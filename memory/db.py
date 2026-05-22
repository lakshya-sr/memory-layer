import json
import sqlite3
import os

try:
    import sqlite_vec
except Exception:
    sqlite_vec = None


def connect_db(path: str = "memory.db"):
    db_path = os.path.abspath(path)
    conn = sqlite3.connect(db_path)
    conn.execute("PRAGMA journal_mode=WAL;")
    conn.execute("PRAGMA synchronous=NORMAL;")

    try:
        conn.enable_load_extension(True)
    except Exception:
        pass

    if sqlite_vec is not None:
        try:
            sqlite_vec.load(conn)
        except Exception:
            # best-effort: if load fails, continue; retrieval will raise later
            pass

    conn.execute("""
    CREATE TABLE IF NOT EXISTS memories (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        conversation_id TEXT,
        role TEXT,
        content TEXT,
        timestamp TEXT
    )
    """)

    # memory_vec virtual table for vector search (using sqlite-vec loadable extension)
    try:
        conn.execute("""
        CREATE VIRTUAL TABLE IF NOT EXISTS memory_vec
        USING vec0(
            embedding FLOAT[300]
        )
        """)
    except Exception:
        # If sqlite-vec isn't available this will fail; tests can still use the
        # memories table for simple operations.
        pass

    conn.commit()
    return conn
