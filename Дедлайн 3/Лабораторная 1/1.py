from typing import Callable


def create_counter() -> Callable[[], int]:
    count = 0

    def counter() -> int:
        nonlocal count
        count += 1
        return count

    return counter


counter = create_counter()
print(counter())
print(counter())
print(counter())
