import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Netflix Content Dashboard", page_icon="🎬", layout="wide")

st.title("🎬 Netflix Content Explorer")
st.caption("Analisis katalog film & serial TV Netflix | Python + Pandas + Streamlit")

df = pd.read_csv("clean_data.csv")

# Pastikan release_year bertipe angka
df["release_year"] = pd.to_numeric(df["release_year"], errors="coerce")

# --- SIDEBAR FILTER ---
st.sidebar.header("Filter Dashboard")
tipe_tersedia = sorted(df["type"].dropna().unique().tolist())
pilih_tipe = st.sidebar.multiselect("Jenis Konten:", tipe_tersedia, default=tipe_tersedia)

min_yr, max_yr = int(df["release_year"].min()), int(df["release_year"].max())
rentang_tahun = st.sidebar.slider("Tahun Rilis:", min_yr, max_yr, (2010, max_yr))

df_filtered = df[
    (df["type"].isin(pilih_tipe)) &
    (df["release_year"].between(rentang_tahun[0], rentang_tahun[1]))
]

# --- KPI CARDS ---
total_movie = (df_filtered["type"] == "Movie").sum()
total_tv = (df_filtered["type"] == "TV Show").sum()

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Judul", f"{len(df_filtered):,}")
c2.metric("Movies", f"{total_movie:,}")
c3.metric("TV Shows", f"{total_tv:,}")
c4.metric("Rentang Tahun", f"{rentang_tahun[0]} - {rentang_tahun[1]}")

st.divider()

# --- BARIS 1: PIE CHART & LINE CHART ---
col_kiri, col_kanan = st.columns([1, 2])

with col_kiri:
    fig_type = px.pie(
        df_filtered,
        names="type",
        title="Proporsi Movie vs TV Show",
        hole=0.45,
        color_discrete_sequence=["#E50914", "#221F1F"],
    )
    st.plotly_chart(fig_type, width="stretch")

with col_kanan:
    trend = df_filtered.groupby(["release_year", "type"]).size().reset_index(name="jumlah")
    fig_trend = px.line(
        trend,
        x="release_year",
        y="jumlah",
        color="type",
        markers=True,
        title="Tren Jumlah Rilis per Tahun",
        color_discrete_map={"Movie": "#E50914", "TV Show": "#564d4d"},
    )
    st.plotly_chart(fig_trend, width="stretch")

# --- BARIS 2: TOP 10 NEGARA & RATING ---
col_bawah1, col_bawah2 = st.columns(2)

with col_bawah1:
    # Ambil negara utama (pertama) jika satu film diproduksi beberapa negara
    negara = (
        df_filtered["country"]
        .dropna()
        .str.split(",")
        .str[0]
        .str.strip()
        .value_counts()
        .head(10)
        .reset_index()
    )
    negara.columns = ["negara", "jumlah"]
    fig_country = px.bar(
        negara.sort_values("jumlah"),
        x="jumlah",
        y="negara",
        orientation="h",
        title="Top 10 Negara Pembuat Konten",
        color="jumlah",
        color_continuous_scale="Reds",
    )
    st.plotly_chart(fig_country, width="stretch")

with col_bawah2:
    rating = df_filtered["rating"].value_counts().head(10).reset_index()
    rating.columns = ["rating", "jumlah"]
    fig_rating = px.bar(
        rating,
        x="rating",
        y="jumlah",
        title="Distribusi Rating Usia (Top 10)",
        color="jumlah",
        color_continuous_scale="Reds",
    )
    st.plotly_chart(fig_rating, width="stretch")

# --- INSIGHT & TABEL ---
st.info("💡 Coba geser slider Tahun Rilis di sidebar kiri untuk melihat lonjakan produksi konten Netflix sekitar 2016–2020.")

with st.expander("Lihat Data Lengkap (50 Baris Pertama)"):
    st.dataframe(df_filtered[["title", "type", "country", "release_year", "rating", "duration"]].head(50), width="stretch")