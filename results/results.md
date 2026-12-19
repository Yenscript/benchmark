# Yenscript benchmark results

Generated: 2026-12-19T13:01:10.109842+00:00

Host: 12th Gen Intel(R) Core(TM) i5-12450H; Windows-10-10.0.19045-SP0; 12 logical CPUs

Median of 3 measured runs after 1 warmup run(s); timings are measured inside each process and exclude interpreter startup.
Times are milliseconds; lower is better. `n/a` means the benchmark was intentionally skipped for that language.

## Median time (ms)

| Language | fib | loop | array | string |
| --- | ---: | ---: | ---: | ---: |
| Yenscript | 16.000 | 34.000 | 14.000 | <0.001 |
| Lua | 109.000 | 92.000 | 54.000 | 339.000 |
| Python | 238.964 | 517.499 | 206.455 | 1.800 |
| Ruby | 123.478 | 339.946 | 174.802 | 1085.008 |
| JavaScript | 17.167 | 34.002 | 23.186 | 2.278 |
| PHP | 234.606 | 161.420 | 98.107 | 35.850 |
| VBScript | 1128.906 | 808.594 | 570.312 | 292.969 |
| PowerShell | n/a | 968.641 | 473.732 | 1952.201 |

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
| Yenscript | 1.00x | 1.00x | 1.00x | n/a |
| Lua | 6.81x | 2.71x | 3.86x | n/a |
| Python | 14.94x | 15.22x | 14.75x | n/a |
| Ruby | 7.72x | 10.00x | 12.49x | n/a |
| JavaScript | 1.07x | 1.00x | 1.66x | n/a |
| PHP | 14.66x | 4.75x | 7.01x | n/a |
| VBScript | 70.56x | 23.78x | 40.74x | n/a |
| PowerShell | n/a | 28.49x | 33.84x | n/a |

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
