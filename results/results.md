# Yenscript benchmark results

Generated: 2026-12-19T10:37:20.845830+00:00

Host: 12th Gen Intel(R) Core(TM) i5-12450H; Windows-10-10.0.19045-SP0; 12 logical CPUs

Median of 3 measured runs after 1 warmup run(s); timings are measured inside each process and exclude interpreter startup.
Times are milliseconds; lower is better. `n/a` means the benchmark was intentionally skipped for that language.

## Median time (ms)

| Language | fib | loop | array | string |
| --- | ---: | ---: | ---: | ---: |
| Yenscript | 37.000 | 55.000 | 28.000 | 1.000 |
| Lua | 101.000 | 79.000 | 61.000 | 285.000 |
| Python | 202.763 | 449.093 | 174.906 | 1.660 |
| Ruby | 106.269 | 235.161 | 137.389 | 918.183 |
| JavaScript | 15.558 | 31.218 | 21.040 | 1.691 |
| PHP | 212.894 | 144.279 | 85.323 | 33.951 |
| VBScript | 1023.438 | 773.438 | 535.156 | 207.031 |
| PowerShell | n/a | 912.867 | 438.566 | 1739.261 |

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
| Yenscript | 2.38x | 1.76x | 1.33x | 1.00x |
| Lua | 6.49x | 2.53x | 2.90x | 285.00x |
| Python | 13.03x | 14.39x | 8.31x | 1.66x |
| Ruby | 6.83x | 7.53x | 6.53x | 918.18x |
| JavaScript | 1.00x | 1.00x | 1.00x | 1.69x |
| PHP | 13.68x | 4.62x | 4.06x | 33.95x |
| VBScript | 65.78x | 24.78x | 25.44x | 207.03x |
| PowerShell | n/a | 29.24x | 20.84x | 1739.26x |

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
