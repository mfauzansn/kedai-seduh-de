"""Baca perubahan dari replication slot PostgreSQL, terapkan ke DuckDB, baru majukan slot.

Urutannya sama dengan watermark di sesi 3: data dulu, posisi baca sesudahnya. Kalau skrip mati di antara keduanya,
perubahan yang sama dibaca ulang, dan upsert per primary key membuat hasilnya tetap sama.
"""
import re
import subprocess
import sys
from pathlib import Path

import duckdb

SLOT, DB, GUDANG = "kedai_cdc", "toko", Path("eksperimen/keluaran/cdc.duckdb")
KOLOM = re.compile(r"(\w+)\[[^\]]+\]:('(?:[^']|'')*'|\S+)")  # contoh: price[integer]:30000


def psql(sql: str) -> list[list[str]]:
    p = subprocess.run(["psql", DB, "-X", "-At", "-F", "\t", "-c", sql], check=True, capture_output=True, text=True)
    return [b.split("\t") for b in p.stdout.splitlines()]


# peek = mengintip tanpa memajukan slot. Slot baru maju di baris paling akhir.
perubahan = psql(f"SELECT lsn, data FROM pg_logical_slot_peek_changes('{SLOT}', NULL, NULL)")
if not perubahan:
    sys.exit("tidak ada perubahan baru")

GUDANG.parent.mkdir(parents=True, exist_ok=True)
con = duckdb.connect(str(GUDANG))
con.execute("CREATE TABLE IF NOT EXISTS produk (product_id INTEGER PRIMARY KEY, product_name VARCHAR, price INTEGER)")
con.execute("BEGIN")
for _, data in perubahan:
    m = re.match(r"table public\.produk: (INSERT|UPDATE|DELETE): (.*)", data)
    if not m:
        continue  # baris BEGIN dan COMMIT
    aksi, nilai = m.group(1), {k: v.strip("'") for k, v in KOLOM.findall(m.group(2))}
    print(aksi, nilai)
    if aksi == "DELETE":
        con.execute("DELETE FROM produk WHERE product_id = ?", [nilai["product_id"]])
    else:
        con.execute("INSERT OR REPLACE INTO produk VALUES (?, ?, ?)",
                    [nilai["product_id"], nilai["product_name"], nilai["price"]])
con.execute("COMMIT")

if "--mati" in sys.argv:
    sys.exit("skrip mati sebelum slot dimajukan")
psql(f"SELECT count(*) FROM pg_logical_slot_get_changes('{SLOT}', '{perubahan[-1][0]}', NULL)")
print("slot maju sampai", perubahan[-1][0])
