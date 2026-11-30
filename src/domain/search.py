# Load from db all tours with country, price, city
# sort py price and rating and return top 5 
# give back

from domain.models import DmCriterias, DmTour
from datasource.repository import Repository

class SearchService():
    def __init__(self, repo: Repository):
        self.repo = repo

    def make_search(self, crit: DmCriterias) -> list[DmTour]:
        t = self.repo.find_by_criteries(crit)
        res = self.sort_tours(t, crit)
        return res

    def sort_tours(self, tours: list[DmTour], crit: DmCriterias) -> list[DmTour]:
        res = [t for t in tours if (crit.price - 30000) <= t.price < crit.price]
        res.sort(key=lambda t: t.price)
        return res[:5]