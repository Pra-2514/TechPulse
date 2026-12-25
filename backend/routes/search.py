
from typing import Optional, Literal

from fastapi import (
    APIRouter,
    Query,
    HTTPException
)

from pymongo.errors import PyMongoError

from services.search_service import (
    search_news,
    get_available_categories,
    get_available_sources
)


router = APIRouter(

    prefix="/api",

    tags=["Search and Filters"]
)


@router.get("/search")
def search_articles(

    keyword: Optional[str] = Query(
        None,
        max_length=200
    ),

    region: Optional[
        Literal["global", "india"]
    ] = None,

    category: Optional[str] = None,

    source: Optional[str] = None,

    days: Optional[int] = Query(
        None,
        ge=1,
        le=365
    ),

    sort_by: Literal[
        "latest",
        "oldest",
        "relevance"
    ] = "latest",

    page: int = Query(
        1,
        ge=1
    ),

    limit: int = Query(
        20,
        ge=1,
        le=100
    )

):

    try:

        return search_news(

            keyword=keyword,

            region=region,

            category=category,

            source=source,

            days=days,

            sort_by=sort_by,

            page=page,

            limit=limit
        )

    except PyMongoError as error:

        print(f"Search error: {error}")

        raise HTTPException(
            status_code=503,
            detail="News search unavailable"
        )


@router.get("/categories")
def available_categories(

    region: Optional[
        Literal["global", "india"]
    ] = None

):

    try:

        categories = get_available_categories(
            region
        )

        return {
            "total": len(categories),
            "categories": categories
        }

    except PyMongoError:

        raise HTTPException(
            status_code=503,
            detail="Database unavailable"
        )


@router.get("/sources")
def available_sources(

    region: Optional[
        Literal["global", "india"]
    ] = None

):

    try:

        sources = get_available_sources(
            region
        )

        return {
            "total": len(sources),
            "sources": sources
        }

    except PyMongoError:

        raise HTTPException(
            status_code=503,
            detail="Database unavailable"
        )
