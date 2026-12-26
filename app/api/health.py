"""Health-check endpoint."""
from fastapi import APIRouter, Response, status

from app.database import connection

router = APIRouter(prefix="/api", tags=["health"])


@router.get("/health")
def health(response: Response) -> dict[str, str]:
    if connection.check_database():
        return {"status": "ok", "database": "connected"}
    response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
    return {"status": "error", "database": "unavailable"}