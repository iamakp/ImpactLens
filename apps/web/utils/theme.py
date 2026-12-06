import streamlit as st


def apply_theme():
    st.markdown("""
    <style>
    /* Application background */
    .stApp {
        background: linear-gradient(135deg, #0B1120, #111C30);
        color: #F8FAFC;
    }

    /* Main layout */
    .block-container {
        max-width: 1400px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    /* Headings */
    h1, h2, h3, h4, h5 {
        color: #F8FAFC !important;
        font-weight: 700 !important;
    }

    /* Text */
    p, li, label, .stMarkdown {
        color: #CBD5E1;
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background: #111C30;
        border-right: 1px solid #263750;
    }

    section[data-testid="stSidebar"] * {
        color: #E2E8F0;
    }

    /* Buttons */
    .stButton > button,
    .stDownloadButton > button {
        background: #2563EB !important;
        color: #FFFFFF !important;
        border: none !important;
        border-radius: 9px !important;
        font-weight: 600 !important;
        padding: 0.6rem 1rem !important;
    }

    .stButton > button:hover,
    .stDownloadButton > button:hover {
        background: #1D4ED8 !important;
    }

    /* Input fields */
    .stTextInput input,
    .stTextArea textarea,
    .stNumberInput input {
        background: #17243A !important;
        color: #FFFFFF !important;
        border: 1px solid #334155 !important;
    }

    /* Select boxes */
    div[data-baseweb="select"] > div {
        background: #17243A !important;
        color: #FFFFFF !important;
        border-color: #334155 !important;
    }

    /* Metrics */
    div[data-testid="stMetric"] {
        background: #142137;
        border: 1px solid #263750;
        border-radius: 12px;
        padding: 16px;
    }

    div[data-testid="stMetricLabel"] {
        color: #94A3B8 !important;
    }

    div[data-testid="stMetricValue"] {
        color: #FFFFFF !important;
    }

    /* Expanders */
    div[data-testid="stExpander"] {
        background: #142137;
        border: 1px solid #263750;
        border-radius: 10px;
    }

    /* Alerts */
    div[data-testid="stAlert"] {
        border-radius: 10px;
    }

    /* Dataframes */
    div[data-testid="stDataFrame"] {
        border: 1px solid #263750;
        border-radius: 8px;
    }

    /* Links */
    a {
        color: #60A5FA !important;
    }

    /* Divider */
    hr {
        border-color: #263750 !important;
    }

    </style>
    """, unsafe_allow_html=True)