from dataclasses import dataclass
from datetime import datetime
import uuid

@dataclass
class DmHotel():
    id: int
    type: str
    meal: str
    operator: str
    rating: float
    distance_for_sea: int
    age: int
    rooms: int

@dataclass
class DmTour():
    id: int
    hotel: DmHotel
    dep_country: str
    arr_country: str
    date: datetime
    nights: int
    p_amount: int
    price: float

@dataclass
class Criterias():
    id: uuid.UUID
    dep_country: str 
    arr_country: str
    date: datetime
    nights: int
    p_amount: int
    price: float