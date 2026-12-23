# Yenscript benchmark results

Generated: 2026-12-23T16:17:01.935311+00:00

Host: 12th Gen Intel(R) Core(TM) i5-12450H; Windows-10-10.0.19045-SP0; 12 logical CPUs

Median of 3 measured runs after 1 warmup run(s); timings are measured inside each process and exclude interpreter startup.
Times are milliseconds; lower is better. `n/a` means the benchmark was intentionally skipped for that language.

## Median time (ms)

| Language | fib | loop | array | string | dispatch | collections | records |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Yenscript | 16.000 | 34.000 | 13.000 | 1.000 | 6.000 | 89.000 | 10.000 |
| C# | 10.133 | 32.342 | 10.650 | 349.166 | 3.367 | 16.155 | 2.895 |
| F# | 11.752 | 32.823 | 9.897 | 348.242 | 3.294 | 16.630 | 3.172 |
| Lua | 105.000 | 85.000 | 57.000 | 317.000 | 11.000 | 14.000 | 53.000 |
| Python | 222.381 | 495.670 | 195.729 | 1.702 | 74.343 | 84.938 | 70.954 |
| Ruby | 116.634 | 260.774 | 151.048 | 1005.025 | 26.877 | 120.051 | 50.060 |
| JavaScript | 16.533 | 33.764 | 21.947 | 2.048 | 7.413 | 55.045 | 21.275 |
| PHP | 224.538 | 153.918 | 91.669 | 37.833 | 30.757 | 27.144 | 38.185 |
| VBScript | 1132.812 | 851.562 | 585.938 | 226.562 | 171.875 | 9640.625 | 125.000 |
| PowerShell | n/a | 1005.221 | 564.045 | 2110.828 | 169.220 | 163.772 | 148.272 |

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
| Yenscript | 1.58x | 1.05x | 1.31x | 1.00x | 1.82x | 6.36x | 3.45x |
| C# | 1.00x | 1.00x | 1.08x | 349.17x | 1.02x | 1.15x | 1.00x |
| F# | 1.16x | 1.01x | 1.00x | 348.24x | 1.00x | 1.19x | 1.10x |
| Lua | 10.36x | 2.63x | 5.76x | 317.00x | 3.34x | 1.00x | 18.31x |
| Python | 21.95x | 15.33x | 19.78x | 1.70x | 22.57x | 6.07x | 24.51x |
| Ruby | 11.51x | 8.06x | 15.26x | 1005.02x | 8.16x | 8.58x | 17.29x |
| JavaScript | 1.63x | 1.04x | 2.22x | 2.05x | 2.25x | 3.93x | 7.35x |
| PHP | 22.16x | 4.76x | 9.26x | 37.83x | 9.34x | 1.94x | 13.19x |
| VBScript | 111.79x | 26.33x | 59.20x | 226.56x | 52.18x | 688.62x | 43.18x |
| PowerShell | n/a | 31.08x | 56.99x | 2110.83x | 51.37x | 11.70x | 51.22x |

## Workloads

- `fib`: recursive fib(32).
- `loop`: 10,000,000 iterations of a bounded integer loop.
- `array`: 2,000,000-element fill/update/sum.
- `string`: 20,000 concatenations of 'abcdefghij'.
- `dispatch`: 200,000 enum/switch/result state-machine steps.
- `collections`: 200,000-key map and set operations.
- `records`: 200,000 record field updates and aggregation.

Checksums were validated for every language: `fib=2178309`, `loop=997765`, `array=995781`, `string=200000`, `dispatch=66652`, `collections=363478`, `records=983301`.

PowerShell's recursive function-call path is exceptionally slow: `fib(32)` takes about three minutes in Windows PowerShell 5.1, so it is omitted from the comparable suite. The PowerShell script keeps the function for manual testing but runs the other six workloads.

## Reproduce

```sh
python run.py --runs 3 --warmup 1
```
