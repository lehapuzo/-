from functools import wraps
from typing import Any, Callable


def safe_exec(func: Callable[..., Any]) -> Callable[..., Any]:
    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        try:
            return func(*args, **kwargs)
        except ZeroDivisionError:
            print("Ошибка: Деление на ноль!")
            return 0

    return wrapper


@safe_exec
def divide(a: float, b: float) -> float:
    return a / b


print(f"Результат 1: {divide(10, 2)}")
print(f"Результат 2: {divide(5, 0)}")
