"""
Tests for the AI Reply Suggestion service.
"""

import pytest
from app.services.ai_reply import suggest_reply


class TestSuggestReply:
    """Test AI reply drafting (uses mock mode)."""

    def test_returns_draft_structure(self):
        result = suggest_reply(
            customer_message="I'd like to reschedule my appointment",
            customer_name="Alice",
        )
        assert "draft_reply" in result
        assert "original_message" in result
        assert "customer_name" in result
        assert "status" in result
        assert "note" in result

    def test_draft_is_not_empty(self):
        result = suggest_reply(
            customer_message="When are you open on weekends?",
            customer_name="Bob",
        )
        assert len(result["draft_reply"]) > 0

    def test_status_is_pending_review(self):
        result = suggest_reply(
            customer_message="Hello",
            customer_name="Carol",
        )
        assert result["status"] == "pending_review"

    def test_includes_customer_name(self):
        result = suggest_reply(
            customer_message="What services do you offer?",
            customer_name="Dave",
        )
        assert "Dave" in result["draft_reply"]

    def test_original_message_preserved(self):
        msg = "I need a quote for bathroom renovation"
        result = suggest_reply(
            customer_message=msg,
            customer_name="Eve",
        )
        assert result["original_message"] == msg

    def test_note_contains_warning(self):
        result = suggest_reply(
            customer_message="test",
            customer_name="Tester",
        )
        assert "DRAFT" in result["note"]
