import psycopg2
from psycopg2.extras import RealDictCursor
import os
import dotenv
dotenv.load_dotenv()
def get_connection():
    return psycopg2.connect(
        dbname=os.getenv("POSTGRES_DB"),
        user=os.getenv("POSTGRES_USER"),
        password=os.getenv("POSTGRES_PASSWORD"),
        host=os.getenv("POSTGRES_HOST"),
        port=os.getenv("POSTGRES_PORT"),
        cursor_factory=RealDictCursor
    )

def create_table():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute('''
        CREATE TABLE IF NOT EXISTS conversations (
            id SERIAL PRIMARY KEY,
            user_id INTEGER NOT NULL,
            message TEXT NOT NULL,
            is_user BOOLEAN NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
    ''')
    conn.commit()
    cur.close()
    conn.close()

def save_message(user_id, message, is_user):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        """
        INSERT INTO conversations (user_id, message, is_user)
        VALUES (%s, %s, %s)
        """,
        (user_id, message, is_user)
    )
    conn.commit()
    cur.close()
    conn.close()

def get_history(user_id, limit=20):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        """
        SELECT message, is_user, created_at FROM conversations
        WHERE user_id = %s
        ORDER BY created_at DESC
        LIMIT %s
        """,
        (user_id, limit)
    )
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return rows

if __name__ == "__main__":
    create_table()
    print("Table créée ou déjà existante.")
