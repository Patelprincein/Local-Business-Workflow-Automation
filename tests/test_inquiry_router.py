"""
Tests for the Inquiry Router service.
"""

import pytest
from app.services.inquiry_router import classify_inquiry, submit_inquiry, route_inquiry


class TestClassifyInquiry:
    """Test keyword-based classification."""

    def test_appointment_keywords(self):
        assert classify_inquiry("I'd like to book an appointment") == "Appointment"
        assert classify_inquiry("Can I schedule a visit for next week?") == "Appointment"
        assert classify_inquiry("I need to reschedule my appointment") == "Appointment"

    def test_billing_keywords(self):
        assert classify_inquiry("I was billed twice last month") == "Billing"
        assert classify_inquiry("Can I get a refund for the overcharge?") == "Billing"
        assert classify_inquiry("What is the price for your services?") == "Billing"

    def test_support_keywords(self):
        assert classify_inquiry("My faucet is broken and leaking") == "Support"
        assert classify_inquiry("I have an urgent issue with the wiring") == "Support"
        assert classify_inquiry("The repair you did is not working") == "Support"

    def test_general_fallback(self):
        assert classify_inquiry("What areas do you service?") == "General"
        assert classify_inquiry("Hello, just wanted to say hi") == "General"

    def test_case_insensitive(self):
        assert classify_inquiry("I NEED TO BOOK AN APPOINTMENT") == "Appointment"
        assert classify_inquiry("REFUND my Payment please") == "Billing"


class TestSubmitInquiry:
    """Test inquiry submission."""

    def test_submit_creates_inquiry(self):
        result = submit_inquiry({
            "customer_name": "Test User",
            "email": "test@example.com",
            "message": "I'd like to schedule a repair visit",
        })
        assert result["id"].startswith("INQ-")
        assert result["customer_name"] == "Test User"
        assert result["category"] == "Appointment"
        assert result["status"] == "new"

    def test_submit_auto_classifies(self):
        result = submit_inquiry({
            "customer_name": "Test User",
            "message": "I was overcharged on my last invoice",
        })
        assert result["category"] == "Billing"


class TestRouteInquiry:
    """Test inquiry routing."""

    def test_route_existing_inquiry(self):
        # First submit an inquiry
        inquiry = submit_inquiry({
            "customer_name": "Route Test",
            "message": "I need help fixing a broken pipe",
        })
        # Then route it
        result = route_inquiry(inquiry["id"])
        assert result is not None
        assert result["status"] == "routed"
        assert result["category"] == "Support"

    def test_route_nonexistent_returns_none(self):
        result = route_inquiry("NONEXISTENT-ID")
        assert result is None
