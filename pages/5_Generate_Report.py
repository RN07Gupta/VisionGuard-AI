import streamlit as st

from PIL import Image

from utils.predict import predict_image
from utils.image_quality import assess_image_quality
from utils.report_generator import generate_pdf_report
from utils.gradcam import (
    generate_gradcam,
    create_gradcam_overlay,
)
from utils.style import apply_custom_css


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Generate Report | VisionGuard AI",
    page_icon="📄",
    layout="wide",
)

apply_custom_css()


# ============================================================
# PAGE TITLE
# ============================================================

st.title("📄 Generate Analysis Report")

st.write(
    """
    Upload an OCT retinal image, analyze it using
    VisionGuard AI, and generate a downloadable PDF report.
    """
)

st.divider()


# ============================================================
# IMAGE UPLOAD
# ============================================================

uploaded_file = st.file_uploader(
    "Upload an OCT retinal image",
    type=[
        "jpg",
        "jpeg",
        "png",
    ],
)


# ============================================================
# PROCESS IMAGE
# ============================================================

if uploaded_file is not None:

    image = Image.open(
        uploaded_file
    ).convert("RGB")

    # --------------------------------------------------------
    # IMAGE PREVIEW
    # --------------------------------------------------------

    st.subheader("Uploaded Image")

    st.image(
        image,
        caption="OCT Retinal Image",
        width=500,
    )

    st.divider()

    # ========================================================
    # ANALYZE IMAGE
    # ========================================================

    if st.button(
        "🔍 Analyze and Generate Report",
        type="primary",
    ):

        with st.spinner(
            "Analyzing OCT image..."
        ):

            # ------------------------------------------------
            # PREDICTION
            # ------------------------------------------------

            result = predict_image(
                image
            )

            # ------------------------------------------------
            # IMAGE QUALITY
            # ------------------------------------------------

            quality = assess_image_quality(
                image
            )

            # ------------------------------------------------
            # LOAD MODEL
            # ------------------------------------------------

            import tensorflow as tf

            model = tf.keras.models.load_model(
                "models/best_eye_disease_model.keras"
            )

            # ------------------------------------------------
            # GRAD-CAM
            # ------------------------------------------------

            heatmap, class_index, gradcam_score = (
                generate_gradcam(
                    image,
                    model,
                    class_index=result["predicted_index"],
                )
            )

            gradcam_overlay = create_gradcam_overlay(
                image,
                heatmap,
                alpha=0.4,
            )

        # ====================================================
        # ANALYSIS RESULT
        # ====================================================

        st.subheader(
            "Analysis Result"
        )

        result_col1, result_col2 = st.columns(2)

        with result_col1:

            st.success(
                f"Predicted Class: "
                f"{result['predicted_class']}"
            )

        with result_col2:

            st.metric(
                "Model Score",
                f"{result['confidence'] * 100:.2f}%",
            )

        # ====================================================
        # IMAGE QUALITY
        # ====================================================

        st.subheader(
            "Image Quality"
        )

        quality_col1, quality_col2 = st.columns(2)

        with quality_col1:

            st.metric(
                "Overall Quality",
                quality["quality_status"],
            )

            st.write(
                f"**Resolution:** "
                f"{quality['width']} × "
                f"{quality['height']}"
            )

            st.write(
                f"**Brightness:** "
                f"{quality['brightness']:.2f}"
            )

        with quality_col2:

            st.write(
                f"**Contrast:** "
                f"{quality['contrast']:.2f}"
            )

            st.write(
                f"**Sharpness:** "
                f"{quality['sharpness']:.2f}"
            )

            st.write(
                f"**Quality Checks:** "
                f"{quality['passed_checks']}/"
                f"{quality['total_checks']}"
            )

        # ====================================================
        # CLASS SCORES
        # ====================================================

        st.subheader(
            "Class Prediction Scores"
        )

        for class_name, probability in (
            result["probabilities"].items()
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

        # ====================================================
        # GRAD-CAM
        # ====================================================

        st.divider()

        st.subheader(
            "🧠 Explainable AI — Grad-CAM"
        )

        st.write(
            """
            Grad-CAM highlights image regions that contributed
            to the model's prediction. It provides a visual
            explanation of the model's focus and should not be
            interpreted as a clinical diagnosis.
            """
        )

        gradcam_col1, gradcam_col2 = st.columns(2)

        with gradcam_col1:

            st.image(
                image,
                caption="Original OCT Image",
                width=350,
            )

        with gradcam_col2:

            st.image(
                gradcam_overlay,
                caption="Grad-CAM Visualization",
                width=350,
            )

        # ====================================================
        # GENERATE PDF
        # ====================================================

        st.divider()

        with st.spinner(
            "Generating PDF report..."
        ):

            report_path = generate_pdf_report(
                predicted_class=(
                    result["predicted_class"]
                ),
                model_score=(
                    result["confidence"]
                ),
                probabilities=(
                    result["probabilities"]
                ),
                quality=quality,
                original_image=image,
                gradcam_image=gradcam_overlay,
            )

        st.success(
            "PDF report generated successfully!"
        )

        # ====================================================
        # DOWNLOAD BUTTON
        # ====================================================

        with open(
            report_path,
            "rb",
        ) as pdf_file:

            pdf_data = pdf_file.read()

        st.download_button(
            label="📥 Download PDF Report",
            data=pdf_data,
            file_name="visionguard_report.pdf",
            mime="application/pdf",
        )

        # ====================================================
        # DISCLAIMER
        # ====================================================

        st.warning(
            """
            ⚠️ Medical Disclaimer

            VisionGuard AI is an educational and research
            project. The generated report is not a medical
            diagnosis and should not replace professional
            clinical evaluation or medical advice.
            """
        )