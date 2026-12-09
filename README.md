# 📊 Dashboard Analisis Sentimen Review Aplikasi BRImo

Aplikasi analitik berbasis web untuk memantau dan menganalisis ulasan pengguna aplikasi **BRImo** dari Google Play Store (periode Januari–Juli 2026) secara interaktif dan *real-time*.

🌐 **Live Demo:** https://sentiment-analysis-brimo-project.streamlit.app/

---

## ✨ Fitur Utama

* **🎛️ Panel Kontrol & Filter (Sidebar):** Filter global berdasarkan *Rentang Waktu*, *Kategori Sentimen* (Positif, Netral, Negatif), dan *Rating Bintang (1–5)*.
* **📊 Ringkasan & Tren:** Menampilkan metrik KPI utama (54.284 ulasan bersih), proporsi sentimen (*Donut Chart*), dan tren volume ulasan mingguan (*Line Chart*).
* **🔍 Klaster Isu Keluhan (Negatif):** Pengelompokan otomatis keluhan nasabah ke dalam 4 klaster utama menggunakan **LDA** (*Login/Verifikasi, Blank Screen, Error Sistem, Kendala Transaksi/Transfer*) lengkap dengan ekspor CSV.
* **🌟 Eksplorasi Ulasan Positif:** Pemantauan apresiasi pengguna (Rating 4 & 5) dengan sub-filter kepuasan dan ekspor CSV.
* **☁️ Word Cloud Kata Kunci:** Perbandingan visual kata kunci dominan antara ulasan negatif dan positif.
* **🧪 Live Sentiment Classifier:** Prediksi sentimen ulasan baru secara *real-time* menggunakan model **Linear SVM** (`Akurasi 88%`).

---

## 🛠️ Teknologi

`Python` • `Streamlit` • `Scikit-Learn` • `Pandas` • `NLTK` • `PySastrawi` • `Plotly` • `WordCloud` • `Joblib`

---

## 🚀 Cara Menjalankan Secara Lokal

```bash
git clone https://github.com/username-anda/nama-repositori-anda.git
cd nama-repositori-anda
pip install -r requirements.txt
streamlit run Dashboard/app.py
```

---

## 👥 Tim Pengembang

Kelompok Savis :

1. **Dame Theresia Rejeki Sidauruk** (`231401022`)
2. **Dini Arya Putri** (`231401025`)
3. **Cikita Natasya Sembiring** (`231401121`)
4. **Nur Aliza Izzati** (231401076)
5. **Edwin Jonatan Purba** (231401091)



