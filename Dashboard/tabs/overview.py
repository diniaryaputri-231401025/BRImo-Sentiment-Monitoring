import pandas as pd
import plotly.express as px
import streamlit as st

from config import SENTIMENT_COLOR_MAP


def render_overview_tab(df_filtered: pd.DataFrame) -> None:
    """Render Tab 1: Sentiment summary metrics, pie chart, and weekly trend."""
    col1, col2, col3, col4 = st.columns(4)
    total_rev = len(df_filtered)
    avg_score = df_filtered["rating"].mean() if total_rev > 0 else 0
    pos_num = len(df_filtered[df_filtered["sentiment"] == "Positif"])
    neg_num = len(df_filtered[df_filtered["sentiment"] == "Negatif"])

    pos_pct = (pos_num / total_rev * 100) if total_rev > 0 else 0
    neg_pct = (neg_num / total_rev * 100) if total_rev > 0 else 0

    col1.metric("Total Ulasan", f"{total_rev:,}")
    col2.metric("Rata-rata Rating", f"{avg_score:.2f} / 5.0")
    col3.metric("Sentimen Positif", f"{pos_num:,}", f"{pos_pct:.1f}%")
    col4.metric(
        "Sentimen Negatif", f"{neg_num:,}", f"-{neg_pct:.1f}%", delta_color="inverse"
    )

    st.markdown("<br>", unsafe_allow_html=True)
    gcol1, gcol2 = st.columns([1, 1.7])

    with gcol1:
        st.markdown("#### **Proporsi Sentimen**")
        fig_pie = px.pie(
            df_filtered,
            names="sentiment",
            color="sentiment",
            color_discrete_map=SENTIMENT_COLOR_MAP,
            hole=0.55,
        )
        fig_pie.update_traces(
            textposition="inside",
            textinfo="percent+label",
            marker=dict(line=dict(color="#222222", width=1)),
        )
        fig_pie.update_layout(
            margin=dict(t=20, b=20, l=10, r=10),
            height=340,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            showlegend=False,
        )
        st.plotly_chart(fig_pie, use_container_width=True)

    with gcol2:
        st.markdown("#### **Tren Volume Ulasan per Minggu**")
        df_trend = (
            df_filtered.set_index("review_date")
            .groupby([pd.Grouper(freq="W-MON"), "sentiment"])
            .size()
            .reset_index(name="jumlah")
        )
        fig_trend = px.line(
            df_trend,
            x="review_date",
            y="jumlah",
            color="sentiment",
            color_discrete_map=SENTIMENT_COLOR_MAP,
            markers=True,
            labels={
                "review_date": "Tanggal",
                "jumlah": "Volume",
                "sentiment": "Sentimen",
            },
        )
        fig_trend.update_layout(
            margin=dict(t=20, b=20, l=10, r=10),
            height=340,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            hovermode="x unified",
            xaxis=dict(showgrid=True, gridcolor="rgba(125,125,125,0.15)"),
            yaxis=dict(showgrid=True, gridcolor="rgba(125,125,125,0.15)"),
        )
        st.plotly_chart(fig_trend, use_container_width=True)
