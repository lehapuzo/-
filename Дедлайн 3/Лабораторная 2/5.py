from typing import Iterator


def filter_logs(log_lst: list[str], keyword: str) -> Iterator[str]:
    for line in log_lst:
        if keyword in line:
            yield line


logs = [
    "INFO: Server started",
    "ERROR: Database connection failed",
    "INFO: User logged in",
    "ERROR: File not found"
]

for error in filter_logs(logs, "ERROR"):
    print(error)
