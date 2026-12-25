
from datetime import datetime, timezone

from typing import Literal

from pydantic import BaseModel, Field


class HistoryEvent(BaseModel):

    year: int = Field(ge=1, le=2100)

    title: str

    description: str

    region: Literal["global", "india"]

    category: str

    created_at: datetime = Field(
        default_factory=lambda:
        datetime.now(timezone.utc)
    )
