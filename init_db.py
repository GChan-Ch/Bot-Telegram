from pathlib import Path
import sqlite3

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

DB_FILE = DATA_DIR / "faq.db"

conn = sqlite3.connect(DB_FILE)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS faq(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    question TEXT NOT NULL,
    answer TEXT NOT NULL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS chat_log(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    telegram_id TEXT,
    username TEXT,
    fullname TEXT,
    question TEXT,
    answer TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
)
""")

# cursor.execute("DELETE FROM faq")

cursor.executemany(
    "INSERT INTO faq(question, answer) VALUES(?, ?)",
    [
        ("jam operasional", "Kami buka Senin-Jumat pukul 08.00-17.00 WIB."),
        ("alamat", "Jl. Sudirman No.1 Jakarta."),
        ("cara daftar", "Silakan klik menu Daftar pada website."),
        ("kontak", "Hubungi kami di 08123456789.")
    ]
)

conn.commit()
conn.close()

print("Database berhasil dibuat:", DB_FILE)
