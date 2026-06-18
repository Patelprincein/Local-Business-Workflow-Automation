# Scripts

Helper scripts for quickly setting up the project on a fresh machine.

## Windows

```powershell
.\scripts\setup.ps1
```

## Mac / Linux

```bash
bash scripts/setup.sh
```

Both scripts:
1. Create a Python virtual environment (`.venv`)
2. Install all dependencies from `requirements.txt`
3. Copy `.env.example` → `.env` (if `.env` doesn't already exist)
4. Print next steps
