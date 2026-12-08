
# import numpy as np
# import tensorflow as tf
# import cv2

# from PIL import Image

# from .preprocess import preprocess_image


# # ============================================================
# # CLASS NAMES
# # ============================================================

# CLASS_NAMES = [
#     "CNV",
#     "DME",
#     "DRUSEN",
#     "NORMAL"
# ]


# # ============================================================
# # GRAD-CAM TARGET LAYER
# # ============================================================

# TARGET_LAYER_NAME = "top_conv"


# # ============================================================
# # GENERATE GRAD-CAM
# # ============================================================

# def generate_gradcam(
#     image,
#     model,
#     class_index=None
# ):

#     # --------------------------------------------------------
#     # PREPROCESS IMAGE
#     # --------------------------------------------------------

#     processed_image = preprocess_image(
#         image
#     )


#     # --------------------------------------------------------
#     # GET OUTER MODEL LAYERS
#     # --------------------------------------------------------

#     augmentation_layer = model.get_layer(
#         "data_augmentation"
#     )

#     efficientnet = model.get_layer(
#         "efficientnetb0"
#     )


#     # --------------------------------------------------------
#     # GET TARGET CONVOLUTIONAL LAYER
#     # --------------------------------------------------------

#     target_layer = efficientnet.get_layer(
#         TARGET_LAYER_NAME
#     )


#     # --------------------------------------------------------
#     # CREATE INPUT TENSOR
#     # --------------------------------------------------------

#     model_input = model.input


#     # --------------------------------------------------------
#     # PASS THROUGH DATA AUGMENTATION
#     # --------------------------------------------------------

#     augmentation_output = augmentation_layer(
#         model_input,
#         training=False
#     )


#     # --------------------------------------------------------
#     # CREATE GRAD-CAM MODEL
#     # --------------------------------------------------------
#     #
#     # We create the graph again using the actual connected
#     # tensors instead of directly using target_layer.output.
#     #
#     # This fixes the:
#     #
#     # "Output with path 0 is not connected to inputs"
#     #
#     # error caused by the nested EfficientNetB0 model.
#     # --------------------------------------------------------

#     grad_model = tf.keras.models.Model(
#         inputs=model_input,
#         outputs=[
#             efficientnet(
#                 augmentation_output,
#                 training=False
#             ),
#             model(
#                 model_input,
#                 training=False
#             )
#         ]
#     )


#     # --------------------------------------------------------
#     # CREATE EFFICIENTNET INTERNAL GRAD-CAM MODEL
#     # --------------------------------------------------------

#     efficientnet_grad_model = tf.keras.models.Model(
#         inputs=efficientnet.input,
#         outputs=[
#             target_layer.output,
#             efficientnet.output
#         ]
#     )


#     # --------------------------------------------------------
#     # FORWARD PASS
#     # --------------------------------------------------------

#     with tf.GradientTape() as tape:

#         # Apply augmentation
#         augmented_image = augmentation_layer(
#             processed_image,
#             training=False
#         )

#         # Get EfficientNet input/output
#         conv_outputs, efficientnet_output = (
#             efficientnet_grad_model(
#                 augmented_image,
#                 training=False
#             )
#         )

#         # Continue through outer model
#         gap_output = model.get_layer(
#             "global_average_pooling2d"
#         )(efficientnet_output)

#         dropout_output = model.get_layer(
#             "dropout"
#         )(gap_output, training=False)

#         predictions = model.get_layer(
#             "disease_prediction"
#         )(dropout_output)

#         # ----------------------------------------------------
#         # SELECT CLASS
#         # ----------------------------------------------------

#         predicted_index = tf.argmax(
#             predictions[0]
#         )

#         if class_index is None:

#             class_index = int(
#                 predicted_index.numpy()
#             )

#         class_score = predictions[
#             :,
#             class_index
#         ]


#     # --------------------------------------------------------
#     # CALCULATE GRADIENTS
#     # --------------------------------------------------------

#     gradients = tape.gradient(
#         class_score,
#         conv_outputs
#     )


#     # --------------------------------------------------------
#     # GLOBAL AVERAGE POOLING
#     # --------------------------------------------------------

#     pooled_gradients = tf.reduce_mean(
#         gradients,
#         axis=(1, 2)
#     )


