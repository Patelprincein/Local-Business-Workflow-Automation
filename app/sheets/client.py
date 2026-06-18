"""
Google Sheets client — handles all read/write operations against
the business's Google Sheet.

When MOCK_SHEETS=true, uses in-memory data so developers can run
the app locally without Google credentials.
"""

from __future__ import annotations

import uuid
from datetime import datetime, timedelta
from typing import Any

from app.config import settings


# ---------------------------------------------------------------------------
# Mock in-memory store (used when MOCK_SHEETS=true)
# ---------------------------------------------------------------------------
_mock_data: dict[str, list[dict[str, Any]]] = {
    "inquiries": [
        {
            "id": "INQ-001",
            "customer_name": "Alice Johnson",
            "email": "alice@example.com",
            "message": "Hi, I'd like to book a plumbing service for next week.",
            "category": "Appointment",
            "status": "new",
            "created_at": "2026-03-10T09:00:00",
        },
        {
            "id": "INQ-002",
            "customer_name": "Bob Smith",
            "email": "bob@example.com",
            "message": "I was billed twice for last month's service.",
            "category": "Billing",
            "status": "new",
            "created_at": "2026-03-10T10:30:00",
        },
        {
            "id": "INQ-003",
            "customer_name": "Carol Davis",
            "email": "carol@example.com",
            "message": "What areas do you service?",
            "category": "General",
            "status": "new",
            "created_at": "2026-03-10T11:15:00",
        },
    ],
    "appointments": [
        {
            "id": "APT-001",
            "customer_name": "Alice Johnson",
            "email": "alice@example.com",
            "service": "Plumbing Repair",
            "date": (datetime.now() + timedelta(hours=20)).strftime("%Y-%m-%d"),
            "time": "10:00",
            "status": "confirmed",
            "reminder_sent": False,
        },
        {
            "id": "APT-002",
            "customer_name": "Dave Wilson",
            "email": "dave@example.com",
            "service": "Electrical Inspection",
            "date": (datetime.now() + timedelta(hours=44)).strftime("%Y-%m-%d"),
            "time": "14:00",
            "status": "confirmed",
            "reminder_sent": False,
        },
        {
            "id": "APT-003",
            "customer_name": "Eve Martinez",
            "email": "eve@example.com",
            "service": "HVAC Maintenance",
            "date": (datetime.now() - timedelta(days=3)).strftime("%Y-%m-%d"),
            "time": "09:00",
            "status": "completed",
            "reminder_sent": True,
        },
    ],
    "customers": [
        {"name": "Alice Johnson", "email": "alice@example.com", "phone": "555-0101"},
        {"name": "Bob Smith", "email": "bob@example.com", "phone": "555-0102"},
        {"name": "Carol Davis", "email": "carol@example.com", "phone": "555-0103"},
        {"name": "Dave Wilson", "email": "dave@example.com", "phone": "555-0104"},
        {"name": "Eve Martinez", "email": "eve@example.com", "phone": "555-0105"},
    ],
    "logs": [],
}


# ---------------------------------------------------------------------------
# Sheets Client
# ---------------------------------------------------------------------------

