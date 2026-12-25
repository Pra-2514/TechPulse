
from typing import Optional, Literal

from fastapi import (
    APIRouter,
    Query,
    HTTPException
)

from pymongo.errors import PyMongoError

from services.history_service import (
    seed_history,
    get_history,
    get_history_categories,
    get_history_years
)


# ==========================================
# Technology History Router
# ==========================================

router = APIRouter(
    prefix="/api/history",
    tags=["Technology History"]
)


# ==========================================
# Seed Technology History Database
# ==========================================

@router.post("/seed")
def seed_history_database():

    try:

        return seed_history()

    except PyMongoError:

        raise HTTPException(
            status_code=503,
            detail="Unable to seed history database"
        )


# ==========================================
# Retrieve Technology History Events
# ==========================================

@router.get("/events")
def history_events(

    region: Optional[
        Literal["global", "india"]
    ] = None,

    category: Optional[str] = None,

    year: Optional[int] = Query(
        None,
        ge=1,
        le=2100
    ),

    decade: Optional[int] = Query(
        None,
        ge=0,
        le=2100
    ),

    keyword: Optional[str] = Query(
        None,
        max_length=100
    ),

    sort: Literal[
        "asc", "desc"
    ] = "asc",

    page: int = Query(
        1,
        ge=1
    ),

    limit: int = Query(
        50,
        ge=1,
        le=100
    )

):

    try:

        return get_history(

            region=region,

            category=category,

            year=year,

            decade=decade,

            keyword=keyword,

            sort=sort,

            page=page,

            limit=limit

        )

    except PyMongoError:

        raise HTTPException(
            status_code=503,
            detail="History database unavailable"
        )


# ==========================================
# Retrieve History Categories
# ==========================================

@router.get("/categories")
def history_categories():

    try:

        return get_history_categories()

    except PyMongoError:

        raise HTTPException(
            status_code=503,
            detail="Unable to retrieve history categories"
        )


# ==========================================
# Retrieve Available Years and Decades
# ==========================================

@router.get("/years")
def history_years():

    try:

        return get_history_years()

    except PyMongoError:

        raise HTTPException(
            status_code=503,
            detail="Unable to retrieve history years"
        )
