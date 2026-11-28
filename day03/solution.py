import sqlite3


def category_counts(tickets):
    if not tickets:
        return []
    conn = sqlite3.connect(":memory:")
    try:
        conn.execute("CREATE TABLE tickets (id TEXT, category TEXT)")
        conn.executemany(
            "INSERT INTO tickets (id, category) VALUES (?, ?)",
            [(t["id"], t["category"]) for t in tickets],
        )
        rows = conn.execute(
            "SELECT category, COUNT(*) AS cnt FROM tickets GROUP BY category ORDER BY cnt DESC, category ASC"
        ).fetchall()
        return [(row[0], row[1]) for row in rows]
    finally:
        conn.close()


def top_category(tickets):
    counts = category_counts(tickets)
    if not counts:
        return None
    return counts[0][0]