class SheetsClient:
    """
    Thin wrapper around Google Sheets (via gspread) with an automatic
    fallback to in-memory mock data for local development.
    """

    def __init__(self) -> None:
        self._use_mock = settings.MOCK_SHEETS
        self._sheet = None

        if not self._use_mock:
            import gspread
            from oauth2client.service_account import ServiceAccountCredentials

            scope = [
                "https://spreadsheets.google.com/feeds",
                "https://www.googleapis.com/auth/drive",
            ]
            creds = ServiceAccountCredentials.from_json_keyfile_name(
                settings.GOOGLE_SHEETS_CREDENTIALS_FILE, scope
            )
            gc = gspread.authorize(creds)
            self._sheet = gc.open_by_key(settings.GOOGLE_SHEET_ID)

    # ------- Inquiries -------

    def get_all_inquiries(self) -> list[dict[str, Any]]:
        """Return every row from the Inquiries tab."""
        if self._use_mock:
            return _mock_data["inquiries"]
        worksheet = self._sheet.worksheet("Inquiries")
        return worksheet.get_all_records()

    def add_inquiry(self, data: dict[str, Any]) -> dict[str, Any]:
        """Append a new inquiry row and return it."""
        inquiry = {
            "id": f"INQ-{uuid.uuid4().hex[:6].upper()}",
            "customer_name": data["customer_name"],
            "email": data.get("email", ""),
            "message": data["message"],
            "category": data.get("category", "General"),
            "status": "new",
            "created_at": datetime.now().isoformat(),
        }
        if self._use_mock:
            _mock_data["inquiries"].append(inquiry)
            return inquiry
        worksheet = self._sheet.worksheet("Inquiries")
        worksheet.append_row(list(inquiry.values()))
        return inquiry

    def update_inquiry_status(self, inquiry_id: str, status: str) -> dict[str, Any] | None:
        """Mark an inquiry as routed / resolved / etc."""
        if self._use_mock:
            for inq in _mock_data["inquiries"]:
                if inq["id"] == inquiry_id:
                    inq["status"] = status
                    return inq
            return None
        worksheet = self._sheet.worksheet("Inquiries")
        records = worksheet.get_all_records()
        for idx, row in enumerate(records, start=2):  # row 1 = header
            if row.get("id") == inquiry_id:
                status_col = list(row.keys()).index("status") + 1
                worksheet.update_cell(idx, status_col, status)
                row["status"] = status
                return row
        return None

    # ------- Appointments -------

    def get_appointments(self, upcoming_hours: int = 48) -> list[dict[str, Any]]:
        """Return appointments within the next N hours."""
        if self._use_mock:
            now = datetime.now()
            cutoff = now + timedelta(hours=upcoming_hours)
            results = []
            for apt in _mock_data["appointments"]:
                apt_dt = datetime.strptime(f"{apt['date']} {apt['time']}", "%Y-%m-%d %H:%M")
                if now <= apt_dt <= cutoff and apt["status"] == "confirmed":
                    results.append(apt)
            return results
        worksheet = self._sheet.worksheet("Appointments")
        return worksheet.get_all_records()

    def mark_reminder_sent(self, appointment_id: str) -> bool:
        """Flag an appointment's reminder as sent."""
        if self._use_mock:
            for apt in _mock_data["appointments"]:
                if apt["id"] == appointment_id:
                    apt["reminder_sent"] = True
                    return True
            return False
        worksheet = self._sheet.worksheet("Appointments")
        records = worksheet.get_all_records()
        for idx, row in enumerate(records, start=2):
            if row.get("id") == appointment_id:
                col = list(row.keys()).index("reminder_sent") + 1
                worksheet.update_cell(idx, col, True)
                return True
        return False

    # ------- Customers -------

    def get_customers(self) -> list[dict[str, Any]]:
        """Return all customers."""
        if self._use_mock:
            return _mock_data["customers"]
        worksheet = self._sheet.worksheet("Customers")
        return worksheet.get_all_records()

    # ------- Logs -------

    def log_event(self, event_type: str, details: str) -> dict[str, Any]:
        """Append an event to the Logs tab."""
        entry = {
            "timestamp": datetime.now().isoformat(),
            "event_type": event_type,
            "details": details,
        }
        if self._use_mock:
            _mock_data["logs"].append(entry)
            return entry
        worksheet = self._sheet.worksheet("Logs")
        worksheet.append_row(list(entry.values()))
        return entry

    # ------- Stats helpers -------

    def get_all_appointments(self) -> list[dict[str, Any]]:
        """Return every appointment (for reporting)."""
        if self._use_mock:
            return _mock_data["appointments"]
        worksheet = self._sheet.worksheet("Appointments")
        return worksheet.get_all_records()


# Singleton instance
sheets_client = SheetsClient()
