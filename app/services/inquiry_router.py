"""
Customer Inquiry Routing Service

Accepts incoming inquiries, auto-classifies them into categories
(General, Support, Billing, Appointment), routes them to the
appropriate handler, and logs the decision.
"""

from __future__ import annotations

from typing import Any

from app.sheets.client import sheets_client


# Keyword-based classification rules
CATEGORY_KEYWORDS: dict[str, list[str]] = {
    "Appointment": [
        "book", "schedule", "appointment", "reserve", "reschedule",
        "cancel appointment", "availability", "slot", "visit",
    ],
    "Billing": [
        "bill", "invoice", "charge", "payment", "refund", "price",
        "cost", "receipt", "overcharge", "billed", "pricing",
    ],
    "Support": [
        "broken", "not working", "issue", "problem", "help",
        "repair", "fix", "complaint", "urgent", "emergency",
    ],
}


def classify_inquiry(message: str) -> str:
    """
    Classify an inquiry message into a category based on keyword matching.
    Falls back to 'General' if no keywords match.
    """
    message_lower = message.lower()
    scores: dict[str, int] = {}

    for category, keywords in CATEGORY_KEYWORDS.items():
        score = sum(1 for kw in keywords if kw in message_lower)
        if score > 0:
            scores[category] = score

    if not scores:
        return "General"

    return max(scores, key=scores.get)


def route_inquiry(inquiry_id: str) -> dict[str, Any] | None:
    """
    Route an existing inquiry: classify it, update its status,
    and log the routing decision.
    """
    # Find the inquiry
    inquiries = sheets_client.get_all_inquiries()
    inquiry = next((i for i in inquiries if i["id"] == inquiry_id), None)
    if inquiry is None:
        return None

    # Classify
    category = classify_inquiry(inquiry["message"])
    inquiry["category"] = category

    # Update status
    sheets_client.update_inquiry_status(inquiry_id, "routed")

    # Log the routing decision
    sheets_client.log_event(
        event_type="inquiry_routed",
        details=f"Inquiry {inquiry_id} routed to '{category}' — message: {inquiry['message'][:80]}",
    )

    return {
        "inquiry_id": inquiry_id,
        "category": category,
        "status": "routed",
        "customer_name": inquiry["customer_name"],
        "message_preview": inquiry["message"][:100],
    }


def submit_inquiry(data: dict[str, Any]) -> dict[str, Any]:
    """
    Accept a new inquiry, auto-classify it, save to Sheets, and log.
    """
    # Auto-classify before saving
    category = classify_inquiry(data.get("message", ""))
    data["category"] = category

    # Save
    inquiry = sheets_client.add_inquiry(data)

    # Log
    sheets_client.log_event(
        event_type="inquiry_received",
        details=f"New inquiry {inquiry['id']} from {inquiry['customer_name']} — category: {category}",
    )

    return inquiry
