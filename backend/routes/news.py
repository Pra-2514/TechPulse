
from typing import Optional, Literal

from fastapi import (
    APIRouter,
    Query,
    HTTPException
)

from pymongo.errors import PyMongoError

from database import check_database_connection

from services.news_service import (

    fetch_all_news,

    get_news,

    get_software_news,

    get_company_news,

    get_outage_news,

    get_official_news,

    get_companies

)


router = APIRouter(

    prefix="/api/news",

    tags=["Technology News"]

)


# ==========================================
# Collect News
# ==========================================

@router.post("/fetch")
def fetch_news():

    if not check_database_connection():

        raise HTTPException(

            status_code=503,

            detail="MongoDB unavailable"

        )

    return fetch_all_news()


# ==========================================
# Latest News
# ==========================================

@router.get("/latest")
def latest_news(

    category: Optional[str] = None,

    company: Optional[str] = None,

    region: Optional[
        Literal["global", "india"]
    ] = None,

    days: Optional[int] = Query(
        None, ge=1, le=365
    ),

    sort_by: Literal[
        "latest", "oldest", "priority"
    ] = "latest",

    page: int = Query(1, ge=1),

    limit: int = Query(20, ge=1, le=100)

):

    try:

        return get_news(

            category=category,

            company=company,

            region=region,

            days=days,

            sort_by=sort_by,

            page=page,

            limit=limit

        )

    except PyMongoError:

        raise HTTPException(

            status_code=503,

            detail="News database unavailable"

        )


# ==========================================
# Global News
# ==========================================

@router.get("/global")
def global_news(

    category: Optional[str] = None,

    page: int = Query(1, ge=1),

    limit: int = Query(20, ge=1, le=100)

):

    return get_news(

        region="global",

        category=category,

        page=page,

        limit=limit

    )


# ==========================================
# Indian News
# ==========================================

@router.get("/india")
def india_news(

    category: Optional[str] = None,

    page: int = Query(1, ge=1),

    limit: int = Query(20, ge=1, le=100)

):

    return get_news(

        region="india",

        category=category,

        page=page,

        limit=limit

    )


# ==========================================
# Software Engineering News
# ==========================================

@router.get("/software")
def software_news(

    region: Optional[
        Literal["global", "india"]
    ] = None,

    days: int = Query(7, ge=1, le=30),

    page: int = Query(1, ge=1),

    limit: int = Query(20, ge=1, le=100)

):

    return get_software_news(

        region=region,

        days=days,

        page=page,

        limit=limit

    )


# ==========================================
# Company News
# ==========================================

@router.get("/company/{company}")
def company_news(

    company: str,

    days: int = Query(7, ge=1, le=365),

    page: int = Query(1, ge=1),

    limit: int = Query(20, ge=1, le=100)

):

    return get_company_news(

        company=company,

        days=days,

        page=page,

        limit=limit

    )


# ==========================================
# Available Companies
# ==========================================

@router.get("/companies")
def available_companies():

    return get_companies()


# ==========================================
# Technical Outage News
# ==========================================

@router.get("/outages")
def outage_news(

    days: int = Query(7, ge=1, le=30),

    page: int = Query(1, ge=1),

    limit: int = Query(20, ge=1, le=100)

):

    return get_outage_news(

        days=days,

        page=page,

        limit=limit

    )


# ==========================================
# Official Company News
# ==========================================

@router.get("/official")
def official_news(

    days: int = Query(7, ge=1, le=30),

    page: int = Query(1, ge=1),

    limit: int = Query(20, ge=1, le=100)

):

    return get_official_news(

        days=days,

        page=page,

        limit=limit

    )


# ==========================================
# Latest 24 Hours
# ==========================================

@router.get("/latest-24h")
def latest_24_hours(

    page: int = Query(1, ge=1),

    limit: int = Query(20, ge=1, le=100)

):

    return get_news(

        days=1,

        sort_by="latest",

        page=page,

        limit=limit

    )
