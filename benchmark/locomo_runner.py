from datasets import load_dataset
from tqdm import tqdm


class LoCoMoRunner:
    def __init__(self, rag_system):
        self.rag = rag_system

    def run(self):
        dataset = load_dataset("snap-research/locomo")

        test_set = dataset["test"]

        correct = 0
        total = 0

        for sample in tqdm(test_set):
            conversation = sample["conversation"]
            question = sample["question"]
            answer = sample.get("answer", "")

            # ingest conversation turns
            for turn in conversation:
                self.rag.retriever.conn.execute(
                    "INSERT INTO memories(content) VALUES (?)",
                    (turn,)
                )

            prediction = self.rag.answer(question)

            if answer and answer.lower() in prediction.lower():
                correct += 1

            total += 1

        accuracy = correct / total if total > 0 else 0.0

        print(f"Accuracy: {accuracy:.4f}")
