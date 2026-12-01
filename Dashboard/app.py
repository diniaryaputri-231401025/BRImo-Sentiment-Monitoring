import os
import re
import base64
import string
import joblib
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from wordcloud import WordCloud
import matplotlib.pyplot as plt

# =========================================================
# 1. KONFIGURASI HALAMAN STREAMLIT & CSS SERAGAM
# =========================================================
st.set_page_config(
    page_title="BRImo Sentiment Dashboard - RO Medan",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Helper untuk memuat gambar lokal ke format Base64
def get_image_base64(path):
    if path and os.path.exists(path):
        with open(path, "rb") as image_file:
            return base64.b64encode(image_file.read()).decode()
    return ""

def cari_path_file(nama_file):
    daftar_jalur = [
        nama_file,
        os.path.join("Dashboard", nama_file),
        os.path.join("..", "Dashboard", nama_file),
        os.path.join(os.path.dirname(__file__), nama_file) if "__file__" in locals() else nama_file,
        os.path.join(os.path.dirname(__file__), "Dashboard", nama_file) if "__file__" in locals() else nama_file
    ]
    return next((p for p in daftar_jalur if os.path.exists(p)), None)

# 1. Logo Putih Transparan Khusus Header (Banner Biru)
path_logo_putih = cari_path_file("logobriputih.png")
header_logo_base64 = get_image_base64(path_logo_putih)

# 2. Logo Berwarna Khusus Sidebar (Logo Bri.png)
path_logo_sidebar = cari_path_file("Logo Bri.png")

st.markdown("""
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
""", unsafe_allow_html=True)

# =========================================================
# 2. FUNGSI LOAD DATA & MODEL (.PKL)
# =========================================================
@st.cache_data
def load_data():
    paths = [
        os.path.join("..", "data", "processed", "final_dashboard_data.csv"),
        os.path.join("data", "processed", "final_dashboard_data.csv"),
        "final_dashboard_data.csv"
    ]
    for p in paths:
        if os.path.exists(p):
            df = pd.read_csv(p)
            df['review_date'] = pd.to_datetime(df['review_date'])
            return df
    raise FileNotFoundError("File 'final_dashboard_data.csv' tidak ditemukan.")

@st.cache_resource
def load_models():
    v_paths = [
        os.path.join("..", "models", "tfidf_vectorizer.pkl"),
        os.path.join("models", "tfidf_vectorizer.pkl"),
        "tfidf_vectorizer.pkl"
    ]
    m_paths = [
        os.path.join("..", "models", "best_sentiment_model.pkl"),
        os.path.join("models", "best_sentiment_model.pkl"),
        "best_sentiment_model.pkl"
    ]
    
    vec_path = next((p for p in v_paths if os.path.exists(p)), None)
    model_path = next((p for p in m_paths if os.path.exists(p)), None)
    
    if not vec_path or not model_path:
        raise FileNotFoundError("Model atau Vectorizer .pkl tidak ditemukan di folder models/.")
        
    tfidf = joblib.load(vec_path)
    model = joblib.load(model_path)
    return tfidf, model

try:
    df_raw = load_data()
    tfidf, model = load_models()
except Exception as e:
    st.error(f"Gagal memuat sistem: {e}")
    st.stop()

# =========================================================
# 3. SIDEBAR FILTER DENGAN LOGO BERWARNA (Logo Bri.png)
# =========================================================
if path_logo_sidebar and os.path.exists(path_logo_sidebar):
    st.sidebar.image(path_logo_sidebar, use_container_width=True)
else:
    st.sidebar.title("🏦 BANK BRI")

st.sidebar.markdown("<br>", unsafe_allow_html=True)
st.sidebar.markdown("### 🎛️ **Panel Kontrol & Filter**")

min_date = df_raw['review_date'].min().date()
max_date = df_raw['review_date'].max().date()

start_date, end_date = st.sidebar.date_input(
    "Rentang Waktu:",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

sentiment_opts = ['Semua'] + list(df_raw['sentiment'].dropna().unique())
selected_sentiment = st.sidebar.selectbox("Filter Sentimen:", sentiment_opts)

rating_opts = ['Semua', 1, 2, 3, 4, 5]
selected_rating = st.sidebar.selectbox("Filter Rating Bintang:", rating_opts)

# Eksekusi Filter
df_filtered = df_raw.copy()
df_filtered = df_filtered[
    (df_filtered['review_date'].dt.date >= start_date) & 
    (df_filtered['review_date'].dt.date <= end_date)
]

if selected_sentiment != 'Semua':
    df_filtered = df_filtered[df_filtered['sentiment'] == selected_sentiment]

if selected_rating != 'Semua':
    df_filtered = df_filtered[df_filtered['rating'] == int(selected_rating)]

st.sidebar.markdown("---")
st.sidebar.markdown("""
    **PT Bank Rakyat Indonesia (Persero) Tbk**  
    *Regional Office Medan*  
    *Data Science Analytics Project*
""")

# =========================================================
# 4. HEADER UTAMA DENGAN LOGO BRI PUTIH (logobriputih.png)
# =========================================================
logo_img_tag = f"<img src='data:image/png;base64,{header_logo_base64}'>" if header_logo_base64 else ""

st.markdown(f"""
    <div class='hero-header'>
        <div>
            <h1>Dashboard Analisis Sentimen Ulasan BRImo</h1>
            <p>Monitoring Pengalaman Pengguna & Deteksi Isu Operasional (Januari – Juli 2026)</p>
        </div>
        <div class='header-logo-container'>
            {logo_img_tag}
        </div>
    </div>
""", unsafe_allow_html=True)

# TAB NAVIGASI (5 TAB LENGKAP)
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📊 Ringkasan & Tren", 
    "🔍 Klaster Isu Keluhan (Negatif)", 
    "🌟 Eksplorasi Ulasan Positif",
    "☁️ Word Cloud Kata Kunci", 
    "🧪 Live Sentiment Classifier"
])

