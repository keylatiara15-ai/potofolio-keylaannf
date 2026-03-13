import sqlite3

conn = sqlite3.connect("database.db")

conn.execute("""
CREATE TABLE pencapaian (
id INTEGER PRIMARY KEY AUTOINCREMENT,
judul TEXT,
tahun TEXT,
deskripsi TEXT
)
""")

conn.execute("""
INSERT INTO pencapaian (judul,tahun,deskripsi)
VALUES
('Pelatihan Kompetensi RPL','2024','Pelatihan 40 jam mengenai algoritma, OOP, database, dan web'),
('PKL Kemenko PMK','2025','Praktik kerja lapangan selama 3 bulan')
""")

conn.commit()
conn.close()

print("Database berhasil dibuat!")