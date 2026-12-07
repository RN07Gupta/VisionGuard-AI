import streamlit as st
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
    page_title="About Project | VisionGuard AI",
    page_icon="ℹ️",
    layout="wide"
)


# ============================================================
# PAGE TITLE
# ============================================================

st.title("ℹ️ About VisionGuard AI")

st.write(
    """
    VisionGuard AI is an educational Deep Learning-based
    retinal image analysis project designed to classify
    OCT retinal images into four categories.
    """
)

st.divider()


# ============================================================
# PROJECT OVERVIEW
# ============================================================

st.header("🎯 Project Overview")

st.write(
    """
    VisionGuard AI uses a trained EfficientNetB0 deep learning
    model to analyze OCT retinal images and classify them into
    four categories:

    • CNV — Choroidal Neovascularization

    • DME — Diabetic Macular Edema

    • DRUSEN — Drusen

    • NORMAL — Normal retinal image

    The system combines Deep Learning, Explainable AI,
    image quality assessment, and an interactive Streamlit
    interface.
    """
)


# ============================================================
# TECHNOLOGY STACK
# ============================================================

st.header("🛠️ Technology Stack")

tech_col1, tech_col2, tech_col3 = st.columns(3)


with tech_col1:

    st.subheader("Deep Learning")

    st.write(
        """
        • TensorFlow / Keras

        • EfficientNetB0

        • Transfer Learning

        • Fine-Tuning
        """
    )


with tech_col2:

    st.subheader("Explainable AI")

    st.write(
        """
        • Grad-CAM

        • Heatmap Visualization

        • Model Prediction Analysis
        """
    )


with tech_col3:

    st.subheader("Application")

    st.write(
        """
        • Python

        • Streamlit

        • PIL

        • OpenCV

        • ReportLab
        """
    )


st.divider()


# ============================================================
# SYSTEM WORKFLOW
# ============================================================

st.header("🔄 System Workflow")

workflow_col1, workflow_col2 = st.columns(2)


with workflow_col1:

    st.markdown(
        """
        **1. Upload OCT Image**

        ↓

        **2. Image Quality Assessment**

        ↓

        **3. Image Preprocessing**

        ↓

        **4. EfficientNetB0 Model**

        ↓

        **5. Disease Classification**
        """
    )


with workflow_col2:

    st.markdown(
        """
        **6. Model Score Generation**

        ↓

        **7. Grad-CAM Explainability**

        ↓

        **8. Disease Information**

        ↓

        **9. PDF Report Generation**
        """
    )


st.divider()


# ============================================================
# KEY FEATURES
# ============================================================

st.header("✨ Key Features")

feature_col1, feature_col2 = st.columns(2)


with feature_col1:

    st.markdown(
        """
        ### 🔬 AI-Based Classification

        Classifies OCT retinal images into four
        predefined categories using EfficientNetB0.

        ### 🧠 Explainable AI

        Grad-CAM provides a visual representation
        of image regions that contributed to the
        model's prediction.

        ### 📊 Prediction Scores

        Displays the model's scores for all four
        classification categories.
        """
    )


with feature_col2:

    st.markdown(
        """
        ### 🖼️ Image Quality Assessment

        Evaluates image resolution, brightness,
        contrast, and sharpness.

        ### 📄 PDF Report

        Generates a downloadable analysis report
        containing prediction and image-quality
        information.

        ### 📚 Disease Information

        Provides educational information about
        the supported retinal conditions.
        """
    )


st.divider()


# ============================================================
# MODEL INFORMATION
# ============================================================

st.header("🤖 Model Information")

model_data = {
    "Model": "EfficientNetB0",
    "Learning Approach": "Transfer Learning + Fine-Tuning",
    "Input Size": "224 × 224 pixels",
    "Number of Classes": "4",
    "Output": "4-class prediction",
    "Explainability": "Grad-CAM"
}


st.table(
    model_data
)


st.divider()


# ============================================================
# PROJECT OBJECTIVES
# ============================================================

st.header("🎯 Project Objectives")

st.markdown(
    """
    1. Develop a Deep Learning model for OCT retinal
       image classification.

    2. Apply transfer learning using EfficientNetB0.

    3. Provide an interactive image analysis interface.

    4. Integrate Explainable AI using Grad-CAM.

    5. Assess basic image quality before analysis.

    6. Provide educational disease information.

    7. Generate a downloadable analysis report.
    """
)


st.divider()


# ============================================================
# PROJECT LIMITATIONS
# ============================================================

st.header("⚠️ Project Limitations")

st.markdown(
    """
    • The system is designed for educational and
      research purposes.

    • Model predictions depend on the quality and
      characteristics of the input image.

    • The model supports only four predefined classes.

    • Model scores should not be interpreted as
      clinically validated probabilities.

    • Grad-CAM provides model explainability but does
      not establish a medical diagnosis.

    • The system does not replace professional
      ophthalmological evaluation.
    """
)


st.divider()


# ============================================================
# MEDICAL DISCLAIMER
# ============================================================

st.header("🩺 Medical Disclaimer")

st.warning(
    """
    VisionGuard AI is an educational and research project.

    It is not intended to diagnose, treat, prevent, or
    replace professional medical evaluation.

    Predictions, model scores, and Grad-CAM visualizations
    should not be used as the sole basis for medical decisions.

    Please consult a qualified eye-care professional for
    clinical evaluation and diagnosis.
    """
)


st.divider()


# ============================================================
# PROJECT SCOPE
# ============================================================

st.header("📌 Project Scope")

st.write(
    """
    VisionGuard AI focuses specifically on Artificial
    Intelligence, Deep Learning, Explainable AI, and
    user-friendly visualization for OCT retinal image
    analysis.

    It is intentionally designed as an AI-focused project
    rather than a hospital-management or patient-management
    system.
    """
)


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.caption(
    "VisionGuard AI • Deep Learning + Explainable AI"
)