
from datetime import date

from typing import Optional, Literal

from fastapi import (
    APIRouter,
    Query,
    HTTPException
)

from pymongo.errors import PyMongoError

from services.archive_service import (
    get_archived_news,
    get_archive_years,
    get_archive_stats
)


router = APIRouter(

    prefix="/api/archive",

    tags=["News Archive"]
)


# ==========================================
# Retrieve Archived News
# ==========================================

@router.get("/news")
def archive_news(

    region: Optional[
        Literal["global", "india"]
    ] = None,

    category: Optional[str] = None,

    year: Optional[int] = Query(
        None, ge=1900, le=2100
    ),

    month: Optional[int] = Query(
        None, ge=1, le=12
    ),

    start_date: Optional[date] = None,

    end_date: Optional[date] = None,

    keyword: Optional[str] = Query(
        None, max_length=100
    ),

    sort: Literal[
        "latest", "oldest"
    ] = "latest",

    page: int = Query(
        1, ge=1
    ),

    limit: int = Query(
        20, ge=1, le=100
    )
):

    if month is not None and year is None:

        raise HTTPException(
            status_code=400,
            detail="Select a year before selecting a month"
        )

    if start_date and end_date:

        if start_date > end_date:

            raise HTTPException(
                status_code=400,
                detail="Start date must not exceed end date"
            )

    if end_date == date.max:

        raise HTTPException(
            status_code=400,
            detail="End date is outside the supported range"
        )

    try:

        return get_archived_news(

            region=region,

            category=category,

            year=year,

            month=month,

            start_date=start_date,

            end_date=end_date,

            keyword=keyword,

            sort=sort,

            page=page,

            limit=limit
        )

    except PyMongoError:

        raise HTTPException(
            status_code=503,
            detail="News archive database unavailable"
        )


# ==========================================
# Available Archive Years
# ==========================================

@router.get("/years")
def archive_years():

    try:

        return get_archive_years()

    except PyMongoError:

        raise HTTPException(
            status_code=503,
            detail="Unable to retrieve archive years"
        )


# ==========================================
# Archive Statistics
# ==========================================

@router.get("/stats")
def archive_statistics():

    try:

        return get_archive_stats()

    except PyMongoError:

        raise HTTPException(
            status_code=503,
            detail="Unable to retrieve archive statistics"
        )
