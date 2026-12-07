
import streamlit as st

from utils.style import apply_custom_css


# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="Model Evaluation | VisionGuard AI",
    page_icon="📊",
    layout="wide"
)


# ============================================================
# CUSTOM STYLE
# ============================================================

apply_custom_css()


# ============================================================
# PAGE HEADER
# ============================================================

st.markdown(
    """
    <div class="vg-hero">

        <div class="vg-section-label">
            MODEL PERFORMANCE
        </div>

        <div class="vg-hero-title">
            Model Evaluation
        </div>

        <div class="vg-hero-subtitle">
            Evaluation overview of the EfficientNetB0 deep learning
            model used by VisionGuard AI for OCT retinal image
            classification.
        </div>

    </div>
    """,
    unsafe_allow_html=True
)


# ============================================================
# MODEL OVERVIEW
# ============================================================

st.markdown("## Model Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Architecture",
        "EfficientNetB0"
    )

with col2:
    st.metric(
        "Input Size",
        "224 × 224"
    )

with col3:
    st.metric(
        "Classes",
        "4"
    )

with col4:
    st.metric(
        "Parameters",
        "4.05M"
    )


# ============================================================
# CLASSIFICATION CLASSES
# ============================================================

st.markdown("## Supported Classes")

classes = [
    ("CNV", "Choroidal Neovascularization"),
    ("DME", "Diabetic Macular Edema"),
    ("DRUSEN", "Drusen"),
    ("NORMAL", "Normal retinal OCT")
]

cols = st.columns(4)

for col, (short_name, full_name) in zip(cols, classes):

    with col:

        st.markdown(
            f"""
            <div class="vg-card">

                <div class="vg-card-title">
                    {short_name}
                </div>

                <div class="vg-card-text">
                    {full_name}
                </div>

            </div>
            """,
            unsafe_allow_html=True
        )


# ============================================================
# CURRENT MODEL INFORMATION
# ============================================================

st.markdown("## Current Model")

st.markdown(
    """
    <div class="vg-card">

        <div class="vg-card-title">
            EfficientNetB0 Transfer Learning
        </div>

        <div class="vg-card-text">

            VisionGuard AI uses EfficientNetB0 as the feature extraction
            backbone. The model was adapted for four-class OCT retinal
            image classification.

            <br><br>

            The model accepts RGB OCT images resized to 224 × 224 pixels
            and produces four class scores corresponding to CNV, DME,
            DRUSEN and NORMAL.

            <br><br>

            The training pipeline also incorporated class weighting,
            validation monitoring, checkpointing and fine-tuning of the
            pretrained network.

        </div>

    </div>
    """,
    unsafe_allow_html=True
)


# ============================================================
# EVALUATION METRICS
# ============================================================

st.markdown("## Evaluation Metrics")

st.markdown(
    """
    The following metrics are used to evaluate the classification
    behaviour of the model:

    - **Accuracy** — proportion of correctly classified images.
    - **Precision** — proportion of predicted samples of a class that
      are actually from that class.
    - **Recall** — proportion of actual samples of a class that are
      correctly identified.
    - **F1-score** — harmonic mean of precision and recall.
    - **Confusion Matrix** — shows how predictions are distributed
      across the four classes.
    """,
)


# ============================================================
# IMPORTANT NOTE
# ============================================================

st.markdown(
    """
    <div class="vg-result">

        <div class="vg-result-label">
            Evaluation Status
        </div>

        <div class="vg-result-value">
            Test Metrics Pending Integration
        </div>

        <div class="vg-card-text" style="margin-top: 0.7rem;">

            The application does not display the older evaluation
            numbers because those results were generated from a
            different MobileNet-based model.

            The current VisionGuard AI model uses EfficientNetB0,
            therefore its final test-set accuracy, precision, recall,
            F1-score and confusion matrix should be generated from
            the current EfficientNetB0 evaluation pipeline.

        </div>

    </div>
    """,
    unsafe_allow_html=True
)


# ============================================================
# EVALUATION WORKFLOW
# ============================================================

st.markdown("## Evaluation Workflow")

steps = [
    (
        "01",
        "Test Dataset",
        "Evaluate the trained model on previously unseen OCT images."
    ),
    (
        "02",
        "Predictions",
        "Generate predicted class labels for each test image."
    ),
    (
        "03",
        "Classification Report",
        "Calculate precision, recall and F1-score for each class."
    ),
    (
        "04",
        "Confusion Matrix",
        "Analyse correct and incorrect predictions between classes."
    )
]

for number, title, description in steps:

    st.markdown(
        f"""
        <div class="vg-card">

            <div style="
                display:flex;
                align-items:center;
                gap:15px;
            ">

                <div style="
                    color:#67e8b5;
                    font-size:0.8rem;
                    font-weight:700;
                    letter-spacing:1px;
                ">
                    {number}
                </div>

                <div>

                    <div class="vg-card-title">
                        {title}
                    </div>

                    <div class="vg-card-text">
                        {description}
                    </div>

                </div>

            </div>

        </div>
        """,
        unsafe_allow_html=True
    )


# ============================================================
# CONFUSION MATRIX PLACEHOLDER
# ============================================================

st.markdown("## Confusion Matrix")

st.info(
    "The confusion matrix will be added after the current "
    "EfficientNetB0 test-set evaluation is generated."
)


# ============================================================
# INTERPRETATION
# ============================================================

st.markdown("## How to Interpret the Results")

col1, col2 = st.columns(2)

with col1:

    st.markdown(
        """
        <div class="vg-card">

            <div class="vg-card-title">
                Higher Recall
            </div>

            <div class="vg-card-text">
                A higher recall means the model identifies a larger
                proportion of the actual samples belonging to that
                class.
            </div>

        </div>
        """,
        unsafe_allow_html=True
    )


with col2:

    st.markdown(
        """
        <div class="vg-card">

            <div class="vg-card-title">
                Higher Precision
            </div>

            <div class="vg-card-text">
                A higher precision means that predictions assigned
                to a particular class are more frequently correct.
            </div>

        </div>
        """,
        unsafe_allow_html=True
    )


# ============================================================
# LIMITATIONS
# ============================================================

st.markdown("## Evaluation Limitations")

st.warning(
    """
    Model evaluation metrics describe performance on the available
    dataset and should not be interpreted as proof of clinical
    diagnostic accuracy. Dataset composition, image quality,
    class imbalance and differences between datasets can affect
    model performance.
    """
)


# ============================================================
# DISCLAIMER
# ============================================================

st.markdown("---")

st.caption(
    "VisionGuard AI is an educational and research-oriented "
    "AI project. It is not a medical diagnostic system and "
    "does not replace professional clinical evaluation."
)


# ============================================================
# FOOTER
# ============================================================

st.markdown(
    """
    <div class="vg-footer">
        VisionGuard AI · Model Evaluation
    </div>
    """,
    unsafe_allow_html=True
)
