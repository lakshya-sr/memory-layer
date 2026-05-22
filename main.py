from memory.db import connect_db
from memory.memory_store import MemoryStore
from memory.retriever import Retriever
from memory.rag import RAGMemory
import json
import os
import urllib.error
import urllib.request


class LlamaCppServerLLM:
    def __init__(self):
        self.base_url = os.environ.get("LLAMA_CPP_BASE_URL", "http://127.0.0.1:8080/v1")
        self.model = os.environ.get("LLAMA_CPP_MODEL", "qwen2.5-0.5b-instruct")
        self.timeout = float(os.environ.get("LLAMA_CPP_TIMEOUT", "60"))

    def generate(self, prompt: str) -> str:
        try:
            payload = {
                "model": self.model,
                "messages": [
                    {"role": "system", "content": "You are a helpful assistant with access to long-term memory."},
                    {"role": "user", "content": prompt},
                ],
                "temperature": 0.2,
                "max_tokens": 256,
                "stream": False,
            }
            request = urllib.request.Request(
                f"{self.base_url}/chat/completions",
                data=json.dumps(payload).encode("utf-8"),
                headers={"Content-Type": "application/json"},
                method="POST",
            )

            with urllib.request.urlopen(request, timeout=self.timeout) as response:
                data = json.loads(response.read().decode("utf-8"))

            choice = data["choices"][0]
            message = choice.get("message", {})
            if isinstance(message, dict) and message.get("content"):
                return message["content"]
            if choice.get("text"):
                return choice["text"]
            return str(data)
        except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, KeyError, ValueError, IndexError):
            return "[llama.cpp server unavailable] " + prompt[:1000]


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
    llm = LlamaCppServerLLM()
    rag = RAGMemory(retriever, llm)

    results = retriever.search("What programming language do I like?", top_k=5)
    print("Retriever results:", results)

    print("LLM answer:\n", rag.answer("What programming language do I like?"))


if __name__ == "__main__":
    demo()
