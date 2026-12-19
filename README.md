# Yenscript benchmarks

Cross-language microbenchmarks comparing Yenscript with Lua, Python, Ruby,
JavaScript, PHP, VBScript, and Windows PowerShell.

The benchmark scripts are deliberately small and self-contained. They use only
standard libraries and measure work inside each process, excluding interpreter
startup. The same four workloads and checksums are used in every language.

## Results

Measured on 2026-12-19 on:

- Windows 10 (10.0.19045), x64
- Intel Core i5-12450H, 12 logical CPUs
- Yenscript compiler 0.1.0 via Yenrun 0.1.0 (Wasmtime 50.0.1)
- Lua 5.5.0, Python 3.12.8, Ruby 4.0.9, Node.js 20.17.0, PHP 8.5.12,
  Windows Script Host 5.812, Windows PowerShell 5.1

Median of 3 measured runs after 1 warmup run. Times are milliseconds; lower is
better. `n/a` means the benchmark was intentionally skipped for that language.

| Language | fib | loop | array | string |
| --- | ---: | ---: | ---: | ---: |
| Yenscript | 36.000 | 57.000 | 73.000 | 270.000 |
| Lua | 98.000 | 81.000 | 51.000 | 184.000 |
| Python | 204.585 | 456.067 | 175.925 | 0.850 |
| Ruby | 106.936 | 243.275 | 138.989 | 236.511 |
| JavaScript | 14.958 | 31.286 | 21.231 | 0.470 |
| PHP | 209.554 | 146.139 | 87.208 | 8.466 |
| VBScript | 1078.125 | 855.469 | 585.938 | 23.438 |
| PowerShell | n/a | 931.491 | 461.046 | 408.256 |

Checksums were validated for every language: `fib=2178309`, `loop=997765`,
`array=995781`, `string=100000`. Full per-run data and relative-speed tables are
in [results/results.md](results/results.md) and [results/results.json](results/results.json).

### What the numbers mean

- For recursive calls and tight numeric loops, Yenscript is in the same range as
  Lua and JavaScript and faster than the dynamic interpreters in this run.
- JavaScript is fastest across all four workloads here. Yenscript is about
  1.8x slower on `loop`, 2.4x on `fib`, and 3.4x on `array` in this run.
- `string` is highly implementation-sensitive: it measures idiomatic repeated
  concatenation (`+`, `..`, `.=`, `+=`), so CPython's in-place optimization and
  V8's ropes are much faster than building immutable strings in Yenscript, Lua,
  Ruby, PHP, or PowerShell. It is not a general string-processing benchmark.
- PowerShell's recursive function-call path is exceptionally slow: `fib(32)`
  takes about three minutes in Windows PowerShell 5.1, so that cell is omitted.
  The PowerShell script keeps the function for manual testing.
- These are microbenchmarks, not a general-purpose language comparison.
  Results vary with CPU load, runtime builds, and the benchmark implementation.

## Workloads

| Name | Work |
| --- | --- |
| `fib` | Recursive `fib(32)` |
| `loop` | 10,000,000 iterations of `(sum + (i % 97)) % 1000003` |
| `array` | Fill, update, and sum a 2,000,000-element integer array |
| `string` | Concatenate `"abcdefghij"` 10,000 times and return its byte length |

## Run

Requirements: Python 3.10+ for the harness, plus whichever runtimes you want to
compare. Yenscript is compiled from source when `yenscriptc.exe` and `yenrun.exe`
are found in a sibling `Yenscript/dist` directory, or via explicit paths.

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
