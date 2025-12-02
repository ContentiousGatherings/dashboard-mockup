from datetime import datetime

import pytest
from sqlmodel import Session, SQLModel, create_engine, select

from db_model import Actor, Claim, Event, Event_type, Location, Source


@pytest.fixture(scope="session")
def engine():
    # Create an in-memory SQLite database for testing
    engine = create_engine("sqlite:///:memory:", echo=True)

    # Create all tables
    # Note: In a real application, you would use:
    # from model import SQLModel
    SQLModel.metadata.create_all(engine)

    print("SQLModel classes have been successfully created and imported.")
    print("The model structure is ready for use with SQLite database.")

    return engine


@pytest.mark.parametrize("table", [Event, Location, Event_type, Actor, Source, Claim])
def test_tables_exist(engine, table):
    with Session(engine) as session:
        hits = session.exec(select(table)).all()
        assert len(hits) == 0
