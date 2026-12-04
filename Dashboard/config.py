import streamlit as st

PAGE_CONFIG = {
    "page_title": "BRImo Sentiment Dashboard",
    "page_icon": "🏦",
    "layout": "wide",
    "initial_sidebar_state": "expanded",
}

SENTIMENT_COLOR_MAP = {
    "Positif": "#00C853",
    "Netral": "#FFB300",
    "Negatif": "#FF3D00",
}

PREDICTION_MAPPING = {
    0: ("Negatif", "#FF3D00", "⚠️"),
    1: ("Netral", "#FFB300", "ℹ️"),
    2: ("Positif", "#00C853", "✅"),
}

CUSTOM_CSS = """
    <style>
    /* Header Card dengan Gradien Modern */
    .hero-header {
        background: linear-gradient(135deg, #00529C 0%, #0077D4 50%, #003366 100%);
        padding: 22px 28px;
        border-radius: 14px;
        margin-bottom: 22px;
        display: flex;
        align-items: center;
        justify-content: space-between;
        box-shadow: 0 6px 20px rgba(0, 51, 102, 0.25);
    }
    .hero-header h1 {
        color: #FFFFFF !important;
        font-size: 24px !important;
        font-weight: 800 !important;
        margin: 0 0 4px 0 !important;
    }
    .hero-header p {
        color: #D6EBFF !important;
        font-size: 13px !important;
        margin: 0 !important;
    }
    .header-logo-container {
        background: transparent;
        display: flex;
        align-items: center;
        justify-content: center;
    }
    .header-logo-container img {
        height: 52px;
        width: auto;
        object-fit: contain;
    }

    /* KUNCI: Menyamakan Tinggi (Height) Semua Card Metrik */
    div[data-testid="column"] > div {
        height: 100%;
    }
    [data-testid="stMetric"] {
        background: rgba(125, 125, 125, 0.08);
        border: 1px solid rgba(125, 125, 125, 0.2);
        padding: 16px 18px;
        border-radius: 12px;
        min-height: 135px; /* Memaksa tinggi seragam */
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        backdrop-filter: blur(10px);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }
    [data-testid="stMetric"]:hover {
        transform: translateY(-3px);
        box-shadow: 0 6px 18px rgba(0, 0, 0, 0.18);
    }
    [data-testid="stMetricValue"] {
        font-size: 26px !important;
        font-weight: 700 !important;
    }
    [data-testid="stMetricLabel"] {
        font-size: 13px !important;
        font-weight: 600 !important;
        opacity: 0.85;
    }

    /* Custom Review Box */
    .review-card {
        background: rgba(125, 125, 125, 0.07);
        border-left: 4px solid #0077D4;
        padding: 14px 18px;
        border-radius: 8px;
        margin-bottom: 12px;
    }
    .review-card-pos {
        background: rgba(125, 125, 125, 0.07);
        border-left: 4px solid #00C853;
        padding: 14px 18px;
        border-radius: 8px;
        margin-bottom: 12px;
    }
    </style>
"""


def inject_custom_css() -> None:
    """Inject uniform custom CSS styles into the Streamlit app."""
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)
