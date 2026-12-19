# Yenscript benchmark results

Generated: 2026-12-19T12:08:29.827150+00:00

Host: 12th Gen Intel(R) Core(TM) i5-12450H; Windows-10-10.0.19045-SP0; 12 logical CPUs

Median of 3 measured runs after 1 warmup run(s); timings are measured inside each process and exclude interpreter startup.
Times are milliseconds; lower is better. `n/a` means the benchmark was intentionally skipped for that language.

## Median time (ms)

| Language | fib | loop | array | string |
| --- | ---: | ---: | ---: | ---: |
| Yenscript | 20.000 | 38.000 | 18.000 | 1.000 |
| Lua | 110.000 | 91.000 | 53.000 | 335.000 |
| Python | 229.258 | 522.249 | 206.223 | 1.983 |
| Ruby | 122.353 | 277.881 | 157.190 | 1062.412 |
| JavaScript | 17.507 | 33.515 | 22.738 | 1.996 |
| PHP | 232.850 | 161.498 | 98.553 | 37.935 |
| VBScript | 1156.250 | 851.562 | 589.844 | 273.438 |
| PowerShell | n/a | 1017.414 | 509.965 | 2325.398 |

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
| Yenscript | 1.14x | 1.13x | 1.00x | 1.00x |
| Lua | 6.28x | 2.72x | 2.94x | 335.00x |
| Python | 13.10x | 15.58x | 11.46x | 1.98x |
| Ruby | 6.99x | 8.29x | 8.73x | 1062.41x |
| JavaScript | 1.00x | 1.00x | 1.26x | 2.00x |
| PHP | 13.30x | 4.82x | 5.48x | 37.94x |
| VBScript | 66.05x | 25.41x | 32.77x | 273.44x |
| PowerShell | n/a | 30.36x | 28.33x | 2325.40x |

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
