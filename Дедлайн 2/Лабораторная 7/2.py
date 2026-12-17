from typing import Any


def build_user_profile(user_id: int, **kwargs: Any) -> dict[str, Any]:
    """Формирует словарь профиля пользователя из ID и дополнительных данных.

    Args:
        user_id: Уникальный идентификатор пользователя.
        **kwargs: Произвольные именованные параметры профиля.

    Returns:
        Словарь, объединяющий user_id и все переданные именованные аргументы.
    """
    profile: dict[str, Any] = {"user_id": user_id}
    profile.update(kwargs)
    return profile


profile = build_user_profile(101, name="Анна", status="online", email="anna@example.com")
print(profile)
