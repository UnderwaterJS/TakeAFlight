from pydantic import BaseModel
from datetime import date

class WCriterias(BaseModel):
    id: int
    dep_country: str | None
    arr_country: str | None
    dep_town: str | None
    arr_town: str | None
    date_in: date | None
    date_out: date | None
    nights: int | None
    p_amount: int | None
    price: float
    hotel_rate: float | None #???????????
    meal: str | None
    status: str | None