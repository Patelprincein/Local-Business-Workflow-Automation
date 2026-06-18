"""
Inquiry routes — submit, list, and route customer inquiries.
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, EmailStr

from app.services.inquiry_router import (
    classify_inquiry,
    route_inquiry,
    submit_inquiry,
)
from app.sheets.client import sheets_client

router = APIRouter(prefix="/api/inquiries", tags=["Inquiries"])


# ---- Request / Response models ----

class InquiryCreate(BaseModel):
    customer_name: str
    email: str = ""
    message: str

    model_config = {"json_schema_extra": {
        "examples": [{
            "customer_name": "Jane Doe",
            "email": "jane@example.com",
            "message": "I'd like to schedule a plumbing inspection.",
        }]
    }}


class InquiryClassifyRequest(BaseModel):
    message: str


# ---- Endpoints ----

@router.get("")
def list_inquiries():
    """Return all customer inquiries."""
    return sheets_client.get_all_inquiries()


@router.post("", status_code=201)
def create_inquiry(data: InquiryCreate):
    """Submit a new customer inquiry. Auto-classifies the category."""
    inquiry = submit_inquiry(data.model_dump())
    return inquiry


@router.post("/{inquiry_id}/route")
def route_existing_inquiry(inquiry_id: str):
    """Route an existing inquiry to the appropriate category."""
    result = route_inquiry(inquiry_id)
    if result is None:
        raise HTTPException(status_code=404, detail=f"Inquiry '{inquiry_id}' not found")
    return result


@router.post("/classify")
def classify_message(data: InquiryClassifyRequest):
    """Classify a message without saving — useful for testing."""
    category = classify_inquiry(data.message)
    return {"message": data.message, "category": category}
