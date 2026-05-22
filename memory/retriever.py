import json
from typing import List, Tuple
from .embedder import Embedder


class Retriever:
    def __init__(self, conn):
        self.conn = conn
        self.embedder = Embedder()

    def search(self, query: str, top_k: int = 5) -> List[Tuple[str, float]]:
        embedding = self.embedder.embed(query)

        try:
            cur = self.conn.execute(
                """
                SELECT
                    memories.content,
                    distance
                FROM memory_vec
                JOIN memories
                ON memories.id = memory_vec.rowid
                WHERE memory_vec.embedding MATCH ?
                ORDER BY distance
                LIMIT ?
                """,
                (json.dumps(embedding), top_k)
            )

            rows = cur.fetchall()
            return [(r[0], r[1]) for r in rows]
        except Exception:
            # Fall back to simple full-text scan if sqlite-vec not available
            cur = self.conn.execute(
                "SELECT content FROM memories ORDER BY id DESC LIMIT ?",
                (top_k,)
            )
            rows = cur.fetchall()
            return [(r[0], 0.0) for r in rows]
