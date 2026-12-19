# 🎬 Netflix Content Explorer Dashboard

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Cleaning-150458?logo=pandas&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Web%20App-FF4B4B?logo=streamlit&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-Interactive%20Charts-3F4F75?logo=plotly&logoColor=white)

Dashboard interaktif untuk mengeksplorasi katalog film dan serial TV Netflix berdasarkan tahun rilis, tipe konten, negara pembuat, dan rating usia. Proyek ini dibuat sebagai eksplorasi *end-to-end data pipeline* sederhana: mulai dari pembersihan data mentah hingga visualisasi berbasis web.

🔗 **Live Demo:** [Coba Dashboard di Sini](https://link-demo-streamlit-kamu.streamlit.app)

---

## ✨ Fitur Utama
- **Filter Interaktif:** Saring data berdasarkan jenis konten (`Movie` / `TV Show`) dan rentang tahun rilis secara *real-time*.
- **Ringkasan KPI Dinamis:** Menampilkan total judul, jumlah film, jumlah serial TV, dan rentang tahun aktif.
- **Visualisasi Data:**
  - *Donut Chart* proporsi Movie vs TV Show.
  - *Line Chart* tren jumlah rilis konten per tahun.
  - *Horizontal Bar Chart* Top 10 negara pembuat konten.
  - *Bar Chart* distribusi rating usia (Top 10).
- **Eksplorasi Tabel:** Fitur *expander* untuk mengintip 50 baris pertama dari data yang sudah difilter.

## 🖼️ Preview
> *(Nanti upload screenshot dashboard ke repo, lalu ganti path di bawah)*
![Dashboard Preview](preview.png)

## 📂 Struktur Proyek
```text
netflix-content-dashboard/
├── app.py              # Aplikasi utama dashboard Streamlit
├── clean_data.csv      # Dataset Netflix yang sudah dibersihkan (8.807 baris)
├── requirements.txt    # Daftar library Python yang dibutuhkan
└── README.md           # Dokumentasi proyek
```

## 🛠️ Tech Stack
- **Python** — Bahasa pemrograman utama
- **Pandas** — *Data cleaning*, transformasi, dan agregasi data
- **Streamlit** — Kerangka kerja *web dashboard* interaktif
- **Plotly Express** — Pembuatan grafik interaktif

## 🚀 Cara Menjalankan di Komputer Lokal
1. **Clone repository ini:**
   ```bash
   git clone [https://github.com/USERNAME_KAMU/netflix-content-dashboard.git](https://github.com/USERNAME_KAMU/netflix-content-dashboard.git)
   cd netflix-content-dashboard
   ```
2. **Instal dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
3. **Jalankan aplikasi:**
   ```bash
   streamlit run app.py
   ```
   Dashboard akan otomatis terbuka di browser pada alamat `http://localhost:8501`.

## 📊 Sumber Data
- Dataset: *Netflix Movies and TV Shows* (Kaggle)
- Total data bersih: **8.807 baris × 12 kolom**