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
| Yenscript | 10.000 | 8.000 | 8.000 | <0.001 | 3.000 | 70.000 | 2.000 |
| C# | 10.480 | 31.952 | 10.495 | 345.664 | 2.990 | 117.539 | 2.271 |
| F# | 11.519 | 31.244 | 10.125 | 350.068 | 3.204 | 119.546 | 2.679 |
| Lua | 104.000 | 84.000 | 49.000 | 329.000 | 10.000 | 259.000 | 88.000 |
| Python | 223.541 | 492.831 | 202.802 | 1.731 | 81.952 | 161.429 | 69.453 |
| Ruby | 126.772 | 311.492 | 160.201 | 1103.232 | 28.697 | 248.173 | 55.547 |
| JavaScript | 20.166 | 36.542 | 25.907 | 1.985 | 10.421 | 192.673 | 15.118 |
| PHP | 237.485 | 161.380 | 93.579 | 39.698 | 28.742 | 60.943 | 41.057 |
| VBScript | 1187.500 | 875.000 | 593.750 | 226.562 | 171.875 | 2351.562 | 132.812 |
| PowerShell | n/a | 1043.612 | 504.358 | 2135.148 | 175.124 | 331.700 | 115.763 |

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
