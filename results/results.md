# Yenscript benchmark results

Generated: 2026-12-19T10:01:25.012519+00:00

Host: 12th Gen Intel(R) Core(TM) i5-12450H; Windows-10-10.0.19045-SP0; 12 logical CPUs

Median of 3 measured runs after 1 warmup run(s); timings are measured inside each process and exclude interpreter startup.
Times are milliseconds; lower is better. `n/a` means the benchmark was intentionally skipped for that language.

## Median time (ms)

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

## Versions

| Language | Version |
| --- | --- |
| Yenscript | yenrun 0.1.0 |
| Lua | Lua 5.5.0  Copyright (C) 1994-2025 Lua.org, PUC-Rio |
| Python | Python 3.12.8 |
| Ruby | ruby 4.0.9 (2026-10-23 revision 3e93b23afc) +PRISM [x64-mingw-ucrt] |
| JavaScript | v20.17.0 |
| PHP | PHP 8.5.12 (cli) (built: Oct 26 2026 09:50:37) (ZTS Visual C++ 2022 x64) |
| VBScript | Windows Script Host 5.812 |
| PowerShell | 5.1.19041.6456 |

## Relative speed

Each cell is the language's median divided by the fastest median among languages that ran the benchmark in this run. Lower is better.

| Language | fib | loop | array | string |
| --- | ---: | ---: | ---: | ---: |
| Yenscript | 2.41x | 1.82x | 3.44x | 574.47x |
| Lua | 6.55x | 2.59x | 2.40x | 391.49x |
| Python | 13.68x | 14.58x | 8.29x | 1.81x |
| Ruby | 7.15x | 7.78x | 6.55x | 503.21x |
| JavaScript | 1.00x | 1.00x | 1.00x | 1.00x |
| PHP | 14.01x | 4.67x | 4.11x | 18.01x |
| VBScript | 72.08x | 27.34x | 27.60x | 49.87x |
| PowerShell | n/a | 29.77x | 21.72x | 868.63x |

## Workloads

- `fib`: recursive fib(32).
- `loop`: 10,000,000 iterations of a bounded integer loop.
- `array`: 2,000,000-element fill/update/sum.
- `string`: 10,000 concatenations of 'abcdefghij'.

Checksums were validated for every language: `fib=2178309`, `loop=997765`, `array=995781`, `string=100000`.

PowerShell's recursive function-call path is exceptionally slow: `fib(32)` takes about three minutes in Windows PowerShell 5.1, so it is omitted from the comparable suite. The PowerShell script keeps the function for manual testing but runs the other three workloads.

## Reproduce

```sh
python run.py --runs 3 --warmup 1
```
