import json
import logging
import math
import tempfile
import uuid
from io import BytesIO
from pathlib import Path
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, render
from django.views.decorators.http import require_GET
from reports.models import AnalysisRecord

from PIL import Image, UnidentifiedImageError

from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.core.files import File
from django.core.files.base import ContentFile
from django.http import FileResponse, JsonResponse
from django.shortcuts import get_object_or_404, render
from django.views.decorators.http import require_GET, require_POST

from accounts.models import PatientProfile

from .models import AnalysisRecord
from .services import _decode_base64_image, generate_report


logger = logging.getLogger(__name__)

ALLOWED_CLASSES = {
    "CNV",
    "DME",
    "DRUSEN",
    "NORMAL",
}


def _image_as_png_content(image):
    """Convert a PIL image into PNG file content."""
    if image is None:
        return None

    buffer = BytesIO()
    image.convert("RGB").save(buffer, format="PNG")

    return ContentFile(buffer.getvalue())


def _get_prediction_payload(request):
    """Read and validate prediction JSON from the POST request."""
    prediction_json = request.POST.get("prediction")

    if not prediction_json:
        raise ValueError(
            "Prediction data was not provided."
        )

    try:
        prediction = json.loads(prediction_json)
    except (json.JSONDecodeError, TypeError) as exc:
        raise ValueError(
            "Prediction data is not valid JSON."
        ) from exc

    if not isinstance(prediction, dict):
        raise ValueError(
            "Prediction data must be a JSON object."
        )

    predicted_class = prediction.get("predicted_class")
    if predicted_class not in ALLOWED_CLASSES:
        raise ValueError(
            "The prediction contains an invalid disease class."
        )

    try:
        confidence = float(prediction.get("confidence"))
    except (TypeError, ValueError) as exc:
        raise ValueError(
            "The model confidence is missing or invalid."
        ) from exc

    if not math.isfinite(confidence) or not 0 <= confidence <= 1:
        raise ValueError(
            "The model confidence must be between 0 and 1."
        )

    probabilities = prediction.get("probabilities")
    quality = prediction.get("quality")

    if not isinstance(probabilities, dict):
        raise ValueError(
            "The probability distribution is missing."
        )

    if not isinstance(quality, dict):
        raise ValueError(
            "The image quality information is missing."
        )

    # Store a normalized numeric confidence in the record.
    prediction["confidence"] = confidence

    return prediction


def _get_or_create_patient_profile(user):
    """
    Retrieve the current user's profile.

    Defaults preserve the existing report endpoint's behavior for
    accounts that do not yet have a PatientProfile.
    """
    patient, _ = PatientProfile.objects.get_or_create(
        user=user,
        defaults={
            "full_name": (
                user.get_full_name()
                or user.username
            ),
            "age": 1,
            "gender": "Other",
            "contact_number": "",
        },
    )

    return patient


# ============================================================
# REPORT HOME
# ============================================================

# def report_home(request):
#     return render(
#         request,
#         "reports/report.html",
#     )
from django.shortcuts import redirect

@login_required
def report_home(request):
    return redirect("analysis_history")


# ============================================================
# GENERATE REPORT AND SAVE ANALYSIS
# ============================================================

