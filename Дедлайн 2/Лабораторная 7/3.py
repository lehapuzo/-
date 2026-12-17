def calc_avg(numbers: list[float]) -> float:
    """Вычисляет среднее арифметическое элементов списка чисел.

    Args:
        numbers: Список чисел (int или float).

    Returns:
        Среднее арифметическое чисел или 0.0, если список пуст.
    """
    if not numbers:
        return 0.0

    return sum(numbers) / len(numbers)


def fmt_fio(parts: list[str], capitalize: bool = True) -> str:
    """Объединяет части ФИО в единую строку с возможностью форматирования регистра.

    Args:
        parts: Список строк, содержащий фамилию, имя и отчество.
        capitalize: Флаг приведения первых букв каждого слова к верхнему регистру.

    Returns:
        Отформатированная строка с ФИО.
    """
    fio = " ".join(parts)

    if capitalize:
        return fio.title()

    return fio


def filter_scores(data_dict: dict[str, int], min_value: int) -> dict[str, int]:
    """Фильтрует словарь с оценками, оставляя записи не ниже заданного порога.

    Args:
        data_dict: Словарь, где ключ — название предмета, значение — оценка.
        min_value: Минимальное пороговое значение оценки.

    Returns:
        Новый словарь с записями, значения которых больше или равны min_value.
    """
    result: dict[str, int] = {}

    for key, value in data_dict.items():
        if value >= min_value:
            result[key] = value

    return result


# Примеры выполнения
print(calc_avg([10, 20, 30, 40]))

print(fmt_fio(["петров", "иван", "сергеевич"]))
print(fmt_fio(["сидорова", "анна", "валерьевна"], capitalize=False))

scores = {"math": 95, "history": 78, "english": 88, "art": 92}
print(filter_scores(scores, 90))
