from db.database import get_connection


def get_session_history(session_id: str) -> list[dict]:
    """Retrieve chat history for a given session ID."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT role, content, created_at FROM messages WHERE session_id = ? ORDER BY created_at ASC",
        (session_id,),
    )
    rows = cursor.fetchall()
    conn.close()
    return [{"role": row["role"], "content": row["content"]} for row in rows]


def save_message(session_id: str, role: str, content: str) -> None:
    """Save a message to the chat history."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO messages (session_id, role, content) VALUES (?, ?, ?)",
        (session_id, role, content),
    )
    conn.commit()
    conn.close()


def clear_session(session_id: str) -> None:
    """Clear all messages for a given session ID."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM messages WHERE session_id = ?", (session_id,))
    conn.commit()
    conn.close()


def get_all_sessions() -> list[str]:
    """Retrieve all active session IDs."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT DISTINCT session_id FROM messages")
    rows = cursor.fetchall()
    conn.close()
    return [row["session_id"] for row in rows]
