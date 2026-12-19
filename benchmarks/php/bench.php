<?php

const FIB_N = 32;
const LOOP_N = 10000000;
const ARRAY_N = 2000000;
const STRING_N = 20000;
const PIECE = "abcdefghij";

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
