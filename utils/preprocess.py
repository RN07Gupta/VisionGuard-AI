# from PIL import Image
# import numpy as np


# IMAGE_SIZE = (224, 224)


# def load_image(image):
#     """
#     Load an image and convert it to RGB.

#     Parameters
#     ----------
#     image : str, Path, PIL.Image.Image
#         Image path or PIL image.

#     Returns
#     -------
#     PIL.Image.Image
#         RGB image.
#     """

#     if isinstance(image, Image.Image):
#         img = image

#     else:
#         img = Image.open(image)

#     img = img.convert("RGB")

#     return img


# def preprocess_image(image):
#     """
#     Prepare an OCT image for model prediction.

#     Parameters
#     ----------
#     image : str, Path, PIL.Image.Image
#         Input OCT image.

#     Returns
#     -------
#     np.ndarray
#         Image array with shape:
#         (1, 224, 224, 3)
#     """

#     img = load_image(image)

#     img = img.resize(
#         IMAGE_SIZE,
#         Image.Resampling.LANCZOS
#     )

#     image_array = np.array(
#         img,
#         dtype=np.float32
#     )

#     image_array = np.expand_dims(
#         image_array,
#         axis=0
#     )

#     return image_array


from PIL import Image
import numpy as np


IMAGE_SIZE = (224, 224)


def load_image(image):
    """
    Load an image and ensure RGB format.
    """

    if isinstance(image, Image.Image):

        if image.mode == "RGB":
            return image

        return image.convert("RGB")

    with Image.open(image) as img:
        return img.convert("RGB")


def preprocess_image(image):
    """
    Prepare an OCT image for model prediction.

    Output shape: (1, 224, 224, 3)
    """

    img = load_image(image)

    img = img.resize(
        IMAGE_SIZE,
        Image.Resampling.LANCZOS
    )

    image_array = np.asarray(
        img,
        dtype=np.float32
    )

    return np.expand_dims(
        image_array,
        axis=0
    )
