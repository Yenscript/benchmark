import time

FIB_N = 32
LOOP_N = 10_000_000
ARRAY_N = 2_000_000
STRING_N = 20_000
PIECE = "abcdefghij"


def fib(n):
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)


def bench_loop(n):
    total = 0
    for i in range(n):
        total = (total + (i % 97)) % 1000003
    return total


def bench_array(n):
    values = [0] * n
    for i in range(n):
        values[i] = i % 251
    total = 0
    for i in range(n):
        value = (values[i] + 1) % 251
        values[i] = value
        total = (total + value) % 1000003
    return total


def bench_string(n):
    text = ""
    for _ in range(n):
        text = text + PIECE
    return len(text.encode("utf-8"))


def report(name, elapsed_us, checksum):
    print(f"{name}\t{elapsed_us}\t{checksum}")


def main():
    for name, function in (
        ("fib", lambda: fib(FIB_N)),
        ("loop", lambda: bench_loop(LOOP_N)),
        ("array", lambda: bench_array(ARRAY_N)),
        ("string", lambda: bench_string(STRING_N)),
    ):
        started = time.perf_counter()
        checksum = function()
        elapsed = round((time.perf_counter() - started) * 1_000_000.0)
        report(name, elapsed, checksum)


if __name__ == "__main__":
    main()
