from database import get_connection
import re
print("FAQ SERVICE LOADED")


def normalize(text: str) -> str:
    """
    Ubah menjadi lowercase dan hilangkan karakter selain huruf/angka.
    """
    text = text.lower()

    text = re.sub(r"[^\w\s]", "", text)

    text = re.sub(r"\s+", " ", text)

    return text.strip()


def get_all_questions():

    conn = get_connection()

    cur = conn.cursor()

    cur.execute("""
        SELECT question
        FROM faq
        ORDER BY question
    """)

    rows = cur.fetchall()

    conn.close()

    return [row[0] for row in rows]


def search(user_question):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT question, answer
        FROM faq
    """)

    rows = cur.fetchall()

    conn.close()

    user_question = normalize(user_question)

    # user_words = set(user_question.split())

    # ==========================
    # 1. Exact Match
    # ==========================
    for faq_question, answer in rows:
        faq_question = normalize(faq_question)

        if user_question == faq_question:
            return answer

    # ==========================
    # 2. Keyword Match
    # ==========================
    for faq_question, answer in rows:

        faq_question = normalize(faq_question)

        # FAQ harus muncul sebagai frasa lengkap
        if faq_question in user_question:
            return answer

    return None
