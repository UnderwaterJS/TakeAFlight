from datetime import datetime
from datasource.database import Base
from sqlalchemy import ForeignKey, BigInteger
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import Optional, Annotated, List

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
    hotel_id: Mapped[int] = mapped_column(ForeignKey("hotels.id"))
    dep_country: Mapped[str]
    arr_country: Mapped[str]
    dep_town: Mapped[str]
    arr_town: Mapped[str]   
    date_in: Mapped[datetime]
    date_out: Mapped[datetime]
    nights: Mapped[int]
    p_amount: Mapped[int]
    price: Mapped[float]

    hotel: Mapped["ORMHotel"] = relationship("ORMHotel")

class ORMCriterias(Base):
    __tablename__ = "criterias"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    dep_country: Mapped[Optional[str]]
    arr_country: Mapped[Optional[str]]
    dep_town: Mapped[Optional[str]]
    arr_town: Mapped[Optional[str]]
    date_in: Mapped[Optional[datetime]]
    date_out: Mapped[Optional[datetime]]
    nights: Mapped[Optional[int]]
    p_amount: Mapped[Optional[int]]
    price: Mapped[Optional[float]]
    hotel_rate: Mapped[Optional[float]]
    meal: Mapped[Optional[str]]
    status: Mapped[Optional[str]]

    user: Mapped["ORMUser"] = relationship(back_populates="criterias")

class ORMUser(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True) # Telegram ID
    is_active: Mapped[bool] = mapped_column(default=True)
    criterias: Mapped[List["ORMCriterias"]] = relationship(back_populates="user")
