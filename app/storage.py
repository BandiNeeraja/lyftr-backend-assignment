from app.models import get_db
from datetime import datetime

def insert_message(msg):
    conn = get_db()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            INSERT INTO messages VALUES (?, ?, ?, ?, ?, ?)
        """, (
            msg["message_id"],
            msg["from"],
            msg["to"],
            msg["ts"],
            msg.get("text"),
            datetime.utcnow().isoformat() + "Z"
        ))
        conn.commit()
        return "created"
    except Exception:
        return "duplicate"
    finally:
        conn.close()

def list_messages(filters, limit, offset):
    conn = get_db()
    query = "SELECT * FROM messages WHERE 1=1"
    params = []

    if filters.get("from"):
        query += " AND from_msisdn = ?"
        params.append(filters["from"])

    if filters.get("since"):
        query += " AND ts >= ?"
        params.append(filters["since"])

    if filters.get("q"):
        query += " AND text LIKE ?"
        params.append(f"%{filters['q']}%")

    total = conn.execute(query.replace("*", "COUNT(*)"), params).fetchone()[0]

    query += " ORDER BY ts ASC, message_id ASC LIMIT ? OFFSET ?"
    params.extend([limit, offset])

    rows = conn.execute(query, params).fetchall()
    conn.close()

    return rows, total

def get_stats():
    conn = get_db()
    cursor = conn.cursor()

    total = cursor.execute("SELECT COUNT(*) FROM messages").fetchone()[0]
    senders = cursor.execute("""
        SELECT from_msisdn, COUNT(*) as count
        FROM messages
        GROUP BY from_msisdn
        ORDER BY count DESC
        LIMIT 10
    """).fetchall()

    first = cursor.execute("SELECT MIN(ts) FROM messages").fetchone()[0]
    last = cursor.execute("SELECT MAX(ts) FROM messages").fetchone()[0]

    conn.close()

    return {
        "total_messages": total,
        "senders_count": len(senders),
        "messages_per_sender": [
            {"from": row["from_msisdn"], "count": row["count"]}
            for row in senders
        ],
        "first_message_ts": first,
        "last_message_ts": last
    }
