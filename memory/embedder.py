from typing import List
import os

try:
    import gensim
    from gensim.models import KeyedVectors
    import gensim.downloader as api
except Exception:
    gensim = None
    KeyedVectors = None
    api = None


class Embedder:
    def __init__(self, model_path: str = None):
        self.dim = 300
        self.model = None
        self.model_path = model_path or os.environ.get("WORD2VEC_PATH")

        if KeyedVectors is not None:
            try:
                if self.model_path and os.path.exists(self.model_path):
                    self.model = KeyedVectors.load_word2vec_format(self.model_path, binary=True)
                else:
                    # try to fetch GoogleNews word2vec from gensim-data
                    self.model = api.load("word2vec-google-news-300")
            except Exception:
                self.model = None

    def embed(self, text: str) -> List[float]:
        # average word vectors for the tokens present in the model
        if self.model is None:
            # deterministic fallback: simple char-based vector hashed into 300 dim
            vec = [0.0] * self.dim
            for i, c in enumerate(text):
                vec[i % self.dim] += (ord(c) % 256) / 256.0
            return [float(x) for x in vec]

        toks = [t for t in text.split() if t in self.model]
        if not toks:
            # if none of the tokens are in vocab, return zero vector
            return [0.0] * self.dim

        vecs = [self.model[t] for t in toks]
        avg = [float(x) for x in (sum((v[i] for v in vecs)) / len(vecs) for i in range(self.dim))]
        return avg
