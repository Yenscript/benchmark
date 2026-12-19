# Yenscript benchmark results

Generated: 2026-12-19T12:39:25.247793+00:00

Host: 12th Gen Intel(R) Core(TM) i5-12450H; Windows-10-10.0.19045-SP0; 12 logical CPUs

Median of 3 measured runs after 1 warmup run(s); timings are measured inside each process and exclude interpreter startup.
Times are milliseconds; lower is better. `n/a` means the benchmark was intentionally skipped for that language.

## Median time (ms)

| Language | fib | loop | array | string |
| --- | ---: | ---: | ---: | ---: |
| Yenscript | 15.000 | 34.000 | 13.000 | 1.000 |
| Lua | 101.000 | 82.000 | 49.000 | 301.000 |
| Python | 211.743 | 471.380 | 181.636 | 1.646 |
| Ruby | 108.715 | 246.826 | 142.857 | 958.026 |
| JavaScript | 15.457 | 32.751 | 21.248 | 1.688 |
| PHP | 214.161 | 150.150 | 89.521 | 35.276 |
| VBScript | 1089.844 | 796.875 | 550.781 | 226.562 |
| PowerShell | n/a | 941.509 | 464.348 | 1910.500 |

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
| Yenscript | 1.00x | 1.04x | 1.00x | 1.00x |
| Lua | 6.73x | 2.50x | 3.77x | 301.00x |
| Python | 14.12x | 14.39x | 13.97x | 1.65x |
| Ruby | 7.25x | 7.54x | 10.99x | 958.03x |
| JavaScript | 1.03x | 1.00x | 1.63x | 1.69x |
| PHP | 14.28x | 4.58x | 6.89x | 35.28x |
| VBScript | 72.66x | 24.33x | 42.37x | 226.56x |
| PowerShell | n/a | 28.75x | 35.72x | 1910.50x |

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
