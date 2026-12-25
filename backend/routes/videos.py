
from typing import Optional, Literal

from fastapi import (
    APIRouter,
    Query,
    HTTPException
)

from pymongo.errors import PyMongoError

from database import check_database_connection

from services.video_service import (
    fetch_all_videos,
    get_videos
)


# ==========================================
# Video API Router
# ==========================================

router = APIRouter(
    prefix="/api/videos",
    tags=["Technology Videos"]
)


# ==========================================
# Fetch Technology Videos
# ==========================================

@router.post("/fetch")
def fetch_videos():

    if not check_database_connection():

        raise HTTPException(
            status_code=503,
            detail="MongoDB database unavailable"
        )

    try:

        return fetch_all_videos()

    except PyMongoError:

        raise HTTPException(
            status_code=503,
            detail="Unable to store technology videos"
        )


# ==========================================
# Retrieve Latest Technology Videos
# ==========================================

@router.get("/latest")
def latest_videos(

    region: Optional[
        Literal["global", "india"]
    ] = None,

    category: Optional[str] = None,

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

        return get_videos(
            region=region,
            category=category,
            page=page,
            limit=limit
        )

    except PyMongoError:

        raise HTTPException(
            status_code=503,
            detail="Video database unavailable"
        )
