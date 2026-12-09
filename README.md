# Proyek Data Analitik
## Analisis Persentase Penduduk Miskin Menurut Kabupaten/Kota di Indonesia

### 1. Deskripsi Proyek
Proyek ini bertujuan untuk menganalisis persentase penduduk miskin menurut kabupaten/kota di Indonesia menggunakan data dari Badan Pusat Statistik (BPS).

Analisis dilakukan melalui proses pengumpulan data, pembersihan data, Exploratory Data Analysis (EDA), serta penyajian hasil analisis dalam bentuk dashboard interaktif.

### 2. Sumber Dataset
- Sumber: Badan Pusat Statistik (BPS)
- URL: https://www.bps.go.id/id/statistics-table/2/NjIxIzI=/persentase-penduduk-miskin-menurut-kabupaten-kota.html
- Tanggal pengunduhan: [Isi tanggal saat kamu mengunduh dataset]
- Jumlah data kabupaten/kota yang dianalisis: 514 wilayah.

### 3. Penjelasan Kolom Dataset
| Kolom | Keterangan |
|---|---|
| wilayah | Nama provinsi atau kabupaten/kota |
| persentase_kemiskinan | Persentase penduduk miskin |
| tahun | Tahun data yang digunakan |

### 4. Struktur Folder
- `data/raw_data.csv`: Dataset asli.
- `data/clean_data.csv`: Dataset yang telah dibersihkan.
- `bersihkan_data.py`: Script pembersihan data.
- `eda.ipynb`: Notebook untuk analisis eksplorasi data.
- `hasil_eda.csv`: Hasil data yang digunakan dalam analisis EDA.
- `app.py`: Program dashboard interaktif.
- `requirements.txt`: Daftar library yang dibutuhkan.

### 5. Tahapan Analisis
1. Mengumpulkan dataset dari BPS.
2. Membersihkan data dari nilai kosong, data duplikat, dan memperbaiki tipe data.
3. Melakukan Exploratory Data Analysis (EDA).
4. Membuat visualisasi untuk memahami persebaran persentase kemiskinan.
5. Menyajikan hasil analisis melalui dashboard interaktif.

### 6. Teknologi yang Digunakan
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Streamlit
- Google Colab

### 7. Kesimpulan
Analisis ini memberikan gambaran mengenai persebaran persentase penduduk miskin di berbagai kabupaten/kota di Indonesia. Hasil analisis dapat digunakan untuk melihat perbedaan kondisi kemiskinan antarwilayah berdasarkan dataset yang digunakan.