color_map = {
    'Positif': '#00C853',
    'Netral': '#FFB300',
    'Negatif': '#FF3D00'
}

# =========================================================
# TAB 1: RINGKASAN & TREN SENTIMEN
# =========================================================
with tab1:
    col1, col2, col3, col4 = st.columns(4)
    total_rev = len(df_filtered)
    avg_score = df_filtered['rating'].mean() if total_rev > 0 else 0
    pos_num = len(df_filtered[df_filtered['sentiment'] == 'Positif'])
    neg_num = len(df_filtered[df_filtered['sentiment'] == 'Negatif'])
    
    pos_pct = (pos_num / total_rev * 100) if total_rev > 0 else 0
    neg_pct = (neg_num / total_rev * 100) if total_rev > 0 else 0
    
    col1.metric("Total Ulasan", f"{total_rev:,}")
    col2.metric("Rata-rata Rating", f"{avg_score:.2f} / 5.0")
    col3.metric("Sentimen Positif", f"{pos_num:,}", f"{pos_pct:.1f}%")
    col4.metric("Sentimen Negatif", f"{neg_num:,}", f"-{neg_pct:.1f}%", delta_color="inverse")
    
    st.markdown("<br>", unsafe_allow_html=True)
    gcol1, gcol2 = st.columns([1, 1.7])
    
    with gcol1:
        st.markdown("#### **Proporsi Sentimen**")
        fig_pie = px.pie(
            df_filtered, 
            names='sentiment', 
            color='sentiment', 
            color_discrete_map=color_map, 
            hole=0.55
        )
        fig_pie.update_traces(
            textposition='inside', 
            textinfo='percent+label',
            marker=dict(line=dict(color='#222222', width=1))
        )
        fig_pie.update_layout(
            margin=dict(t=20, b=20, l=10, r=10), 
            height=340,
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            showlegend=False
        )
        st.plotly_chart(fig_pie, use_container_width=True)
        
    with gcol2:
        st.markdown("#### **Tren Volume Ulasan per Minggu**")
        df_trend = df_filtered.set_index('review_date').groupby([pd.Grouper(freq='W-MON'), 'sentiment']).size().reset_index(name='jumlah')
        fig_trend = px.line(
            df_trend, 
            x='review_date', 
            y='jumlah', 
            color='sentiment', 
            color_discrete_map=color_map, 
            markers=True,
            labels={'review_date': 'Tanggal', 'jumlah': 'Volume', 'sentiment': 'Sentimen'}
        )
        fig_trend.update_layout(
            margin=dict(t=20, b=20, l=10, r=10), 
            height=340,
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            hovermode="x unified",
            xaxis=dict(showgrid=True, gridcolor='rgba(125,125,125,0.15)'),
            yaxis=dict(showgrid=True, gridcolor='rgba(125,125,125,0.15)')
        )
        st.plotly_chart(fig_trend, use_container_width=True)

