import random
import string


def generate_password():
    '''Функция генерации пароля'''

    # Запрашиваем длину пароля
    length = int(input("Введите длину пароля: "))

    # Проверяем минимально возможную длину (4 — по одному символу каждого типа)
    if length < 4:
        print("Длина пароля должна быть не меньше 4.")
        return

    # Наборы символов
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    symbols = string.punctuation

    # Гарантируем наличие хотя бы одного символа каждого типа
    password = [
        random.choice(lowercase),
        random.choice(uppercase),
        random.choice(digits),
        random.choice(symbols)
    ]

    # Добавляем оставшиеся случайные символы из всех типов
    all_chars = lowercase + uppercase + digits + symbols
    password += random.choices(all_chars, k=length - 4)

    # Перемешиваем символы, чтобы порядок был случайным
    random.shuffle(password)

    # Преобразуем список в строку и выводим
    print("Ваш сгенерированный пароль:", "".join(password))


generate_password()
