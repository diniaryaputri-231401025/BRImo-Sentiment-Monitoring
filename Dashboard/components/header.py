import streamlit as st


def render_header(header_logo_base64: str) -> None:
    """Render the hero banner header with the white BRI logo."""
    logo_img_tag = (
        f"<img src='data:image/png;base64,{header_logo_base64}'>"
        if header_logo_base64
        else ""
    )

    st.markdown(
        f"""
        <div class='hero-header'>
            <div>
                <h1>Dashboard Analisis Sentimen Ulasan BRImo</h1>
                <p>Monitoring Pengalaman Pengguna & Deteksi Isu Operasional (Januari – Juli 2026)</p>
            </div>
            <div class='header-logo-container'>
                {logo_img_tag}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
