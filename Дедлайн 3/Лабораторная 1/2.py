from functools import wraps
from typing import Callable


def make_bold(func: Callable[..., str]) -> Callable[..., str]:
    @wraps(func)
    def wrapper(*args, **kwargs) -> str:
        result = func(*args, **kwargs)
        return f"<b>{result}</b>"

    return wrapper


@make_bold
def get_text() -> str:
    return "Hello, World!"


print(get_text())
