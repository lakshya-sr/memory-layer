class RAGMemory:
    def __init__(self, retriever, llm):
        self.retriever = retriever
        self.llm = llm

    def build_context(self, query: str, top_k: int = 5) -> str:
        memories = self.retriever.search(query, top_k)

        context = "\n".join([m[0] for m in memories])

        return context

    def answer(self, query: str) -> str:
        context = self.build_context(query)

        prompt = f"""
Relevant memory:
{context}

Question:
{query}
"""

        return self.llm.generate(prompt)
