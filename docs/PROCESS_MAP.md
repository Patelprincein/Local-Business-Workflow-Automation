# Process Maps — Before & After Automation

This document shows how the existing manual processes were mapped and then automated. Understanding the **before** helps justify **why** each automation exists.

---

## 1. Customer Inquiry Routing

### Before (Manual Process)

```mermaid
flowchart TD
    A[Customer sends email/call] --> B[Staff reads message]
    B --> C{What is it about?}
    C -->|Appointment| D[Forward to scheduling person]
    C -->|Billing| E[Forward to billing person]
    C -->|Support| F[Forward to technician]
    C -->|General| G[Reply with general info]
    D --> H[Wait for response]
    E --> H
    F --> H
    G --> H
    H --> I[Customer gets reply — maybe hours later]
```

**Pain points:**
- Staff manually reads every message and decides who handles it
- Messages sometimes get lost or forwarded to the wrong person
- Response time depends on how busy the staff member is

### After (Automated)

```mermaid
flowchart TD
    A[Customer sends inquiry via form/email] --> B[n8n webhook receives it]
    B --> C[API auto-classifies by keywords]
    C --> D{Category}
    D -->|Appointment| E[Routed + logged in Sheets]
    D -->|Billing| E
    D -->|Support| E
    D -->|General| E
    E --> F[AI drafts a reply suggestion]
    F --> G[Staff reviews and sends — minutes later]
```

**Improvements:**
- ⚡ Instant classification — no manual reading needed
- 📝 Every inquiry is logged with timestamp and category
- 🤖 AI drafts a reply so staff only needs to review, not write from scratch
- ⏱️ Response time reduced from hours to minutes

---

## 2. Appointment Reminders

### Before (Manual Process)

```mermaid
flowchart TD
    A[Staff checks calendar each morning] --> B[Writes down tomorrow's appointments]
    B --> C[Manually calls or emails each customer]
    C --> D{Customer answers?}
    D -->|Yes| E[Confirm appointment]
    D -->|No| F[Try again later — often forgotten]
    F --> G[Customer no-shows]
```

**Pain points:**
- Staff forgets to check some days
- No-shows are costly — wasted time slots
- Calling each customer takes 30+ minutes daily

### After (Automated)

```mermaid
flowchart TD
    A[Daily 9 AM — n8n cron triggers] --> B[API checks next 48h appointments]
    B --> C{Any pending reminders?}
    C -->|Yes| D[Format reminder emails]
    D --> E[n8n sends emails automatically]
    E --> F[API marks reminders as sent]
    C -->|No| G[Nothing to do — done]
```

**Improvements:**
- 🔄 Runs automatically every day — no one needs to remember
- 📧 Professional formatted email sent to every customer
- ✅ Tracks which reminders were sent — no duplicates
- 📉 Reduced no-shows by sending consistent 48-hour reminders

---

## 3. Weekly Business Reporting

### Before (Manual Process)

```mermaid
flowchart TD
    A[End of week] --> B[Staff counts inquiries from email/notes]
    B --> C[Staff counts appointments from calendar]
    C --> D[Staff types up summary in Word/email]
    D --> E[Sends to business owner]
    E --> F[Owner reads — maybe]
```

**Pain points:**
- Takes 1-2 hours to compile manually
- Numbers are approximate — easy to miss items
- Often skipped because it's tedious
- No consistent format

### After (Automated)

```mermaid
flowchart TD
    A[Monday 8 AM — n8n cron triggers] --> B[API aggregates from Google Sheets]
    B --> C[Counts by category, status, and period]
    C --> D[Formats professional email report]
    D --> E[n8n emails to business owner]
```

**Improvements:**
- 🕐 Zero manual effort — runs itself every Monday
- 📊 Accurate numbers pulled directly from the data
- 📬 Delivered to inbox, formatted and ready to read
- 📈 Consistent format makes week-over-week comparison easy

---

## Summary: Time Saved

| Process | Before (Manual) | After (Automated) | Time Saved |
|---|---|---|---|
| Inquiry routing | 5-10 min per inquiry | Instant (< 1 sec) | ~95% |
| Appointment reminders | 30-45 min daily | Fully automatic | 100% |
| Weekly reporting | 1-2 hours weekly | Fully automatic | 100% |
| Reply drafting | 5-15 min per reply | 1-2 min (review only) | ~80% |

> **Total estimated savings:** 5-8 hours per week of repetitive admin work.
