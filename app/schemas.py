from pydantic import BaseModel, Field

from enum import Enum

from datetime import datetime, timezone

from uuid import UUID, uuid4


class TimeStamp(BaseModel):
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )
    updated_at: datetime | None = None


class TaskStatus(str, Enum):
    COMPLETED = "COMPLETED"
    PENDING = "PENDING"


class Task(TimeStamp):
    id: UUID = Field(default_factory=uuid4)
    description: str = Field(min_length=1)
    status: TaskStatus = TaskStatus.PENDING


class TaskUpdate(BaseModel):
    description: str | None = Field(default=None, min_length=1)
    status: TaskStatus | None = None