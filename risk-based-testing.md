# RISK-BASED TESTING SHOPEEFOOD

## Identitas Mahasiswa
- Nama: Melfiana Anwar Saputri
- NIM: 2304030058
- Kode UAS: UAS-85
- Aplikasi: ShopeeFood

## 1. Tujuan Pengujian
Risk-Based Testing bertujuan untuk menentukan
prioritas pengujian berdasarkan tingkat risiko
pada fitur aplikasi ShopeeFood.

## 2. Kriteria Penilaian Risiko

Likelihood (Kemungkinan):
- 1 = Sangat Rendah
- 2 = Rendah
- 3 = Sedang
- 4 = Tinggi
- 5 = Sangat Tinggi

Impact (Dampak):
- 1 = Sangat Rendah
- 2 = Rendah
- 3 = Sedang
- 4 = Tinggi
- 5 = Sangat Tinggi

Rumus Risiko = Likelihood × Impact

## 3. Analisis Risiko

| ID | Fitur | L | I | Skor | Prioritas |
|---|---|---|---|---|---|
| R01 | Pencarian | 3 | 3 | 9 | Sedang |
| R02 | Keranjang | 4 | 4 | 16 | Tinggi |
| R03 | Voucher | 4 | 4 | 16 | Tinggi |
| R04 | Checkout | 4 | 5 | 20 | Tinggi |
| R05 | Menu Restoran | 3 | 3 | 9 | Sedang |
| R06 | Pembayaran | 5 | 5 | 25 | Kritis |

## 4. Prioritas Pengujian

- Kritis (21-25)
- Tinggi (13-20)
- Sedang (6-12)
- Rendah (1-5)

Pengujian diprioritaskan pada fitur pembayaran,
checkout, keranjang, dan voucher.

## 5. Rekomendasi Pengujian
- Menguji kesesuaian total pembayaran.
- Menguji perhitungan ongkos kirim.
- Menguji penerapan voucher.
- Menguji jumlah makanan di keranjang.
- Menguji halaman checkout.

## 6. Kesimpulan
Fitur pembayaran memiliki tingkat risiko tertinggi
berdasarkan estimasi penilaian. Oleh karena itu,
fitur tersebut perlu mendapatkan prioritas
pengujian lebih awal.

Penilaian risiko ini merupakan estimasi awal
dan perlu dikonfirmasi melalui pengujian.
