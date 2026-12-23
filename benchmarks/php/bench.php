<?php

const FIB_N = 32;
const LOOP_N = 10000000;
const ARRAY_N = 2000000;
const STRING_N = 20000;
const DISPATCH_N = 200000;
const COLLECTIONS_N = 100000;
const RECORDS_N = 200000;
const PIECE = "abcdefghij";
const MODE_IDLE = 0;
const MODE_RUNNING = 1;
const MODE_PAUSED = 2;

function fib(int $n): int {
    if ($n < 2) {
        return $n;
    }
    return fib($n - 1) + fib($n - 2);
}

function bench_loop(int $n): int {
    $total = 0;
    for ($i = 0; $i < $n; $i++) {
        $total = ($total + ($i % 97)) % 1000003;
    }
    return $total;
}

function bench_array(int $n): int {
    $values = array_fill(0, $n, 0);
    for ($i = 0; $i < $n; $i++) {
        $values[$i] = $i % 251;
    }
    $total = 0;
    for ($i = 0; $i < $n; $i++) {
        $value = ($values[$i] + 1) % 251;
        $values[$i] = $value;
        $total = ($total + $value) % 1000003;
    }
    return $total;
}

function bench_string(int $n): int {
    $text = "";
    for ($i = 0; $i < $n; $i++) {
        $text = $text . PIECE;
    }
    return strlen($text);
}

function next_mode(int $mode): int {
    return ($mode + 1) % 3;
}

function weigh(int $mode, int $i): array {
    if ($mode === MODE_IDLE) {
        $value = $i % 97;
        return [$value !== 0, $value];
    }
    if ($mode === MODE_RUNNING) {
        return [true, $i % 89 + 1];
    }
    return [true, $i % 83 + 2];
}

function bench_dispatch(int $n): int {
    $total = 0;
    $mode = MODE_IDLE;
    for ($i = 0; $i < $n; $i++) {
        [$ok, $value] = weigh($mode, $i);
        $total = ($total + ($ok ? $value : 1)) % 1000003;
        $mode = next_mode($mode);
    }
    return $total;
}

function bench_collections(int $n): int {
    $mapping = [];
    for ($i = 0; $i < $n; $i++) $mapping["k" . $i] = ($i * 7) % 1009;
    $total = 0;
    for ($i = 0; $i < $n; $i++) $total = ($total + $mapping["k" . $i]) % 1000003;
    $seen = [];
    for ($i = 0; $i < $n; $i++) $seen["k" . $i] = true;
    for ($i = 0; $i < $n; $i++) if (isset($seen["k" . $i])) $total = ($total + 1) % 1000003;
    for ($i = 0; $i < $n; $i++) $mapping["k" . $i] += 3;
    for ($i = 0; $i < $n; $i++) $total = ($total + $mapping["k" . $i]) % 1000003;
    return $total;
}

function bench_records(int $n): int {
    $points = [];
    for ($i = 0; $i < $n; $i++) $points[$i] = [$i % 251, ($i * 3) % 251];
    for ($i = 0; $i < $n; $i++) {
        $points[$i][0] = ($points[$i][0] + 1) % 251;
        $points[$i][1] = ($points[$i][1] + 2) % 251;
    }
    $total = 0;
    for ($i = 0; $i < $n; $i++) {
        $total = ($total + $points[$i][0] * 3 + $points[$i][1]) % 1000003;
    }
    return $total;
}

function run_benchmark(string $name, callable $fn): void {
    $started = hrtime(true);
    $checksum = $fn();
    $elapsed = intdiv(hrtime(true) - $started, 1000);
    echo $name . "\t" . $elapsed . "\t" . $checksum . "\n";
}

run_benchmark("fib", fn() => fib(FIB_N));
run_benchmark("loop", fn() => bench_loop(LOOP_N));
run_benchmark("array", fn() => bench_array(ARRAY_N));
run_benchmark("string", fn() => bench_string(STRING_N));
run_benchmark("dispatch", fn() => bench_dispatch(DISPATCH_N));
run_benchmark("collections", fn() => bench_collections(COLLECTIONS_N));
run_benchmark("records", fn() => bench_records(RECORDS_N));