# =========================================================
# TAB 2: KLASTER ISU KELUHAN (LDA) - NEGATIF
# =========================================================
with tab2:
    st.markdown("#### **Sebaran Klaster Isu Keluhan Pengguna (Sentimen Negatif)**")
    st.caption("Hasil pengelompokan ulasan komplain menggunakan model Latent Dirichlet Allocation (LDA)")
    
    df_neg = df_filtered[df_filtered['sentiment'] == 'Negatif']
    
    if len(df_neg) > 0:
        topic_counts = df_neg['topic_name'].value_counts().reset_index()
        topic_counts.columns = ['Klaster Isu', 'Jumlah Ulasan']
        
        tcol1, tcol2 = st.columns([1.6, 1])
        with tcol1:
            fig_top = px.bar(
                topic_counts, 
                x='Jumlah Ulasan', 
                y='Klaster Isu', 
                orientation='h',
                color='Jumlah Ulasan', 
                color_continuous_scale=['#FFA8A8', '#E03131'], 
                text='Jumlah Ulasan'
            )
            fig_top.update_layout(
                yaxis={'categoryorder': 'total ascending'}, 
                height=320,
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                margin=dict(t=10, b=10, l=10, r=10),
                coloraxis_showscale=False,
                xaxis=dict(showgrid=True, gridcolor='rgba(125,125,125,0.15)')
            )
            st.plotly_chart(fig_top, use_container_width=True)
            
        with tcol2:
            st.markdown("##### **Rekap Total Per Isu**")
            st.dataframe(topic_counts, hide_index=True, use_container_width=True, height=270)
            
        st.markdown("---")
        
        st.markdown("### 🔍 **Eksplorasi Seluruh Isi Ulasan per Klaster**")
        
        fcol1, fcol2 = st.columns([2, 1])
        with fcol1:
            daftar_topik = list(topic_counts['Klaster Isu'].unique())
            selected_top = st.selectbox("Pilih Klaster Isu yang Ingin Dilihat:", daftar_topik)
        with fcol2:
            limit_sample = st.selectbox("Tampilkan Kartu Cuplikan Sebanyak:", [5, 10, 20, "Tampilkan Semua"], index=0, key="limit_neg")
            
        df_selected_topic = df_neg[df_neg['topic_name'] == selected_top].copy()
        
        m1, m2, m3 = st.columns(3)
        m1.metric("Total Ulasan di Klaster Ini", f"{len(df_selected_topic):,} ulasan")
        m2.metric("Jumlah Rating 1 (Sangat Buruk)", f"{len(df_selected_topic[df_selected_topic['rating'] == 1]):,}")
        m3.metric("Jumlah Rating 2 (Buruk)", f"{len(df_selected_topic[df_selected_topic['rating'] == 2]):,}")
        
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown(f"##### 📋 **Cuplikan Ulasan: {selected_top}**")
        
        if limit_sample == "Tampilkan Semua":
            samples_to_show = df_selected_topic
        else:
            samples_to_show = df_selected_topic.head(int(limit_sample))
            
        for _, r in samples_to_show.iterrows():
            badge_color = "#E03131" if r['rating'] == 1 else "#FF922B"
            st.markdown(f"""
                <div class='review-card'>
                    <div style='display: flex; justify-content: space-between; font-size: 13px; opacity: 0.85; margin-bottom: 6px;'>
                        <span>⭐ <b style='color: {badge_color};'>Rating {r['rating']}</b> &nbsp;|&nbsp; 👤 <b>{r.get('user_name', 'Pengguna BRImo')}</b></span>
                        <span>🗓️ <i>{r['review_date'].strftime('%d %B %Y')}</i></span>
                    </div>
                    <div style='font-size: 14px; line-height: 1.5;'>"{r['review_text']}"</div>
                </div>
            """, unsafe_allow_html=True)
            
        with st.expander(f"📂 **Buka Tabel Lengkap Seluruh Ulasan ({len(df_selected_topic):,} Data)**"):
            kolom_tabel = ['review_date', 'rating', 'user_name', 'review_text']
            kolom_tersedia = [c for c in kolom_tabel if c in df_selected_topic.columns]
            
            df_display = df_selected_topic[kolom_tersedia].copy()
            df_display.reset_index(drop=True, inplace=True)
            df_display.index = df_display.index + 1
            df_display.index.name = 'No'
            
            df_display.rename(columns={
                'review_date': 'Tanggal',
                'rating': 'Rating',
                'user_name': 'Nama Pengguna',
                'review_text': 'Isi Ulasan Pengguna'
            }, inplace=True)
            
            st.dataframe(df_display, use_container_width=True, height=400)
            
            csv_data = df_display.to_csv(index=True, encoding='utf-8')
            st.download_button(
                label=f"📥 Download Data '{selected_top}' (CSV)",
                data=csv_data,
                file_name=f"ulasan_negatif_{selected_top.lower().replace(' ', '_')}.csv",
                mime="text/csv",
                key="btn_dl_neg"
            )
    else:
        st.info("ℹ️ Tidak ada data ulasan negatif pada kombinasi filter yang dipilih di Sidebar.")

