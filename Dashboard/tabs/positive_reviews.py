import pandas as pd
import streamlit as st

from components.reviews import render_review_cards, render_review_table_expander


def render_positive_reviews_tab(df_filtered: pd.DataFrame) -> None:
    """Render Tab 3: Positive sentiment review exploration and CSV export."""
    st.markdown("#### **Eksplorasi Ulasan Positif (Kepuasan & Apresiasi Pengguna)**")
    st.caption(
        "Monitoring fitur unggulan dan kepuasan nasabah berdasarkan ulasan Rating 4 dan 5"
    )

    df_pos = df_filtered[df_filtered["sentiment"] == "Positif"]
    if len(df_pos) == 0:
        st.info("ℹ️ Tidak ada data ulasan positif pada filter yang dipilih.")
        return

    p1, p2, p3 = st.columns(3)
    p1.metric("Total Ulasan Positif", f"{len(df_pos):,} ulasan")
    p2.metric(
        "Rating 5 (Sangat Puas ⭐⭐⭐⭐⭐)",
        f"{len(df_pos[df_pos['rating'] == 5]):,}",
    )
    p3.metric(
        "Rating 4 (Puas ⭐⭐⭐⭐)",
        f"{len(df_pos[df_pos['rating'] == 4]):,}",
    )

    st.markdown("---")

    pcol1, pcol2 = st.columns([2, 1])
    with pcol1:
        rating_subfilter = st.radio(
            "Filter Tingkat Kepuasan:",
            ["Semua Positif (Rating 4 & 5)", "Rating 5 Saja", "Rating 4 Saja"],
            horizontal=True,
        )
    with pcol2:
        limit_sample_pos = st.selectbox(
            "Tampilkan Kartu Cuplikan Sebanyak:",
            [5, 10, 20, "Tampilkan Semua"],
            index=0,
            key="limit_pos",
        )

    df_selected_pos = df_pos.copy()
    if rating_subfilter == "Rating 5 Saja":
        df_selected_pos = df_selected_pos[df_selected_pos["rating"] == 5]
    elif rating_subfilter == "Rating 4 Saja":
        df_selected_pos = df_selected_pos[df_selected_pos["rating"] == 4]

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown(
        f"##### 📋 **Cuplikan Ulasan Positif ({len(df_selected_pos):,} Ulasan Tersedia)**"
    )

    render_review_cards(
        df=df_selected_pos,
        limit=limit_sample_pos,
        card_class="review-card-pos",
        badge_color_fn=lambda _rating: "#00C853",
    )

    render_review_table_expander(
        df=df_selected_pos,
        expander_title=f"📂 **Buka Tabel Lengkap Seluruh Ulasan Positif ({len(df_selected_pos):,} Data)**",
        download_label="📥 Download Data Ulasan Positif (CSV)",
        file_name="ulasan_positif_brimo.csv",
        download_key="btn_dl_pos",
    )
