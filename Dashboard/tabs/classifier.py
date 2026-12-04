import re
import string

import streamlit as st

from config import PREDICTION_MAPPING


def _preprocess_text(text: str) -> str:
    """Normalize input text by lowercasing and removing digits and punctuation."""
    cleaned = text.lower()
    cleaned = re.sub(r"\d+", "", cleaned)
    return cleaned.translate(str.maketrans("", "", string.punctuation))


def render_classifier_tab(tfidf, model) -> None:
    """Render Tab 5: Real-time sentiment inference simulator."""
    st.markdown("#### **Simulasi Klasifikasi Sentimen Real-Time**")
    st.caption(
        "Uji coba inferensi model machine learning terlatih (.pkl) secara interaktif."
    )

    user_input = st.text_area(
        "Tulis kalimat ulasan aplikasi:",
        placeholder="Contoh: Sangat terbantu fitur QRIS dan transfer gratisnya, respon aplikasinya juga cepat sekali!",
        height=110,
    )

    if st.button("Jalankan Prediksi Sentimen", type="primary"):
        if not user_input.strip():
            st.warning("Silakan masukkan teks ulasan terlebih dahulu.")
            return

        clean_txt = _preprocess_text(user_input)
        vec = tfidf.transform([clean_txt])
        pred = model.predict(vec)[0]

        res_label, res_color, res_icon = PREDICTION_MAPPING.get(
            pred, ("Tidak Diketahui", "#95a5a6", "❓")
        )

        st.markdown(
            f"""
            <div style='background: {res_color}18; border-left: 5px solid {res_color}; padding: 16px 20px; border-radius: 10px; margin-top: 15px;'>
                <h3 style='color: {res_color}; margin: 0; font-size: 20px;'>{res_icon} Hasil Prediksi: <b>{res_label}</b></h3>
                <p style='margin: 8px 0 0 0; opacity: 0.85; font-size: 14px;'><b>Teks yang dievaluasi:</b> "{user_input}"</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
