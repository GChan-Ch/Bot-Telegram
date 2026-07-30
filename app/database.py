from pathlib import Path
import sqlite3

# Folder root project
BASE_DIR = Path(__file__).resolve().parent.parent

# Pastikan folder data ada
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

DB_NAME = DATA_DIR / "faq.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def log_chat(telegram_id, username, fullname, question, answer):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO chat_log(
            telegram_id,
            username,
            fullname,
            question,
            answer
        )
        VALUES(?,?,?,?,?)
        """,
        (
            telegram_id,
            username,
            fullname,
            question,
            answer
        )
    )

    conn.commit()

    conn.close()
