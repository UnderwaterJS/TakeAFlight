from dataclasses import dataclass
from datetime import datetime

@dataclass
class DmHotel():
    id: int
    type: str | None
    meal: str | None
    operator: str | None
    rating: float | None
    distance_for_sea: int | None
    age: int | None

@dataclass
class DmTour():
    id: int
    hotel: DmHotel
    dep_country: str
    arr_country: str
    dep_town: str
    arr_town: str
    date_in: datetime
    date_out: datetime
    nights: int
    p_amount: int
    price: float

@dataclass
class DmCriterias():
    id: int
    dep_country: str | None
    arr_country: str | None
    dep_town: str | None
    arr_town: str | None
    date_in: datetime | None
    date_out: datetime | None
    nights: int | None
    p_amount: int | None
    price: float | None
    hotel_rate: float | None #???????????
    meal: str | None
    status: str | None