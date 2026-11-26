
from collections import deque

# Словарь мест: номер места -> имя владельца
seats = {
    1: None,
    2: None,
    3: None,
    4: None,
    5: None
}

# Очередь ожидания
waiting_queue = deque()


def book_seat(name):
    # Проверяем, не зарегистрирован ли человек ранее
    for owner in seats.values():
        if owner == name:
            print("Вы уже забронировали место.")
            return

    if name in waiting_queue:
        print("Вы уже находитесь в очереди ожидания.")
        return

    # Ищем свободное место
    for seat, owner in seats.items():
        if owner is None:
            seats[seat] = name
            print(f"Место №{seat} успешно забронировано для {name}!")
            return

    # Если свободных мест нет, добавляем в очередь
    waiting_queue.append(name)
    print(f"Все места заняты. {name} добавлен в очередь ожидания.")


def cancel_booking(seat):
    if seat not in seats:
        print("Такого места не существует.")
        return

    if seats[seat] is None:
        print("Это место свободно.")
        return

    old_owner = seats[seat]
    seats[seat] = None

    print(f"Бронь {old_owner} на месте №{seat} отменена.")

    # Передача места первому ожидающему
    if waiting_queue:
        next_person = waiting_queue.popleft()
        seats[seat] = next_person
        print(
            f"Место №{seat} автоматически передано "
            f"пользователю {next_person}."
        )


def show_seats():
    print("\n===== СОСТОЯНИЕ МЕСТ =====")

    for seat, owner in seats.items():
        if owner is None:
            print(f"Место №{seat} — Свободно")
        else:
            print(f"Место №{seat} — Забронировано: {owner}")


def show_queue():
    print("\n===== ОЧЕРЕДЬ ОЖИДАНИЯ =====")

    if waiting_queue:
        for number, person in enumerate(waiting_queue, 1):
            print(f"{number}. {person}")
    else:
        print("Очередь ожидания пуста.")


# Главное меню
while True:
    print("\n===== СИСТЕМА БРОНИРОВАНИЯ =====")
    print("1. Забронировать место")
    print("2. Отменить бронирование")
    print("3. Показать все места")
    print("4. Показать очередь ожидания")
    print("5. Выйти")

    choice = input("Выберите действие: ")

    if choice == "1":
        name = input("Введите имя: ").strip()

        if name:
            book_seat(name)
        else:
            print("Имя не может быть пустым.")

    elif choice == "2":
        try:
            seat = int(input("Введите номер места: "))
            cancel_booking(seat)
        except ValueError:
            print("Ошибка! Введите целое число.")

    elif choice == "3":
        show_seats()

    elif choice == "4":
        show_queue()

    elif choice == "5":
        print("Программа завершена.")
        break

    else:
        print("Неверный выбор. Попробуйте снова.")
