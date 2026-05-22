# SQLite-Vec RAG Memory Layer (local-first)

This repository contains a lightweight Retrieval-Augmented Generation (RAG) memory layer using SQLite + sqlite-vec, Sentence Transformers embeddings, and a small benchmarking harness for the LoCoMo dataset.

Quickstart:

1. Build and install sqlite-vec (required for vector search):

```bash
cd sqlite-vec
make loadable
```

2. Install Python dependencies and run demo:

```bash
./scripts/setup.sh
./scripts/run_locomo.sh
```

Files of interest:

- `memory/` - memory layer implementation
- `benchmark/` - LoCoMo runner and metrics
- `main.py` - demo
- `requirements.txt` - Python packages
# memory-layer