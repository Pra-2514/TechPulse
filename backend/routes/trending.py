
from typing import Optional, Literal

from fastapi import APIRouter, Query, HTTPException
from pymongo.errors import PyMongoError

from services.trending_service import (
    get_trending_news
)


router = APIRouter(

    prefix="/api/news",

    tags=["Trending News"]
)


@router.get("/trending")
def trending_news(

    region: Optional[
        Literal["global", "india"]
    ] = None,

    category: Optional[str] = None,

    limit: int = Query(
        20,
        ge=1,
        le=100
    )

):

    try:

        return get_trending_news(

            region=region,

            category=category,

            limit=limit
        )

    except PyMongoError:

        raise HTTPException(
            status_code=503,
            detail="Database unavailable"
        )
