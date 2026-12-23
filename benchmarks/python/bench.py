import time
from enum import IntEnum

FIB_N = 32
LOOP_N = 10_000_000
ARRAY_N = 2_000_000
STRING_N = 20_000
DISPATCH_N = 200_000
COLLECTIONS_N = 100_000
RECORDS_N = 200_000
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


class Mode(IntEnum):
    IDLE = 0
    RUNNING = 1
    PAUSED = 2


def next_mode(mode):
    return Mode((mode + 1) % 3)


def weigh(mode, i):
    if mode == Mode.IDLE:
        value = i % 97
        return value != 0, value
    if mode == Mode.RUNNING:
        return True, i % 89 + 1
    return True, i % 83 + 2


def bench_dispatch(n):
    total = 0
    mode = Mode.IDLE
    for i in range(n):
        ok, value = weigh(mode, i)
        total = (total + (value if ok else 1)) % 1000003
        mode = next_mode(mode)
    return total


def bench_collections(n):
    mapping = {}
    for i in range(n):
        mapping["k" + str(i)] = (i * 7) % 1009
    total = 0
    for i in range(n):
        total = (total + mapping["k" + str(i)]) % 1000003
    seen = set()
    for i in range(n):
        seen.add("k" + str(i))
    for i in range(n):
        if "k" + str(i) in seen:
            total = (total + 1) % 1000003
    for i in range(n):
        key = "k" + str(i)
        mapping[key] = mapping[key] + 3
    for i in range(n):
        total = (total + mapping["k" + str(i)]) % 1000003
    return total


def bench_records(n):
    points = [[0, 0] for _ in range(n)]
    for i in range(n):
        points[i][0] = i % 251
        points[i][1] = (i * 3) % 251
    for point in points:
        point[0] = (point[0] + 1) % 251
        point[1] = (point[1] + 2) % 251
    total = 0
    for point in points:
        total = (total + point[0] * 3 + point[1]) % 1000003
    return total


def report(name, elapsed_us, checksum):
    print(f"{name}\t{elapsed_us}\t{checksum}")


def main():
    for name, function in (
        ("fib", lambda: fib(FIB_N)),
        ("loop", lambda: bench_loop(LOOP_N)),
        ("array", lambda: bench_array(ARRAY_N)),
        ("string", lambda: bench_string(STRING_N)),
        ("dispatch", lambda: bench_dispatch(DISPATCH_N)),
        ("collections", lambda: bench_collections(COLLECTIONS_N)),
        ("records", lambda: bench_records(RECORDS_N)),
    ):
        started = time.perf_counter()
        checksum = function()
        elapsed = round((time.perf_counter() - started) * 1_000_000.0)
        report(name, elapsed, checksum)


if __name__ == "__main__":
    main()
