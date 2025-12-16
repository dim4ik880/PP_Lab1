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

    def change_date(self, new_date):
        self.date = new_date
        print("Дата изменена")

# Класс билета
class Ticket:
    def __init__(self, event, user):
        self.event = event
        self.user = user
        self.status = "active"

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

    # Покупка билета
    def buy_ticket(self, user, event):
        count = 0
        for t in self.tickets:
            if t.event == event and t.status == "active":
                count = count + 1

        if count < event.venue.capacity:
            t = Ticket(event, user)
            self.tickets.append(t)
            print("Билет успешно куплен!")
        else:
            print("Извините, мест больше нет.")

    # Просмотр билетов пользователя
    def show_user_tickets(self, user):
        print("Билеты пользователя " + user.username + ":")
        for t in self.tickets:
            if t.user == user and t.status == "active":
                print("- " + t.event.title + " (" + t.event.date + ")")

    def find_event(self, title):
        for e in self.events:
            if e.title == title:
                return e
        return None

    def cancel_ticket(self, user, event_index):
        target_event = self.events[event_index]
        for t in self.tickets:
            if t.user == user and t.event == target_event and t.status == "active":
                t.status = "cancelled"
                print("Билет отменен.")
                return
        print("Билет не найден.")



# Консольное меню

system = BookingSystem()
# Тестовые данные
v1 = system.add_venue("DK Gorizont", "Lenina 1", 50)
system.add_event("Novogodniy Concert", "31.12.2025", v1, 1000)

current_user = None

while True:
    print("\n1. Войти / Регистрация")
    print("2. Показать афишу")
    print("3. Купить билет")
    print("4. Мои билеты")
    print("0. Выход")

    command = input("Введите номер команды: ")

    if command == "1":
        name = input("Имя: ")
        email = input("Email: ")
        current_user = system.add_user(name, email)
        print("Вы зарегистрированы.")

    elif command == "2":
        i = 0
        for e in system.events:
            print(str(i) + ". " + e.title + " | " + e.date + " | " + str(e.price))
            i = i + 1

    elif command == "3":
        if current_user:
            try:
                idx = int(input("Введите номер события: "))
                system.buy_ticket(current_user, system.events[idx])
            except:
                print("Ошибка")
        else:
            print("Нужно войти")

    elif command == "4":
        if current_user:
            system.show_user_tickets(current_user)
        else:
            print("Нужно войти")

    elif command == "5":
        if current_user == None:
            print("Сначала нужно войти")
        else:
            try:
                idx = int(input("Введите номер события для отмены билета: "))
                system.cancel_ticket(current_user, idx)
            except:
                print("Ошибка ввода")

    elif command == "6":
        # Изменение даты
        try:
            idx = int(input("Номер события: "))
            if idx >= 0 and idx < len(system.events):
                new_date = input("Новая дата: ")
                system.events[idx].change_date(new_date)
            else:
                print("Нет такого события")
        except:
            print("Ошибка")

    elif command == "0":
        break