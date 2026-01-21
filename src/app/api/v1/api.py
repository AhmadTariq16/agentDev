"""
API v1 router that aggregates all v1 endpoints.

Simplified to only include health checks for now. Agent functionality
will be powered by Google ADK instead of custom agent infrastructure.
"""
from fastapi import APIRouter

from src.app.api.v1.endpoints import health

api_router = APIRouter()

api_router.include_router(health.router, prefix="/health", tags=["health"])
