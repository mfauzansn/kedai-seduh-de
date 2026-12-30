# Kedai Seduh: proyek Data Engineering

Repo latihanmu selama Bootcamp Data Engineering anakdata. Kedai Seduh adalah jaringan kedai kopi **rekaan**; datanya
dibangkitkan program di `data/generator/`, jadi angkanya sama di laptop siapa pun.

## Mulai (sekitar 10 menit)

1. Di halaman repo ini di GitHub, klik **Code → Codespaces → Create codespace on main**. Tunggu sampai terminal
   menampilkan prompt (pertama kali 3-5 menit: paket Python dipasang dan data dibangkitkan).
2. Di terminal, jalankan:

   ```bash
   make semua
   ```

   Selesai kalau baris terakhir berbunyi `Done. PASS=5 WARN=0 ERROR=0 SKIP=0 NO-OP=0 REUSED=0 TOTAL=5`.
3. Matikan codespace kalau sudah selesai (**Codespaces → Stop**). Kuota gratis GitHub sekitar 60 jam per bulan
   untuk mesin 2 core; codespace yang dibiarkan menyala ikut menghabiskannya.

Tanpa Codespaces: pasang Python 3.12, lalu `python -m venv .venv`, aktifkan, `pip install -r requirements.txt`,
dan `make semua`.

## Isi folder

| Folder | Isi | Diubah di sesi |
|---|---|---|
| `data/` | pembangkit data rekaan dan hasilnya (`kedai-seduh/`, tidak ikut di-commit) | - |
| `ingest/` | skrip yang memindahkan data sumber ke lapisan raw | 3 |
| `kedai_dbt/` | proyek dbt: staging, mart, tes, snapshot | 4, 5, 9, video bonus |
| `orkestrasi/` | jadwal pipeline (Airflow) | 7 |
| `.github/workflows/` | CI tiap pull request, pipeline terjadwal | 7, video bonus |
| `tests/` | tes Python untuk skrip ingest | 3, video bonus |
| `eksperimen/` | percobaan di luar pipeline: demo CDC dari PostgreSQL | 8 |
| `docs/` | template design doc satu sampai dua halaman | 9, 10 |

Perintah lain: `make data` (bangkitkan ulang data), `make ingest`, `make dbt`, `make uji`, `make bersih`.

Sumber cuaca: NASA Langley Research Center POWER Project (https://power.larc.nasa.gov), data publik.

## Hak pakai

Repo ini template Bootcamp Data Engineering anakdata. Peserta boleh menyalin, mengubah, dan mempublikasikan hasilnya
(misalnya sebagai portofolio di GitHub). Data Kedai Seduh sepenuhnya rekaan; nama dan email pelanggan dibangkitkan
program dan tidak merujuk orang sungguhan.
