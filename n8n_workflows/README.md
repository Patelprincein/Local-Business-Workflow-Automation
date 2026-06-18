# n8n Workflows

This folder contains importable **n8n workflow JSON files** for the Local Business Workflow Automation project.

---

## 📋 Included Workflows

| File | Trigger | What It Does |
|---|---|---|
| `customer_inquiry_routing.json` | Webhook (on demand) | Receives a customer inquiry via webhook, calls the API to classify and route it |
| `appointment_reminder.json` | Daily cron (9 AM) | Checks for upcoming appointments (48h window), sends reminder emails |
| `weekly_report.json` | Monday cron (8 AM) | Pulls weekly stats from the API and emails the report to the owner |
| `ai_reply_suggestion.json` | Webhook (on demand) | Takes a customer message, calls the AI endpoint, returns a draft reply for review |

---

## 🚀 How to Import

1. Start n8n: `docker compose up -d`
2. Open **http://localhost:5678** (login: `admin` / `changeme`)
3. Click **"Add workflow"** → **"Import from File"**
4. Select one of the JSON files from this folder
5. Update any **HTTP Request** node URLs if your API runs on a different host/port
6. Activate the workflow with the toggle in the top-right corner

---

## ⚙️ Configuration After Import

Each workflow uses `http://host.docker.internal:8000` to reach the FastAPI backend.
If your setup is different, update the URL in each **HTTP Request** node.

For credentials (SMTP email, etc.), configure them in n8n under **Settings → Credentials**.

---

## 📖 More Details

See [docs/WORKFLOW_GUIDE.md](../docs/WORKFLOW_GUIDE.md) for a full guide on customizing triggers, recipients, and adding new workflows.
