# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [1.0.0] — 2026-06-18

### Added
- **Inquiry Router** — keyword-based auto-classification of customer messages into
  Appointment, Billing, Support, and General categories
- **Appointment Reminder Service** — fetches upcoming appointments within a
  configurable window (default: 48 hours) and formats professional reminder emails
- **Weekly Reporting** — aggregates inquiry and appointment data into a structured
  summary report delivered via n8n on a Monday schedule
- **AI Reply Suggestion** — OpenAI (`gpt-4o-mini`) draft replies for customer
  messages; always flagged as pending human review before sending
- **Google Sheets integration** — full CRUD layer via `gspread`, with automatic
  fallback to in-memory mock data when `MOCK_SHEETS=true`
- **FastAPI REST API** — 11 endpoints covering inquiries, appointments, reports,
  and AI suggestion; interactive Swagger docs at `/docs`
- **n8n workflows** — 4 importable JSON workflows:
  `customer_inquiry_routing`, `appointment_reminder`,
  `weekly_report`, `ai_reply_suggestion`
- **Mock-first development** — full test suite runs without any external API keys
- **26 unit tests** — 100% pass rate in mock mode using `pytest`
- **Documentation** — `SETUP_GUIDE.md`, `WORKFLOW_GUIDE.md`, `PROCESS_MAP.md`
- **Docker support** — `docker-compose.yml` spins up n8n locally

### Technical Stack
- Python 3.11 + FastAPI + Uvicorn
- Google Sheets API via `gspread`
- OpenAI API (`gpt-4o-mini`)
- n8n (Docker) for workflow orchestration
- pytest for automated testing

---

## [Unreleased]

### Planned
- SMS notifications via Twilio integration
- Web-based inquiry submission form
- Customer portal for appointment self-management
- Webhook signature verification for n8n security
