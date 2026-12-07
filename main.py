import streamlit as st


st.set_page_config(
    page_title="VisionGuard AI",
    page_icon="👁️",
    layout="wide",
)


pages = {
    "": [
        st.Page(
            "app.py",
            title="Home",
            icon="🏠",
            default=True,
        ),
    ],
    "VisionGuard AI": [
        st.Page(
            "pages/2_Disease_Prediction.py",
            title="Disease Prediction",
            icon="🔬",
        ),
        st.Page(
            "pages/3_GradCAM_Visualization.py",
            title="GradCAM Visualization",
            icon="🧠",
        ),
        st.Page(
            "pages/4_Disease_Information.py",
            title="Disease Information",
            icon="📚",
        ),
        st.Page(
            "pages/5_Generate_Report.py",
            title="Generate Report",
            icon="📄",
        ),
        st.Page(
            "pages/6_About_Project.py",
            title="About Project",
            icon="ℹ️",
        ),
    ],
}


pg = st.navigation(pages)

pg.run()