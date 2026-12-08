# import base64
# from io import BytesIO

# import cv2
# import numpy as np

# from PIL import Image, UnidentifiedImageError

# from utils.predict import predict_image, load_model
# from utils.image_quality import assess_image_quality
# from utils.gradcam import (
#     generate_gradcam,
#     create_gradcam_overlay,
# )


# def _array_to_base64_png(image_array):
#     """
#     Convert a NumPy RGB image array into a Base64 PNG string.
#     """

#     image_array = np.asarray(
#         image_array
#     )

#     image_array = np.clip(
#         image_array,
#         0,
#         255
#     ).astype(
#         np.uint8
#     )

#     image = Image.fromarray(
#         image_array
#     )

#     buffer = BytesIO()

#     image.save(
#         buffer,
#         format="PNG"
#     )

#     return base64.b64encode(
#         buffer.getvalue()
#     ).decode(
#         "utf-8"
#     )


# def _heatmap_to_base64_png(heatmap):
#     """
#     Convert the normalized Grad-CAM heatmap into
#     a colorized PNG image.
#     """

#     heatmap = np.asarray(
#         heatmap
#     )

#     heatmap = np.clip(
#         heatmap,
#         0,
#         1
#     )

#     heatmap_uint8 = (
#         heatmap * 255
#     ).astype(
#         np.uint8
#     )

#     heatmap_uint8 = cv2.resize(
#         heatmap_uint8,
#         (224, 224),
#         interpolation=cv2.INTER_LINEAR
#     )

#     heatmap_color = cv2.applyColorMap(
#         heatmap_uint8,
#         cv2.COLORMAP_JET
#     )

#     heatmap_color = cv2.cvtColor(
#         heatmap_color,
#         cv2.COLOR_BGR2RGB
#     )

#     image = Image.fromarray(
#         heatmap_color
#     )

#     buffer = BytesIO()

#     image.save(
#         buffer,
#         format="PNG"
#     )

#     return base64.b64encode(
#         buffer.getvalue()
#     ).decode(
#         "utf-8"
#     )


# def predict_uploaded_image(uploaded_file):
#     """
#     Run VisionGuard AI image quality assessment,
#     EfficientNetB0 prediction, and Grad-CAM
#     explainability on an uploaded OCT image.

#     Grad-CAM is handled independently from the
#     prediction pipeline. If Grad-CAM fails,
#     the prediction result is still returned.
#     """

#     if uploaded_file is None:
#         raise ValueError(
#             "No image was uploaded."
#         )

#     try:
#         image = Image.open(
#             uploaded_file
#         )

#         image = image.convert(
#             "RGB"
#         )

#     except (
#         UnidentifiedImageError,
#         OSError,
#         ValueError
#     ) as exc:

#         raise ValueError(
#             "The uploaded file is not a valid image."
#         ) from exc


#     # =========================================================
#     # IMAGE QUALITY
#     # =========================================================

#     try:

#         quality = assess_image_quality(
#             image
#         )

#     except Exception as exc:

#         raise RuntimeError(
#             "The image quality assessment "
#             "could not be completed."
#         ) from exc


#     # =========================================================
#     # AI PREDICTION
#     # =========================================================

#     try:

#         prediction = predict_image(
#             image
#         )

#     except FileNotFoundError as exc:

#         raise RuntimeError(
#             "The VisionGuard AI model "
#             "is not available."
#         ) from exc

#     except Exception as exc:

#         raise RuntimeError(
#             "The AI prediction could not "
#             "be completed."
#         ) from exc


#     # =========================================================
#     # GRAD-CAM
#     # =========================================================

#     gradcam_result = {
#         "available": False,
#         "class_index": int(
#             prediction["predicted_index"]
#         ),
#         "confidence": float(
#             prediction["confidence"]
#         ),
#         "heatmap": None,
#         "overlay": None,
#     }


#     try:

#         # raise RuntimeError(
#         #     "TEST: Simulated Grad-CAM failure."
#         # )
        
#         model = load_model()


#         heatmap, class_index, confidence = (
#             generate_gradcam(
#                 image=image,
#                 model=model,
#                 class_index=prediction[
#                     "predicted_index"
#                 ]
#             )
#         )


#         overlay = create_gradcam_overlay(
#             image=image,
#             heatmap=heatmap,
#             alpha=0.4
#         )


#         heatmap_base64 = (
#             _heatmap_to_base64_png(
#                 heatmap
#             )
#         )


#         overlay_base64 = (
#             _array_to_base64_png(
#                 overlay
#             )
#         )


#         gradcam_result = {
#             "available": True,
#             "class_index": int(
#                 class_index
#             ),
#             "confidence": float(
#                 confidence
#             ),
#             "heatmap": (
#                 "data:image/png;base64,"
#                 + heatmap_base64
#             ),
#             "overlay": (
#                 "data:image/png;base64,"
#                 + overlay_base64
#             ),
#         }


#     except Exception as exc:

#         # -----------------------------------------------------
#         # IMPORTANT:
#         #
#         # Grad-CAM failure must NOT cancel a valid prediction.
#         #
#         # The exception is logged for development/debugging,
#         # while the API continues returning the prediction.
#         # -----------------------------------------------------

#         print(
#             "Grad-CAM generation failed:",
#             repr(exc)
#         )


