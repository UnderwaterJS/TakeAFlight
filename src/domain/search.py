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

    def sort_tours(self, tours: list[DmTour]) -> list[DmTour]:
        n = len(tours)
        if n <= 5:
            return tours
        copy = tours
        res = []
        while len(res) < 5:
            min = copy[0].price
            l = 0
            for i in range(len(copy)):
                if tours[i].price < min:
                    min = tours[i].price
                    l = i
            res.append(copy[l])
            del copy[l]
        return res