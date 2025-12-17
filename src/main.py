# Консольное меню
from src.BookingSystem import BookingSystem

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

