import streamlit as st
from utils.style import apply_custom_css


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="VisionGuard AI",
    page_icon="👁️",
    layout="wide",
)


# ============================================================
# CUSTOM CSS
# ============================================================

apply_custom_css()


# ============================================================
# HERO SECTION
# ============================================================

st.markdown(
    """
    <div class="vg-hero">
        <div class="vg-hero-title">👁️ VisionGuard AI</div>
        <div class="vg-hero-subtitle">
            AI-Powered Retinal OCT Image Analysis
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# WELCOME
# ============================================================

st.markdown("## Welcome to VisionGuard AI")

st.write(
    """
    VisionGuard AI is a Deep Learning-based retinal image
    analysis system designed to classify OCT images into
    four categories: CNV, DME, DRUSEN, and NORMAL.
    """
)


# ============================================================
# KEY FEATURES
# ============================================================

st.markdown("## Key Features")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(
        """
        <div class="vg-card">
            <div class="vg-card-title">🔬 AI Prediction</div>
            <div class="vg-card-text">
                Classifies retinal OCT images using a trained
                EfficientNetB0 deep learning model.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with col2:
    st.markdown(
        """
        <div class="vg-card">
            <div class="vg-card-title">🧠 Explainable AI</div>
            <div class="vg-card-text">
                Uses Grad-CAM to visualize image regions that
                contributed to the model's prediction.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with col3:
    st.markdown(
        """
        <div class="vg-card">
            <div class="vg-card-title">📊 Image Analysis</div>
            <div class="vg-card-text">
                Provides image quality indicators and prediction
                scores for the four retinal categories.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ============================================================
# SUPPORTED CATEGORIES
# ============================================================

st.markdown("## Supported Retinal Categories")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(
        """
        <div class="vg-card">
            <div class="vg-card-title">CNV</div>
            <div class="vg-card-text">
                Choroidal Neovascularization
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with col2:
    st.markdown(
        """
        <div class="vg-card">
            <div class="vg-card-title">DME</div>
            <div class="vg-card-text">
                Diabetic Macular Edema
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with col3:
    st.markdown(
        """
        <div class="vg-card">
            <div class="vg-card-title">DRUSEN</div>
            <div class="vg-card-text">
                Retinal Drusen
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with col4:
    st.markdown(
        """
        <div class="vg-card">
            <div class="vg-card-title">NORMAL</div>
            <div class="vg-card-text">
                Normal Retinal OCT
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ============================================================
# WORKFLOW
# ============================================================

st.markdown("## How VisionGuard AI Works")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(
        """
        <div class="vg-card">
            <div class="vg-card-title">1️⃣ Upload</div>
            <div class="vg-card-text">
                Upload an OCT retinal image.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with col2:
    st.markdown(
        """
        <div class="vg-card">
            <div class="vg-card-title">2️⃣ Analyze</div>
            <div class="vg-card-text">
                The image is preprocessed and passed through
                the trained deep learning model.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with col3:
    st.markdown(
        """
        <div class="vg-card">
            <div class="vg-card-title">3️⃣ Explain</div>
            <div class="vg-card-text">
                Grad-CAM provides an explanation of the
                model's visual focus.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with col4:
    st.markdown(
        """
        <div class="vg-card">
            <div class="vg-card-title">4️⃣ Report</div>
            <div class="vg-card-text">
                Generate a downloadable analysis report.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ============================================================
# MODEL OVERVIEW
# ============================================================

st.markdown("## Model Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Model", "EfficientNetB0")

with col2:
    st.metric("Input Size", "224 × 224")

with col3:
    st.metric("Classes", "4")


# ============================================================
# PROJECT PURPOSE
# ============================================================

st.markdown("## Project Purpose")

st.write(
    """
    VisionGuard AI combines Deep Learning, Explainable AI,
    image quality analysis, and an interactive Streamlit
    interface to demonstrate an end-to-end retinal OCT
    image analysis workflow.
    """
)


# ============================================================
# MEDICAL DISCLAIMER
# ============================================================

st.warning(
    """
    ⚠️ Medical Disclaimer

    VisionGuard AI is an educational and research project.
    Its predictions are not a medical diagnosis and should
    not replace examination or advice from a qualified
    eye-care professional.
    """
)


# ============================================================
# FOOTER
# ============================================================

st.markdown(
    """
    <div class="vg-footer">
        VisionGuard AI • Deep Learning • Explainable AI • Streamlit
    </div>
    """,
    unsafe_allow_html=True,
)