from datetime import datetime
from decimal import Decimal
from datasource.database import Base
from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column
from typing import Optional, Annotated

null_str = Annotated[Optional[str], mapped_column()]

class ORMHotel(Base):
    __tablename__ = "hotels"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    hotel_type: Mapped[Optional[str]]
    meal: Mapped[Optional[str]]
    operator: Mapped[Optional[str]]
    rating: Mapped[Optional[float]]
    distance_for_sea: Mapped[Optional[int]]
    age: Mapped[Optional[int]]

class ORMTour(Base):
    __tablename__ = "tours"

    id: Mapped[int] = mapped_column(primary_key=True)
    hotel: Mapped[ORMHotel]
    dep_country: Mapped[str]
    arr_country: Mapped[str]
    dep_town: Mapped[str]
    arr_town: Mapped[str]
    date_in: Mapped[datetime]
    date_out: Mapped[datetime]
    nights: Mapped[int]
    p_amount: Mapped[int]
    price: Mapped[float]

class ORMCriterias(Base):
    __tablename__ = "criterias"

    id: Mapped[int]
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

class User(Base):
    __tablename__ = "users"

    id: int
    criterias: ForeignKey(ORMCriterias.id)
    is_active: str