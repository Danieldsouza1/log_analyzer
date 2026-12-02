import sqlite3


def create_connection(path="logs.db"):
    conn = sqlite3.connect(path)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS entries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            user TEXT,
            server TEXT,
            ip TEXT,
            command TEXT
        )
    """)
    return conn


def insert_entries(conn, entries):
    conn.execute("DELETE FROM entries")  # start fresh on every run

    rows = []
    for e in entries:
        rows.append((e.timestamp.isoformat(), e.user, e.server, e.ip, e.command))

    conn.executemany(
        "INSERT INTO entries (timestamp, user, server, ip, command) VALUES (?, ?, ?, ?, ?)",
        rows,
    )
    conn.commit()