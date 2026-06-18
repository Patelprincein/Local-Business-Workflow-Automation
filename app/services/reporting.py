"""
Reporting Service

Aggregates data from Google Sheets to produce business summaries:
inquiry counts by category/status, appointment stats, and a
ready-to-send weekly report.
"""

from __future__ import annotations

from collections import Counter
from datetime import datetime, timedelta
from typing import Any

from app.sheets.client import sheets_client


def get_inquiry_summary() -> dict[str, Any]:
    """
    Aggregate inquiry counts grouped by category and status.
    """
    inquiries = sheets_client.get_all_inquiries()

    by_category = Counter(inq.get("category", "Unknown") for inq in inquiries)
    by_status = Counter(inq.get("status", "unknown") for inq in inquiries)

    return {
        "total_inquiries": len(inquiries),
        "by_category": dict(by_category),
        "by_status": dict(by_status),
    }


def get_appointment_summary() -> dict[str, Any]:
    """
    Aggregate appointment stats: upcoming, completed, no-show, etc.
    """
    appointments = sheets_client.get_all_appointments()

    by_status = Counter(apt.get("status", "unknown") for apt in appointments)

    now = datetime.now()
    upcoming = [
        apt for apt in appointments
        if apt["status"] == "confirmed"
        and datetime.strptime(f"{apt['date']} {apt['time']}", "%Y-%m-%d %H:%M") > now
    ]

    return {
        "total_appointments": len(appointments),
        "upcoming_count": len(upcoming),
        "by_status": dict(by_status),
    }


def generate_weekly_report() -> dict[str, Any]:
    """
    Build a full weekly summary suitable for emailing to the business
    owner. Combines inquiry and appointment data.
    """
    inquiry_stats = get_inquiry_summary()
    appointment_stats = get_appointment_summary()

    report = {
        "report_title": "Weekly Business Summary",
        "generated_at": datetime.now().isoformat(),
        "period": {
            "from": (datetime.now() - timedelta(days=7)).strftime("%Y-%m-%d"),
            "to": datetime.now().strftime("%Y-%m-%d"),
        },
        "inquiries": inquiry_stats,
        "appointments": appointment_stats,
        "email_body": _format_report_email(inquiry_stats, appointment_stats),
    }

    # Log report generation
    sheets_client.log_event(
        event_type="report_generated",
        details=f"Weekly report generated — {inquiry_stats['total_inquiries']} inquiries, "
                f"{appointment_stats['total_appointments']} appointments",
    )

    return report


def _format_report_email(
    inquiries: dict[str, Any],
    appointments: dict[str, Any],
) -> str:
    """Format the weekly report as a readable email body."""
    lines = [
        "📊 Weekly Business Summary",
        "=" * 40,
        "",
        "📬 CUSTOMER INQUIRIES",
        f"   Total: {inquiries['total_inquiries']}",
    ]

    for cat, count in inquiries["by_category"].items():
        lines.append(f"   • {cat}: {count}")

    lines += [
        "",
        "   Status breakdown:",
    ]
    for status, count in inquiries["by_status"].items():
        lines.append(f"   • {status}: {count}")

    lines += [
        "",
        "📅 APPOINTMENTS",
        f"   Total: {appointments['total_appointments']}",
        f"   Upcoming: {appointments['upcoming_count']}",
    ]

    for status, count in appointments["by_status"].items():
        lines.append(f"   • {status}: {count}")

    lines += [
        "",
        "=" * 40,
        "Generated automatically by Local Business Workflow Automation",
    ]

    return "\n".join(lines)
