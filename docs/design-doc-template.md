# Design doc: [nama pipeline]

Penulis: [nama] · Tanggal: [tanggal] · Status: draf / disetujui · Repo: [tautan]

Panjang akhirnya satu sampai dua halaman. Hapus semua kalimat miring sesudah bagiannya terisi.

## 1. Masalah dan pemakai

*Dua atau tiga kalimat. Siapa yang memutuskan apa dari data ini, kapan, dan apa yang terjadi sekarang tanpa pipeline ini?*

## 2. Tujuan dan batas

- Tujuan: [metric], satu baris per [grain], siap sebelum pukul [jam].
- Tidak dikerjakan: [hal yang mungkin ditanyakan orang].

## 3. Sumber data

| Sumber | Bentuk dan ukuran | Pemilik | Masalah yang sudah diketahui |
|---|---|---|---|
| [nama] | [tabel, API, berkas; jumlah baris] | [tim] | [duplikat, terlambat, zona waktu] |

## 4. Rancangan

*Jalur data dari sumber sampai sajian. Tulis pola muat tiap sumber dan grain tiap tabel mart.*

| Lapisan | Isi | Grain atau pola muat |
|---|---|---|
| raw | [tabel] | [muat penuh / bertahap / per partisi] |
| staging | [model] | [satu baris per ...] |
| mart | [model] | [satu baris per ...] |

## 5. Keputusan dan alternatif

*Minimal dua keputusan. Alternatif yang ditolak wajib ada, dengan alasan yang bisa dibantah orang lain.*

| Yang dipilih | Yang ditolak | Alasan |
|---|---|---|
| [pilihan] | [alternatif] | [alasan dengan angka atau keadaan nyata] |

## 6. Kualitas, akses, dan risiko

- Tes: [nama tes dan apa yang ditangkapnya].
- Kalau gagal: [siapa yang tahu, lewat apa, dan bagaimana mengulangnya].
- Data pribadi: [kolomnya, di lapisan mana, siapa yang boleh membaca].
- Risiko yang belum ditangani: [tulis jujur].

## 7. Biaya

[layanan yang dipakai, harga atau kuotanya, dan tanggal kamu membaca harganya]
