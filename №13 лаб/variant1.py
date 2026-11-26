
shopping_list = []

while True:
    print("\n===== СПИСОК ПОКУПОК =====")
    print("1. Добавить товар")
    print("2. Удалить товар")
    print("3. Показать все товары")
    print("4. Выйти")

    choice = input("Выберите действие: ")

    if choice == "1":
        product = input("Введите название товара: ").strip()

        if product:
            shopping_list.append(product)
            print("Товар успешно добавлен!")
        else:
            print("Название товара не может быть пустым.")

    elif choice == "2":
        product = input("Введите название товара для удаления: ").strip()

        if product in shopping_list:
            shopping_list.remove(product)
            print("Товар успешно удален!")
        else:
            print("Такого товара нет в списке.")

    elif choice == "3":
        if shopping_list:
            print("\nВаш список покупок:")
            for number, product in enumerate(shopping_list, 1):
                print(f"{number}. {product}")
        else:
            print("Список покупок пуст.")

    elif choice == "4":
        print("Программа завершена.")
        break

    else:
        print("Неверный выбор. Попробуйте снова.")