#     # =========================================================
#     # FINAL RESPONSE
#     # =========================================================

#     return {
#         "quality": quality,

#         **prediction,

#         "gradcam": gradcam_result,
#     }


import base64
from io import BytesIO

import cv2
import numpy as np

from PIL import Image, UnidentifiedImageError

from utils.predict import predict_image, load_model
from utils.image_quality import assess_image_quality


# Limit OpenCV threads to reduce resource usage
cv2.setNumThreads(1)


def _array_to_base64_png(image_array):
    """
    Convert a NumPy RGB image array into a Base64 PNG string.
    """

    image_array = np.asarray(image_array)

    image_array = np.clip(
        image_array,
        0,
        255
    ).astype(np.uint8)

    image = Image.fromarray(image_array)

    buffer = BytesIO()

    image.save(
        buffer,
        format="PNG"
    )

    return base64.b64encode(
        buffer.getvalue()
    ).decode("utf-8")


def _heatmap_to_base64_png(heatmap):
    """
    Convert the normalized Grad-CAM heatmap into
    a colorized PNG image.
    """

    heatmap = np.asarray(heatmap)

    heatmap = np.clip(
        heatmap,
        0,
        1
    )

    heatmap_uint8 = (
        heatmap * 255
    ).astype(np.uint8)

    heatmap_uint8 = cv2.resize(
        heatmap_uint8,
        (224, 224),
        interpolation=cv2.INTER_LINEAR
    )

    heatmap_color = cv2.applyColorMap(
        heatmap_uint8,
        cv2.COLORMAP_JET
    )

    heatmap_color = cv2.cvtColor(
        heatmap_color,
        cv2.COLOR_BGR2RGB
    )

    image = Image.fromarray(heatmap_color)

    buffer = BytesIO()

    image.save(
        buffer,
        format="PNG"
    )

    return base64.b64encode(
        buffer.getvalue()
    ).decode("utf-8")


def predict_uploaded_image(uploaded_file):
    """
    Run VisionGuard AI image quality assessment,
    EfficientNetB0 prediction, and Grad-CAM
    explainability on an uploaded OCT image.

    Grad-CAM is handled independently from the
    prediction pipeline. If Grad-CAM raises a Python
    exception, the prediction result is still returned.
    """

    if uploaded_file is None:
        raise ValueError(
            "No image was uploaded."
        )

    try:

        with Image.open(uploaded_file) as uploaded_image:
            image = uploaded_image.convert("RGB")

    except (
        UnidentifiedImageError,
        OSError,
        ValueError
    ) as exc:

        raise ValueError(
            "The uploaded file is not a valid image."
        ) from exc


    # =========================================================
    # IMAGE QUALITY
    # =========================================================

    try:

        print(
            "Starting image quality assessment...",
            flush=True
        )

        quality = assess_image_quality(image)

        print(
            "Image quality assessment completed.",
            flush=True
        )

    except Exception as exc:

        raise RuntimeError(
            "The image quality assessment "
            "could not be completed."
        ) from exc


    # =========================================================
    # AI PREDICTION
    # =========================================================

    try:

        prediction = predict_image(image)

    except FileNotFoundError as exc:

        raise RuntimeError(
            "The VisionGuard AI model "
            "is not available."
        ) from exc

    except Exception as exc:

        print(
            "AI prediction failed:",
            repr(exc),
            flush=True
        )

        raise RuntimeError(
            "The AI prediction could not "
            "be completed."
        ) from exc


    # =========================================================
    # GRAD-CAM
    # =========================================================

    gradcam_result = {
        "available": False,
        "class_index": int(
            prediction["predicted_index"]
        ),
        "confidence": float(
            prediction["confidence"]
        ),
        "heatmap": None,
        "overlay": None,
    }


    try:

        print(
            "Starting Grad-CAM generation...",
            flush=True
        )

        # Lazy import to avoid loading Grad-CAM
        # unnecessarily during Django startup.
        from utils.gradcam import (
            generate_gradcam,
            create_gradcam_overlay,
        )

        # Reuse the existing cached model.
        model = load_model()

        heatmap, class_index, confidence = (
            generate_gradcam(
                image=image,
                model=model,
                class_index=prediction[
                    "predicted_index"
                ]
            )
        )

        print(
            "Grad-CAM generated successfully.",
            flush=True
        )

        overlay = create_gradcam_overlay(
            image=image,
            heatmap=heatmap,
            alpha=0.4
        )

        heatmap_base64 = (
            _heatmap_to_base64_png(heatmap)
        )

        overlay_base64 = (
            _array_to_base64_png(overlay)
        )

        gradcam_result = {
            "available": True,
            "class_index": int(class_index),
            "confidence": float(confidence),
            "heatmap": (
                "data:image/png;base64,"
                + heatmap_base64
            ),
            "overlay": (
                "data:image/png;base64,"
                + overlay_base64
            ),
        }

        print(
            "Grad-CAM processing completed.",
            flush=True
        )

    except Exception as exc:

        print(
            "Grad-CAM generation failed:",
            repr(exc),
            flush=True
        )


    # =========================================================
    # FINAL RESPONSE
    # =========================================================

    print(
        "Returning final prediction response.",
        flush=True
    )

    return {
        "quality": quality,

        **prediction,

        "gradcam": gradcam_result,
    }
