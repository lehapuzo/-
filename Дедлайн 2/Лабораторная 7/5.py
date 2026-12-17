from typing import Any


def format_report(report_title: str, *data: str, **properties: Any) -> None:
    """Выводит в консоль структурированный отчёт с данными и метаданными.

    Args:
        report_title: Заголовок отчёта.
        *data: Позиционные аргументы с пунктами отчёта.
        **properties: Именованные аргументы с метаданными (автор, дата и т.д.).
    """
    print(f"--- Отчет: {report_title} ---")
    print("Данные:")
    for item in data:
        print(f" - {item}")

    print("\nСвойства:")
    for key, value in properties.items():
        print(f" - {key}: {value}")
    print("-" * 30)


format_report(
    "Ежедневный отчет",
    "Продажи выросли на 10%",
    "Новых клиентов: 5",
    author="Сидоров А.В.",
    date="2025-11-04"
)
