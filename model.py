class Event:
    date: datetime  # Swedish timezone
    present: List[Actor]  # list of present actors
    size: int  # The number of people in the event

    sources: List[Source]  # References to the sources of the event

    location: Location  # location of the event

    type: Event_type  # The type of the event, limited categories

    claim: List[Claim]  # The claims present at the event


class Actor:  # represents a grp, organisation or individual
    name: str
    size: int  # number of people in the actor


class Source:
    url: str  # Url the image of the source
    journal: str  # limited possibilities
    date_published: datetime  # date when the newspaper was published


class Location:
    name: str  # short name from source
    coordinate: Tuple[float, float]  # coordinates for geocoding
    landskap: str  # the 'landskap' ~= region, of the location (used for mapping and filtering)
    kommun: str  # (municipality) the next level below landskap
    town: str | None  # town/city/village within the municipality
    adress: str | None  # as small as we are likely able to go
    nominatim_adress: str  # full adress taken from nominatim


class Event_type:
    name: str  # limited possibilities, but not few


class claim:
    expression: str  # the claim of the protest event
