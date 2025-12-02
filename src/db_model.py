from datetime import datetime
from typing import Optional

from sqlmodel import Field, SQLModel


class Location(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    coordinate_lat: float
    coordinate_lon: float
    landskap: str
    kommun: str
    town: Optional[str] = None
    adress: Optional[str] = None
    nominatim_adress: str


class Event_type(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str


class Actor(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    size: int


class Source(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    url: str
    journal: str
    date_published: datetime


class Claim(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    expression: str


class Event(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    date: datetime
    size: int

    # Relationships
    location_id: Optional[int] = Field(default=None, foreign_key="location.id")
    event_type_id: Optional[int] = Field(default=None, foreign_key="event_type.id")


# Association tables for many-to-many relationships
class EventActor(SQLModel, table=True):
    event_id: int = Field(default=None, foreign_key="event.id", primary_key=True)
    actor_id: int = Field(default=None, foreign_key="actor.id", primary_key=True)


class EventSource(SQLModel, table=True):
    event_id: int = Field(default=None, foreign_key="event.id", primary_key=True)
    source_id: int = Field(default=None, foreign_key="source.id", primary_key=True)


class EventClaim(SQLModel, table=True):
    event_id: int = Field(default=None, foreign_key="event.id", primary_key=True)
    claim_id: int = Field(default=None, foreign_key="claim.id", primary_key=True)
