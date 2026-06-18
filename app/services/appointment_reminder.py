"""
Appointment Reminder Service

Fetches upcoming appointments from Google Sheets, formats reminder
messages, and provides endpoints for n8n to trigger email/SMS sends.
"""

from __future__ import annotations

from datetime import datetime
from typing import Any

from app.sheets.client import sheets_client


def get_pending_reminders(hours_ahead: int = 48) -> list[dict[str, Any]]:
    """
    Return a list of formatted reminders for appointments in the
    next `hours_ahead` hours that haven't been reminded yet.
    """
    appointments = sheets_client.get_appointments(upcoming_hours=hours_ahead)
    reminders = []

    for apt in appointments:
        if apt.get("reminder_sent"):
            continue

        reminder = {
            "appointment_id": apt["id"],
            "customer_name": apt["customer_name"],
            "email": apt["email"],
            "service": apt["service"],
            "date": apt["date"],
            "time": apt["time"],
            "subject": f"Reminder: Your {apt['service']} appointment",
            "body": _format_reminder_body(apt),
        }
        reminders.append(reminder)

    return reminders


def mark_reminders_sent(appointment_ids: list[str]) -> dict[str, Any]:
    """
    Mark a list of appointments as 'reminder sent' and log the action.
    Returns a summary of what was updated.
    """
    results = {"success": [], "failed": []}

    for apt_id in appointment_ids:
        if sheets_client.mark_reminder_sent(apt_id):
            results["success"].append(apt_id)
            sheets_client.log_event(
                event_type="reminder_sent",
                details=f"Reminder sent for appointment {apt_id}",
            )
        else:
            results["failed"].append(apt_id)

    return {
        "total_processed": len(appointment_ids),
        "successful": len(results["success"]),
        "failed": len(results["failed"]),
        "details": results,
    }


def _format_reminder_body(appointment: dict[str, Any]) -> str:
    """Format a friendly reminder email body."""
    return (
        f"Hi {appointment['customer_name']},\n\n"
        f"This is a friendly reminder about your upcoming appointment:\n\n"
        f"  📅 Service: {appointment['service']}\n"
        f"  📆 Date: {appointment['date']}\n"
        f"  🕐 Time: {appointment['time']}\n\n"
        f"If you need to reschedule or cancel, please reply to this email "
        f"or give us a call.\n\n"
        f"Thank you for choosing our services!\n\n"
        f"— The Team"
    )
