# Yenscript benchmark results

Generated: 2026-12-23T17:03:00.182859+00:00

Host: 12th Gen Intel(R) Core(TM) i5-12450H; Windows-10-10.0.19045-SP0; 12 logical CPUs

Median of 3 measured runs after 1 warmup run(s); timings are measured inside each process and exclude interpreter startup.
Times are milliseconds; lower is better. `n/a` means the benchmark was intentionally skipped for that language.

## Median time (ms)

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
| Yenscript | 1.00x | 1.00x | 1.00x | n/a | 1.00x | 1.15x | 1.00x |
| C# | 1.05x | 3.99x | 1.31x | n/a | 1.00x | 1.93x | 1.14x |
| F# | 1.15x | 3.91x | 1.27x | n/a | 1.07x | 1.96x | 1.34x |
| Lua | 10.40x | 10.50x | 6.12x | n/a | 3.34x | 4.25x | 44.00x |
| Python | 22.35x | 61.60x | 25.35x | n/a | 27.41x | 2.65x | 34.73x |
| Ruby | 12.68x | 38.94x | 20.03x | n/a | 9.60x | 4.07x | 27.77x |
| JavaScript | 2.02x | 4.57x | 3.24x | n/a | 3.49x | 3.16x | 7.56x |
| PHP | 23.75x | 20.17x | 11.70x | n/a | 9.61x | 1.00x | 20.53x |
| VBScript | 118.75x | 109.38x | 74.22x | n/a | 57.48x | 38.59x | 66.41x |
| PowerShell | n/a | 130.45x | 63.04x | n/a | 58.57x | 5.44x | 57.88x |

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
