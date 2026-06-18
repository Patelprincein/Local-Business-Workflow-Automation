# Local Business Workflow Automation — Windows Setup Script
# Run this once from the project root to get started quickly.
#
# Usage:
#   .\scripts\setup.ps1

$ErrorActionPreference = "Stop"

Write-Host ""
Write-Host "=============================================" -ForegroundColor Cyan
Write-Host "  Local Business Workflow Automation Setup  " -ForegroundColor Cyan
Write-Host "=============================================" -ForegroundColor Cyan
Write-Host ""

# ---- Check Python ----
Write-Host "[1/4] Checking Python version..." -ForegroundColor Yellow
try {
    $pyVersion = python --version 2>&1
    Write-Host "      Found: $pyVersion" -ForegroundColor Green
} catch {
    Write-Host "ERROR: Python not found. Install Python 3.11+ from https://python.org" -ForegroundColor Red
    exit 1
}

# ---- Create virtual environment ----
Write-Host "[2/4] Creating virtual environment (.venv)..." -ForegroundColor Yellow
if (-Not (Test-Path ".venv")) {
    python -m venv .venv
    Write-Host "      Created .venv" -ForegroundColor Green
} else {
    Write-Host "      .venv already exists — skipping" -ForegroundColor DarkGray
}

# ---- Install dependencies ----
Write-Host "[3/4] Installing dependencies..." -ForegroundColor Yellow
& ".venv\Scripts\pip.exe" install -r requirements.txt --quiet
Write-Host "      Dependencies installed" -ForegroundColor Green

# ---- Copy .env ----
Write-Host "[4/4] Setting up environment config..." -ForegroundColor Yellow
if (-Not (Test-Path ".env")) {
    Copy-Item ".env.example" ".env"
    Write-Host "      Copied .env.example -> .env" -ForegroundColor Green
} else {
    Write-Host "      .env already exists — skipping" -ForegroundColor DarkGray
}

# ---- Done ----
Write-Host ""
Write-Host "=============================================" -ForegroundColor Cyan
Write-Host "  Setup complete!                           " -ForegroundColor Green
Write-Host "=============================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Next steps:" -ForegroundColor White
Write-Host "  1. Activate your venv:   .venv\Scripts\activate"
Write-Host "  2. (Optional) Edit .env with your API keys"
Write-Host "  3. Run tests:             python -m pytest tests/ -v"
Write-Host "  4. Start the API:         python -m uvicorn app.main:app --reload"
Write-Host "  5. Start n8n:             docker compose up -d"
Write-Host ""
Write-Host "See docs\SETUP_GUIDE.md for full instructions." -ForegroundColor DarkGray
Write-Host ""
