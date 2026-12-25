
from fastapi import APIRouter, Query, HTTPException
from pymongo.errors import PyMongoError

from services.analytics_service import (
    get_dashboard_analytics,
    get_category_analytics,
    get_source_analytics,
    get_daily_analytics
)


router = APIRouter(

    prefix="/api/analytics",

    tags=["News Analytics"]
)


@router.get("/dashboard")
def dashboard():

    try:
        return get_dashboard_analytics()

    except PyMongoError:

        raise HTTPException(
            status_code=503,
            detail="Database unavailable"
        )


@router.get("/categories")
def category_analytics():

    try:

        return {
            "categories": get_category_analytics()
        }

    except PyMongoError:

        raise HTTPException(
            status_code=503,
            detail="Database unavailable"
        )


@router.get("/sources")
def source_analytics():

    try:

        return {
            "sources": get_source_analytics()
        }

    except PyMongoError:

        raise HTTPException(
            status_code=503,
            detail="Database unavailable"
        )


@router.get("/daily")
def daily_analytics(

    days: int = Query(
        7,
        ge=1,
        le=90
    )

):

    try:

        return {
            "days": days,
            "data": get_daily_analytics(days)
        }

    except PyMongoError:

        raise HTTPException(
            status_code=503,
            detail="Database unavailable"
        )
