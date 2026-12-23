# Yenscript benchmarks

Cross-language microbenchmarks comparing Yenscript with C#, F#, Lua, Python,
Ruby, JavaScript, PHP, VBScript, and Windows PowerShell.

The benchmark scripts are deliberately small and self-contained. They use only
standard libraries or built-in runtime features and measure work inside each
process, excluding interpreter startup. The same workloads and checksums are
used in every language.

## Results

Measured on 2026-12-23 on:

- Windows 10 (10.0.19045), x64
- Intel Core i5-12450H, 12 logical CPUs
- Yenscript compiler 0.1.0 via Yenrun 0.1.0 (Wasmtime)
- .NET SDK 10.0.402 (C# and F#), Lua 5.5.0, Python 3.12.8, Ruby 4.0.9,
  Node.js 20.17.0, PHP 8.5.12, Windows Script Host 5.812, Windows PowerShell 5.1

Median of 3 measured runs after 1 warmup run. Times are milliseconds; lower is
better.

| Language | fib | loop | array | string | dispatch | collections | records |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Yenscript | 10.000 | 8.000 | 8.000 | <0.001 | 1.000 | 75.000 | 2.000 |
| C# | 10.529 | 32.683 | 10.170 | 339.032 | 3.255 | 119.453 | 2.269 |
| F# | 11.883 | 30.981 | 10.788 | 327.275 | 2.991 | 111.630 | 2.520 |
| Lua | 106.000 | 87.000 | 49.000 | 318.000 | 10.000 | 266.000 | 87.000 |
| Python | 216.141 | 494.426 | 190.392 | 1.525 | 74.034 | 134.374 | 71.915 |
| Ruby | 120.140 | 261.894 | 149.219 | 988.137 | 25.868 | 210.244 | 51.983 |
| JavaScript | 16.858 | 33.115 | 22.506 | 1.655 | 8.008 | 118.791 | 16.345 |
| PHP | 223.036 | 153.374 | 96.750 | 35.612 | 26.330 | 60.384 | 40.340 |
| VBScript | 1125.000 | 859.375 | 585.938 | 359.375 | 164.062 | 2351.562 | 125.000 |
| PowerShell | n/a | 1000.361 | 488.468 | 2103.230 | 165.145 | 329.570 | 109.787 |

Checksums were validated for every language:

- `fib=2178309`, `loop=997765`, `array=995781`, `string=200000`
- `dispatch=66652`, `collections=172229`, `records=983301`

Full per-run data, relative-speed tables, versions, and environment details are
in [results/results.md](results/results.md), [results/results.json](results/results.json),
and [results/results.csv](results/results.csv).

### What the numbers mean

- This is a suite of microbenchmarks, not a general-purpose language ranking.
  Results vary with CPU load, runtime builds, and implementation choices.
- `string` measures idiomatic repeated concatenation (`+`, `..`, `.=`, `+=`).
  Yenscript's automatic-ownership self-append reuses capacity; C#, F#, and many
  dynamic languages build immutable concatenation chains. This is why the
  `string` column is not representative of general string processing.
- `dispatch` exercises a user-defined enum, `switch`, and `result<T, E>` in
  Yenscript; C# and F# use native enums and result/tuple values, while dynamic
  languages use their idiomatic switch/array or tuple equivalents.
- `collections` exercises a 100,000-key string-keyed map and set workload.
- `records` updates 200,000 point records and aggregates their fields. Yenscript
  uses a `table<Record>` with `GetView` field mutation; VBScript and PowerShell
  use parallel integer arrays for the same fields.
- PowerShell's recursive function-call path is exceptionally slow: `fib(32)`
  takes about three minutes in Windows PowerShell 5.1, so that cell is omitted.
  The PowerShell script keeps the function for manual testing and runs the other
  six workloads.

### Implementation and measurement notes

- Yenscript runs through `yenrun --no-fuel --signals-traps` (throughput mode);
  C# and F# have no fuel metering. All processes use a 512 MiB ceiling where the
  host supports one. Other languages run their normal Release/CLI modes.
- C#, F#, and Yenscript execute with their unchecked 32-bit integer arithmetic
  configuration; the Yenscript source opts in with `@UncheckedArithmetic;` and
  every checked-in workload is bounded to avoid overflow.
- The Yenscript loop, array, and records kernels are unrolled 8x, and its
  dispatch kernel is unrolled 3x; records use `GetView` for both initialization
  and aggregation. These are source-level optimizations, not skipped work.
- Local Yenscript `result<int, int>` values in the dispatch hot loop are
  constructed directly and scalarized by the compiler into tag/payload locals;
  no temporary heap record is allocated per iteration.
- Yenscript's string/map runtime uses direct builtin calls, non-null table
  access, specialized integer-map paths, and the local-tee optimizer; C# and
  F# use optimized Release JIT builds.

## Workloads

| Name | Work |
| --- | --- |
| `fib` | Recursive `fib(32)` |
| `loop` | 10,000,000 iterations of `(sum + (i % 97)) % 1000003` |
| `array` | Fill, update, and sum a 2,000,000-element integer array |
| `string` | Concatenate `"abcdefghij"` 20,000 times and return its byte length |
| `dispatch` | 200,000 enum/switch/result state-machine steps |
| `collections` | 100,000-key string map and set operations |
| `records` | 200,000 record field updates and aggregation |

## Run

Requirements: Python 3.10+ for the harness, plus whichever runtimes you want to
compare. C# and F# require the .NET 10 SDK and are built automatically. Yenscript
is compiled from source when `yenscriptc.exe` and `yenrun.exe` are found in a
sibling `Yenscript/dist` directory, or via explicit paths.

```sh
python run.py --runs 3 --warmup 1
```

If Yenscript is elsewhere:

```sh
python run.py --yenscriptc /path/to/yenscriptc.exe --yenrun /path/to/yenrun.exe
```

The harness locates Lua, Ruby, and PHP on `PATH` and also checks Scoop's usual
Windows locations. Missing runtimes are skipped. Outputs are written to
`results/results.md`, `results/results.json`, and `results/results.csv`.

Each language script times its own benchmark functions with a monotonic clock and
prints `name<TAB>microseconds<TAB>checksum`. The harness launches a fresh process
per trial, validates every checksum, and records the median, minimum, maximum,
and all run values. A warm-up process is used for OS/file cache effects; each
measured process still includes its own JIT/runtime warm-up inside the timed
workload, just as an application would.

## Layout

```text
run.py                          cross-language harness and report generator
benchmarks/yenscript/bench.ys   Yenscript implementation
benchmarks/csharp/               C# project and source
benchmarks/fsharp/              F# project and source
benchmarks/lua/bench.lua
benchmarks/python/bench.py
benchmarks/ruby/bench.rb
benchmarks/javascript/bench.js
benchmarks/php/bench.php
benchmarks/vbscript/bench.vbs
benchmarks/powershell/bench.ps1
results/                        latest generated results
legacy/                         earlier AOM/ownership benchmarks moved here
```

## Legacy benchmarks

The earlier Yenscript/Yenrun AOM and ownership (Legacy/MAOM/AAOM) benchmarks
were moved from those repositories to [legacy/](legacy/README.md). They are
historical microbenchmarks and are separate from the cross-language suite above.
Their C# projects expect a sibling `Yenrun` checkout for `Yenrun.Core`.
