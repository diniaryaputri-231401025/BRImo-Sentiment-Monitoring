import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st
from wordcloud import WordCloud


def _render_wordcloud_panel(
    df_filtered: pd.DataFrame,
    sentiment: str,
    title: str,
    colormap: str,
    empty_message: str,
) -> None:
    """Render a single sentiment word cloud panel."""
    st.markdown(title)
    text = " ".join(
        df_filtered[df_filtered["sentiment"] == sentiment]["cleaned_text"].dropna()
    )
    if len(text.strip()) == 0:
        st.info(empty_message)
        return

    wc = WordCloud(
        width=650,
        height=380,
        background_color="#1E1E24",
        colormap=colormap,
    ).generate(text)
    fig, ax = plt.subplots(figsize=(6.5, 3.8), facecolor="#1E1E24")
    ax.imshow(wc, interpolation="bilinear")
    ax.axis("off")
    plt.tight_layout(pad=0)
    st.pyplot(fig)
    plt.close(fig)


def render_wordcloud_tab(df_filtered: pd.DataFrame) -> None:
    """Render Tab 4: Negative and positive keyword word clouds."""
    st.markdown("#### **Eksplorasi Kata Kunci Sentimen**")
    wcol1, wcol2 = st.columns(2)

    with wcol1:
        _render_wordcloud_panel(
            df_filtered=df_filtered,
            sentiment="Negatif",
            title="##### 🔴 Kata Kunci Ulasan Negatif",
            colormap="Reds",
            empty_message="Data negatif tidak mencukupi untuk Word Cloud.",
        )

    with wcol2:
        _render_wordcloud_panel(
            df_filtered=df_filtered,
            sentiment="Positif",
            title="##### 🟢 Kata Kunci Ulasan Positif",
            colormap="Greens",
            empty_message="Data positif tidak mencukupi untuk Word Cloud.",
        )
