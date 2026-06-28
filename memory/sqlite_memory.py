import sqlite3


conn = sqlite3.connect(
    "memory.db",
    check_same_thread=False
)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS conversations(
id INTEGER PRIMARY KEY AUTOINCREMENT,
customer TEXT,
query TEXT
)
""")

conn.commit()


def save_memory(customer, query):

    cursor.execute(
        """
        INSERT INTO conversations
        (customer,query)
        VALUES (?,?)
        """,
        (customer, query)
    )

    conn.commit()


def get_previous_issue(customer):

    cursor.execute(
        """
        SELECT query
        FROM conversations
        WHERE customer=?
        ORDER BY id DESC
        LIMIT 1
        """,
        (customer,)
    )

    row = cursor.fetchone()

    if row:
        return row[0]

    return "No previous issue found."