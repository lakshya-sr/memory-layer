#!/usr/bin/env bash
set -euo pipefail

ROOT=$(cd "$(dirname "$0")/.." && pwd)
cd "$ROOT"

echo "Installing Python requirements..."
python -m pip install -r requirements.txt

echo "Cloning and building sqlite-vec (loadable extension)..."
if [ ! -d "sqlite-vec" ]; then
  git clone https://github.com/asg017/sqlite-vec.git
fi
cd sqlite-vec
make loadable || true

echo "Setup complete. You may need to copy the produced vec0.so into your sqlite extension path." 
