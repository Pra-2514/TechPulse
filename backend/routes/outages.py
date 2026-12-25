
from typing import Optional

from fastapi import (
    APIRouter,
    Query,
    HTTPException
)

from pymongo.errors import PyMongoError

from services.outage_service import (
    fetch_all_outages,
    get_outages,
    get_active_outages,
    get_status_sources
)


router = APIRouter(
    prefix="/api/outages",
    tags=["Official Technical Outages"]
)


@router.post("/fetch")
def fetch_outages():

    try:
        return fetch_all_outages()

    except PyMongoError:
        raise HTTPException(
            status_code=503,
            detail="Database unavailable"
        )


@router.get("/latest")
def latest_outages(
    company: Optional[str] = None,
    status: Optional[str] = None,
    days: int = Query(7, ge=1, le=365),
    page: int = Query(1, ge=1),
    limit: int = Query(20, ge=1, le=100)
):

    try:
        return get_outages(
            company=company,
            status=status,
            days=days,
            page=page,
            limit=limit
        )

    except PyMongoError:
        raise HTTPException(
            status_code=503,
            detail="Database unavailable"
        )


@router.get("/active")
def active_outages():

    try:
        return get_active_outages()

    except PyMongoError:
        raise HTTPException(
            status_code=503,
            detail="Database unavailable"
        )


@router.get("/sources")
def outage_sources():

    return get_status_sources()
