from datetime import datetime

import pytest
from sqlmodel import Session, SQLModel, create_engine, select

from db_model import (
    Actor,
    Claim,
    Event,
    Event_type,
    EventActor,
    EventClaim,
    EventSource,
    Location,
    Source,
)


@pytest.fixture(scope="session")
def engine():
    # Create an in-memory SQLite database for testing
    engine = create_engine("sqlite:///:memory:", echo=True)

    # Create all tables
    SQLModel.metadata.create_all(engine)

    return engine


def test_create_location(engine):
    with Session(engine) as session:
        location = Location(
            name="Test Location",
            coordinate_lat=59.3293,
            coordinate_lon=18.0686,
            landskap="Stockholm",
            kommun="Stockholm",
            nominatim_adress="Test Address",
        )
        session.add(location)
        session.commit()
        assert len(session.exec(select(Location)).all()) == 1


def test_create_event_type(engine):
    with Session(engine) as session:
        event_type = Event_type(name="Test Event Type")
        session.add(event_type)
        session.commit()
        assert len(session.exec(select(Location)).all()) == 1


def test_create_actor(engine):
    with Session(engine) as session:
        actor = Actor(name="Test Actor", size=10)
        session.add(actor)
        session.commit()
        assert len(session.exec(select(Location)).all()) == 1


def test_create_source(engine):
    with Session(engine) as session:
        source = Source(
            url="https://example.com",
            journal="Test Journal",
            date_published=datetime.now(),
        )
        session.add(source)
        session.commit()
        assert len(session.exec(select(Location)).all()) == 1


def test_create_claim(engine):
    with Session(engine) as session:
        claim = Claim(expression="Test claim expression")
        session.add(claim)
        session.commit()
        assert len(session.exec(select(Location)).all()) == 1


def test_create_event(engine):
    with Session(engine) as session:
        event = Event(date=datetime.now(), size=5)
        session.add(event)
        session.commit()
        assert len(session.exec(select(Event)).all()) == 1


def test_create_event_actor(engine):
    with Session(engine) as session:
        event_actor = EventActor(event_id=1, actor_id=1)
        session.add(event_actor)
        session.commit()
        assert len(session.exec(select(EventActor)).all()) == 1


def test_create_event_source(engine):
    with Session(engine) as session:
        event_source = EventSource(event_id=1, source_id=1)
        session.add(event_source)
        session.commit()
        assert len(session.exec(select(EventSource)).all()) == 1


def test_create_event_claim(engine):
    with Session(engine) as session:
        event_claim = EventClaim(event_id=1, claim_id=1)
        session.add(event_claim)
        session.commit()
        assert len(session.exec(select(EventClaim)).all()) == 1
