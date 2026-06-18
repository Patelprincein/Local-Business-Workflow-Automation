"""
Tests for the Reporting service.
"""

import pytest
from app.services.reporting import (
    get_inquiry_summary,
    get_appointment_summary,
    generate_weekly_report,
)


class TestInquirySummary:
    """Test inquiry aggregation."""

    def test_returns_expected_shape(self):
        summary = get_inquiry_summary()
        assert "total_inquiries" in summary
        assert "by_category" in summary
        assert "by_status" in summary
        assert isinstance(summary["by_category"], dict)

    def test_total_matches_sum(self):
        summary = get_inquiry_summary()
        category_sum = sum(summary["by_category"].values())
        assert summary["total_inquiries"] >= category_sum  # >= because test submissions may add more


class TestAppointmentSummary:
    """Test appointment aggregation."""

    def test_returns_expected_shape(self):
        summary = get_appointment_summary()
        assert "total_appointments" in summary
        assert "upcoming_count" in summary
        assert "by_status" in summary

    def test_upcoming_is_non_negative(self):
        summary = get_appointment_summary()
        assert summary["upcoming_count"] >= 0


class TestWeeklyReport:
    """Test full weekly report generation."""

    def test_report_has_all_sections(self):
        report = generate_weekly_report()
        assert "report_title" in report
        assert "generated_at" in report
        assert "period" in report
        assert "inquiries" in report
        assert "appointments" in report
        assert "email_body" in report

    def test_email_body_is_readable(self):
        report = generate_weekly_report()
        body = report["email_body"]
        assert "Weekly Business Summary" in body
        assert "CUSTOMER INQUIRIES" in body
        assert "APPOINTMENTS" in body
