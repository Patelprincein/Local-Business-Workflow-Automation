#!/usr/bin/env bash
# Local Business Workflow Automation — Mac/Linux Setup Script
# Run this once from the project root to get started quickly.
#
# Usage:
#   bash scripts/setup.sh

set -e

echo ""
echo "============================================="
echo "  Local Business Workflow Automation Setup  "
echo "============================================="
echo ""

# ---- Check Python ----
echo "[1/4] Checking Python version..."
if ! command -v python3 &>/dev/null; then
    echo "ERROR: python3 not found. Install Python 3.11+ from https://python.org"
    exit 1
fi
PYTHON_VER=$(python3 --version)
echo "      Found: $PYTHON_VER"

# ---- Create virtual environment ----
echo "[2/4] Creating virtual environment (.venv)..."
if [ ! -d ".venv" ]; then
    python3 -m venv .venv
    echo "      Created .venv"
else
    echo "      .venv already exists — skipping"
fi

# ---- Install dependencies ----
echo "[3/4] Installing dependencies..."
.venv/bin/pip install -r requirements.txt --quiet
echo "      Dependencies installed"

# ---- Copy .env ----
echo "[4/4] Setting up environment config..."
if [ ! -f ".env" ]; then
    cp .env.example .env
    echo "      Copied .env.example -> .env"
else
    echo "      .env already exists — skipping"
fi

# ---- Done ----
echo ""
echo "============================================="
echo "  Setup complete!"
echo "============================================="
echo ""
echo "Next steps:"
echo "  1. Activate your venv:   source .venv/bin/activate"
echo "  2. (Optional) Edit .env with your API keys"
echo "  3. Run tests:             python -m pytest tests/ -v"
echo "  4. Start the API:         python -m uvicorn app.main:app --reload"
echo "  5. Start n8n:             docker compose up -d"
echo ""
echo "See docs/SETUP_GUIDE.md for full instructions."
echo ""
