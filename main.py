import xml.etree.ElementTree as ET
import xml.dom.minidom
import os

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

    def save_to_xml(self, filename="data.xml"):
        root = ET.Element("booking_system")

        # сохранение площадки
        venues_node = ET.SubElement(root, "venues")
        for v in self.venues:
            v_node = ET.SubElement(venues_node, "venue")
            v_node.set("name", v.name)
            v_node.set("address", v.address)
            v_node.set("capacity", str(v.capacity))

        # сохранение пользователй
        users_node = ET.SubElement(root, "users")
        for u in self.users:
            u_node = ET.SubElement(users_node, "user")
            u_node.set("username", u.username)
            u_node.set("email", u.email)

        # собхранение событий
        events_node = ET.SubElement(root, "events")
        for e in self.events:
            e_node = ET.SubElement(events_node, "event")
            e_node.set("title", e.title)
            e_node.set("date", e.date)
            e_node.set("price", str(e.price))
            # Сохраняем имя площадки, чтобы потом найти её
            e_node.set("venue_name", e.venue.name)

        # сохранение билетов
        tickets_node = ET.SubElement(root, "tickets")
        for t in self.tickets:
            t_node = ET.SubElement(tickets_node, "ticket")
            t_node.set("user_email", t.user.email)
            t_node.set("event_title", t.event.title)
            t_node.set("status", t.status)

        # для норм оформления xml
        xml_str = ET.tostring(root, encoding='utf-8')
        parsed = xml.dom.minidom.parseString(xml_str)
        pretty_xml = parsed.toprettyxml(indent="  ")

        with open(filename, "w", encoding="utf-8") as f:
            f.write(pretty_xml)

        print("Все данные сохранены в файл " + filename)

    def load_from_xml(self, filename="data.xml"):
        if not os.path.exists(filename):
            print("Файл не найден!")
            return

        try:
            tree = ET.parse(filename)
            root = tree.getroot()

            # очищаем текущие данные перед загрузкой
            self.venues = []
            self.users = []
            self.events = []
            self.tickets = []

            # загрузка площадки
            venues_node = root.find("venues")
            if venues_node is not None:
                for v_node in venues_node:
                    self.add_venue(
                        v_node.get("name"),
                        v_node.get("address"),
                        int(v_node.get("capacity"))
                    )

            # загрузка пользователей
            users_node = root.find("users")
            if users_node is not None:
                for u_node in users_node:
                    self.add_user(
                        u_node.get("username"),
                        u_node.get("email")
                    )

            # загрузка события
            events_node = root.find("events")
            if events_node is not None:
                for e_node in events_node:
                    v_name = e_node.get("venue_name")
                    # Ищем объект площадки в загруженном списке
                    found_venue = None
                    for v in self.venues:
                        if v.name == v_name:
                            found_venue = v
                            break

                    if found_venue:
                        self.add_event(
                            e_node.get("title"),
                            e_node.get("date"),
                            found_venue,
                            float(e_node.get("price"))
                        )

            # загрузка билетов
            tickets_node = root.find("tickets")
            if tickets_node is not None:
                for t_node in tickets_node:
                    u_email = t_node.get("user_email")
                    e_title = t_node.get("event_title")
                    status = t_node.get("status")

                    # Ищем юзера
                    found_user = None
                    for u in self.users:
                        if u.email == u_email:
                            found_user = u
                            break

                    # Ищем событие
                    found_event = self.find_event(e_title)

                    if found_user and found_event:
                        t = Ticket(found_event, found_user)
                        t.status = status
                        self.tickets.append(t)

            print("Данные успешно загружены из XML!")

        except Exception as e:
            print("Ошибка при чтении файла: " + str(e))


# Консольное меню

system = BookingSystem()
# Тестовые данные
v1 = system.add_venue("DK Gorizont", "Lenina 1", 50)
v2 = system.add_venue("Small Club", "Pushkina 10", 3)
system.add_event("Novogodniy Concert", "31.12.2025", v1, 1000)
system.add_event("Rap Concert", "15.01.2025", v2, 500)

current_user = None

while True:
    print("\n--- МЕНЮ ---")
    if current_user:
        print("Вы вошли как: " + current_user.username)
    else:
        print("Вы гость")

    print("1. Войти / Регистрация")
    print("2. Показать афишу (все события)")
    print("3. Купить билет")
    print("4. Мои билеты")
    print("5. Отменить билет")
    print("6. Перенести событие (для админа)")
    print("7. Сохранить в XML")
    print("8. Загрузить из XML")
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

    elif command == "7":
        system.save_to_xml()

    elif command == "8":
        system.load_from_xml()
        if current_user:
            found = False
            for u in system.users:
                if u.email == current_user.email:
                    current_user = u
                    found = True
                    break
            if not found:
                current_user = None
                print("Текущая сессия сброшена после загрузки данных.")

    elif command == "0":
        break