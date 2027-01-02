from enum import StrEnum
from uuid import UUID

from pydantic import AwareDatetime, BaseModel, ConfigDict, Field


class EventType(StrEnum):
    LOGIN = "login"
    VIDEO_VIEW = "video_view"
    LIKE = "like"
    COMMENT = "comment"
    UPLOAD = "upload"


class PlatformEvent(BaseModel):
    model_config = ConfigDict(extra="forbid")

    event_id: UUID
    user_id: str = Field(min_length=1)
    session_id: str = Field(min_length=1)
    event_type: EventType
    occurred_at: AwareDatetime
