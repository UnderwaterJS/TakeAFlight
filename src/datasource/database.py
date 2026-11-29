from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase

class Base(DeclarativeBase):
    pass

engine = create_engine("postgresql+psycopg://user:pass@localhost/db")

Base.metadata.create_all(engine)