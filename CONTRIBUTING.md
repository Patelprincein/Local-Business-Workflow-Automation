# Contributing to Local Business Workflow Automation

Thank you for your interest in contributing! This document explains how to set up the project locally, run tests, and submit changes.

---

## 🚀 Quick Setup

```bash
# 1. Fork and clone
git clone https://github.com/your-username/local-business-workflow-automation
cd "local-business-workflow-automation"

# 2. Create a virtual environment
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # Mac/Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Copy environment config
copy .env.example .env          # Windows
# cp .env.example .env          # Mac/Linux
```

No API keys are needed — the project runs fully in mock mode by default.

---

## 🧪 Running Tests

```bash
python -m pytest tests/ -v
```

All 26 tests must pass before submitting a pull request. Tests run in mock mode automatically — no Google Sheets or OpenAI credentials required.

---

## 📂 Project Structure

```
app/
├── config.py           # Environment settings
├── main.py             # FastAPI app entry point
├── routes/             # API endpoint definitions
├── services/           # Core business logic
└── sheets/             # Google Sheets client (with mock fallback)

n8n_workflows/          # Importable n8n workflow JSON files
tests/                  # pytest unit tests
docs/                   # Setup and usage documentation
scripts/                # Helper scripts for onboarding
```

---

## 🔧 Making Changes

### Adding a New Feature

1. **Service layer first**: Add your logic to `app/services/`
2. **Route second**: Expose it via a new or existing router in `app/routes/`
3. **Test it**: Add tests to `tests/` covering the new service function
4. **Document it**: Update `README.md` and relevant `docs/` files

### Adding a New n8n Workflow

1. Build and test the workflow in your local n8n instance
2. Export it as JSON (`⋮ → Export`)
3. Save the file to `n8n_workflows/`
4. Document it in `n8n_workflows/README.md`

---

## 📋 Pull Request Guidelines

- **One feature or fix per PR** — keeps reviews focused
- **Tests required** — new business logic must have tests
- **No secrets** — never commit `.env`, `credentials.json`, or any API key
- **Descriptive commit messages** — use present tense: `Add SMS notification support`
- **Update CHANGELOG.md** — add your change under `[Unreleased]`

---

## 🐛 Reporting Bugs

Use the [GitHub Issues](../../issues) page and select the **Bug Report** template.
Please include:
- What you expected to happen
- What actually happened
- Steps to reproduce
- Your Python version and OS

---

## 💡 Suggesting Features

Use the [GitHub Issues](../../issues) page and select the **Feature Request** template.

---

## 📄 License

By contributing, you agree that your contributions will be licensed under the [MIT License](LICENSE).
