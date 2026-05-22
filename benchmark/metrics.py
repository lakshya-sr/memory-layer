def recall_at_k(relevant, retrieved, k):
    retrieved_k = retrieved[:k]
    if not relevant:
        return 0.0
    hits = len(set(relevant) & set(retrieved_k))
    return hits / len(relevant)
