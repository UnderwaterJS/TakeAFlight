from datasource.database import init_db, SessionFabric
from datasource.repository import Repository
from domain.search import SearchService
from domain.models import DmCriterias
from datetime import datetime

def parse_crit(crit: str):
    parts = crit.split()
    if len(parts) != 3:
        raise ValueError
    #tm = datetime.fromisoformat(parts[1])
    return DmCriterias(id = 1, 
                       dep_country=" ",
                       arr_country=parts[0],
                       dep_town=" ",
                       arr_town=" ",
                       date_in=None,
                       date_out=None,
                       nights=int(parts[1]),
                       p_amount=None,
                       price=float(parts[2]),
                       hotel_rate=None,
                       meal=" ",
                       status=" ")

def main():
    init_db()
    repo = Repository(SessionFabric)
    ss = SearchService(repo)
    text = input()
    crits = parse_crit(text)
    tours = ss.make_search(crits)
    res = ss.sort_tours(tours)
    print(*res, sep='\n')

if __name__ == "__main__":
    main()