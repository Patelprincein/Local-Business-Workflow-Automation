"""
Reporting routes — generate business summaries and weekly reports.
"""

from fastapi import APIRouter

from app.services.reporting import (
    generate_weekly_report,
    get_appointment_summary,
    get_inquiry_summary,
)

router = APIRouter(prefix="/api/reports", tags=["Reports"])


@router.get("/inquiries")
def inquiry_report():
    """Get inquiry statistics grouped by category and status."""
    return get_inquiry_summary()


@router.get("/appointments")
def appointment_report():
    """Get appointment statistics."""
    return get_appointment_summary()


@router.get("/weekly")
def weekly_report():
    """
    Generate a full weekly business summary. Includes formatted
    email body ready for n8n to send.
    """
    return generate_weekly_report()
