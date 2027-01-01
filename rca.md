# ROOT CAUSE ANALYSIS (RCA) SHOPEEFOOD

## Identitas Mahasiswa
- Nama: Melfiana Anwar Saputri
- NIM: 2304030058
- Kode UAS: UAS-85
- Aplikasi: ShopeeFood

## 1. Tujuan RCA
Root Cause Analysis (RCA) bertujuan untuk
mengidentifikasi kemungkinan penyebab utama
dari permasalahan pada aplikasi ShopeeFood
serta memberikan rekomendasi perbaikan.

## 2. Analisis Potensi Defect

| ID | Permasalahan | Dugaan Penyebab | Rekomendasi |
|---|---|---|---|
| DF01 | Pencarian tidak sesuai | Ketidaksesuaian kata kunci | Perbaikan algoritma pencarian |
| DF02 | Jumlah keranjang tidak sesuai | Data keranjang tidak sinkron | Sinkronisasi data keranjang |
| DF03 | Voucher tidak terpakai | Syarat voucher tidak terpenuhi | Perjelas informasi voucher |
| DF04 | Total pembayaran tidak sesuai | Kesalahan perhitungan biaya | Validasi perhitungan total |
| DF05 | Menu restoran tidak tampil | Gangguan koneksi atau server | Optimasi pemuatan data |

## 3. Metode 5 Whys

### Permasalahan: Voucher tidak terpakai

1. Mengapa voucher tidak terpakai?
   Karena voucher tidak dapat diterapkan.

2. Mengapa voucher tidak dapat diterapkan?
   Karena persyaratan voucher belum terpenuhi.

3. Mengapa persyaratan belum terpenuhi?
   Karena pengguna belum mengetahui ketentuannya.

4. Mengapa pengguna belum mengetahui ketentuannya?
   Karena informasi voucher kurang jelas.

5. Mengapa informasi kurang jelas?
   Karena penyajian informasi belum optimal.

## 4. Rekomendasi Perbaikan
- Memperjelas persyaratan voucher.
- Melakukan validasi data secara berkala.
- Meningkatkan kestabilan sistem.
- Melakukan pengujian setiap pembaruan fitur.

## 5. Kesimpulan
Analisis ini merupakan identifikasi dugaan
penyebab masalah dan rekomendasi perbaikan.
Hasil perlu dikonfirmasi melalui pengujian langsung.