#     # --------------------------------------------------------
#     # REMOVE BATCH DIMENSION
#     # --------------------------------------------------------

#     conv_outputs = conv_outputs[0]

#     pooled_gradients = pooled_gradients[0]


#     # --------------------------------------------------------
#     # WEIGHT FEATURE MAPS
#     # --------------------------------------------------------

#     conv_outputs = (
#         conv_outputs
#         * pooled_gradients
#     )


#     # --------------------------------------------------------
#     # CREATE HEATMAP
#     # --------------------------------------------------------

#     heatmap = tf.reduce_sum(
#         conv_outputs,
#         axis=-1
#     )


#     # --------------------------------------------------------
#     # REMOVE NEGATIVE VALUES
#     # --------------------------------------------------------

#     heatmap = tf.maximum(
#         heatmap,
#         0
#     )


#     # --------------------------------------------------------
#     # NORMALIZE HEATMAP
#     # --------------------------------------------------------

#     max_value = tf.reduce_max(
#         heatmap
#     )

#     if float(max_value.numpy()) > 0:

#         heatmap = (
#             heatmap
#             / max_value
#         )


#     heatmap = heatmap.numpy()


#     # --------------------------------------------------------
#     # GET MODEL SCORE
#     # --------------------------------------------------------

#     predictions = predictions[0].numpy()

#     confidence = float(
#         predictions[class_index]
#     )


#     # --------------------------------------------------------
#     # RETURN RESULTS
#     # --------------------------------------------------------

#     return (
#         heatmap,
#         class_index,
#         confidence
#     )


# # ============================================================
# # CREATE GRAD-CAM OVERLAY
# # ============================================================

# def create_gradcam_overlay(
#     image,
#     heatmap,
#     alpha=0.4
# ):

#     # --------------------------------------------------------
#     # LOAD ORIGINAL IMAGE
#     # --------------------------------------------------------

#     if isinstance(
#         image,
#         Image.Image
#     ):

#         original = image.convert(
#             "RGB"
#         )

#     else:

#         original = Image.open(
#             image
#         ).convert(
#             "RGB"
#         )


#     # --------------------------------------------------------
#     # RESIZE ORIGINAL IMAGE
#     # --------------------------------------------------------

#     original = original.resize(
#         (224, 224)
#     )

#     original = np.array(
#         original
#     )


#     # --------------------------------------------------------
#     # RESIZE HEATMAP
#     # --------------------------------------------------------

#     heatmap_resized = cv2.resize(
#         heatmap,
#         (224, 224)
#     )


#     # --------------------------------------------------------
#     # CONVERT HEATMAP TO UINT8
#     # --------------------------------------------------------

#     heatmap_uint8 = np.uint8(
#         255 * heatmap_resized
#     )


#     # --------------------------------------------------------
#     # APPLY COLOR MAP
#     # --------------------------------------------------------

#     heatmap_color = cv2.applyColorMap(
#         heatmap_uint8,
#         cv2.COLORMAP_JET
#     )


#     # --------------------------------------------------------
#     # BGR → RGB
#     # --------------------------------------------------------

#     heatmap_color = cv2.cvtColor(
#         heatmap_color,
#         cv2.COLOR_BGR2RGB
#     )


#     # --------------------------------------------------------
#     # CREATE OVERLAY
#     # --------------------------------------------------------

#     overlay = cv2.addWeighted(
#         original,
#         1 - alpha,
#         heatmap_color,
#         alpha,
#         0
#     )


#     return overlay



import numpy as np
import cv2

from PIL import Image

from .preprocess import preprocess_image


# ============================================================
# CLASS NAMES
# ============================================================

CLASS_NAMES = [
    "CNV",
    "DME",
    "DRUSEN",
    "NORMAL"
]


# ============================================================
# GRAD-CAM CONFIGURATION
# ============================================================

TARGET_LAYER_NAME = "top_conv"

_feature_model = None
_cached_model = None


# ============================================================
# GRAD-CAM FEATURE MODEL
# ============================================================

