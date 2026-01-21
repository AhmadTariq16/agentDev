"""
Health check endpoint.
"""
from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()


class HealthResponse(BaseModel):
    """Health check response model."""
    status: str
    version: str


@router.get("", response_model=HealthResponse)
async def health_check() -> HealthResponse:
    """
    Health check endpoint.
    """
    from src.app.core.config import get_settings
    
    settings = get_settings()
    return HealthResponse(
        status="healthy",
        version=settings.app_version
    )
