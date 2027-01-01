from fastapi import APIRouter
from .endpoints import health, notification

api_router = APIRouter()

api_router.include_router(health.router, prefix="/health", tags=["health"])
api_router.include_router(notification.router, prefix="/notifications", tags=["notifications"])