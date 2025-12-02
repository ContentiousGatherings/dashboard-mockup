import random
from datetime import datetime, timedelta
from typing import List, Optional

from sqlmodel import Session, create_engine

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

# Database setup
DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(DATABASE_URL, echo=True)

# Sample data for generating random values - Swedish labor movement (1820-1940)
EVENT_TYPES = [
    "Strejk",  # Strike
    "Fackföreningsmöte",  # Union meeting
    "Politisk manifestation",  # Political rally
    "Nykterhetsrörelse möte",  # Temperance movement meeting
    "Folkrörelsetårg",  # Popular movement march
    "Kvinnors rösträtt möte",  # Women's suffrage meeting
    "Arbetarkonferens",  # Workers' conference
    "Lockout",  # Lockout
    "Demonstration",  # Demonstration
    "Församlingsmöte",  # Parish meeting
    "Arbetarrörelse möte",  # Labor movement meeting
    "Politiskt möte",  # Political meeting
    "Arbetarfest",  # Workers' celebration/festival
]

ACTOR_NAMES = [
    "LO (Landsorganisationen)",  # Swedish Trade Union Confederation
    "SAP (Socialdemokratiska arbetarepartiet)",  # Social Democratic Party
    "Metall",  # Metalworkers' union
    "Kommunal",  # Municipal Workers' Union
    "Svenska Gruvindustriarbetareförbundet",  # Mining workers' union
    "Svenska Tobaksarbetareförbundet",  # Tobacco workers' union
    "Svenska Textilarbetareförbundet",  # Textile workers' union
    "Svenska Träindustriarbetareförbundet",  # Wood industry workers' union
    "Landsorganisationen i Sverige",  # National organization
    "Nykterhetsrörelsen",  # Temperance movement
    "Kvinnornas rösträtt",  # Women's suffrage
    "Frikyrkorörelsen",  # Free church movement
    "Vänsterpartiet Kommunisterna",  # Left Party Communists
    "Jordbruksarbetareförbundet",  # Agricultural workers' union
]

SOURCE_JOURNALS = [
    "Social-Demokraten",  # Social Democratic newspaper
    "Arbetet",  # Labor newspaper
    "Ny Tid",  # New Times
    "Folkets Röst",  # People's Voice
    "Stormklockan",  # The Storm Bell
    "Proletären",  # The Proletarian
    "Brand",  # Fire/Torch
    "Tiden",  # The Times (SAP theoretical journal)
    "Fackföreningsrörelsen",  # Trade Union Movement
    "Politiken",  # Politics
]

CLAIM_EXPRESSIONS = [
    "Åtta timmars arbetsdag!",  # Eight-hour workday!
    "Rösträtt för alla!",  # Suffrage for all!
    "Lika lön för lika arbete!",  # Equal pay for equal work!
    "Arbetarklassen måste organisera sig!",  # The working class must organize!
    "Ned med strejkbrytare!",  # Down with strikebreakers!
    "Solidaritet med de strejkande!",  # Solidarity with the strikers!
    "Bättre arbetsvillkor nu!",  # Better working conditions now!
    "Förbud mot barnarbete!",  # Ban child labor!
    "Socialism är framtiden!",  # Socialism is the future!
    "Kvinnors rättigheter är mänskliga rättigheter!",  # Women's rights are human rights!
    "Fred och demokrati!",  # Peace and democracy!
    "Kampen fortsätter!",  # The struggle continues!
]

