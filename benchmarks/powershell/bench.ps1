$ErrorActionPreference = "Stop"

$FIB_N = 32
$LOOP_N = 10000000
$ARRAY_N = 2000000
$STRING_N = 10000
$PIECE = "abcdefghij"

function Get-Fib([int]$n) {
    if ($n -lt 2) { return $n }
    return (Get-Fib ($n - 1)) + (Get-Fib ($n - 2))
}

function Invoke-BenchLoop([int]$n) {
    [int]$total = 0
    for ([int]$i = 0; $i -lt $n; $i++) {
        $total = ($total + ($i % 97)) % 1000003
    }
    return $total
}

function Invoke-BenchArray([int]$n) {
    [int[]]$values = [int[]]::new($n)
    for ([int]$i = 0; $i -lt $n; $i++) {
        $values[$i] = $i % 251
    }
    [int]$total = 0
    for ([int]$i = 0; $i -lt $n; $i++) {
        [int]$value = ($values[$i] + 1) % 251
        $values[$i] = $value
        $total = ($total + $value) % 1000003
    }
    return $total
}

function Invoke-BenchString([int]$n) {
    [string]$text = ""
    for ([int]$i = 0; $i -lt $n; $i++) {
        $text = $text + $PIECE
    }
    return $text.Length
}

function Measure-Benchmark([string]$name, [scriptblock]$body) {
    $watch = [System.Diagnostics.Stopwatch]::StartNew()
    $checksum = & $body
    $watch.Stop()
    $elapsedUs = [long]($watch.Elapsed.TotalMilliseconds * 1000)
    [Console]::Out.WriteLine("$name`t$elapsedUs`t$checksum")
}

# fib(32) is omitted for Windows PowerShell 5.1: recursive PowerShell
# function calls make this workload take several minutes. The other
# languages run it at the shared FIB_N.
Measure-Benchmark "loop" { Invoke-BenchLoop $LOOP_N }
Measure-Benchmark "array" { Invoke-BenchArray $ARRAY_N }
Measure-Benchmark "string" { Invoke-BenchString $STRING_N }
