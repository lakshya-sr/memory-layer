import os
import tempfile
from memory.db import connect_db
from memory.memory_store import MemoryStore


def test_add_and_retrieve_memory():
    tmp = tempfile.NamedTemporaryFile(delete=False)
    tmp.close()
    db_path = tmp.name

    conn = connect_db(db_path)
    store = MemoryStore(conn)

    row_id = store.add_memory(
        conversation_id="t1",
        role="user",
        content="I love apples",
        timestamp="2026-05-22",
    )

    assert row_id is not None

    cur = conn.execute("SELECT content FROM memories WHERE id = ?", (row_id,))
    row = cur.fetchone()
    assert row[0] == "I love apples"

    os.unlink(db_path)
