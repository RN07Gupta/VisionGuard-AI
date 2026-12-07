
import streamlit as st


def apply_custom_css():

    st.markdown(
        """
        <style>

        /* =========================================================
           VISIONGUARD AI — MEDICAL AI DASHBOARD THEME
        ========================================================= */


        /* =========================================================
           GLOBAL APP
        ========================================================= */

        .stApp {

            background: #0b0f14;

            color: #f1f5f9;
        }


        .main .block-container {

            max-width: 1380px;

            padding-top: 2.5rem;
            padding-bottom: 4rem;
            padding-left: 3rem;
            padding-right: 3rem;
        }


        /* =========================================================
           SIDEBAR
        ========================================================= */

        section[data-testid="stSidebar"] {

            background: #080c11;

            border-right: 1px solid #202830;
        }


        section[data-testid="stSidebar"] > div {

            padding-top: 1.5rem;
            padding-left: 1rem;
            padding-right: 1rem;
        }


        section[data-testid="stSidebar"] p {

            color: #94a3b8;
        }


        section[data-testid="stSidebar"] span {

            color: #cbd5e1;
        }


        /* Sidebar navigation */

        section[data-testid="stSidebar"] [data-testid="stPageLink"] {

            border-radius: 8px;

            margin-bottom: 5px;

            padding: 0.15rem 0.25rem;

            transition: background 0.2s ease;
        }


        section[data-testid="stSidebar"] [data-testid="stPageLink"]:hover {

            background: #151c23;
        }


        /* =========================================================
           HEADINGS
        ========================================================= */

        h1 {

            color: #f8fafc !important;

            font-size: 2.2rem !important;

            font-weight: 700 !important;

            letter-spacing: -0.8px !important;

            margin-bottom: 0.8rem;
        }


        h2 {

            color: #f1f5f9 !important;

            font-size: 1.55rem !important;

            font-weight: 650 !important;

            letter-spacing: -0.3px !important;

            margin-top: 2rem;
        }


        h3 {

            color: #e2e8f0 !important;

            font-size: 1.15rem !important;

            font-weight: 600 !important;
        }


        /* =========================================================
           NORMAL TEXT
        ========================================================= */

        p {

            color: #a8b3bf;

            line-height: 1.7;
        }


        /* =========================================================
           LINKS
        ========================================================= */

        a {

            color: #67e8b5 !important;
        }


        /* =========================================================
           BUTTONS
        ========================================================= */

        .stButton > button {

            background: #67e8b5;

            color: #07110d;

            border: 1px solid #67e8b5;

            border-radius: 8px;

            padding: 0.65rem 1.3rem;

            font-weight: 700;

            transition:
                background 0.2s ease,
                transform 0.2s ease;
        }


        .stButton > button:hover {

            background: #4ade9d;

            border-color: #4ade9d;

            transform: translateY(-1px);
        }


        .stButton > button:active {

            transform: translateY(0);
        }


        /* =========================================================
           FILE UPLOADER
        ========================================================= */

        [data-testid="stFileUploader"] {

            background: #10161d;

            border: 1px dashed #34404c;

            border-radius: 10px;

            padding: 1rem;

            transition:
                border-color 0.2s ease,
                background 0.2s ease;
        }


        [data-testid="stFileUploader"]:hover {

            background: #131a22;

            border-color: #67e8b5;
        }


        /* =========================================================
           METRIC CARDS
        ========================================================= */

        [data-testid="stMetric"] {

            background: #10161d;

            border: 1px solid #252f39;

            border-radius: 10px;

            padding: 1.1rem;

            box-shadow: none;
        }


        [data-testid="stMetricLabel"] {

            color: #7f8b97 !important;

            font-size: 0.85rem;
        }


        [data-testid="stMetricValue"] {

            color: #f8fafc !important;

            font-size: 1.65rem;

            font-weight: 700;
        }


        /* =========================================================
           ALERTS
        ========================================================= */

        [data-testid="stAlert"] {

            background: #111820;

            border-radius: 8px;

            border: 1px solid #2a3540;

            color: #cbd5e1;

            line-height: 1.65;
        }


        /* =========================================================
           DIVIDERS
        ========================================================= */

        hr {

            border: none;

            border-top: 1px solid #202830;

            margin-top: 1.8rem;

            margin-bottom: 1.8rem;
        }


        /* =========================================================
           SELECTBOX
        ========================================================= */

        div[data-baseweb="select"] > div {

            background: #10161d;

            border: 1px solid #303b46;

            border-radius: 8px;

            color: #f1f5f9;
        }


        div[data-baseweb="select"] > div:hover {

            border-color: #67e8b5;
        }


        /* =========================================================
           TEXT INPUTS
        ========================================================= */

        input {

            background: #10161d !important;

            color: #f1f5f9 !important;

            border-color: #303b46 !important;

            border-radius: 8px !important;
        }


        /* =========================================================
           PROGRESS BAR
        ========================================================= */

        div[data-testid="stProgress"] > div {

            background: #1b242d;

            border-radius: 20px;
        }


        div[data-testid="stProgress"] > div > div {

            background: #67e8b5;

            border-radius: 20px;
        }


        /* =========================================================
           DATAFRAME
        ========================================================= */

        [data-testid="stDataFrame"] {

            border: 1px solid #252f39;

            border-radius: 10px;

            overflow: hidden;
        }


        /* =========================================================
           IMAGES
        ========================================================= */

        img {

            border-radius: 10px;
        }


        /* =========================================================
           CAPTIONS
        ========================================================= */

        .stCaption {

            color: #71808d !important;

            font-size: 0.82rem;
        }


        /* =========================================================
           CUSTOM CARD
        ========================================================= */

        .vg-card {

            background: #10161d;

            border: 1px solid #252f39;

            border-radius: 12px;

            padding: 1.5rem;

            margin-bottom: 1rem;

            min-height: 120px;

            transition:
                border-color 0.2s ease,
                transform 0.2s ease;
        }


        .vg-card:hover {

            border-color: #3b4a57;

            transform: translateY(-2px);
        }


        .vg-card-title {

            color: #f8fafc;

            font-size: 1.1rem;

            font-weight: 650;

            margin-bottom: 0.55rem;
        }


        .vg-card-text {

            color: #8f9ba7;

            font-size: 0.94rem;

            line-height: 1.65;
        }


        /* =========================================================
           HERO SECTION
        ========================================================= */

        .vg-hero {

            background: #10161d;

            border: 1px solid #29343f;

            border-radius: 14px;

            padding: 2.8rem;

            margin-bottom: 2rem;

            position: relative;

            overflow: hidden;
        }


        /* Small accent line */

        .vg-hero::before {

            content: "";

            position: absolute;

            left: 0;
            top: 0;
            bottom: 0;

            width: 4px;

            background: #67e8b5;
        }


        .vg-hero-title {

            font-size: 2.65rem;

            font-weight: 750;

            letter-spacing: -1px;

            color: #f8fafc;

            margin-bottom: 0.7rem;
        }


        .vg-hero-subtitle {

            font-size: 1.05rem;

            color: #9aa6b2;

            max-width: 850px;

            line-height: 1.7;
        }


        /* =========================================================
           SPECIAL RESULT / PREDICTION PANEL
        ========================================================= */

        .vg-result {

            background: #10161d;

            border: 1px solid #2c3945;

            border-radius: 12px;

            padding: 1.8rem;

            margin: 1rem 0;
        }


        .vg-result-label {

            color: #788592;

            font-size: 0.78rem;

            text-transform: uppercase;

            letter-spacing: 1.2px;

            margin-bottom: 0.4rem;
        }


        .vg-result-value {

            color: #67e8b5;

            font-size: 2rem;

            font-weight: 750;
        }


        /* =========================================================
           SECTION LABEL
        ========================================================= */

        .vg-section-label {

            color: #67e8b5;

            font-size: 0.75rem;

            font-weight: 700;

            text-transform: uppercase;

            letter-spacing: 1.5px;

            margin-bottom: 0.45rem;
        }


        /* =========================================================
           STATUS BADGE
        ========================================================= */

        .vg-badge {

            display: inline-block;

            background: #13251f;

            color: #67e8b5;

            border: 1px solid #285542;

            border-radius: 999px;

            padding: 0.35rem 0.8rem;

            font-size: 0.78rem;

            font-weight: 650;
        }


        /* =========================================================
           DOWNLOAD BUTTON
        ========================================================= */

        .stDownloadButton > button {

            background: #10161d;

            color: #dbe5ec;

            border: 1px solid #35414c;

            border-radius: 8px;

            font-weight: 650;

            transition:
                background 0.2s ease,
                border-color 0.2s ease;
        }


        .stDownloadButton > button:hover {

            background: #171f27;

            border-color: #67e8b5;

            color: #f8fafc;
        }


        /* =========================================================
           CHECKBOX
        ========================================================= */

        [data-testid="stCheckbox"] label {

            color: #b7c1ca !important;
        }


        /* =========================================================
           RADIO BUTTONS
        ========================================================= */

        [data-testid="stRadio"] label {

            color: #b7c1ca !important;
        }


        /* =========================================================
           EXPANDERS
        ========================================================= */

        [data-testid="stExpander"] {

            background: #10161d;

            border: 1px solid #252f39;

            border-radius: 10px;
        }


        /* =========================================================
           FOOTER
        ========================================================= */

        .vg-footer {

            text-align: center;

            color: #596673;

            font-size: 0.8rem;

            padding-top: 3rem;

            padding-bottom: 1rem;

            border-top: 1px solid #1c252d;

            margin-top: 3rem;
        }


        /* =========================================================
           SCROLLBAR
        ========================================================= */

        ::-webkit-scrollbar {

            width: 7px;
        }


        ::-webkit-scrollbar-track {

            background: #080c11;
        }


        ::-webkit-scrollbar-thumb {

            background: #303b46;

            border-radius: 10px;
        }


        ::-webkit-scrollbar-thumb:hover {

            background: #465461;
        }


        /* =========================================================
           MOBILE
        ========================================================= */

        @media (max-width: 768px) {

            .main .block-container {

                padding-left: 1rem;
                padding-right: 1rem;
            }


            .vg-hero {

                padding: 1.8rem;
            }


            .vg-hero-title {

                font-size: 2rem;
            }


            h1 {

                font-size: 1.8rem !important;
            }

        }

        </style>
        """,
        unsafe_allow_html=True,
    )
