# Setup Guide — Local Business Workflow Automation

This guide walks you through setting up the project from scratch. No programming experience required — just follow each step carefully.

---

## Prerequisites

| Tool | Why You Need It | How to Get It |
|---|---|---|
| **Python 3.11+** | Runs the backend API | [python.org/downloads](https://www.python.org/downloads/) |
| **Docker Desktop** | Runs n8n (workflow engine) | [docker.com/products/docker-desktop](https://www.docker.com/products/docker-desktop/) |
| **Google Account** | Google Sheets as database | You probably already have one |

---

## Step 1: Download the Project

```bash
git clone <your-repo-url>
cd "Local Business Workflow Automation"
```

Or simply download and unzip the project folder.

---

## Step 2: Install Python Dependencies

Open a terminal in the project folder and run:

```bash
pip install -r requirements.txt
```

---

## Step 3: Configure Environment Variables

1. Copy the example file:
   ```bash
   copy .env.example .env       # Windows
   cp .env.example .env         # Mac/Linux
   ```

2. Open `.env` in any text editor and fill in:

| Variable | What to Put |
|---|---|
| `OPENAI_API_KEY` | Your OpenAI API key (get one at [platform.openai.com](https://platform.openai.com/api-keys)) |
| `GOOGLE_SHEET_ID` | The ID from your Google Sheet URL (the long string between `/d/` and `/edit`) |
| `MOCK_SHEETS` | Set to `false` when you have real Google Sheets credentials |
| `MOCK_OPENAI` | Set to `false` when you have a real OpenAI key |

> **Tip:** Leave `MOCK_SHEETS=true` and `MOCK_OPENAI=true` to test locally without any credentials!

---

## Step 4: Set Up Google Sheets (When Ready)

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project (e.g., "Business Automation")
3. Enable the **Google Sheets API** and **Google Drive API**
4. Go to **Credentials** → **Create Credentials** → **Service Account**
5. Download the JSON key file and save it as `credentials.json` in the project root
6. Create a Google Sheet with these tabs: **Inquiries**, **Appointments**, **Customers**, **Logs**
7. Share the Google Sheet with the service account email (found in `credentials.json`)

---

## Step 5: Start the API Server

```bash
python -m uvicorn app.main:app --reload
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
```

Visit **http://localhost:8000/docs** to see all available API endpoints with a test interface.

---

## Step 6: Start n8n (Workflow Engine)

```bash
docker compose up -d
```

Then visit **http://localhost:5678** (login: `admin` / `changeme`).

---

## Step 7: Import Workflows into n8n

1. In n8n, click **"Add workflow"** → **"Import from File"**
2. Import each file from the `n8n_workflows/` folder:
   - `customer_inquiry_routing.json`
   - `appointment_reminder.json`
   - `weekly_report.json`
   - `ai_reply_suggestion.json`
3. Activate the workflows you want to use

---

## Testing Locally

Run the automated tests to verify everything works:

```bash
python -m pytest tests/ -v
```

All tests should pass in mock mode without any external credentials.

---

## Troubleshooting

| Problem | Solution |
|---|---|
| `ModuleNotFoundError` | Run `pip install -r requirements.txt` again |
| Port 8000 in use | Change `APP_PORT` in `.env` |
| n8n can't reach API | Make sure the API is running on port 8000, and n8n uses `host.docker.internal:8000` |
| Google Sheets errors | Verify `credentials.json` exists and the sheet is shared with the service account |
