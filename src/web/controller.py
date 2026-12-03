from web.mapper import to_dmn_crits, to_web_tour
from domain.search import SearchService

class Controller():
    def __init__(self, logic: SearchService):
        self.logic = logic
        
    def search(self, crits: dict) -> tuple[list[dict] | None, int]:
        dmn_crits = to_dmn_crits(crits)
        tours = self.logic.make_search(dmn_crits)
        if tours is None:
            return None, 400
        res = [to_web_tour(t) for t in tours]
        return res, 200