@login_required
@require_POST
def generate_report_view(request):
    uploaded_file = request.FILES.get("image")

    if uploaded_file is None:
        return JsonResponse(
            {
                "success": False,
                "error": "No OCT image was provided.",
            },
            status=400,
        )

    try:
        prediction = _get_prediction_payload(request)

        # Validate the uploaded image and make a PNG copy for storage.
        uploaded_file.seek(0)

        try:
            with Image.open(uploaded_file) as image:
                image.load()
                original_png = _image_as_png_content(
                    image.convert("RGB")
                )
        except (
            UnidentifiedImageError,
            OSError,
            ValueError,
        ) as exc:
            raise ValueError(
                "The uploaded file is not a valid image."
            ) from exc
        finally:
            uploaded_file.seek(0)

        patient = _get_or_create_patient_profile(
            request.user
        )

        analysis_id = uuid.uuid4().hex

        # Generate outside MEDIA_ROOT first. The finished PDF is then
        # saved through the model's FileField storage.
        temporary_directory = (
            Path(tempfile.gettempdir())
            / "visionguard_ai_reports"
        )
        temporary_directory.mkdir(
            parents=True,
            exist_ok=True,
        )

        temporary_pdf_path = (
            temporary_directory
            / f"analysis_{analysis_id}.pdf"
        )

        record = None

        try:
            generated_pdf_path = generate_report(
                uploaded_file=uploaded_file,
                prediction_json=prediction,
                patient=patient,
                output_path=temporary_pdf_path,
            )

            generated_pdf_path = Path(
                generated_pdf_path
            )

            if not generated_pdf_path.is_file():
                raise RuntimeError(
                    "The generated PDF file could not be found."
                )

            gradcam = prediction.get("gradcam")
            if not isinstance(gradcam, dict):
                gradcam = {}

            heatmap_image = _decode_base64_image(
                gradcam.get("heatmap")
            )

            overlay_image = _decode_base64_image(
                gradcam.get("overlay")
            )

            # Backward compatibility with an older response shape.
            if overlay_image is None:
                overlay_image = _decode_base64_image(
                    prediction.get("gradcam_image")
                )

            gradcam_available = bool(
                gradcam.get("available")
                or heatmap_image is not None
                or overlay_image is not None
            )

            record = AnalysisRecord(
                patient=patient,
                predicted_class=prediction["predicted_class"],
                confidence=prediction["confidence"],
                probabilities=prediction["probabilities"],
                image_quality=prediction["quality"],
                gradcam_available=gradcam_available,
            )

            # FileField.save() uses the configured storage backend.
            if original_png is not None:
                record.original_image.save(
                    f"oct_{analysis_id}.png",
                    original_png,
                    save=False,
                )

            heatmap_content = _image_as_png_content(
                heatmap_image
            )
            if heatmap_content is not None:
                record.heatmap_image.save(
                    f"heatmap_{analysis_id}.png",
                    heatmap_content,
                    save=False,
                )

            overlay_content = _image_as_png_content(
                overlay_image
            )
            if overlay_content is not None:
                record.gradcam_overlay.save(
                    f"overlay_{analysis_id}.png",
                    overlay_content,
                    save=False,
                )

            with generated_pdf_path.open("rb") as pdf_file:
                record.pdf_report.save(
                    f"analysis_{analysis_id}.pdf",
                    File(pdf_file),
                    save=False,
                )

            record.save()

        finally:
            # Remove the temporary PDF whether the operation succeeds
            # or fails. The saved FileField copy is retained.
            try:
                temporary_pdf_path.unlink(
                    missing_ok=True
                )
            except OSError:
                logger.warning(
                    "Could not remove temporary report file: %s",
                    temporary_pdf_path,
                )

        request.session["visionguard_report_id"] = record.pk

        return JsonResponse(
            {
                "success": True,
                "message": (
                    "VisionGuard AI report generated and saved."
                ),
                "download_url": "/reports/download/",
                "analysis_id": record.pk,
            },
            status=200,
        )

    except ValueError as exc:
        return JsonResponse(
            {
                "success": False,
                "error": str(exc),
            },
            status=400,
        )

    except RuntimeError as exc:
        logger.exception(
            "VisionGuard report generation failed."
        )
        return JsonResponse(
            {
                "success": False,
                "error": str(exc),
            },
            status=500,
        )

    except Exception:
        logger.exception(
            "VisionGuard analysis persistence failed."
        )
        return JsonResponse(
            {
                "success": False,
                "error": (
                    "The analysis or PDF could not be saved. "
                    "Check the Django terminal for details."
                ),
            },
            status=500,
        )


# ============================================================
# DOWNLOAD MOST RECENT REPORT FOR THIS SESSION
# ============================================================

