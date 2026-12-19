# Legacy benchmarks

These benchmarks were moved here from the Yenscript and Yenrun repositories.

- [ownership-benchmark.md](ownership-benchmark.md) — Legacy/MAOM/AAOM ownership
  and DOD benchmarks, with source programs under `yenrun/benchmarks/OwnershipBenchmark/`.
- [aom.md](aom.md) — AOM documentation including the historical AOM benchmark.
  Its `AomBenchmark` program is under `yenrun/benchmarks/AomBenchmark/`.

The C# benchmark projects reference `Yenrun.Core` and test fixtures from a
sibling `Yenrun` checkout:

```text
../Yenrun/src/Yenrun.Core/Yenrun.Core.fsproj
../Yenrun/tests/Yenrun.Tests/fixtures/aom-api.wasm
```

They are not part of the cross-language benchmark run by [../run.py](../run.py).
