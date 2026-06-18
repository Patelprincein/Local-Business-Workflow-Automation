"""
AI routes — generate reply suggestions (draft only, human review required).
"""

from fastapi import APIRouter
from pydantic import BaseModel

from app.services.ai_reply import suggest_reply

router = APIRouter(prefix="/api/ai", tags=["AI Reply Suggestion"])


# ---- Request model ----

class SuggestReplyRequest(BaseModel):
    customer_message: str
    customer_name: str = "Customer"
    context: str = ""

    model_config = {"json_schema_extra": {
        "examples": [{
            "customer_message": "I'd like to reschedule my appointment from Friday to Monday.",
            "customer_name": "Alice Johnson",
            "context": "Existing appointment APT-001 on Friday 10 AM",
        }]
    }}


# ---- Endpoints ----

@router.post("/suggest-reply")
def get_reply_suggestion(data: SuggestReplyRequest):
    """
    Generate an AI-drafted reply suggestion for a customer message.

    ⚠️ The reply is a DRAFT — it must be reviewed and approved by
    a human before sending to the customer.
    """
    result = suggest_reply(
        customer_message=data.customer_message,
        customer_name=data.customer_name,
        context=data.context,
    )
    return result
