from memory.db import connect_db
from memory.memory_store import MemoryStore
from memory.retriever import Retriever
from memory.rag import RAGMemory


class QwenLLM:
    def __init__(self):
        self.pipe = None
        try:
            from transformers import pipeline
            # attempt to load Qwen 3.5 0.6b model; requires internet and sufficient resources
            try:
                self.pipe = pipeline(
                    "text-generation",
                    model="qwen/qwen-3.5-0.6b",
                    trust_remote_code=True,
                )
            except Exception:
                self.pipe = None
        except Exception:
            self.pipe = None

    def generate(self, prompt: str) -> str:
        if self.pipe is None:
            return "[Qwen fallback] " + prompt[:1000]

        out = self.pipe(prompt, max_new_tokens=128)
        # pipeline returns list of dicts with generated_text or 'generated_text'
        try:
            return out[0].get("generated_text") or out[0]["generated_text"]
        except Exception:
            return str(out)


def demo():
    conn = connect_db("memory_demo.db")

    store = MemoryStore(conn)

    store.add_memory(
        conversation_id="conv1",
        role="user",
        content="My favorite programming language is Rust",
        timestamp="2026-05-22",
    )

    retriever = Retriever(conn)
    llm = QwenLLM()
    rag = RAGMemory(retriever, llm)

    results = retriever.search("What programming language do I like?", top_k=5)
    print("Retriever results:", results)

    print("LLM answer:\n", rag.answer("What programming language do I like?"))


if __name__ == "__main__":
    demo()
