from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

class Base(DeclarativeBase):
    pass

engine = create_engine("postgresql+psycopg2://underwater:12345@127.0.0.1:15432/flight_db")
SessionFabric = sessionmaker(engine, expire_on_commit=False)

def init_db():
    import datasource.models
    Base.metadata.create_all(engine)