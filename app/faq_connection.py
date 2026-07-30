from database import get_connection

conn = get_connection()
cur = conn.cursor()

cur.execute("SELECT id, question FROM faq")

for row in cur.fetchall():
    print(row)

conn.close()
