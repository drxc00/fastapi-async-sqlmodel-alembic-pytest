from sqlmodel import SQLModel, Field, text
from uuid import UUID, uuid4
from typing import Optional
from datetime import datetime, timezone
from sqlalchemy import Column, TIMESTAMP

class SongBase(SQLModel):
    title: str
    artist: str
    album: str
    release_year: int
    genre: str
    duration_seconds: int

class Song(SongBase, table=True):
    id: Optional[UUID] = Field(primary_key=True, default_factory=uuid4)
    created_at: datetime = Field(default_factory=lambda: datetime.now(
        timezone.utc), sa_column=Column(TIMESTAMP(timezone=True), server_default=text("CURRENT_TIMESTAMP")))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(
        timezone.utc), sa_column=Column(TIMESTAMP(timezone=True), server_default=text("CURRENT_TIMESTAMP")))

class SongCreate(SongBase):
    pass
