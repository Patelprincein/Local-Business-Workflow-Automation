# 🏢 Local Business Workflow Automation

[![CI](https://github.com/your-username/local-business-workflow-automation/actions/workflows/ci.yml/badge.svg)](https://github.com/your-username/local-business-workflow-automation/actions/workflows/ci.yml)
[![Python](https://img.shields.io/badge/Python-3.11%2B-blue?logo=python&logoColor=white)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Tests](https://img.shields.io/badge/tests-26%20passing-brightgreen)](tests/)

> A Python + n8n automation tool that reduces repetitive admin work for small local businesses — covering **customer inquiry routing**, **appointment reminders**, **basic reporting**, and **AI-powered reply suggestions**.

---

## ✨ Features

| Feature | Description |
|---|---|
| **📬 Inquiry Routing** | Auto-classifies customer messages (Appointment, Billing, Support, General) and routes them — no manual sorting |
| **📅 Appointment Reminders** | Daily automated emails to customers with upcoming appointments (48h ahead) |
| **📊 Weekly Reports** | Auto-generated business summaries delivered to your inbox every Monday |
| **🤖 AI Reply Drafts** | OpenAI-powered draft replies for customer messages — human always reviews before sending |

---

## 🏗️ Architecture

```
┌──────────────────────────────────────────────────────────┐
│                      n8n (Orchestrator)                   │
│  ┌──────────────┐ ┌──────────────┐ ┌───────────────────┐ │
│  │ Inquiry Route │ │ Appt Remind  │ │ Reply Suggestion  │ │
│  │   Workflow    │ │  Workflow    │ │    Workflow        │ │
│  └──────┬───────┘ └──────┬───────┘ └────────┬──────────┘ │
│         │                │                   │            │
│  ┌──────┴────────────────┴───────────────────┴──────────┐ │
│  │              FastAPI Backend (REST API)               │ │
│  │  /inquiries  /appointments  /reports  /ai/suggest     │ │
│  └──────┬────────────────┬───────────────────┬──────────┘ │
│         │                │                   │            │
│  ┌──────┴──┐  ┌──────────┴─────┐  ┌─────────┴─────────┐  │
│  │ Google  │  │   Scheduler    │  │    OpenAI API      │  │
│  │ Sheets  │  │   (APScheduler)│  │    (gpt-4o-mini)   │  │
│  └─────────┘  └────────────────┘  └───────────────────┘  │
└──────────────────────────────────────────────────────────┘
```

---

## 🛠️ Tech Stack

| Layer | Technology | Purpose |
|---|---|---|
| Orchestration | **n8n** (Docker) | Visual workflow automation |
| Backend API | **Python 3.11 + FastAPI** | Business logic & REST endpoints |
| Data layer | **Google Sheets API** | Customer data, appointments, logs |
| AI | **OpenAI API** (`gpt-4o-mini`) | Draft reply suggestions |
| Testing | **pytest** | 26 automated unit tests |

---

## 🚀 Quick Start

### Option A — Automated setup (recommended)

```powershell
# Windows
.\scripts\setup.ps1
```

```bash
# Mac / Linux
bash scripts/setup.sh
```

### Option B — Manual setup

#### 1. Clone & install

```bash
git clone https://github.com/your-username/local-business-workflow-automation
cd "local-business-workflow-automation"
pip install -r requirements.txt
```

#### 2. Configure

```bash
copy .env.example .env    # Windows
# cp .env.example .env    # Mac/Linux
```

Edit `.env` with your API keys — or leave mock mode on for testing:
```env
MOCK_SHEETS=true
MOCK_OPENAI=true
```

#### 3. Start the API

```bash
python -m uvicorn app.main:app --reload
```

Visit **http://localhost:8000/docs** for the interactive Swagger UI.

#### 4. Start n8n

```bash
docker compose up -d
```

Visit **http://localhost:5678** and import the workflows from `n8n_workflows/`.

---

## 📂 Project Structure

```
Local Business Workflow Automation/
├── app/
│   ├── main.py                # FastAPI entry point
│   ├── config.py              # Settings from .env
│   ├── services/
│   │   ├── inquiry_router.py      # Customer inquiry classification & routing
│   │   ├── appointment_reminder.py # Reminder scheduling & formatting
│   │   ├── reporting.py           # Business stats & weekly reports
│   │   └── ai_reply.py           # OpenAI reply draft generation
│   ├── sheets/
│   │   └── client.py             # Google Sheets CRUD (with mock mode)
│   └── routes/
│       ├── inquiries.py           # /api/inquiries endpoints
│       ├── appointments.py        # /api/appointments endpoints
│       ├── reports.py             # /api/reports endpoints
│       └── ai.py                  # /api/ai endpoints
├── n8n_workflows/
│   ├── customer_inquiry_routing.json
│   ├── appointment_reminder.json
│   ├── weekly_report.json
│   └── ai_reply_suggestion.json
├── docs/
│   ├── SETUP_GUIDE.md         # Step-by-step setup (non-technical)
│   ├── WORKFLOW_GUIDE.md      # How to customize n8n workflows
│   └── PROCESS_MAP.md         # Before/after process diagrams
├── tests/
│   ├── conftest.py            # Mock mode enforcement for all tests
│   ├── test_inquiry_router.py
│   ├── test_appointment_reminder.py
│   ├── test_reporting.py
│   └── test_ai_reply.py
├── scripts/
│   ├── setup.ps1              # Windows quickstart
│   └── setup.sh               # Mac/Linux quickstart
├── .github/
│   ├── workflows/ci.yml       # GitHub Actions CI (Python 3.11–3.13)
│   └── ISSUE_TEMPLATE/        # Bug report & feature request templates
├── requirements.txt
├── pyproject.toml
├── docker-compose.yml
├── .env.example
├── CHANGELOG.md
├── CONTRIBUTING.md
└── .gitignore
```

---

## 🔌 API Endpoints

| Endpoint | Method | Description |
|---|---|---|
| `/health` | GET | Health check (for n8n) |
| `/api/inquiries` | GET | List all inquiries |
| `/api/inquiries` | POST | Submit a new inquiry |
| `/api/inquiries/{id}/route` | POST | Route an inquiry |
| `/api/inquiries/classify` | POST | Test classification |
| `/api/appointments/reminders` | GET | Get pending reminders |
| `/api/appointments/reminders/send` | POST | Mark reminders as sent |
| `/api/reports/inquiries` | GET | Inquiry stats |
| `/api/reports/appointments` | GET | Appointment stats |
| `/api/reports/weekly` | GET | Full weekly report |
| `/api/ai/suggest-reply` | POST | Get AI reply draft |

---

## 🧪 Running Tests

```bash
python -m pytest tests/ -v
```

All 26 tests run in mock mode — no API keys or Google credentials needed.

---

## 📖 Documentation

- **[Setup Guide](docs/SETUP_GUIDE.md)** — Step-by-step for first-time setup
- **[Workflow Guide](docs/WORKFLOW_GUIDE.md)** — How to edit and add n8n workflows
- **[Process Maps](docs/PROCESS_MAP.md)** — Before/after diagrams showing what was automated
- **[Contributing](CONTRIBUTING.md)** — How to contribute
- **[Changelog](CHANGELOG.md)** — Version history

---

## 🎯 Design Principles

1. **Map before building** — Documented the manual processes before writing code to avoid building unused features
2. **Human in the loop** — AI drafts replies, but humans always review and approve
3. **Mock-first development** — Everything works locally without real API keys
4. **Non-technical maintenance** — Documentation clear enough for someone non-technical to maintain, adjust triggers, and add workflows

---

## 📄 License

MIT — use it, modify it, automate your business. See [LICENSE](LICENSE).
