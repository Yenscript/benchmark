# Yenscript benchmark results

Generated: 2026-12-19T10:14:17.051325+00:00

Host: 12th Gen Intel(R) Core(TM) i5-12450H; Windows-10-10.0.19045-SP0; 12 logical CPUs

Median of 3 measured runs after 1 warmup run(s); timings are measured inside each process and exclude interpreter startup.
Times are milliseconds; lower is better. `n/a` means the benchmark was intentionally skipped for that language.

## Median time (ms)

| Language | fib | loop | array | string |
| --- | ---: | ---: | ---: | ---: |
| Yenscript | 36.000 | 55.000 | 70.000 | <0.001 |
| Lua | 98.000 | 81.000 | 47.000 | 285.000 |
| Python | 204.113 | 451.133 | 177.232 | 1.614 |
| Ruby | 106.347 | 240.831 | 137.992 | 944.339 |
| JavaScript | 15.093 | 31.797 | 20.359 | 1.975 |
| PHP | 205.305 | 143.966 | 85.132 | 34.423 |
| VBScript | 1023.438 | 777.344 | 535.156 | 210.938 |
| PowerShell | n/a | 911.215 | 441.890 | 1752.420 |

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
| Yenscript | 2.39x | 1.73x | 3.44x | n/a |
| Lua | 6.49x | 2.55x | 2.31x | n/a |
| Python | 13.52x | 14.19x | 8.71x | n/a |
| Ruby | 7.05x | 7.57x | 6.78x | n/a |
| JavaScript | 1.00x | 1.00x | 1.00x | n/a |
| PHP | 13.60x | 4.53x | 4.18x | n/a |
| VBScript | 67.81x | 24.45x | 26.29x | n/a |
| PowerShell | n/a | 28.66x | 21.70x | n/a |

## Workloads

- `fib`: recursive fib(32).
- `loop`: 10,000,000 iterations of a bounded integer loop.
- `array`: 2,000,000-element fill/update/sum.
- `string`: 20,000 concatenations of 'abcdefghij'.

Checksums were validated for every language: `fib=2178309`, `loop=997765`, `array=995781`, `string=200000`.

PowerShell's recursive function-call path is exceptionally slow: `fib(32)` takes about three minutes in Windows PowerShell 5.1, so it is omitted from the comparable suite. The PowerShell script keeps the function for manual testing but runs the other three workloads.

## Reproduce

```sh
python run.py --runs 3 --warmup 1
```
