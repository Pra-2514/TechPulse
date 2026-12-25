
from datetime import datetime, timezone

from typing import Literal, Optional

from pydantic import BaseModel, Field


class VideoArticle(BaseModel):

    video_id: str

    title: str

    description: str = ""

    source: str

    category: str = "technology"

    region: Literal["global", "india"]

    thumbnail_url: str

    video_url: str

    published_at: Optional[datetime] = None

    fetched_at: datetime = Field(
        default_factory=lambda:
        datetime.now(timezone.utc)
    )
