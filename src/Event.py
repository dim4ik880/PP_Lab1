# событие
from src.Venue import Venue


class Event:
    def __init__(self, title: str, date: str, venue: Venue, price: float):
        self.title = title
        self.date = date
        self.venue = venue
        self.price = price
        self.tickets = []

    def change_date(self, new_date):
        self.date = new_date
        print("Дата изменена")