# Location data as tuples (name, coordinate_lat, coordinate_lon, landskap, kommun, town, adress, nominatim_adress)
LOCATION_DATA = [
    (
        "Stockholm",
        59.3293,
        18.0686,
        "Stockholms län",
        "Stockholm",
        "Stockholm",
        "Sveavägen 100",
        "Sveavägen 100, Stockholm, Sweden",
    ),
    (
        "Uppsala",
        59.8586,
        17.6389,
        "Uppsala län",
        "Uppsala",
        "Uppsala",
        "Gustav Adolfs Torg 1",
        "Gustav Adolfs Torg 1, Uppsala, Sweden",
    ),
    (
        "Malmö",
        55.6051,
        13.0038,
        "Skåne län",
        "Malmö",
        "Malmö",
        "Kungsgatan 20",
        "Kungsgatan 20, Malmö, Sweden",
    ),
    (
        "Göteborg",
        57.7089,
        11.9746,
        "Västra Götalands län",
        "Göteborg",
        "Göteborg",
        "Drottninggatan 30",
        "Drottninggatan 30, Göteborg, Sweden",
    ),
    (
        "Lund",
        55.7083,
        13.1916,
        "Skåne län",
        "Lund",
        "Lund",
        "Smedjegatan 40",
        "Smedjegatan 40, Lund, Sweden",
    ),
    (
        "Visby",
        57.6328,
        18.2911,
        "Gotlands län",
        "Visby",
        "Visby",
        "Storgatan 50",
        "Storgatan 50, Visby, Sweden",
    ),
    (
        "Helsingborg",
        56.0450,
        12.7036,
        "Skåne län",
        "Helsingborg",
        "Helsingborg",
        "Norrgränd 60",
        "Norrgränd 60, Helsingborg, Sweden",
    ),
    (
        "Jönköping",
        57.7844,
        14.1619,
        "Jönköpings län",
        "Jönköping",
        "Jönköping",
        "Smedgatan 70",
        "Smedgatan 70, Jönköping, Sweden",
    ),
    (
        "Karlstad",
        59.3844,
        13.5020,
        "Westergötlands län",
        "Karlstad",
        "Karlstad",
        "Kyrkogatan 80",
        "Kyrkogatan 80, Karlstad, Sweden",
    ),
    (
        "Umeå",
        63.8273,
        20.2654,
        "Västerbottens län",
        "Umeå",
        "Umeå",
        "Storgatan 90",
        "Storgatan 90, Umeå, Sweden",
    ),
    # Smaller villages and historically significant labor movement locations
    (
        "Sundsvall",
        62.3908,
        17.3069,
        "Västernorrlands län",
        "Sundsvall",
        "Sundsvall",
        "Storgatan 15",
        "Storgatan 15, Sundsvall, Sweden",
    ),
    (
        "Norberg",
        60.0575,
        15.9192,
        "Västmanlands län",
        "Norberg",
        "Norberg",
        "Kyrkogatan 5",
        "Kyrkogatan 5, Norberg, Sweden",
    ),
    (
        "Kramfors",  # Near Ådalen
        62.9333,
        17.7833,
        "Västernorrlands län",
        "Kramfors",
        "Kramfors",
        "Torget 1",
        "Torget 1, Kramfors, Sweden",
    ),
    (
        "Sandviken",
        60.6167,
        16.7667,
        "Gävleborgs län",
        "Sandviken",
        "Sandviken",
        "Järnvägsgatan 10",
        "Järnvägsgatan 10, Sandviken, Sweden",
    ),
    (
        "Härnösand",
        62.6322,
        17.9378,
        "Västernorrlands län",
        "Härnösand",
        "Härnösand",
        "Stora Torget 3",
        "Stora Torget 3, Härnösand, Sweden",
    ),
    (
        "Söderhamn",
        61.3033,
        17.0658,
        "Gävleborgs län",
        "Söderhamn",
        "Söderhamn",
        "Oxtorgsgatan 12",
        "Oxtorgsgatan 12, Söderhamn, Sweden",
    ),
    (
        "Kiruna",
        67.8558,
        20.2253,
        "Norrbottens län",
        "Kiruna",
        "Kiruna",
        "Hjalmar Lundbohmsvägen 1",
        "Hjalmar Lundbohmsvägen 1, Kiruna, Sweden",
    ),
    (
        "Gällivare",
        67.1333,
        20.6500,
        "Norrbottens län",
        "Gällivare",
        "Gällivare",
        "Centrumgatan 5",
        "Centrumgatan 5, Gällivare, Sweden",
    ),
    (
        "Falun",
        60.6042,
        15.6262,
        "Dalarnas län",
        "Falun",
        "Falun",
        "Stora Torget 1",
        "Stora Torget 1, Falun, Sweden",
    ),
    (
        "Borlänge",
        60.4858,
        15.4361,
        "Dalarnas län",
        "Borlänge",
        "Borlänge",
        "Storgatan 20",
        "Storgatan 20, Borlänge, Sweden",
    ),
    (
        "Gävle",
        60.6749,
        17.1413,
        "Gävleborgs län",
        "Gävle",
        "Gävle",
        "Norra Skeppsbron 5",
        "Norra Skeppsbron 5, Gävle, Sweden",
    ),
    (
        "Örebro",
        59.2753,
        15.2134,
        "Örebro län",
        "Örebro",
        "Örebro",
        "Drottninggatan 1",
        "Drottninggatan 1, Örebro, Sweden",
    ),
    (
        "Norrköping",
        58.5877,
        16.1924,
        "Östergötlands län",
        "Norrköping",
        "Norrköping",
        "Drottninggatan 30",
        "Drottninggatan 30, Norrköping, Sweden",
    ),
    (
        "Linköping",
        58.4108,
        15.6214,
        "Östergötlands län",
        "Linköping",
        "Linköping",
        "Storgatan 35",
        "Storgatan 35, Linköping, Sweden",
    ),
    (
        "Västerås",
        59.6099,
        16.5448,
        "Västmanlands län",
        "Västerås",
        "Västerås",
        "Stora Torget 5",
        "Stora Torget 5, Västerås, Sweden",
    ),
    (
        "Eskilstuna",
        59.3667,
        16.5077,
        "Södermanlands län",
        "Eskilstuna",
        "Eskilstuna",
        "Kungsgatan 1",
        "Kungsgatan 1, Eskilstuna, Sweden",
    ),
    (
        "Skellefteå",
        64.7506,
        20.9525,
        "Västerbottens län",
        "Skellefteå",
        "Skellefteå",
        "Trädgårdsgatan 5",
        "Trädgårdsgatan 5, Skellefteå, Sweden",
    ),
    (
        "Borås",
        57.7210,
        12.9401,
        "Västra Götalands län",
        "Borås",
        "Borås",
        "Stora Torget 1",
        "Stora Torget 1, Borås, Sweden",
    ),
    (
        "Trollhättan",
        58.2836,
        12.2886,
        "Västra Götalands län",
        "Trollhättan",
        "Trollhättan",
        "Kungsgatan 15",
        "Kungsgatan 15, Trollhättan, Sweden",
    ),
    (
        "Ludvika",
        60.1497,
        15.1881,
        "Dalarnas län",
        "Ludvika",
        "Ludvika",
        "Carlavägen 24",
        "Carlavägen 24, Ludvika, Sweden",
    ),
]


