# BAGIAN D — COST OF QUALITY, DRE, DAN CMMI

## Identitas Mahasiswa
- Nama: Melfiana Anwar Saputri
- NIM: 2304030058
- Kode UAS: UAS-85
- Aplikasi: ShopeeFood

## D.1 Perhitungan Cost of Quality (CoQ)

Diketahui:
- X = 8
- Y = 5
- Satuan biaya = juta rupiah per kuartal

| Kategori | Sebelum | Sesudah |
|---|---:|---:|
| Prevention | 8+8 = 16 | 3×16 = 48 |
| Appraisal | 12+5 = 17 | 2×17 = 34 |
| Internal Failure | 40+2(8) = 56 | 0,7×56 = 39,2 |
| External Failure | 70+3(5) = 85 | 0,35×85 = 29,75 |
| Total | 174 | 150,95 |

### Total CoQ Sebelum Program
= 16 + 17 + 56 + 85
= Rp174 juta

### Total CoQ Sesudah Program
= 48 + 34 + 39,2 + 29,75
= Rp150,95 juta

### Persentase Penurunan
= (174 - 150,95) / 174 × 100%
= 13,25%

## D.2 Penghematan, Payback Period, dan DRE

### Penghematan per Kuartal
= 174 - 150,95
= Rp23,05 juta

### Biaya Program
= 15 + X
= 15 + 8
= Rp23 juta

### Payback Period
= 23 / 23,05
= 0,998 kuartal
= 2,99 bulan

### DRE Sebelum Program
Defect sebelum rilis = 80 + 8 = 88
Defect setelah rilis = 40 + 5 = 45

DRE = 88 / (88 + 45) × 100%
DRE = 66,17%

### DRE Sesudah Program
Defect sebelum rilis = 120
Defect setelah rilis = 10

DRE = 120 / (120 + 10) × 100%
DRE = 92,31%

### Interpretasi
Program peningkatan kualitas mampu menurunkan
biaya kualitas sebesar 13,25% dan meningkatkan
DRE dari 66,17% menjadi 92,31%.

## D.3 Analisis CMMI

Organisasi berada pada CMMI Level 3 (Defined).

Alasan:
- Proyek memiliki perencanaan.
- Pengelolaan konfigurasi sudah diterapkan.
- Standar proses digunakan seluruh tim.
- Metrik belum digunakan untuk pengendalian
  proses secara statistik.

Untuk mencapai Level 4 diperlukan:
1. Pengendalian proses secara statistik.
2. Pengukuran kualitas menggunakan target
   kuantitatif yang terukur.

## D.4 Rencana Perbaikan PDCA

### Plan
Mengurangi jumlah defect yang ditemukan
setelah rilis minimal 20%.

### Do
Meningkatkan pengujian fitur penting
sebelum aplikasi dirilis.

### Check
Membandingkan jumlah defect sebelum
dan sesudah program perbaikan.

### Act
Menetapkan prosedur pengujian yang
terbukti efektif sebagai standar tim.

## Kesimpulan
Berdasarkan perhitungan, program peningkatan
mutu dapat mengurangi biaya kegagalan dan
meningkatkan efektivitas deteksi defect.
