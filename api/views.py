from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.http import require_POST

from .services import predict_uploaded_image


@login_required
@require_POST
def predict(request):
    """
    API endpoint for OCT image prediction.

    Expects:

        POST /api/predict/

    with multipart/form-data:

        image=<OCT image>

    Returns:

        Image quality assessment
        AI prediction
        Confidence
        Probability distribution
    """

    # --------------------------------------------------------
    # GET UPLOADED IMAGE
    # --------------------------------------------------------

    uploaded_file = request.FILES.get(
        "image"
    )

    # --------------------------------------------------------
    # NO IMAGE
    # --------------------------------------------------------

    if not uploaded_file:

        return JsonResponse(
            {
                "success": False,
                "error": (
                    "No image was uploaded. "
                    "Please select an OCT image first."
                )
            },
            status=400
        )

    # --------------------------------------------------------
    # BASIC FILE TYPE CHECK
    # --------------------------------------------------------

    allowed_types = {
        "image/jpeg",
        "image/png",
    }

    content_type = (
        uploaded_file.content_type or ""
    ).lower()

    if content_type not in allowed_types:

        return JsonResponse(
            {
                "success": False,
                "error": (
                    "Unsupported image format. "
                    "Please upload a JPG, JPEG or PNG image."
                )
            },
            status=400
        )

    # --------------------------------------------------------
    # PROCESS IMAGE
    # --------------------------------------------------------

    try:

        result = predict_uploaded_image(
            uploaded_file
        )

        # ----------------------------------------------------
        # SAFETY CHECK
        # ----------------------------------------------------

        if not isinstance(
            result,
            dict
        ):

            return JsonResponse(
                {
                    "success": False,
                    "error": (
                        "The AI service returned an "
                        "invalid response."
                    )
                },
                status=500
            )

        return JsonResponse(
            {
                "success": True,
                "prediction": result
            },
            status=200
        )

    # --------------------------------------------------------
    # INVALID IMAGE
    # --------------------------------------------------------

    except ValueError as exc:

        return JsonResponse(
            {
                "success": False,
                "error": str(exc)
            },
            status=400
        )

    # --------------------------------------------------------
    # AI / MODEL FAILURE
    # --------------------------------------------------------

    except RuntimeError as exc:

        return JsonResponse(
            {
                "success": False,
                "error": str(exc)
            },
            status=500
        )

    # --------------------------------------------------------
    # UNEXPECTED ERROR
    # --------------------------------------------------------

    except Exception:

        return JsonResponse(
            {
                "success": False,
                "error": (
                    "An unexpected error occurred "
                    "while processing the image. "
                    "Please try again."
                )
            },
            status=500
        )