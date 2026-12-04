import pandas as pd
import plotly.express as px
import streamlit as st

from components.reviews import render_review_cards, render_review_table_expander


def render_negative_clusters_tab(df_filtered: pd.DataFrame) -> None:
    """Render Tab 2: Negative sentiment LDA issue clusters and review explorer."""
    st.markdown("#### **Sebaran Klaster Isu Keluhan Pengguna (Sentimen Negatif)**")
    st.caption(
        "Hasil pengelompokan ulasan komplain menggunakan model Latent Dirichlet Allocation (LDA)"
    )

    df_neg = df_filtered[df_filtered["sentiment"] == "Negatif"]
    if len(df_neg) == 0:
        st.info(
            "ℹ️ Tidak ada data ulasan negatif pada kombinasi filter yang dipilih di Sidebar."
        )
        return

    topic_counts = df_neg["topic_name"].value_counts().reset_index()
    topic_counts.columns = ["Klaster Isu", "Jumlah Ulasan"]

    tcol1, tcol2 = st.columns([1.6, 1])
    with tcol1:
        fig_top = px.bar(
            topic_counts,
            x="Jumlah Ulasan",
            y="Klaster Isu",
            orientation="h",
            color="Jumlah Ulasan",
            color_continuous_scale=["#FFA8A8", "#E03131"],
            text="Jumlah Ulasan",
        )
        fig_top.update_layout(
            yaxis={"categoryorder": "total ascending"},
            height=320,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            margin=dict(t=10, b=10, l=10, r=10),
            coloraxis_showscale=False,
            xaxis=dict(showgrid=True, gridcolor="rgba(125,125,125,0.15)"),
        )
        st.plotly_chart(fig_top, use_container_width=True)

    with tcol2:
        st.markdown("##### **Rekap Total Per Isu**")
        st.dataframe(topic_counts, hide_index=True, use_container_width=True, height=270)

    st.markdown("---")
    st.markdown("### 🔍 **Eksplorasi Seluruh Isi Ulasan per Klaster**")

    fcol1, fcol2 = st.columns([2, 1])
    with fcol1:
        daftar_topik = list(topic_counts["Klaster Isu"].unique())
        selected_top = st.selectbox(
            "Pilih Klaster Isu yang Ingin Dilihat:", daftar_topik
        )
    with fcol2:
        limit_sample = st.selectbox(
            "Tampilkan Kartu Cuplikan Sebanyak:",
            [5, 10, 20, "Tampilkan Semua"],
            index=0,
            key="limit_neg",
        )

    df_selected_topic = df_neg[df_neg["topic_name"] == selected_top].copy()

    m1, m2, m3 = st.columns(3)
    m1.metric("Total Ulasan di Klaster Ini", f"{len(df_selected_topic):,} ulasan")
    m2.metric(
        "Jumlah Rating 1 (Sangat Buruk)",
        f"{len(df_selected_topic[df_selected_topic['rating'] == 1]):,}",
    )
    m3.metric(
        "Jumlah Rating 2 (Buruk)",
        f"{len(df_selected_topic[df_selected_topic['rating'] == 2]):,}",
    )

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown(f"##### 📋 **Cuplikan Ulasan: {selected_top}**")

    render_review_cards(
        df=df_selected_topic,
        limit=limit_sample,
        card_class="review-card",
        badge_color_fn=lambda rating: "#E03131" if rating == 1 else "#FF922B",
    )

    render_review_table_expander(
        df=df_selected_topic,
        expander_title=f"📂 **Buka Tabel Lengkap Seluruh Ulasan ({len(df_selected_topic):,} Data)**",
        download_label=f"📥 Download Data '{selected_top}' (CSV)",
        file_name=f"ulasan_negatif_{selected_top.lower().replace(' ', '_')}.csv",
        download_key="btn_dl_neg",
    )
