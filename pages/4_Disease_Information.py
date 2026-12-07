import streamlit as st

from utils.disease_info import (
    load_disease_information,
    get_disease_info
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
    page_title="Disease Information | VisionGuard AI",
    page_icon="📚",
    layout="wide"
)


# ============================================================
# PAGE TITLE
# ============================================================

st.title("📚 Disease Information")

st.write(
    """
    Explore general information about the retinal conditions
    included in the VisionGuard AI classification system.
    """
)

st.divider()


# ============================================================
# LOAD DISEASE INFORMATION
# ============================================================

try:

    disease_data = load_disease_information()

except Exception as error:

    st.error(
        "Unable to load disease information."
    )

    st.exception(error)

    st.stop()


# ============================================================
# DISEASE SELECTION
# ============================================================

available_diseases = list(
    disease_data.keys()
)

selected_disease = st.selectbox(
    "Select a condition",
    available_diseases
)


# ============================================================
# GET SELECTED DISEASE INFORMATION
# ============================================================

try:

    disease_info = get_disease_info(
        selected_disease
    )

except Exception as error:

    st.error(
        "Unable to retrieve information "
        "for the selected condition."
    )

    st.exception(error)

    st.stop()


st.divider()


# ============================================================
# DISEASE HEADER
# ============================================================

disease_name = disease_info.get(
    "name",
    selected_disease
)

short_name = disease_info.get(
    "short_name",
    selected_disease
)

category = disease_info.get(
    "category",
    "Retinal Condition"
)


st.header(
    f"🔬 {disease_name}"
)

st.caption(
    f"Classification: {short_name} • {category}"
)


# ============================================================
# DESCRIPTION
# ============================================================

if disease_info.get("description"):

    st.subheader(
        "📖 Overview"
    )

    st.write(
        disease_info["description"]
    )


# ============================================================
# COMMON FEATURES
# ============================================================

if disease_info.get("common_features"):

    st.subheader(
        "🔍 Common Features"
    )

    features = disease_info[
        "common_features"
    ]

    if isinstance(features, list):

        for feature in features:

            st.write(
                f"• {feature}"
            )

    else:

        st.write(
            features
        )


# ============================================================
# CLINICAL NOTE
# ============================================================

if disease_info.get("clinical_note"):

    st.subheader(
        "🩺 Clinical Note"
    )

    st.info(
        disease_info["clinical_note"]
    )


# ============================================================
# DISCLAIMER
# ============================================================

st.divider()

st.warning(
    """
    Medical Disclaimer

    The information provided on this page is for educational
    and research purposes only.

    VisionGuard AI is not a medical diagnostic system.
    The information presented here should not be used for
    self-diagnosis, treatment decisions, or medical advice.

    Please consult a qualified eye-care professional for
    proper clinical evaluation and diagnosis.
    """
)