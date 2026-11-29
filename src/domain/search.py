# Load from db all tours with country, price, city
# sort py price and rating and return top 5 
# give back

from domain.models import DmCriterias, DmTour
from datasource.repository import Repository

class SearchService():
    def __init__(self, repo: Repository):
        self.repo = repo

    def make_search(self, crit: DmCriterias) -> list[DmTour]:
        res = self.repo.find_by_criteries(crit)
        return res

    # def sort_tours(self, tours: list[DmTour]) -> list[DmTour]:
    #     pass