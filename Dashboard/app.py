import streamlit as st

from components import render_header, render_sidebar
from config import PAGE_CONFIG, inject_custom_css
from tabs import (
    render_classifier_tab,
    render_negative_clusters_tab,
    render_overview_tab,
    render_positive_reviews_tab,
    render_wordcloud_tab,
)
from utils import find_asset_path, get_image_base64, load_data, load_models


def main() -> None:
    st.set_page_config(**PAGE_CONFIG)
    inject_custom_css()

    path_logo_putih = find_asset_path("logobriputih.png")
    header_logo_base64 = get_image_base64(path_logo_putih)
    path_logo_sidebar = find_asset_path("Logo Bri.png")

    try:
        df_raw = load_data()
        tfidf, model = load_models()
    except Exception as exc:
        st.error(f"Gagal memuat sistem: {exc}")
        st.stop()

    df_filtered = render_sidebar(df_raw, path_logo_sidebar)
    render_header(header_logo_base64)

    tab1, tab2, tab3, tab4, tab5 = st.tabs(
        [
            "📊 Ringkasan & Tren",
            "🔍 Klaster Isu Keluhan (Negatif)",
            "🌟 Eksplorasi Ulasan Positif",
            "☁️ Word Cloud Kata Kunci",
            "🧪 Live Sentiment Classifier",
        ]
    )

    with tab1:
        render_overview_tab(df_filtered)
    with tab2:
        render_negative_clusters_tab(df_filtered)
    with tab3:
        render_positive_reviews_tab(df_filtered)
    with tab4:
        render_wordcloud_tab(df_filtered)
    with tab5:
        render_classifier_tab(tfidf, model)


if __name__ == "__main__":
    main()
