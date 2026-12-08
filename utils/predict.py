# from pathlib import Path

# import numpy as np
# import tensorflow as tf

# from .preprocess import preprocess_image


# # ============================================================
# # PROJECT PATHS
# # ============================================================

# PROJECT_ROOT = Path(__file__).resolve().parent.parent

# MODEL_PATH = (
#     PROJECT_ROOT
#     / "models"
#     / "eye_disease_model.keras"
# )


# # ============================================================
# # MODEL CONFIGURATION
# # ============================================================

# CLASS_NAMES = [
#     "CNV",
#     "DME",
#     "DRUSEN",
#     "NORMAL"
# ]


# # ============================================================
# # MODEL LOADING
# # ============================================================

# _model = None


# def load_model():
#     """
#     Load the trained VisionGuard AI model.

#     The model is loaded only once and then reused.
#     """

#     global _model

#     if _model is None:

#         if not MODEL_PATH.exists():

#             raise FileNotFoundError(
#                 f"Model file not found:\n{MODEL_PATH}\n\n"
#                 "Please complete Phase 1 model training first."
#             )

#         _model = tf.keras.models.load_model(
#             MODEL_PATH
#         )

#     return _model


# # ============================================================
# # PREDICTION
# # ============================================================

# def predict_image(image):
#     """
#     Predict the disease class for an OCT image.

#     Parameters
#     ----------
#     image : str, Path, PIL.Image.Image
#         OCT image.

#     Returns
#     -------
#     dict
#         Prediction information containing:

#         predicted_class
#         predicted_index
#         confidence
#         probabilities
#     """

#     model = load_model()

#     processed_image = preprocess_image(
#         image
#     )

#     predictions = model.predict(
#         processed_image,
#         verbose=0
#     )

#     probabilities = predictions[0]

#     predicted_index = int(
#         np.argmax(probabilities)
#     )

#     predicted_class = CLASS_NAMES[
#         predicted_index
#     ]

#     confidence = float(
#         probabilities[predicted_index]
#     )

#     probability_dict = {
#         class_name: float(probability)
#         for class_name, probability
#         in zip(
#             CLASS_NAMES,
#             probabilities
#         )
#     }

#     result = {
#         "predicted_class": predicted_class,

#         "predicted_index": predicted_index,

#         "confidence": confidence,

#         "confidence_percentage": (
#             confidence * 100
#         ),

#         "probabilities": probability_dict
#     }

#     return result


from pathlib import Path

import numpy as np

from .preprocess import preprocess_image


# ============================================================
# PROJECT PATHS
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

MODEL_PATH = (
    PROJECT_ROOT
    / "models"
    / "eye_disease_model.keras"
)


# ============================================================
# MODEL CONFIGURATION
# ============================================================

CLASS_NAMES = [
    "CNV",
    "DME",
    "DRUSEN",
    "NORMAL"
]


# ============================================================
# MODEL LOADING
# ============================================================

_model = None


def load_model():
    """
    Load the trained model only once
    and reuse it for subsequent requests.
    """

    global _model

    if _model is None:

        import tensorflow as tf

        if not MODEL_PATH.exists():
            raise FileNotFoundError(
                f"Model file not found: {MODEL_PATH}"
            )

        print("Loading VisionGuard AI model...", flush=True)

        _model = tf.keras.models.load_model(
            MODEL_PATH,
            compile=False
        )

        print("Model loaded successfully.", flush=True)

    return _model


# ============================================================
# PREDICTION
# ============================================================

def predict_image(image):
    """
    Predict the disease class for an OCT image.
    """

    model = load_model()

    processed_image = preprocess_image(image)

    print("Starting AI prediction...", flush=True)

    predictions = model(
        processed_image,
        training=False
    ).numpy()

    probabilities = predictions[0]

    predicted_index = int(
        np.argmax(probabilities)
    )

    predicted_class = CLASS_NAMES[
        predicted_index
    ]

    confidence = float(
        probabilities[predicted_index]
    )

    probability_dict = {
        class_name: float(probability)
        for class_name, probability
        in zip(CLASS_NAMES, probabilities)
    }

    result = {
        "predicted_class": predicted_class,

        "predicted_index": predicted_index,

        "confidence": confidence,

        "confidence_percentage": confidence * 100,

        "probabilities": probability_dict
    }

    print("AI prediction completed.", flush=True)

    return result
