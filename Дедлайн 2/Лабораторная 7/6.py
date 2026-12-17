from typing import Any


def find_common_elements(list1: list[Any], list2: list[Any]) -> list[Any]:
    """Находит общие уникальные элементы для двух списков.

    Args:
        list1: Первый список элементов.
        list2: Второй список элементов.

    Returns:
        Новый список, содержащий элементы, присутствующие в обоих списках, без дубликатов.
    """
    return list(set(list1) & set(list2))


list1 = [1, 2, 3, 4, 5, 5]
list2 = [4, 5, 6, 7, 8, 5]
common = find_common_elements(list1, list2)
print(common)
