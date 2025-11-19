groupmates = [
    {
        "name": "Бабаев",
        "surname": "Илья",
        "exams": ["УД", "ЭЭиС", "Web"],
        "marks": [3, 3, 3]
    },
    {
        "name": "Емельянов",
        "surname": "Николай",
        "exams": ["История", "АиГ", "КТП"],
        "marks": [3, 2, 3]
    },
    {
        "name": "Кузеванов",
        "surname": "Максим",
        "exams": ["Философия", "ИС", "КТП"],
        "marks": [3, 5, 3]
    },
    {
        "name": "Хворостов",
        "surname": "Даниил",
        "exams": ["КТП", "ИС", "КТП"],
        "marks": [3, 3, 3]
    },
    {
        "name": "Шитов",
        "surname": "Кирилл",
        "exams": ["СИАОД", "ИС", "КТП"],
        "marks": [5, 4, 5]
    }
]
def mean_score(marks_list):
    """
    Принимает список оценок и возвращает среднее значение.
    Если список пустой (на всякий случай) — вернёт 0.
    """
    if not marks_list:
        return 0
    return sum(marks_list) / len(marks_list)


def format_row(name, surname, exams, marks, avg):
    """
    Собирает одну строку для табличного вывода.
    Здесь все выравнивания по ширине колонок.
    """
    template = "{:<12}{:<15}{:<40}{:<18}{:>5.2f}"
    return template.format(name, surname, exams, marks, avg)


def print_students_table(data):
    """
    Печатает список студентов в виде таблицы.
    data — список словарей с ключами name, surname, exams, marks.
    """
    # заголовок таблицы
    header = format_row(
        "Имя",
        "Фамилия",
        "Сданные экзамены",
        "Оценки",
        0  # сюда временно подставляем число, чтобы формат не ругался
    )
    # убираем последний «0», он нам в шапке не нужен
    header = header[:-5] + "Средний"

    print(header)
    print("-" * len(header))

    # выводим строки по студентам
    for student in data:
        exams_str = ", ".join(student["exams"])
        marks_str = " ".join(str(m) for m in student["marks"])
        avg = mean_score(student["marks"])

        print(
            format_row(
                student["name"],
                student["surname"],
                exams_str,
                marks_str,
                avg
            )
        )


def select_students(data, limit):
    """
    Возвращает новый список студентов,
    у которых средний балл строго выше limit.
    Реализовано через встроенную функцию filter.
    """
    def is_good(st):
        return mean_score(st["marks"]) > limit

    return list(filter(is_good, data))


def main():
    try:
        threshold = float(input("Минимально допустимый средний балл: "))
    except ValueError:
        print("Ошибка: введите число, например 3.7")
        return

    # предполагаем, что groupmates уже определён выше в программе
    filtered = select_students(groupmates, threshold)

    if not filtered:
        print("Нет студентов, удовлетворяющих заданному порогу.")
        return

    print(f"\nСтуденты с средним баллом выше {threshold}:\n")
    print_students_table(filtered)


if __name__ == "__main__":
    main()