# =========================================================
# TAB 3: EKSPLORASI ULASAN POSITIF (TAB BARU)
# =========================================================
with tab3:
    st.markdown("#### **Eksplorasi Ulasan Positif (Kepuasan & Apresiasi Pengguna)**")
    st.caption("Monitoring fitur unggulan dan kepuasan nasabah berdasarkan ulasan Rating 4 dan 5")
    
    df_pos = df_filtered[df_filtered['sentiment'] == 'Positif']
    
    if len(df_pos) > 0:
        # Ringkasan KPI Positif
        p1, p2, p3 = st.columns(3)
        p1.metric("Total Ulasan Positif", f"{len(df_pos):,} ulasan")
        p2.metric("Rating 5 (Sangat Puas ⭐⭐⭐⭐⭐)", f"{len(df_pos[df_pos['rating'] == 5]):,}")
        p3.metric("Rating 4 (Puas ⭐⭐⭐⭐)", f"{len(df_pos[df_pos['rating'] == 4]):,}")
        
        st.markdown("---")
        
        # Kontrol Tampilan
        pcol1, pcol2 = st.columns([2, 1])
        with pcol1:
            rating_subfilter = st.radio("Filter Tingkat Kepuasan:", ["Semua Positif (Rating 4 & 5)", "Rating 5 Saja", "Rating 4 Saja"], horizontal=True)
        with pcol2:
            limit_sample_pos = st.selectbox("Tampilkan Kartu Cuplikan Sebanyak:", [5, 10, 20, "Tampilkan Semua"], index=0, key="limit_pos")
            
        df_selected_pos = df_pos.copy()
        if rating_subfilter == "Rating 5 Saja":
            df_selected_pos = df_selected_pos[df_selected_pos['rating'] == 5]
        elif rating_subfilter == "Rating 4 Saja":
            df_selected_pos = df_selected_pos[df_selected_pos['rating'] == 4]
            
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown(f"##### 📋 **Cuplikan Ulasan Positif ({len(df_selected_pos):,} Ulasan Tersedia)**")
        
        if limit_sample_pos == "Tampilkan Semua":
            samples_pos_to_show = df_selected_pos
        else:
            samples_pos_to_show = df_selected_pos.head(int(limit_sample_pos))
            
        for _, r in samples_pos_to_show.iterrows():
            st.markdown(f"""
                <div class='review-card-pos'>
                    <div style='display: flex; justify-content: space-between; font-size: 13px; opacity: 0.85; margin-bottom: 6px;'>
                        <span>⭐ <b style='color: #00C853;'>Rating {r['rating']}</b> &nbsp;|&nbsp; 👤 <b>{r.get('user_name', 'Pengguna BRImo')}</b></span>
                        <span>🗓️ <i>{r['review_date'].strftime('%d %B %Y')}</i></span>
                    </div>
                    <div style='font-size: 14px; line-height: 1.5;'>"{r['review_text']}"</div>
                </div>
            """, unsafe_allow_html=True)
            
        # Tabel Seluruh Ulasan Positif dengan Nomor Urut 1, 2, 3...
        with st.expander(f"📂 **Buka Tabel Lengkap Seluruh Ulasan Positif ({len(df_selected_pos):,} Data)**"):
            kolom_tabel = ['review_date', 'rating', 'user_name', 'review_text']
            kolom_tersedia = [c for c in kolom_tabel if c in df_selected_pos.columns]
            
            df_display_pos = df_selected_pos[kolom_tersedia].copy()
            df_display_pos.reset_index(drop=True, inplace=True)
            df_display_pos.index = df_display_pos.index + 1
            df_display_pos.index.name = 'No'
            
            df_display_pos.rename(columns={
                'review_date': 'Tanggal',
                'rating': 'Rating',
                'user_name': 'Nama Pengguna',
                'review_text': 'Isi Ulasan Pengguna'
            }, inplace=True)
            
            st.dataframe(df_display_pos, use_container_width=True, height=400)
            
            csv_data_pos = df_display_pos.to_csv(index=True, encoding='utf-8')
            st.download_button(
                label="📥 Download Data Ulasan Positif (CSV)",
                data=csv_data_pos,
                file_name="ulasan_positif_brimo.csv",
                mime="text/csv",
                key="btn_dl_pos"
            )
    else:
        st.info("ℹ️ Tidak ada data ulasan positif pada filter yang dipilih.")

