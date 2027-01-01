# BAGIAN E — ANALISIS LAPORAN MUTU TIKETKU

## Identitas Mahasiswa
- Nama: Melfiana Anwar Saputri
- NIM: 2304030058
- Kode UAS: UAS-85

## E.1 Identifikasi Masalah

| No | Masalah | Konsep yang Dilanggar |
|---|---|---|
| 1 | Developer langsung mengubah branch utama | SCM |
| 2 | Versi menggunakan nama final, final2, final_baru | Version Control |
| 3 | Tidak ada baseline | Configuration Management |
| 4 | Perubahan tidak dicatat | Change Control |
| 5 | Semua defect diberi severity Critical | Defect Management |
| 6 | Defect ditutup tanpa pengujian ulang | Defect Lifecycle |
| 7 | Laporan hanya berisi aplikasi error | Defect Reporting |
| 8 | RCA hanya menyalahkan programmer | Root Cause Analysis |
| 9 | Semua pengujian menggunakan otomatisasi UI | Test Strategy |
| 10 | Tidak ada unit test | Testing Level |
| 11 | Semua fitur mendapat waktu uji yang sama | Risk-Based Testing |
| 12 | ISO 9001 dianggap otomatis CMMI Level 5 | Process Maturity |

Nomor pertemuan perlu disesuaikan dengan
modul pembelajaran dosen.
## E.2 Perbaikan Dokumen

### 1. Perbaikan Rencana SCM
Setiap perubahan dilakukan melalui branch
fitur atau perbaikan. Perubahan diperiksa
melalui Pull Request sebelum digabungkan
ke branch main.

Setiap perubahan harus memiliki catatan,
persetujuan, dan nomor versi yang jelas.

### 2. Perbaikan Pengelolaan Defect
Setiap defect dicatat berdasarkan tingkat
dampak dan prioritasnya.

Laporan defect harus berisi:
- ID defect
- Deskripsi masalah
- Langkah pengujian
- Hasil yang diharapkan
- Hasil aktual
- Severity dan priority
- Bukti pengujian

Defect hanya boleh ditutup setelah
perbaikan berhasil diuji ulang.

### 3. Perbaikan Strategi Pengujian
Pengujian dilakukan menggunakan kombinasi
manual testing, unit testing, dan automation
testing sesuai kebutuhan.

Fitur pembayaran mendapatkan prioritas
lebih tinggi dibandingkan fitur perubahan
foto profil karena dampak kegagalannya
lebih besar.

## E.3 Tiga Masalah Paling Berbahaya

Skor risiko berikut merupakan estimasi
berdasarkan probabilitas dan dampak.

| Masalah | Probabilitas | Dampak | Skor |
|---|---:|---:|---:|
| Defect ditutup tanpa retest | 4 | 5 | 20 |
| Pengujian pembayaran tidak diprioritaskan | 4 | 5 | 20 |
| Perubahan langsung pada main | 4 | 4 | 16 |

Rumus risiko = Probabilitas x Dampak.

### 1. Defect ditutup tanpa retest
Risiko ini dapat menyebabkan kesalahan
masih terjadi setelah aplikasi dirilis.
Dampaknya dapat meningkatkan biaya
external failure.

### 2. Pengujian pembayaran tidak diprioritaskan
Kesalahan pembayaran dapat merugikan
pengguna dan perusahaan.

Kondisi ini dapat meningkatkan biaya
penanganan keluhan dan perbaikan setelah
aplikasi dirilis.

### 3. Perubahan langsung pada main
Perubahan tanpa pemeriksaan dapat
menyebabkan kesalahan pada sistem utama.

Hal ini dapat meningkatkan biaya
internal failure maupun external failure.

## Kesimpulan
Laporan mutu TiketKu perlu diperbaiki
dalam pengelolaan konfigurasi, pengelolaan
defect, dan strategi pengujian.

Penerapan proses pengujian yang terstruktur
dapat membantu mengurangi risiko kegagalan
serta meningkatkan kualitas perangkat lunak.
