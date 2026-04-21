import sqlite3

def init_db():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS pipeline_logs (
        name TEXT,
        start_time TEXT,
        end_time TEXT,
        runtime REAL,
        status TEXT,
        output TEXT,
        error TEXT
    )
    """)

    conn.commit()
    conn.close()