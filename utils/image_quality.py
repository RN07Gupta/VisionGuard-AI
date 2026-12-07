
import cv2
import numpy as np

from PIL import Image


# ============================================================
# IMAGE QUALITY ASSESSMENT
# ============================================================

def assess_image_quality(image):
    """
    Assess the basic quality of an OCT image.

    Checks:
    - Resolution
    - Brightness
    - Contrast
    - Sharpness

    Parameters
    ----------
    image : str, Path, PIL.Image.Image

    Returns
    -------
    dict
        Image quality information.
    """

    # --------------------------------------------------------
    # LOAD IMAGE
    # --------------------------------------------------------

    if isinstance(
        image,
        Image.Image
    ):

        pil_image = image.convert(
            "RGB"
        )

    else:

        pil_image = Image.open(
            image
        ).convert(
            "RGB"
        )


    # --------------------------------------------------------
    # CONVERT TO NUMPY
    # --------------------------------------------------------

    image_array = np.array(
        pil_image
    )


    # --------------------------------------------------------
    # IMAGE DIMENSIONS
    # --------------------------------------------------------

    width, height = pil_image.size


    # --------------------------------------------------------
    # GRAYSCALE IMAGE
    # --------------------------------------------------------

    gray_image = cv2.cvtColor(
        image_array,
        cv2.COLOR_RGB2GRAY
    )


    # --------------------------------------------------------
    # BRIGHTNESS
    # --------------------------------------------------------

    brightness = float(
        np.mean(gray_image)
    )


    # --------------------------------------------------------
    # CONTRAST
    # --------------------------------------------------------

    contrast = float(
        np.std(gray_image)
    )


    # --------------------------------------------------------
    # SHARPNESS
    # --------------------------------------------------------
    #
    # Variance of Laplacian is a commonly used
    # image sharpness indicator.
    #
    # Higher value generally means a sharper image.
    # --------------------------------------------------------

    sharpness = float(
        cv2.Laplacian(
            gray_image,
            cv2.CV_64F
        ).var()
    )


    # --------------------------------------------------------
    # RESOLUTION CHECK
    # --------------------------------------------------------

    resolution_ok = (
        width >= 100
        and height >= 100
    )


    # --------------------------------------------------------
    # BRIGHTNESS CHECK
    # --------------------------------------------------------

    brightness_ok = (
        30 <= brightness <= 225
    )


    # --------------------------------------------------------
    # CONTRAST CHECK
    # --------------------------------------------------------

    contrast_ok = (
        contrast >= 15
    )


    # --------------------------------------------------------
    # SHARPNESS CHECK
    # --------------------------------------------------------

    sharpness_ok = (
        sharpness >= 50
    )


    # --------------------------------------------------------
    # OVERALL QUALITY
    # --------------------------------------------------------

    checks = [
        resolution_ok,
        brightness_ok,
        contrast_ok,
        sharpness_ok
    ]

    passed_checks = sum(
        checks
    )

    if passed_checks == 4:

        quality_status = "Good"

    elif passed_checks >= 2:

        quality_status = "Acceptable"

    else:

        quality_status = "Poor"


    # --------------------------------------------------------
    # RETURN RESULTS
    # --------------------------------------------------------

    return {

        "width": width,

        "height": height,

        "brightness": brightness,

        "contrast": contrast,

        "sharpness": sharpness,

        "resolution_ok": resolution_ok,

        "brightness_ok": brightness_ok,

        "contrast_ok": contrast_ok,

        "sharpness_ok": sharpness_ok,

        "passed_checks": passed_checks,

        "total_checks": 4,

        "quality_status": quality_status
    }

