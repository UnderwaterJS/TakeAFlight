# Load from db all tours with country, price, city
# sort py price and rating and return top 5 
# give back

from domain.models import DmCriterias, DmTour
from datasource.repository import Repository

class SearchService():
    def __init__(self, repo: Repository):
        self.repo = repo

    def find_by_criteries(self, crit: DmCriterias) -> dict:
        if crit.dep_town:
            t = self.repo.get_tours_by_town()
        elif crit.dep_country:
            t = self.repo.get_tours_by_country()
        res = self.sort_tours(t)
        return res

    def sort_tours(self, tours: DmTour) -> dict:
        #dict {int: list[DmTour]}
        pass