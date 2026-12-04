import os

import pandas as pd
import streamlit as st


def render_sidebar(df_raw: pd.DataFrame, logo_path: str | None) -> pd.DataFrame:
    """Render sidebar filters and return the filtered dataframe."""
    if logo_path and os.path.exists(logo_path):
        st.sidebar.image(logo_path, use_container_width=True)
    else:
        st.sidebar.title("🏦 BANK BRI")

    st.sidebar.markdown("<br>", unsafe_allow_html=True)
    st.sidebar.markdown("### 🎛️ **Panel Kontrol & Filter**")

    min_date = df_raw["review_date"].min().date()
    max_date = df_raw["review_date"].max().date()

    date_selection = st.sidebar.date_input(
        "Rentang Waktu:",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date,
    )
    if isinstance(date_selection, (tuple, list)) and len(date_selection) == 2:
        start_date, end_date = date_selection
    elif isinstance(date_selection, (tuple, list)) and len(date_selection) == 1:
        start_date = end_date = date_selection[0]
    else:
        start_date = end_date = date_selection

    sentiment_opts = ["Semua"] + list(df_raw["sentiment"].dropna().unique())
    selected_sentiment = st.sidebar.selectbox("Filter Sentimen:", sentiment_opts)

    rating_opts = ["Semua", 1, 2, 3, 4, 5]
    selected_rating = st.sidebar.selectbox("Filter Rating Bintang:", rating_opts)

    df_filtered = df_raw[
        (df_raw["review_date"].dt.date >= start_date)
        & (df_raw["review_date"].dt.date <= end_date)
    ].copy()

    if selected_sentiment != "Semua":
        df_filtered = df_filtered[df_filtered["sentiment"] == selected_sentiment]

    if selected_rating != "Semua":
        df_filtered = df_filtered[df_filtered["rating"] == int(selected_rating)]

    st.sidebar.markdown("---")
    st.sidebar.markdown("**PT Bank Rakyat Indonesia (Persero) Tbk**")

    return df_filtered
