# Analisis Profitabilitas Penjualan Multi-Channel

Dashboard analitik bisnis interaktif berbasis **Streamlit, Pandas, dan Plotly** untuk mengevaluasi profitabilitas transaksi retail omnichannel (`Toko`, `Shopee`, `Tokopedia`, `Website`). Proyek ini membantu pemilik toko melihat mana channel dan produk yang benar-benar menghasilkan profit bersih, melacak transaksi rugi akibat biaya tersembunyi dan diskon, serta mensimulasikan untung/rugi sebelum menentukan harga promo.

> **Live Demo:** *Tambahkan link Streamlit Community Cloud di sini setelah deploy.*

---

## 1. Masalah Bisnis
Banyak pemilik toko mengira **omzet tertinggi = keuntungan terbesar**. Padahal di channel online (`Shopee`, `Tokopedia`, `Website`), terdapat biaya tambahan berupa **ongkos kirim, komisi platform, dan biaya packing** yang menggerus margin, bahkan membuat penjualan produk murah satuan berakhir rugi ketika diberi diskon.

---

## 2. Temuan Utama (Dataset 2024: 55.000 Transaksi)
- **Ringkasan Keseluruhan:** Total Penjualan **Rp18,78 M** | Total Biaya **Rp10,16 M** | Profit Bersih **Rp8,62 M** (**Margin 45,90%**).
- **Perbandingan Channel:**
  | Channel | Transaksi | Penjualan | Profit Bersih | Margin | Order Rugi |
  |---|---:|---:|---:|---:|---:|
  | **Toko** | 16.621 | Rp5,65 M | Rp3,01 M | **53,24%** | **0** |
  | **Shopee** | 16.590 | **Rp5,66 M** | Rp2,38 M | **42,07%** | **635** |
  | **Tokopedia** | 13.677 | Rp4,63 M | Rp1,98 M | 42,82% | 507 |
  | **Website** | 8.112 | Rp2,83 M | Rp1,25 M | 43,96% | 280 |
- **Kebocoran Margin:** Terdapat **1.422 transaksi rugi (2,59%)** dengan total kerugian **-Rp12,06 juta**, seluruhnya terjadi di channel online.
- **Penyebab Utama:** Kategori **Stationery** menyumbang **1.265 dari 1.422 order rugi** (~89%), terutama *Sticky Notes Lucu* (571 order, -Rp5,55 jt), *Pensil Set Eco* (420 order, -Rp3,52 jt), dan *Notebook Daur Ulang* (274 order, -Rp2,22 jt).
  - Kasus terparah: `ORD033581` (*Sticky Notes Lucu*, Tokopedia, `qty=1`, diskon 30%) dijual Rp20.300 dengan total biaya Rp50.710 → rugi **-Rp30.410 (margin -149,8%)**.
- **Efek Diskon:** Margin rata-rata turun dari **50,00%** (diskon 0%) → **44,66%** (10%) → **38,14%** (20%) → **29,57%** (30%).

---

## 3. Fitur Dashboard
- **3 Filter Sidebar (`Channel Penjualan`, `Kategori Produk`, `Bulan 2024`):** Default kosong menampilkan seluruh data, dilengkapi tombol **Reset ke Semua Data**.
- **Tab 1: Ringkasan & Perbandingan Channel:** 4 kartu KPI, grafik perbandingan omzet vs profit vs margin per channel, rincian komponen biaya, tabel perbandingan, dan kotak insight bisnis.
- **Tab 2: Order Rugi & Efek Diskon:** Ringkasan order rugi, grafik produk/kategori penyumbang rugi, dampak diskon terhadap margin, ringkasan `event_promo`, Top 20 transaksi paling rugi, dan rekomendasi marketing.
- **Tab 3: Kalkulator Untung/Rugi:** Simulasi interaktif produk, channel online, `qty`, dan diskon (%) dengan estimasi profit, margin, rincian biaya, serta perhitungan minimum pembelian agar tidak rugi.

---

## 4. Preview Aplikasi

### Tab 1: Ringkasan & Perbandingan Channel
![Ringkasan & Perbandingan Channel](assets/tab1.png)

### Tab 2: Order Rugi & Efek Diskon
![Order Rugi & Efek Diskon](assets/tab2.png)

### Tab 3: Kalkulator Untung/Rugi
![Kalkulator Untung/Rugi](assets/tab3.png)

---

## 5. Struktur Proyek
```text
retail-profitability-dashboard/
├── .streamlit/
│   └── config.toml                 # Konfigurasi tema biru tua Streamlit
├── data/
│   └── retail_indonesia_55k.csv    # Dataset utama (55.000 transaksi, 2024)
├── assets/
│   ├── tab1.png                    # Screenshot Tab 1
│   ├── tab2.png                    # Screenshot Tab 2
│   └── tab3.png                    # Screenshot Tab 3
├── app.py                          # Kode utama dashboard Streamlit
├── requirements.txt                # Daftar dependensi Python
├── todo.md                         # Checklist progres pengerjaan proyek
└── README.md                       # Dokumentasi proyek
```

---

## 6. Cara Menjalankan di Lokal

1. Clone repository ini lalu masuk ke folder proyek:
   ```bash
   git clone <repo-url>
   cd retail-profitability-dashboard
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Jalankan aplikasi Streamlit:
   ```bash
   streamlit run app.py
   ```

---

## 7. Keterbatasan & Sumber Data
- **Sumber Data:** *Indonesian Retail Sales & Cost Dataset* (`retail_indonesia_55k.csv`, Kaggle: `lycusbendln/indonesian-retail-sales-and-cost-dataset`).
- Dataset mencakup data simulasi 1 tahun penuh (Jan–Des 2024) dengan distribusi harian yang relatif merata, sehingga lebih tepat untuk **analisis profitabilitas & omnichannel**, bukan *time-series forecasting*.
- Pada Tab **Kalkulator Untung/Rugi**, komponen ongkos kirim, komisi platform, dan biaya packing dihitung menggunakan **rata-rata historis per channel** dari dataset.
