# класс для площадки
class Venue:
    def __init__(self, name, address, capacity):
        self.name = name
        self.address = address
        self.capacity = capacity

# класс пользователя
class User:
    def __init__(self, username, email):
        self.username = username
        self.email = email

# событие
class Event:
    def __init__(self, title: str, date: str, venue: Venue, price: float):
        self.title = title
        self.date = date
        self.venue = venue
        self.price = price
        self.tickets = []

# Основной класс системы
class BookingSystem:
    def __init__(self):
        self.venues = []
        self.events = []
        self.users = []
        self.tickets = []

    def add_venue(self, name, address, capacity):
        v = Venue(name, address, capacity)
        self.venues.append(v)
        return v

    def add_event(self, title, date, venue, price):
        e = Event(title, date, venue, price)
        self.events.append(e)
        return e

    def add_user(self, name, email):
        u = User(name, email)
        self.users.append(u)
        return u