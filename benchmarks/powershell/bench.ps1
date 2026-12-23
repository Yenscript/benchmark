$ErrorActionPreference = "Stop"

$FIB_N = 32
$LOOP_N = 10000000
$ARRAY_N = 2000000
$STRING_N = 20000
$DISPATCH_N = 200000
$COLLECTIONS_N = 100000
$RECORDS_N = 200000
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

function Invoke-BenchDispatch([int]$n) {
    [int]$total = 0
    [int]$mode = 0
    for ([int]$i = 0; $i -lt $n; $i++) {
        [int]$value = 0
        switch ($mode) {
            0 {
                $value = $i % 97
                if ($value -eq 0) { $value = 1 }
            }
            1 { $value = ($i % 89) + 1 }
            default { $value = ($i % 83) + 2 }
        }
        $total = ($total + $value) % 1000003
        $mode = ($mode + 1) % 3
    }
    return $total
}

function Invoke-BenchCollections([int]$n) {
    $mapping = [System.Collections.Generic.Dictionary[string,int]]::new()
    for ([int]$i = 0; $i -lt $n; $i++) {
        $mapping["k$i"] = ($i * 7) % 1009
    }
    [int]$total = 0
    for ([int]$i = 0; $i -lt $n; $i++) {
        $total = ($total + $mapping["k$i"]) % 1000003
    }
    $seen = [System.Collections.Generic.HashSet[string]]::new()
    for ([int]$i = 0; $i -lt $n; $i++) {
        [void]$seen.Add("k$i")
    }
    for ([int]$i = 0; $i -lt $n; $i++) {
        if ($seen.Contains("k$i")) { $total = ($total + 1) % 1000003 }
    }
    for ([int]$i = 0; $i -lt $n; $i++) {
        $mapping["k$i"] = $mapping["k$i"] + 3
    }
    for ([int]$i = 0; $i -lt $n; $i++) {
        $total = ($total + $mapping["k$i"]) % 1000003
    }
    return $total
}

function Invoke-BenchRecords([int]$n) {
    [int[]]$xs = [int[]]::new($n)
    [int[]]$ys = [int[]]::new($n)
    for ([int]$i = 0; $i -lt $n; $i++) {
        $xs[$i] = $i % 251
        $ys[$i] = ($i * 3) % 251
    }
    for ([int]$i = 0; $i -lt $n; $i++) {
        $xs[$i] = ($xs[$i] + 1) % 251
        $ys[$i] = ($ys[$i] + 2) % 251
    }
    [int]$total = 0
    for ([int]$i = 0; $i -lt $n; $i++) {
        $total = ($total + $xs[$i] * 3 + $ys[$i]) % 1000003
    }
    return $total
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
Measure-Benchmark "dispatch" { Invoke-BenchDispatch $DISPATCH_N }
Measure-Benchmark "collections" { Invoke-BenchCollections $COLLECTIONS_N }
Measure-Benchmark "records" { Invoke-BenchRecords $RECORDS_N }