def get_weighted_year():
    """
    Generate a year between 1820-1940 with weighted distribution:
    - Starts low (~10 events) in 1820
    - Peak around 1880
    - Peak around 1910
    - Subsides toward 1940
    """
    # Define probability weights for each decade
    # Years 1820-1940 = 120 years
    decade_weights = {
        1820: 1,  # Very low start
        1830: 2,
        1840: 3,
        1850: 5,
        1860: 8,
        1870: 12,
        1880: 20,  # First peak
        1890: 15,
        1900: 18,
        1910: 22,  # Second peak (highest)
        1920: 16,
        1930: 10,
        1940: 5,  # Subsiding
    }

    # Create weighted list of decades
    weighted_decades = []
    for decade, weight in decade_weights.items():
        weighted_decades.extend([decade] * weight)

    # Select a decade, then add random years within that decade
    decade = random.choice(weighted_decades)
    year = decade + random.randint(0, 9)

    # Ensure we don't exceed 1940
    if year > 1940:
        year = 1940

    return year


def create_tables():
    """Create all database tables"""
    from db_model import SQLModel

    SQLModel.metadata.create_all(engine)


def seed_event_types() -> List[Event_type]:
    """Seed event types from the EVENT_TYPES list"""
    event_types = []
    for event_type_name in EVENT_TYPES:
        event_type = Event_type(name=event_type_name)
        event_types.append(event_type)

    return event_types


def seed_actors() -> List[Actor]:
    """Seed actors with random names and sizes"""
    actors = []
    for i in range(1, 201):  # Generate 200 actors
        actor = Actor(
            name=random.choice(ACTOR_NAMES) + f" {i}", size=random.randint(10, 10000)
        )
        actors.append(actor)

    return actors


def seed_sources() -> List[Source]:
    """Seed sources with random URLs, journals, and publication dates"""
    sources = []
    for i in range(1, 501):  # Generate 500 sources
        # Create a date between 1820-1940
        year = get_weighted_year()
        month = random.randint(1, 12)
        day = random.randint(1, 28)  # Use 28 to avoid invalid dates
        date_published = datetime(year, month, day)

        source = Source(
            url=f"https://example.com/source_{i}.html",
            journal=random.choice(SOURCE_JOURNALS),
            date_published=date_published,
        )
        sources.append(source)

    return sources


def seed_claims() -> List[Claim]:
    """Seed claims with random expressions"""
    claims = []
    for i in range(1, 301):  # Generate 300 claims
        claim = Claim(expression=random.choice(CLAIM_EXPRESSIONS) + f" {i}")
        claims.append(claim)

    return claims


def seed_locations() -> List[Location]:
    """Seed locations with data from LOCATION_DATA tuple list"""
    locations = []
    for location_data in LOCATION_DATA:
        (
            name,
            coordinate_lat,
            coordinate_lon,
            landskap,
            kommun,
            town,
            adress,
            nominatim_adress,
        ) = location_data
        location = Location(
            name=name,
            coordinate_lat=coordinate_lat,
            coordinate_lon=coordinate_lon,
            landskap=landskap,
            kommun=kommun,
            town=town,
            adress=adress,
            nominatim_adress=nominatim_adress,
        )
        locations.append(location)
    return locations


def seed_events(event_types: List[Event_type], sources: List[Source]) -> List[Event]:
    """Seed events with random dates, sizes, and relationships"""
    events = []
    for i in range(1, 2001):  # Generate 2000 events
        # Generate date between 1820-1940 with weighted distribution
        year = get_weighted_year()
        month = random.randint(1, 12)
        day = random.randint(1, 28)  # Use 28 to avoid invalid dates
        date = datetime(year, month, day)

        # Create event with random size and event_type
        event = Event(
            date=date,
            size=random.randint(10, 5000),
            event_type_id=random.choice(event_types).id,
        )
        events.append(event)

    return events