def get_feature_model(model):
    """
    Create the feature extraction model once
    and reuse it for subsequent requests.
    """

    global _feature_model
    global _cached_model

    import tensorflow as tf

    if _feature_model is None or _cached_model is not model:

        efficientnet = model.get_layer(
            "efficientnetb0"
        )

        target_layer = efficientnet.get_layer(
            TARGET_LAYER_NAME
        )

        _feature_model = tf.keras.Model(
            inputs=efficientnet.input,
            outputs=target_layer.output
        )

        _cached_model = model

        print(
            "Grad-CAM feature model initialized.",
            flush=True
        )

    return _feature_model


# ============================================================
# GENERATE GRAD-CAM
# ============================================================

def generate_gradcam(
    image,
    model,
    class_index=None
):

    import tensorflow as tf

    processed_image = preprocess_image(image)

    augmentation_layer = model.get_layer(
        "data_augmentation"
    )

    efficientnet = model.get_layer(
        "efficientnetb0"
    )

    feature_model = get_feature_model(model)

    # ========================================================
    # FEATURE EXTRACTION WITHOUT GRADIENT TRACKING
    # ========================================================

    augmented_image = augmentation_layer(
        processed_image,
        training=False
    )

    conv_outputs = feature_model(
        augmented_image,
        training=False
    )

    # ========================================================
    # GRADIENT TRACKING
    # ========================================================

    with tf.GradientTape(
        watch_accessed_variables=False
    ) as tape:

        tape.watch(conv_outputs)

        # Remaining EfficientNetB0 layers
        x = efficientnet.get_layer(
            "top_bn"
        )(conv_outputs, training=False)

        x = efficientnet.get_layer(
            "top_activation"
        )(x)

        # Outer classification model
        x = model.get_layer(
            "global_average_pooling2d"
        )(x)

        x = model.get_layer(
            "dropout"
        )(x, training=False)

        predictions = model.get_layer(
            "disease_prediction"
        )(x)

        if class_index is None:

            class_index = int(
                tf.argmax(predictions[0]).numpy()
            )

        class_index = int(class_index)

        class_score = predictions[:, class_index]

    # ========================================================
    # CALCULATE GRADIENTS
    # ========================================================

    gradients = tape.gradient(
        class_score,
        conv_outputs
    )

    if gradients is None:

        raise RuntimeError(
            "Unable to calculate Grad-CAM gradients."
        )

    # ========================================================
    # GLOBAL AVERAGE POOLING
    # ========================================================

    pooled_gradients = tf.reduce_mean(
        gradients,
        axis=(1, 2)
    )

    # ========================================================
    # WEIGHT FEATURE MAPS
    # ========================================================

    weighted_features = (
        conv_outputs[0] * pooled_gradients[0]
    )

    heatmap = tf.reduce_sum(
        weighted_features,
        axis=-1
    )

    # Remove negative values
    heatmap = tf.maximum(
        heatmap,
        0
    )

    # Normalize heatmap
    heatmap = tf.math.divide_no_nan(
        heatmap,
        tf.reduce_max(heatmap)
    )

    confidence = float(
        predictions[0, class_index].numpy()
    )

    heatmap = heatmap.numpy()

    return (
        heatmap,
        class_index,
        confidence
    )


# ============================================================
# CREATE GRAD-CAM OVERLAY
# ============================================================

def create_gradcam_overlay(
    image,
    heatmap,
    alpha=0.4
):

    if isinstance(image, Image.Image):

        original = image.convert("RGB")

    else:

        with Image.open(image) as img:
            original = img.convert("RGB")

    # Resize original image
    original = original.resize(
        (224, 224)
    )

    original = np.asarray(
        original,
        dtype=np.uint8
    )

    # Resize heatmap
    heatmap_resized = cv2.resize(
        heatmap,
        (224, 224)
    )

    heatmap_uint8 = np.uint8(
        255 * np.clip(
            heatmap_resized,
            0,
            1
        )
    )

    # Apply color map
    heatmap_color = cv2.applyColorMap(
        heatmap_uint8,
        cv2.COLORMAP_JET
    )

    heatmap_color = cv2.cvtColor(
        heatmap_color,
        cv2.COLOR_BGR2RGB
    )

    # Create overlay
    overlay = cv2.addWeighted(
        original,
        1 - alpha,
        heatmap_color,
        alpha,
        0
    )

    return overlay
