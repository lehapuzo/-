def sum_numbers(*args: float) -> float:
    """Вычисляет сумму произвольного количества числовых аргументов.

    Args:
        *args: Произвольное количество чисел (int или float).

    Returns:
        Сумма всех переданных чисел.
    """
    return sum(args)


print(sum_numbers(1, 2, 3, 4, 5))