def create_relationships(
    events: List[Event], actors: List[Actor], sources: List[Source], claims: List[Claim]
):
    """Create many-to-many relationships with appropriate distributions"""

    # Create EventActor relationships (1-5 actors per event, with power law distribution)
    for event in events:
        # Most events have 1-3 actors, some have more (power law)
        num_actors = random.choices(
            [1, 2, 3, 4, 5, 6, 7], weights=[0.3, 0.25, 0.2, 0.1, 0.08, 0.05, 0.02]
        )[0]

        # Ensure we don't exceed available actors
        num_actors = min(num_actors, len(actors))

        selected_actors = random.sample(actors, num_actors)
        for actor in selected_actors:
            event_actor = EventActor(event_id=event.id, actor_id=actor.id)
            # Note: We'll insert these into the database separately

    # Create EventSource relationships (1-5 sources per event, with power law distribution)
    for event in events:
        # Most events have 1-2 sources, some have more (power law)
        num_sources = random.choices(
            [1, 2, 3, 4, 5, 6], weights=[0.4, 0.3, 0.15, 0.08, 0.05, 0.02]
        )[0]

        # Ensure we don't exceed available sources
        num_sources = min(num_sources, len(sources))

        selected_sources = random.sample(sources, num_sources)
        for source in selected_sources:
            event_source = EventSource(event_id=event.id, source_id=source.id)
            # Note: We'll insert these into the database separately

    # Create EventClaim relationships (1-3 claims per event)
    for event in events:
        num_claims = random.randint(1, 3)
        # Ensure we don't exceed available claims
        num_claims = min(num_claims, len(claims))

        selected_claims = random.sample(claims, num_claims)
        for claim in selected_claims:
            event_claim = EventClaim(event_id=event.id, claim_id=claim.id)
            # Note: We'll insert these into the database separately


def main():
    """Main function to seed the database"""
    print("Creating tables...")
    create_tables()

    # First, seed and commit event_types and locations since events depend on their IDs
    with Session(engine) as session:
        print("Seeding event types...")
        event_types = seed_event_types()
        session.add_all(event_types)

        print("Seeding locations...")
        locations = seed_locations()
        session.add_all(locations)

        print("Seeding actors...")
        actors = seed_actors()
        session.add_all(actors)

        print("Seeding sources...")
        sources = seed_sources()
        session.add_all(sources)

        print("Seeding claims...")
        claims = seed_claims()
        session.add_all(claims)

        # Commit these first so they get IDs
        print("Committing base data...")
        session.commit()

        # Refresh to ensure we have IDs
        for et in event_types:
            session.refresh(et)
        for loc in locations:
            session.refresh(loc)

        print("Seeding events...")
        events = seed_events(event_types, sources)
        session.add_all(events)

        print("Committing events...")
        session.commit()

        # Refresh events to get their IDs
        for event in events:
            session.refresh(event)

        print("Creating event-location relationships...")
        # Assign locations to events
        for i, event in enumerate(events):
            # Assign a location to each event (10% of events get no location)
            if random.random() > 0.1:
                selected_location = random.choice(locations)
                event.location_id = selected_location.id

        session.commit()

        print("Creating relationships in database...")
        # Create event-actor relationships
        for i, event in enumerate(events):
            num_actors = random.choices(
                [1, 2, 3, 4, 5, 6, 7], weights=[0.3, 0.25, 0.2, 0.1, 0.08, 0.05, 0.02]
            )[0]
            num_actors = min(num_actors, len(actors))

            selected_actors = random.sample(actors, num_actors)
            for actor in selected_actors:
                event_actor = EventActor(event_id=event.id, actor_id=actor.id)
                session.add(event_actor)

        # Create event-source relationships
        for i, event in enumerate(events):
            num_sources = random.choices(
                [1, 2, 3, 4, 5, 6], weights=[0.4, 0.3, 0.15, 0.08, 0.05, 0.02]
            )[0]
            num_sources = min(num_sources, len(sources))

            selected_sources = random.sample(sources, num_sources)
            for source in selected_sources:
                event_source = EventSource(event_id=event.id, source_id=source.id)
                session.add(event_source)

        # Create event-claim relationships
        for i, event in enumerate(events):
            num_claims = random.randint(1, 3)
            num_claims = min(num_claims, len(claims))

            selected_claims = random.sample(claims, num_claims)
            for claim in selected_claims:
                event_claim = EventClaim(event_id=event.id, claim_id=claim.id)
                session.add(event_claim)

        session.commit()

    print("Database seeding completed successfully!")


if __name__ == "__main__":
    main()
