# Workflow Customization Guide

This guide explains how to modify, extend, and add new workflows in n8n — no coding required.

---

## Overview of Included Workflows

| Workflow | Trigger | What It Does |
|---|---|---|
| **Customer Inquiry Routing** | Webhook (on demand) | Receives a customer inquiry, auto-classifies it, routes to the right category |
| **Appointment Reminder** | Daily at 9 AM | Checks for upcoming appointments, sends reminder emails |
| **Weekly Report** | Monday at 8 AM | Generates a business summary and emails it to the owner |
| **AI Reply Suggestion** | Webhook (on demand) | Drafts an AI reply for a customer message (human reviews before sending) |

---

## How to Access n8n

1. Make sure Docker is running: `docker compose up -d`
2. Open your browser to **http://localhost:5678**
3. Log in with: **admin** / **changeme** (change this in `docker-compose.yml`)

---

## Editing an Existing Workflow

### Changing the Schedule (Cron Triggers)

Some workflows run on a schedule. To change the timing:

1. Open the workflow in n8n
2. Click on the **trigger node** (the first node, e.g. "Daily 9 AM Trigger")
3. Click the **"Cron Expression"** field
4. Change the expression:

| Expression | Meaning |
|---|---|
| `0 9 * * *` | Every day at 9:00 AM |
| `0 8 * * 1` | Every Monday at 8:00 AM |
| `0 */2 * * *` | Every 2 hours |
| `0 9,17 * * *` | Twice daily at 9 AM and 5 PM |
| `0 9 * * 1-5` | Weekdays only at 9 AM |

5. Click **"Save"** and make sure the workflow is **Active** (toggle in the top right)

### Changing Email Recipients

1. Open the workflow
2. Click on the **email node** (e.g. "Send Reminder Email" or "Email Report to Owner")
3. Change the **"To Email"** field to the new recipient
4. Save the workflow

### Changing the API URL

If you run the API on a different port or server:

1. Open the workflow
2. Click on each **HTTP Request** node
3. Update the URL from `http://host.docker.internal:8000/...` to your new URL
4. Save

---

## Adding a New Workflow

### Example: Adding a "New Customer Welcome Email"

1. In n8n, click **"Add workflow"**
2. Add a **Schedule Trigger** node (e.g., run every hour)
3. Add an **HTTP Request** node:
   - Method: `GET`
   - URL: `http://host.docker.internal:8000/api/inquiries`
4. Add a **Filter** node to find new inquiries from the last hour
5. Add an **Email Send** node with a welcome message
6. Connect the nodes: Trigger → HTTP Request → Filter → Email
7. Save and activate

### Example: Adding a "Monthly Summary" Report

1. Create a new workflow
2. Add a **Schedule Trigger** with cron: `0 8 1 * *` (1st of each month at 8 AM)
3. Add an **HTTP Request** node pointing to `GET /api/reports/weekly`
4. Add an **Email Send** node
5. Connect and activate

---

## Common Customizations

### Adding SMS Notifications (via Twilio)

1. In n8n, go to **Settings** → **Credentials** → **Add credential** → **Twilio**
2. Enter your Twilio Account SID, Auth Token, and phone number
3. In any workflow, add a **Twilio** node after the data-fetching step
4. Configure the message body using the data from previous nodes

### Adding Slack Notifications

1. Add a **Slack** credential in n8n (you'll need a Slack webhook URL)
2. Add a **Slack** node to any workflow
3. Set the channel and message template

### Connecting to a Different Data Source

If you want to use a different spreadsheet or database:

1. Add the appropriate credential in n8n (Google Sheets, Airtable, PostgreSQL, etc.)
2. Replace the **HTTP Request** nodes with native n8n nodes for your data source
3. Map the data fields accordingly

---

## Tips for Non-Technical Users

- **Always test first**: Use the "Execute Workflow" button (▶️) before activating a workflow
- **Check execution history**: Click "Executions" in the left sidebar to see past runs and errors
- **Duplicate before editing**: Right-click a workflow → "Duplicate" so you have a backup
- **Use n8n docs**: The built-in help (?) on each node explains every field
