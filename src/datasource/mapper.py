from domain.models import DmCriterias, DmTour, DmHotel
from datasource.models import ORMCriterias, ORMTour, ORMHotel

def to_orm_criteria(dc: DmCriterias) -> ORMCriterias:
    return ORMCriterias(id = dc.id,
                     dep_country = dc.dep_country,
                     arr_country = dc.arr_country,
                     dep_town = dc.dep_town,
                     arr_town = dc.arr_town,
                     date_in = dc.date_in,
                     date_out = dc.date_out,
                     nights=dc.nights,
                     p_amount=dc.p_amount,
                     price=dc.price,
                     hotel_rate=dc.hotel_rate,
                     meal=dc.meal,
                     status=dc.status)

def to_dmn_tour(t: ORMTour) -> DmTour:
    h = t.hotel
    return DmTour(id = t.id,
                  hotel = to_dmn_hotel(h),
                  dep_country=t.dep_country,
                  arr_country=t.arr_country,
                  dep_town = t.dep_town,
                  arr_town = t.arr_town,
                  date_in = t.date_in,
                  date_out = t.date_out,
                  nights = t.nights,
                  p_amount = t.p_amount,
                  price = t.price)

def to_dmn_hotel(h: ORMHotel) -> DmHotel:
    return DmHotel(id = h.id,
                   type = h.hotel_type,
                   meal = h.meal,
                   operator = h.operator,
                   rating = h.rating,
                   distance_for_sea = h.distance_for_sea,
                   age = h.age)