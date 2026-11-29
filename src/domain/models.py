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
    dep_country: str 
    arr_country: str
    dep_town: str
    arr_town: str
    date_in: datetime
    date_out: datetime
    nights: int
    p_amount: int
    price: float
    hotel_rate: float
    meal: str
    status: str