@login_required
@require_GET
def download_report(request):
    record_id = request.session.get(
        "visionguard_report_id"
    )

    if not record_id:
        return JsonResponse(
            {
                "success": False,
                "error": (
                    "No report is available. Generate a report first."
                ),
            },
            status=404,
        )

    record = get_object_or_404(
        AnalysisRecord,
        pk=record_id,
        patient__user=request.user,
    )

    if not record.pdf_report:
        return JsonResponse(
            {
                "success": False,
                "error": "The saved PDF report is unavailable.",
            },
            status=404,
        )

    try:
        pdf_file = record.pdf_report.open("rb")
    except (OSError, ValueError):
        logger.exception(
            "Could not open saved PDF for analysis %s.",
            record.pk,
        )
        return JsonResponse(
            {
                "success": False,
                "error": "The saved PDF report could not be opened.",
            },
            status=404,
        )

    return FileResponse(
        pdf_file,
        as_attachment=True,
        filename=f"VisionGuard_Analysis_{record.pk}.pdf",
        content_type="application/pdf",
    )


# ============================================================
# AUTHENTICATED ACCESS TO SAVED ANALYSIS FILES
# ============================================================

@login_required
@require_GET
def analysis_file(request, record_id, file_kind):
    """
    Serve a saved file only if it belongs to the logged-in patient.

    Supported file_kind values:
      original, heatmap, overlay, pdf
    """
    record = get_object_or_404(
        AnalysisRecord,
        pk=record_id,
        patient__user=request.user,
    )

    file_fields = {
        "original": record.original_image,
        "heatmap": record.heatmap_image,
        "overlay": record.gradcam_overlay,
        "pdf": record.pdf_report,
    }

    requested_file = file_fields.get(file_kind)

    if requested_file is None:
        return JsonResponse(
            {
                "success": False,
                "error": "Unsupported analysis file type.",
            },
            status=400,
        )

    if not requested_file:
        return JsonResponse(
            {
                "success": False,
                "error": "This file is not available for the analysis.",
            },
            status=404,
        )

    content_types = {
        "original": "image/png",
        "heatmap": "image/png",
        "overlay": "image/png",
        "pdf": "application/pdf",
    }

    try:
        file_handle = requested_file.open("rb")
    except (OSError, ValueError):
        logger.exception(
            "Could not open %s file for analysis %s.",
            file_kind,
            record.pk,
        )
        return JsonResponse(
            {
                "success": False,
                "error": "The requested file could not be opened.",
            },
            status=404,
        )

    return FileResponse(
        file_handle,
        as_attachment=(file_kind == "pdf"),
        filename=Path(requested_file.name).name,
        content_type=content_types[file_kind],
    )
    

# ============================================================
# PATIENT ANALYSIS HISTORY
# ============================================================

@login_required
@require_GET
def analysis_history(request):
    """
    Show only analysis records belonging to the logged-in patient.
    """
    from django.core.paginator import Paginator

    patient = PatientProfile.objects.filter(
        user=request.user
    ).first()

    if patient is None:
        records = AnalysisRecord.objects.none()
    else:
        records = AnalysisRecord.objects.filter(
            patient=patient
        ).order_by("-created_at")

    paginator = Paginator(records, 10)
    page_obj = paginator.get_page(
        request.GET.get("page")
    )

    return render(
        request,
        "reports/history.html",
        {
            "page_obj": page_obj,
            "records": page_obj.object_list,
            "patient": patient,
        },
    )
    

# ============================================================
# PATIENT ANALYSIS DETAIL
# ============================================================

@login_required
@require_GET
def analysis_detail(request, record_id):
    """
    Display one analysis record belonging to the logged-in patient.
    """
    record = get_object_or_404(
        AnalysisRecord.objects.select_related("patient"),
        pk=record_id,
        patient__user=request.user,
    )

    return render(
        request,
        "reports/analysis_detail.html",
        {
            "record": record,
            "patient": record.patient,
        },
    )

