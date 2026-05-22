import json
from typing import Optional
from .embedder import Embedder


class MemoryStore:
    def __init__(self, conn):
        self.conn = conn
        self.embedder = Embedder()

    def add_memory(self, conversation_id: str, role: str, content: str, timestamp: str) -> int:
        embedding = self.embedder.embed(content)

        cur = self.conn.cursor()

        cur.execute(
            """
            INSERT INTO memories (
                conversation_id,
                role,
                content,
                timestamp
            ) VALUES (?, ?, ?, ?)
            """,
            (conversation_id, role, content, timestamp)
        )

        row_id = cur.lastrowid

        try:
            cur.execute(
                "INSERT INTO memory_vec(rowid, embedding) VALUES (?, ?)",
                (row_id, json.dumps(embedding))
            )
        except Exception:
            # sqlite-vec not available; ignore vector insert
            pass

        self.conn.commit()
        return row_id
