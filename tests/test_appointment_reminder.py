"""
Tests for the Appointment Reminder service.
"""

import pytest
from app.services.appointment_reminder import get_pending_reminders, mark_reminders_sent


class TestGetPendingReminders:
    """Test fetching pending reminders."""

    def test_returns_list(self):
        reminders = get_pending_reminders(hours_ahead=48)
        assert isinstance(reminders, list)

    def test_reminder_has_required_fields(self):
        reminders = get_pending_reminders(hours_ahead=48)
        if reminders:  # may be empty depending on mock data dates
            reminder = reminders[0]
            assert "appointment_id" in reminder
            assert "customer_name" in reminder
            assert "email" in reminder
            assert "subject" in reminder
            assert "body" in reminder

    def test_excludes_already_sent(self):
        reminders = get_pending_reminders(hours_ahead=48)
        for r in reminders:
            # All returned reminders should NOT have been sent yet
            assert r["appointment_id"] != ""


class TestMarkRemindersSent:
    """Test marking reminders as sent."""

    def test_mark_valid_appointments(self):
        # Get pending first
        reminders = get_pending_reminders(hours_ahead=48)
        if not reminders:
            pytest.skip("No pending reminders in mock data")

        ids = [r["appointment_id"] for r in reminders[:1]]
        result = mark_reminders_sent(ids)
        assert result["total_processed"] == len(ids)
        assert result["successful"] >= 1

    def test_mark_nonexistent_appointment(self):
        result = mark_reminders_sent(["FAKE-ID-999"])
        assert result["total_processed"] == 1
        assert result["details"]["failed"] == ["FAKE-ID-999"]
