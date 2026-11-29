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

    def get_tours_by_country(self, c: str) -> list[DmTour]:
        with self.session_fabr() as session:
            tours = session.get(ORMCriterias, c)
        return [to_dmn_tour(t) for t in tours]

    def find_by_criteries(self, crit: DmCriterias) -> list[DmTour]:
        t = self.get_tours_by_country(crit.arr_country)
        with self.session_fabr() as session:
            tours = session.execute(select(ORMTour).where(ORMTour.price <= crit.price,
                                                  ORMTour.nights == crit.nights,
                                                  ORMTour.date_in == crit.date_in,
                                                  ORMTour.p_amount == crit.p_amount))
        return [to_dmn_tour(t) for t in tours]
        
    def get_tours_by_town(self):
        pass
        #there maybe need use session.select()
        
    #def maybe need func to download tours into db.