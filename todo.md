# Checklist Proyek: Analisis Profitabilitas Penjualan Multi-Channel

## Jam 1: Setup & Data
- [x] Inisialisasi repository Git (`git init`) dan struktur folder (`data/`, `assets/`, `.streamlit/`)
- [x] Pindahkan `retail_indonesia_55k.csv` ke `data/`
- [x] Buat `requirements.txt` (`streamlit==1.46.1`, `pandas==2.3.0`, `plotly==6.2.0`)
- [x] Buat kerangka `app.py`: load CSV dengan `@st.cache_data` dan 3 filter sidebar (default kosong = semua data, dengan tombol reset)

## Jam 2: Tab 1 (Ringkasan & Perbandingan Channel)
- [x] 4 kartu KPI (Total Penjualan, Total Biaya, Profit Bersih, Margin Bersih)
- [x] Grafik Omzet vs Profit Bersih & Margin per channel
- [x] Grafik rincian komponen biaya per channel dan tabel perbandingan
- [x] Penjelasan insight bisnis di bawah Tab 1

## Jam 3: Tab 2 (Order Rugi & Efek Diskon)
- [x] Bar chart produk/kategori penyumbang rugi terbanyak
- [x] Grafik margin rata-rata per level diskon (0% sampai 30%) & ringkasan `event_promo`
- [x] Tabel Top 20 transaksi paling rugi
- [x] Penjelasan insight bisnis & rekomendasi marketing di bawah Tab 2

## Jam 4: Tab 3 (Kalkulator Untung/Rugi) & UI Polish
- [x] Input produk, channel online (`Shopee`, `Tokopedia`, `Website`), `qty`, dan diskon (%)
- [x] Output status Untung/Rugi, rincian biaya, kesimpulan otomatis, dan saran titik impas (`min_qty`)
- [x] Terapkan tema visual biru tua, sky blue, putih, dan hitam (`.streamlit/config.toml` + custom CSS)
- [x] Rapikan copywriting (tanpa tanda em-dash) dan verifikasi dengan `streamlit.testing.v1.AppTest`

## Jam 5: Finishing & Deploy
- [x] Ambil 3 screenshot dashboard dan simpan ke `assets/` (`tab1.png`, `tab2.png`, `tab3.png`)
- [x] Tulis & perbarui `README.md` dan `todo.md`
- [ ] Commit & push ke GitHub, lalu deploy ke Streamlit Community Cloud (tambahkan link Live Demo di `README.md`)
