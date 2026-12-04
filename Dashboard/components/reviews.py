from typing import Callable

import pandas as pd
import streamlit as st


def render_review_cards(
    df: pd.DataFrame,
    limit: int | str,
    card_class: str,
    badge_color_fn: Callable[[int], str],
) -> None:
    """Render styled review cards up to the selected limit."""
    samples = df if limit == "Tampilkan Semua" else df.head(int(limit))

    for _, row in samples.iterrows():
        badge_color = badge_color_fn(row["rating"])
        user_name = row.get("user_name", "Pengguna BRImo")
        review_date = row["review_date"].strftime("%d %B %Y")
        st.markdown(
            f"""
            <div class='{card_class}'>
                <div style='display: flex; justify-content: space-between; font-size: 13px; opacity: 0.85; margin-bottom: 6px;'>
                    <span>⭐ <b style='color: {badge_color};'>Rating {row['rating']}</b> &nbsp;|&nbsp; 👤 <b>{user_name}</b></span>
                    <span>🗓️ <i>{review_date}</i></span>
                </div>
                <div style='font-size: 14px; line-height: 1.5;'>"{row['review_text']}"</div>
            </div>
            """,
            unsafe_allow_html=True,
        )


def render_review_table_expander(
    df: pd.DataFrame,
    expander_title: str,
    download_label: str,
    file_name: str,
    download_key: str,
) -> None:
    """Render an expandable full review table with 1-based indexing and CSV export."""
    with st.expander(expander_title):
        columns_order = ["review_date", "rating", "user_name", "review_text"]
        available_cols = [c for c in columns_order if c in df.columns]

        df_display = df[available_cols].copy()
        df_display.reset_index(drop=True, inplace=True)
        df_display.index = df_display.index + 1
        df_display.index.name = "No"

        df_display.rename(
            columns={
                "review_date": "Tanggal",
                "rating": "Rating",
                "user_name": "Nama Pengguna",
                "review_text": "Isi Ulasan Pengguna",
            },
            inplace=True,
        )

        st.dataframe(df_display, use_container_width=True, height=400)

        csv_data = df_display.to_csv(index=True, encoding="utf-8")
        st.download_button(
            label=download_label,
            data=csv_data,
            file_name=file_name,
            mime="text/csv",
            key=download_key,
        )
