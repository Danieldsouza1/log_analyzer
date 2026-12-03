import sqlite3

conn = sqlite3.connect("logs.db")

queries = [
    (
        "All entries by bob",
        "SELECT * FROM entries WHERE user = 'bob'",
    ),
    (
        "Top 3 users by number of entries",
        """
        SELECT user, COUNT(*)
        FROM entries
        GROUP BY user
        ORDER BY COUNT(*) DESC
        LIMIT 3
        """,
    ),
    (
        "All rm commands (exact rm only, not rmdir)",
        """
        SELECT * FROM entries
        WHERE command = 'rm' OR command LIKE 'rm %'
        """,
    ),
    (
        "Entries per user per day, top 5",
        """
        SELECT user, date(timestamp) AS day, COUNT(*)
        FROM entries
        GROUP BY user, day
        ORDER BY COUNT(*) DESC
        LIMIT 5
        """,
    ),
    (
        "After-hours entries (before 6 AM or from 10 PM)",
        """
        SELECT timestamp, user, command
        FROM entries
        WHERE CAST(strftime('%H', timestamp) AS INTEGER) < 6
           OR CAST(strftime('%H', timestamp) AS INTEGER) >= 22
        """,
    ),
]

for title, sql in queries:
    print(f"\n{title}")
    for row in conn.execute(sql):
        print(row)

conn.close()