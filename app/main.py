"""
Local Business Workflow Automation — FastAPI Application

Main entry point that wires together all route modules and
provides a health-check endpoint for n8n.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.routes import ai, appointments, inquiries, reports

# ---------------------------------------------------------------------------
# App setup
# ---------------------------------------------------------------------------

app = FastAPI(
    title="Local Business Workflow Automation",
    description=(
        "REST API for a small business automation tool — handles customer "
        "inquiry routing, appointment reminders, basic reporting, and "
        "AI-powered reply suggestions. Designed to be orchestrated by n8n."
    ),
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# CORS — allow n8n and local development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------------------------------------------------------------------
# Register route modules
# ---------------------------------------------------------------------------

app.include_router(inquiries.router)
app.include_router(appointments.router)
app.include_router(reports.router)
app.include_router(ai.router)


# ---------------------------------------------------------------------------
# Root & health-check
# ---------------------------------------------------------------------------

@app.get("/", tags=["Health"])
def root():
    """Root endpoint — basic info."""
    return {
        "app": "Local Business Workflow Automation",
        "version": "1.0.0",
        "docs": "/docs",
        "health": "/health",
    }


@app.get("/health", tags=["Health"])
def health_check():
    """
    Health-check endpoint used by n8n to verify the API is running.
    """
    return {
        "status": "healthy",
        "mock_mode": {
            "sheets": settings.MOCK_SHEETS,
            "openai": settings.MOCK_OPENAI,
        },
        "environment": settings.APP_ENV,
    }


# ---------------------------------------------------------------------------
# Run with: uvicorn app.main:app --reload
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "app.main:app",
        host=settings.APP_HOST,
        port=settings.APP_PORT,
        reload=settings.is_development,
    )
