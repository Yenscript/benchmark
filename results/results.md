# Yenscript benchmark results

Generated: 2026-12-23T17:14:24.437355+00:00

Host: 12th Gen Intel(R) Core(TM) i5-12450H; Windows-10-10.0.19045-SP0; 12 logical CPUs

Median of 3 measured runs after 1 warmup run(s); timings are measured inside each process and exclude interpreter startup.
Times are milliseconds; lower is better. `n/a` means the benchmark was intentionally skipped for that language.

## Median time (ms)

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

## Versions

| Language | Version |
| --- | --- |
| Yenscript | yenrun 0.1.0 |
| C# | 10.0.402 |
| F# | 10.0.402 |
| Lua | Lua 5.5.0  Copyright (C) 1994-2025 Lua.org, PUC-Rio |
| Python | Python 3.12.8 |
| Ruby | ruby 4.0.9 (2026-10-23 revision 3e93b23afc) +PRISM [x64-mingw-ucrt] |
| JavaScript | v20.17.0 |
| PHP | PHP 8.5.12 (cli) (built: Oct 26 2026 09:50:37) (ZTS Visual C++ 2022 x64) |
| VBScript | Windows Script Host 5.812 |
| PowerShell | 5.1.19041.6456 |

## Relative speed

Each cell is the language's median divided by the fastest median among languages that ran the benchmark in this run. Lower is better.

| Language | fib | loop | array | string | dispatch | collections | records |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Yenscript | 1.00x | 1.00x | 1.00x | n/a | 1.00x | 1.24x | 1.00x |
| C# | 1.05x | 4.09x | 1.27x | n/a | 3.25x | 1.98x | 1.13x |
| F# | 1.19x | 3.87x | 1.35x | n/a | 2.99x | 1.85x | 1.26x |
| Lua | 10.60x | 10.88x | 6.12x | n/a | 10.00x | 4.41x | 43.50x |
| Python | 21.61x | 61.80x | 23.80x | n/a | 74.03x | 2.23x | 35.96x |
| Ruby | 12.01x | 32.74x | 18.65x | n/a | 25.87x | 3.48x | 25.99x |
| JavaScript | 1.69x | 4.14x | 2.81x | n/a | 8.01x | 1.97x | 8.17x |
| PHP | 22.30x | 19.17x | 12.09x | n/a | 26.33x | 1.00x | 20.17x |
| VBScript | 112.50x | 107.42x | 73.24x | n/a | 164.06x | 38.94x | 62.50x |
| PowerShell | n/a | 125.05x | 61.06x | n/a | 165.15x | 5.46x | 54.89x |

## Workloads

- `fib`: recursive fib(32).
- `loop`: 10,000,000 iterations of a bounded integer loop.
- `array`: 2,000,000-element fill/update/sum.
- `string`: 20,000 concatenations of 'abcdefghij'.
- `dispatch`: 200,000 enum/switch/result state-machine steps.
- `collections`: 100,000-key string map and set operations.
- `records`: 200,000 record field updates and aggregation.

Checksums were validated for every language: `fib=2178309`, `loop=997765`, `array=995781`, `string=200000`, `dispatch=66652`, `collections=172229`, `records=983301`.

PowerShell's recursive function-call path is exceptionally slow: `fib(32)` takes about three minutes in Windows PowerShell 5.1, so it is omitted from the comparable suite. The PowerShell script keeps the function for manual testing but runs the other six workloads.

## Reproduce

```sh
python run.py --runs 3 --warmup 1
```
