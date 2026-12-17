from functools import wraps
import time
from typing import Any, Callable


def timer(func: Callable[..., Any]) -> Callable[..., Any]:
    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        start_time = time.time()
        result = func(*args, **kwargs)
        elapsed_time = time.time() - start_time
        print(f"Время выполнения функции {func.__name__}: {elapsed_time:.4f} сек")
        return result

    return wrapper


@timer
def slow_func() -> None:
    # имитация долгой работы
    for _ in range(1000000):
        pass


slow_func()
