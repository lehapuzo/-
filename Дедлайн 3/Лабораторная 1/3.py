from functools import wraps
from typing import Any, Callable


def logger(func: Callable[..., Any]) -> Callable[..., Any]:
    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        print(f"Вызов функции {func.__name__} с аргументами: {args} {kwargs}")
        result = func(*args, **kwargs)
        print(f"Результат: {result}")
        return result

    return wrapper


@logger
def add(a: int, b: int) -> int:
    return a + b


add(5, 10)
