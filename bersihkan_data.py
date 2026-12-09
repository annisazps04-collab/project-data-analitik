
import pandas as pd
import numpy as np

# Membaca dataset asli
df = pd.read_csv(
    "data/raw_data.csv",
    skiprows=3,
    header=None,
    names=["wilayah", "persentase_kemiskinan"]
)

# Menghapus baris kosong
df = df.dropna()

# Menghapus data duplikat
df = df.drop_duplicates()

# Memastikan tipe data angka
df["persentase_kemiskinan"] = pd.to_numeric(
    df["persentase_kemiskinan"],
    errors="coerce"
)

df = df.dropna()

# Menambahkan tahun data
df["tahun"] = 2026

# Mengidentifikasi jenis wilayah
df["jenis_wilayah"] = np.where(
    df["wilayah"].str.isupper(),
    "Provinsi",
    "Kabupaten/Kota"
)

# Menyimpan dataset bersih
df.to_csv("data/clean_data.csv", index=False)

print("Pembersihan data berhasil!")
print("Jumlah data:", len(df))
print("\nInformasi dataset:")
print(df.info())
print("\n5 data pertama:")
print(df.head())
