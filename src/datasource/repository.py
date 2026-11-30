from domain.models import DmCriterias, DmTour
from datasource.models import ORMCriterias, ORMTour, ORMHotel
from datasource.mapper import to_orm_criteria, to_dmn_tour
from sqlalchemy.orm import sessionmaker
from sqlalchemy import select

class Repository():
    def __init__(self, session_fabr: sessionmaker):
        self.session_fabr = session_fabr

    def save_criteria(self):
        pass

    def find_by_criteries(self, crit: DmCriterias) -> list[DmTour]:
        with self.session_fabr() as session:
            tours = session.scalars(select(ORMTour).where(ORMTour.arr_country == crit.arr_country,
                                                          ORMTour.price <= crit.price,
                                                          ORMTour.nights == crit.nights)).all()
                                                          #ORMTour.date_in == crit.date_in,
                                                          #ORMTour.p_amount == crit.p_amount)).all()
            return [to_dmn_tour(t) for t in tours]
        
    #def maybe need func to download tours into db.