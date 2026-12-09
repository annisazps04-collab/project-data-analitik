import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np

st.set_page_config(
    page_title="Dashboard Kemiskinan Indonesia",
    page_icon="📊",
    layout="wide"
)

# Membaca dataset
df = pd.read_csv("data/clean_data.csv")

# Mengolah informasi wilayah
df["wilayah"] = df["wilayah"].astype(str).str.strip()

df["jenis_wilayah"] = np.where(
    df["wilayah"].str.isupper(),
    "Provinsi",
    "Kabupaten/Kota"
)

df["provinsi"] = df["wilayah"].where(
    df["jenis_wilayah"] == "Provinsi"
).ffill()

df["persentase_kemiskinan"] = pd.to_numeric(
    df["persentase_kemiskinan"],
    errors="coerce"
)

df = df.dropna(subset=["persentase_kemiskinan"])

# Mengambil kabupaten/kota
data = df[df["jenis_wilayah"] == "Kabupaten/Kota"].copy()

# Judul dashboard
st.title("📊 Dashboard Data Sosial-Ekonomi Indonesia")
st.subheader("Analisis Persentase Penduduk Miskin Menurut Kabupaten/Kota")

st.markdown("""
Dashboard ini menyajikan analisis persentase penduduk
miskin berdasarkan data Badan Pusat Statistik (BPS).
""")

st.caption("Sumber: Badan Pusat Statistik (BPS) | Tahun data: 2026")

# Filter
st.sidebar.header("Filter Data")

provinsi = st.sidebar.selectbox(
    "Pilih Provinsi",
    ["Semua Provinsi"] + sorted(data["provinsi"].dropna().unique().tolist())
)

cari = st.sidebar.text_input("Cari Kabupaten/Kota")

filtered = data.copy()

if provinsi != "Semua Provinsi":
    filtered = filtered[filtered["provinsi"] == provinsi]

if cari:
    filtered = filtered[
        filtered["wilayah"].str.contains(cari, case=False, na=False)
    ]

if filtered.empty:
    st.warning("Data tidak ditemukan. Silakan ubah filter.")
    st.stop()

# KPI
st.subheader("Ringkasan Data")

col1, col2, col3 = st.columns(3)

col1.metric("Jumlah Wilayah", len(filtered))
col2.metric(
    "Rata-rata Kemiskinan",
    f"{filtered['persentase_kemiskinan'].mean():.2f}%"
)
col3.metric(
    "Kemiskinan Tertinggi",
    f"{filtered['persentase_kemiskinan'].max():.2f}%"
)

st.divider()

# Grafik 1
st.subheader("10 Wilayah dengan Persentase Kemiskinan Tertinggi")

top10 = filtered.nlargest(10, "persentase_kemiskinan")

fig1 = px.bar(
    top10,
    x="persentase_kemiskinan",
    y="wilayah",
    orientation="h",
    color="persentase_kemiskinan",
    labels={
        "persentase_kemiskinan": "Kemiskinan (%)",
        "wilayah": "Kabupaten/Kota"
    }
)

fig1.update_layout(yaxis={"categoryorder": "total ascending"})
st.plotly_chart(fig1, use_container_width=True)

# Grafik 2
st.subheader("Distribusi Persentase Kemiskinan")

fig2 = px.histogram(
    filtered,
    x="persentase_kemiskinan",
    nbins=15,
    labels={"persentase_kemiskinan": "Kemiskinan (%)"}
)

st.plotly_chart(fig2, use_container_width=True)

# Grafik 3
st.subheader("Rata-rata Kemiskinan Berdasarkan Provinsi")

rata_provinsi = (
    filtered.groupby("provinsi")["persentase_kemiskinan"]
    .mean()
    .reset_index()
    .sort_values("persentase_kemiskinan", ascending=False)
)

fig3 = px.bar(
    rata_provinsi,
    x="provinsi",
    y="persentase_kemiskinan",
    labels={
        "provinsi": "Provinsi",
        "persentase_kemiskinan": "Rata-rata Kemiskinan (%)"
    }
)

st.plotly_chart(fig3, use_container_width=True)

# Tabel data
st.subheader("Tabel Data Kemiskinan")

st.dataframe(
    filtered[["wilayah", "provinsi", "persentase_kemiskinan"]],
    use_container_width=True
)

# Temuan
st.subheader("Temuan Utama")

tertinggi = filtered.loc[
    filtered["persentase_kemiskinan"].idxmax()
]

terendah = filtered.loc[
    filtered["persentase_kemiskinan"].idxmin()
]

st.write(
    f"1. Rata-rata persentase kemiskinan adalah "
    f"{filtered['persentase_kemiskinan'].mean():.2f}%."
)

st.write(
    f"2. Wilayah dengan persentase kemiskinan tertinggi adalah "
    f"{tertinggi['wilayah']} sebesar "
    f"{tertinggi['persentase_kemiskinan']:.2f}%."
)

st.write(
    f"3. Wilayah dengan persentase kemiskinan terendah adalah "
    f"{terendah['wilayah']} sebesar "
    f"{terendah['persentase_kemiskinan']:.2f}%."
)

st.caption("Dashboard Data Analitik | Project UAS")
