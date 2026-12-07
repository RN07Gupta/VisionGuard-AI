import base64
import binascii
import json
from io import BytesIO

from PIL import Image, UnidentifiedImageError

from utils.report_generator import generate_pdf_report


def _decode_base64_image(data):
    """
    Decode a Base64 string or data URL into an RGB PIL Image.
    Invalid or missing image data returns None.
    """
    if not data or not isinstance(data, str):
        return None

    try:
        if "," in data:
            _, encoded_data = data.split(",", 1)
        else:
            encoded_data = data

        image_bytes = base64.b64decode(
            encoded_data,
            validate=True,
        )

        with Image.open(BytesIO(image_bytes)) as image:
            image.load()
            return image.convert("RGB")

    except (
        ValueError,
        TypeError,
        binascii.Error,
        UnidentifiedImageError,
        OSError,
    ):
        return None


def _parse_prediction_json(prediction_json):
    """Parse and validate the prediction payload."""
    if not prediction_json:
        raise ValueError("Prediction data was not provided.")

    if isinstance(prediction_json, dict):
        prediction = prediction_json
    else:
        try:
            prediction = json.loads(prediction_json)
        except (json.JSONDecodeError, TypeError) as exc:
            raise ValueError(
                "The prediction data is invalid."
            ) from exc

    if not isinstance(prediction, dict):
        raise ValueError(
            "The prediction data has an invalid format."
        )

    return prediction


def generate_report(
    uploaded_file,
    prediction_json,
    patient=None,
    output_path=None,
):
    """
    Generate a VisionGuard AI PDF report.

    output_path, when provided, determines where the PDF is written.
    """
    if uploaded_file is None:
        raise ValueError("No OCT image was provided.")

    prediction = _parse_prediction_json(prediction_json)

    predicted_class = prediction.get("predicted_class")
    confidence = prediction.get("confidence")
    probabilities = prediction.get("probabilities")
    quality = prediction.get("quality")

    if predicted_class not in {
        "CNV",
        "DME",
        "DRUSEN",
        "NORMAL",
    }:
        raise ValueError(
            "The prediction contains an invalid disease class."
        )

    if confidence is None:
        raise ValueError(
            "The model confidence is missing."
        )

    try:
        confidence = float(confidence)
    except (TypeError, ValueError) as exc:
        raise ValueError(
            "The model confidence is invalid."
        ) from exc

    if not 0.0 <= confidence <= 1.0:
        raise ValueError(
            "The model confidence must be between 0 and 1."
        )

    if not isinstance(probabilities, dict):
        raise ValueError(
            "The probability distribution is missing."
        )

    if not isinstance(quality, dict):
        raise ValueError(
            "The image quality information is missing."
        )

    try:
        uploaded_file.seek(0)

        with Image.open(uploaded_file) as image:
            image.load()
            original_image = image.convert("RGB")

    except (
        UnidentifiedImageError,
        OSError,
        ValueError,
    ) as exc:
        raise ValueError(
            "The uploaded file is not a valid image."
        ) from exc
    finally:
        try:
            uploaded_file.seek(0)
        except (AttributeError, OSError):
            pass

    gradcam = prediction.get("gradcam")
    heatmap_image = None
    overlay_image = None

    if isinstance(gradcam, dict):
        heatmap_image = _decode_base64_image(
            gradcam.get("heatmap")
        )
        overlay_image = _decode_base64_image(
            gradcam.get("overlay")
        )

    # Support older prediction responses.
    if overlay_image is None:
        overlay_image = _decode_base64_image(
            prediction.get("gradcam_image")
        )

    try:
        report_path = generate_pdf_report(
            predicted_class=predicted_class,
            model_score=confidence,
            probabilities=probabilities,
            quality=quality,
            original_image=original_image,
            heatmap_image=heatmap_image,
            overlay_image=overlay_image,
            patient=patient,
            output_path=output_path,
        )

    except TypeError as exc:
        raise RuntimeError(
            "The report generator has an incompatible function "
            "signature. Check utils/report_generator.py."
        ) from exc

    except Exception as exc:
        raise RuntimeError(
            "The VisionGuard AI PDF report could not be generated."
        ) from exc

    if report_path is None:
        raise RuntimeError(
            "The report generator did not return a PDF path."
        )

    return report_path