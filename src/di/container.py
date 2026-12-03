from datasource.database import init_db, SessionFabric
from datasource.repository import Repository
from domain.search import SearchService
from web.controller import Controller

class Container():
    def __init__(self):
        self.repo = Repository(SessionFabric)
        self.ss = SearchService(self.repo)
        self.clr = Controller(self.ss)
