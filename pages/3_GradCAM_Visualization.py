
import streamlit as st

from PIL import Image

import matplotlib.pyplot as plt

import tensorflow as tf

from utils.predict import predict_image
from utils.gradcam import (
    generate_gradcam,
    create_gradcam_overlay,
    CLASS_NAMES
)

from utils.style import apply_custom_css


st.set_page_config(
    page_title="Disease Prediction | VisionGuard AI",
    page_icon="🔬",
    layout="wide"
)

apply_custom_css()

# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Grad-CAM | VisionGuard AI",
    page_icon="🧠",
    layout="wide"
)


# ============================================================
# PAGE TITLE
# ============================================================

st.title(
    "🧠 Grad-CAM Visualization"
)

st.write(
    """
    Visualize the regions of an OCT image that contributed
    to the VisionGuard AI model's prediction using
    Grad-CAM (Gradient-weighted Class Activation Mapping).
    """
)


# ============================================================
# MEDICAL / EXPLAINABILITY NOTE
# ============================================================

st.info(
    """
    Grad-CAM highlights image regions that contributed
    to the model's prediction.

    It is an explainability technique and does not prove
    that a highlighted region contains a disease.
    """
)


st.divider()


# ============================================================
# MODEL LOADING
# ============================================================

@st.cache_resource
def load_visionguard_model():

    model = tf.keras.models.load_model(
        "models/best_eye_disease_model.keras"
    )

    return model


# ============================================================
# IMAGE UPLOADER
# ============================================================

uploaded_file = st.file_uploader(
    "Upload an OCT retinal image",
    type=[
        "jpg",
        "jpeg",
        "png"
    ]
)


# ============================================================
# PROCESS IMAGE
# ============================================================

if uploaded_file is not None:

    # --------------------------------------------------------
    # LOAD IMAGE
    # --------------------------------------------------------

    image = Image.open(
        uploaded_file
    ).convert("RGB")


    # --------------------------------------------------------
    # DISPLAY UPLOADED IMAGE
    # --------------------------------------------------------

    st.subheader(
        "Uploaded OCT Image"
    )

    st.image(
        image,
        caption="Original OCT Image",
        width=500
    )


    st.divider()


    # ========================================================
    # GENERATE ANALYSIS
    # ========================================================

    if st.button(
        "🧠 Generate Grad-CAM",
        type="primary"
    ):

        try:

            # ------------------------------------------------
            # LOAD MODEL
            # ------------------------------------------------

            with st.spinner(
                "Loading VisionGuard AI model..."
            ):

                model = load_visionguard_model()


            # ------------------------------------------------
            # PREDICTION
            # ------------------------------------------------

            with st.spinner(
                "Analyzing image..."
            ):

                prediction_result = predict_image(
                    image
                )


            predicted_class = (
                prediction_result[
                    "predicted_class"
                ]
            )

            confidence = (
                prediction_result[
                    "confidence"
                ]
            )


            # ------------------------------------------------
            # GRAD-CAM
            # ------------------------------------------------

            with st.spinner(
                "Generating Grad-CAM visualization..."
            ):

                heatmap, predicted_index, confidence = (
                    generate_gradcam(
                        image,
                        model
                    )
                )


            predicted_class = (
                CLASS_NAMES[
                    predicted_index
                ]
            )


            # ------------------------------------------------
            # CREATE OVERLAY
            # ------------------------------------------------

            overlay = create_gradcam_overlay(
                image,
                heatmap,
                alpha=0.4
            )


            # =================================================
            # PREDICTION RESULT
            # =================================================

            st.subheader(
                "Prediction Result"
            )

            result_col1, result_col2 = (
                st.columns(2)
            )


            with result_col1:

                st.success(
                    f"Predicted Class: "
                    f"{predicted_class}"
                )


            with result_col2:

                st.metric(
                    "Model Score",
                    f"{confidence * 100:.2f}%"
                )


            st.divider()


            # =================================================
            # VISUALIZATION
            # =================================================

            st.subheader(
                "Explainable AI Visualization"
            )


            col1, col2, col3 = (
                st.columns(3)
            )


            # -------------------------------------------------
            # ORIGINAL
            # -------------------------------------------------

            with col1:

                st.markdown(
                    "### Original"
                )

                st.image(
                    image,
                    caption="Original OCT",
                    use_container_width=True
                )


            # -------------------------------------------------
            # HEATMAP
            # -------------------------------------------------

            with col2:

                st.markdown(
                    "### Grad-CAM Heatmap"
                )

                fig_heatmap, ax_heatmap = (
                    plt.subplots(
                        figsize=(5, 5)
                    )
                )

                ax_heatmap.imshow(
                    heatmap,
                    cmap="jet"
                )

                ax_heatmap.set_title(
                    "Grad-CAM Heatmap"
                )

                ax_heatmap.axis(
                    "off"
                )

                st.pyplot(
                    fig_heatmap
                )

                plt.close(
                    fig_heatmap
                )


            # -------------------------------------------------
            # OVERLAY
            # -------------------------------------------------

            with col3:

                st.markdown(
                    "### Grad-CAM Overlay"
                )

                st.image(
                    overlay,
                    caption=(
                        "Original + Grad-CAM"
                    ),
                    use_container_width=True
                )


            st.divider()


            # =================================================
            # CLASS SCORES
            # =================================================

            st.subheader(
                "Class Prediction Scores"
            )

            for class_name, probability in (
                prediction_result[
                    "probabilities"
                ].items()
            ):

                st.write(
                    f"**{class_name}**"
                )

                st.progress(
                    float(probability)
                )

                st.caption(
                    f"{probability * 100:.2f}%"
                )


            st.divider()


            # =================================================
            # EXPLANATION
            # =================================================

            st.subheader(
                "How to Interpret Grad-CAM"
            )

            st.write(
                """
                Grad-CAM uses gradients flowing through the
                convolutional layers of the deep learning
                model to identify image regions that
                contributed to the selected prediction.
                """
            )

            st.write(
                """
                Warmer regions in the visualization represent
                areas that contributed more strongly to the
                model's prediction, while cooler regions
                represent lower contribution.
                """
            )


            # =================================================
            # DISCLAIMER
            # =================================================

            st.warning(
                """
                Medical Disclaimer

                VisionGuard AI is an educational and research
                project. Grad-CAM visualizations are intended
                only to explain model behavior and should not
                be interpreted as medical evidence or a
                clinical diagnosis.

                A qualified eye-care professional should
                evaluate OCT images and make clinical
                decisions.
                """
            )


        except Exception as error:

            st.error(
                "Unable to generate Grad-CAM."
            )

            st.exception(
                error
            )

