"""
Appointment routes — get pending reminders and mark them as sent.
"""

from fastapi import APIRouter
from pydantic import BaseModel

from app.services.appointment_reminder import get_pending_reminders, mark_reminders_sent

router = APIRouter(prefix="/api/appointments", tags=["Appointments"])


# ---- Request models ----

class MarkSentRequest(BaseModel):
    appointment_ids: list[str]

    model_config = {"json_schema_extra": {
        "examples": [{"appointment_ids": ["APT-001", "APT-002"]}]
    }}


# ---- Endpoints ----

@router.get("/reminders")
def list_pending_reminders(hours: int = 48):
    """
    Get all pending appointment reminders for the next N hours.
    Default: 48 hours ahead.
    """
    reminders = get_pending_reminders(hours_ahead=hours)
    return {
        "count": len(reminders),
        "hours_ahead": hours,
        "reminders": reminders,
    }


@router.post("/reminders/send")
def mark_sent(data: MarkSentRequest):
    """
    Mark appointment reminders as sent (called by n8n after
    actually sending the emails/SMS).
    """
    result = mark_reminders_sent(data.appointment_ids)
    return result
