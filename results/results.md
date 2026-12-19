# Yenscript benchmark results

Generated: 2026-12-19T11:59:20.003750+00:00

Host: 12th Gen Intel(R) Core(TM) i5-12450H; Windows-10-10.0.19045-SP0; 12 logical CPUs

Median of 3 measured runs after 1 warmup run(s); timings are measured inside each process and exclude interpreter startup.
Times are milliseconds; lower is better. `n/a` means the benchmark was intentionally skipped for that language.

## Median time (ms)

| Language | fib | loop | array | string |
| --- | ---: | ---: | ---: | ---: |
| Yenscript | 36.000 | 35.000 | 21.000 | 1.000 |
| Lua | 109.000 | 82.000 | 48.000 | 286.000 |
| Python | 204.430 | 456.697 | 176.812 | 1.601 |
| Ruby | 106.534 | 238.450 | 139.892 | 945.381 |
| JavaScript | 15.303 | 32.788 | 20.595 | 1.826 |
| PHP | 273.883 | 219.110 | 127.033 | 34.236 |
| VBScript | 1054.688 | 761.719 | 535.156 | 214.844 |
| PowerShell | n/a | 949.067 | 482.614 | 1953.839 |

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
| Yenscript | 2.35x | 1.07x | 1.02x | 1.00x |
| Lua | 7.12x | 2.50x | 2.33x | 286.00x |
| Python | 13.36x | 13.93x | 8.59x | 1.60x |
| Ruby | 6.96x | 7.27x | 6.79x | 945.38x |
| JavaScript | 1.00x | 1.00x | 1.00x | 1.83x |
| PHP | 17.90x | 6.68x | 6.17x | 34.24x |
| VBScript | 68.92x | 23.23x | 25.98x | 214.84x |
| PowerShell | n/a | 28.95x | 23.43x | 1953.84x |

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