# =========================================================
# TAB 4: WORD CLOUD
# =========================================================
with tab4:
    st.markdown("#### **Eksplorasi Kata Kunci Sentimen**")
    wcol1, wcol2 = st.columns(2)
    
    with wcol1:
        st.markdown("##### 🔴 Kata Kunci Ulasan Negatif")
        t_neg = " ".join(df_filtered[df_filtered['sentiment'] == 'Negatif']['cleaned_text'].dropna())
        if len(t_neg.strip()) > 0:
            wc1 = WordCloud(
                width=650, 
                height=380, 
                background_color='#1E1E24', 
                colormap='Reds'
            ).generate(t_neg)
            fig, ax = plt.subplots(figsize=(6.5, 3.8), facecolor='#1E1E24')
            ax.imshow(wc1, interpolation='bilinear')
            ax.axis('off')
            plt.tight_layout(pad=0)
            st.pyplot(fig)
        else:
            st.info("Data negatif tidak mencukupi untuk Word Cloud.")
            
    with wcol2:
        st.markdown("##### 🟢 Kata Kunci Ulasan Positif")
        t_pos = " ".join(df_filtered[df_filtered['sentiment'] == 'Positif']['cleaned_text'].dropna())
        if len(t_pos.strip()) > 0:
            wc2 = WordCloud(
                width=650, 
                height=380, 
                background_color='#1E1E24', 
                colormap='Greens'
            ).generate(t_pos)
            fig, ax = plt.subplots(figsize=(6.5, 3.8), facecolor='#1E1E24')
            ax.imshow(wc2, interpolation='bilinear')
            ax.axis('off')
            plt.tight_layout(pad=0)
            st.pyplot(fig)
        else:
            st.info("Data positif tidak mencukupi untuk Word Cloud.")

# =========================================================
# TAB 5: LIVE SENTIMENT CLASSIFIER
# =========================================================
with tab5:
    st.markdown("#### **Simulasi Klasifikasi Sentimen Real-Time**")
    st.caption("Uji coba inferensi model machine learning terlatih (.pkl) secara interaktif.")
    
    user_input = st.text_area(
        "Tulis kalimat ulasan aplikasi:",
        placeholder="Contoh: Sangat terbantu fitur QRIS dan transfer gratisnya, respon aplikasinya juga cepat sekali!",
        height=110
    )
    
    if st.button("Jalankan Prediksi Sentimen", type="primary"):
        if user_input.strip():
            clean_txt = user_input.lower()
            clean_txt = re.sub(r'\d+', '', clean_txt)
            clean_txt = clean_txt.translate(str.maketrans('', '', string.punctuation))
            
            vec = tfidf.transform([clean_txt])
            pred = model.predict(vec)[0]
            
            mapping = {
                0: ('Negatif', '#FF3D00', '⚠️'),
                1: ('Netral', '#FFB300', 'ℹ️'),
                2: ('Positif', '#00C853', '✅')
            }
            res_label, res_color, res_icon = mapping.get(pred, ('Tidak Diketahui', '#95a5a6', '❓'))
            
            st.markdown(f"""
                <div style='background: {res_color}18; border-left: 5px solid {res_color}; padding: 16px 20px; border-radius: 10px; margin-top: 15px;'>
                    <h3 style='color: {res_color}; margin: 0; font-size: 20px;'>{res_icon} Hasil Prediksi: <b>{res_label}</b></h3>
                    <p style='margin: 8px 0 0 0; opacity: 0.85; font-size: 14px;'><b>Teks yang dievaluasi:</b> "{user_input}"</p>
                </div>
            """, unsafe_allow_html=True)
        else:
            st.warning("Silakan masukkan teks ulasan terlebih dahulu.")