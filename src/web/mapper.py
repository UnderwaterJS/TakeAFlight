from domain.models import DmTour, DmHotel, DmCriterias
from datetime import datetime

def to_web_hotel(hotel: DmHotel) -> dict:
    return {
        "id": str(hotel.id),
        "type": hotel.type,
        "meal": hotel.meal,
        "operator": hotel.operator,
        "rating": hotel.rating,
        "distance_for_sea": hotel.distance_for_sea,
        "age": hotel.age
    }

def to_web_tour(tour: DmTour) -> dict:
    return {
        "id": str(tour.id),
        "hotel": to_web_hotel(tour.hotel), 
        "dep_country": tour.dep_country,
        "arr_country": tour.arr_country,
        "dep_town": tour.dep_town,
        "arr_town": tour.arr_town,
        "date_in": tour.date_in.isoformat() if isinstance(tour.date_in, datetime) else tour.date_in,
        "date_out": tour.date_out.isoformat() if isinstance(tour.date_out, datetime) else tour.date_out,
        "nights": tour.nights,
        "p_amount": tour.p_amount,
        "price": tour.price
    }
    
def to_dmn_crits(c: dict) -> DmCriterias:
    return DmCriterias(
    id = c.get(id),
    dep_country = c.get("dep_country"),
    arr_country = c.get("arr_country"),
    dep_town = c.get("dep_town"),
    arr_town = c.get("arr_town"),
    date_in = c.get("date_in"),
    date_out = c.get("date_out"),
    nights = c.get("nights"),
    p_amount = c.get("p_amount"),
    price = c.get("price"),
    hotel_rate = c.get("hotel_rate"),
    meal = c.get("meal"),
    status = c.get("status"))