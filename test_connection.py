from db_config import get_db_connection

try:
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("SELECT COUNT(*) FROM transactions;")
    count = cur.fetchone()[0]

    print("Database connected successfully!")
    print("Total transactions:", count)

    cur.close()
    conn.close()

except Exception as e:
    print("Database connection failed:", e)