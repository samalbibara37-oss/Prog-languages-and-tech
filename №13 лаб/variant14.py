
def check_brackets(expression):
    stack = []

    brackets = {
        ')': '(',
        ']': '[',
        '}': '{'
    }

    for symbol in expression:

        if symbol in "([{":
            stack.append(symbol)

        elif symbol in ")]}":

            if not stack:
                return False

            last = stack.pop()

            if last != brackets[symbol]:
                return False

    return len(stack) == 0


while True:
    print("\n===== ПРОВЕРКА СКОБОК =====")
    print("1. Проверить последовательность")
    print("2. Выйти")

    choice = input("Выберите действие: ")

    if choice == "1":
        expression = input("Введите выражение: ")

        if check_brackets(expression):
            print("Скобки расставлены правильно!")
        else:
            print("Ошибка! Неправильная последовательность скобок.")

    elif choice == "2":
        print("Программа завершена.")
        break

    else:
        print("Неверный выбор.")
