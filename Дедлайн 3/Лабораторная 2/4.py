from typing import Iterator


def my_range(start: float, end: float, step: float = 1.0) -> Iterator[float]:
    if step == 0:
        raise ValueError("Шаг не может быть равен нулю")

    current = start
    if step > 0:
        while current < end:
            yield round(current, 10)
            current += step
    else:
        while current > end:
            yield round(current, 10)
            current += step


for i in my_range(1, 3, 0.5):
    print(i)
