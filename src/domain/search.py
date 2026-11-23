# Load from db all tours with country, price, city
# sort py price and rating and return top 5 
# give back

from domain.models import Criterias, DmTour
class Search():
    def __init__(self, repo):
        self.repo = repo

    def find_by_criteries(self, crit: Criterias) -> DmTour:
        
        pass