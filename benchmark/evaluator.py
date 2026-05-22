from .metrics import recall_at_k


class Evaluator:
    def __init__(self, retriever):
        self.retriever = retriever

    def evaluate_recall(self, query, relevant_texts, k=5):
        retrieved = [r[0] for r in self.retriever.search(query, top_k=k)]
        return recall_at_k(relevant_texts, retrieved, k)
