import time


def fibonacci(n):
    if n <= 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)


def tail_fibonacci(n, accumulator=1, prev=0):
    if n <= 0:
        return prev
    if n == 1:
        return accumulator
    return tail_fibonacci(n - 1, accumulator + prev, accumulator)


n = 35

# Замер обычной рекурсии
start_time = time.time()
print(f"Fibonacci({n}) = {fibonacci(n)}")
print(f"Time taken (Naive): {time.time() - start_time:.6f} seconds")

# Замер хвостовой рекурсии
start_time = time.time()
print(f"Tail Fibonacci({n}) = {tail_fibonacci(n)}")
print(f"Time taken (Tail): {time.time() - start_time:.6f} seconds")
