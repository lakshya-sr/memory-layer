# SQLite-Vec RAG Memory Layer (local-first)

This repository contains a lightweight Retrieval-Augmented Generation (RAG) memory layer using SQLite + sqlite-vec, Word2Vec embeddings, a llama.cpp server-backed LLM client, and a small benchmarking harness for the LoCoMo dataset.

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

3. Start a llama.cpp server before running the demo. Example:

```bash
./llama-server -m /path/to/model.gguf --host 127.0.0.1 --port 8080
```

The demo client talks to the server through the OpenAI-compatible endpoint at `http://127.0.0.1:8080/v1/chat/completions` by default. You can override it with `LLAMA_CPP_BASE_URL`.

Files of interest:

- `memory/` - memory layer implementation
- `benchmark/` - LoCoMo runner and metrics
- `main.py` - demo
- `requirements.txt` - Python packages
# memory-layer