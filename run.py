#!/usr/bin/env python3
"""Run the Yenscript cross-language benchmark suite.

Each language script measures its own benchmark bodies with a monotonic timer
and prints: name<TAB>microseconds<TAB>checksum. This harness starts a fresh
process per trial, verifies the checksums, takes the median of measured trials,
and writes machine-readable and Markdown results.
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import platform
import re
import shutil
import statistics
import subprocess
import sys
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parent
BENCHMARKS = (
    "fib",
    "loop",
    "array",
    "string",
    "dispatch",
    "collections",
    "records",
)
EXPECTED_CHECKSUMS = {
    "fib": 2178309,
    "loop": 997765,
    "array": 995781,
    "string": 200000,
    "dispatch": 66652,
    "collections": 172229,
    "records": 983301,
}
WORK = {
    "fib": "recursive fib(32)",
    "loop": "10,000,000 iterations of a bounded integer loop",
    "array": "2,000,000-element fill/update/sum",
    "string": "20,000 concatenations of 'abcdefghij'",
    "dispatch": "200,000 enum/switch/result state-machine steps",
    "collections": "100,000-key string map and set operations",
    "records": "200,000 record field updates and aggregation",
}
LANGUAGE_ORDER = [
    "yenscript",
    "csharp",
    "fsharp",
    "lua",
    "python",
    "ruby",
    "javascript",
    "php",
    "vbscript",
    "powershell",
]

# A PowerShell function call has very high overhead; fib(32) takes about
# three minutes in Windows PowerShell 5.1, so that one cell is intentionally
# omitted rather than holding up the suite or comparing unequal workloads.
LANGUAGE_SKIPS = {"powershell": {"fib"}}


@dataclass
class Language:
    key: str
    label: str
    source: Path
    command: list[str]
    version_command: list[str]
    skip: set[str]
    binary: str


def which_or(*candidates: str) -> str | None:
    for candidate in candidates:
        if not candidate:
            continue
        found = shutil.which(candidate)
        if found:
            return found
        path = Path(candidate)
        if path.is_file():
            return str(path)
    return None


def find_yenscript_tool(name: str, explicit: str | None) -> str | None:
    candidates = []
    if explicit:
        candidates.append(explicit)
    env_home = os.environ.get("YENSCRIPT_HOME")
    if env_home:
        candidates.append(str(Path(env_home) / "dist" / name))
        candidates.append(str(Path(env_home) / name))
    candidates.extend(
        [
            str(ROOT / "dist" / name),
            str(ROOT.parent / "Yenscript" / "dist" / name),
            str(Path.cwd() / "dist" / name),
        ]
    )
    for candidate in candidates:
        path = Path(candidate)
        if path.is_file():
            return str(path)
    return which_or(name)


def first_line(text: str) -> str:
    for line in text.splitlines():
        if line.strip():
            return line.strip()
    return "unknown"


def get_version(command: list[str]) -> str:
    try:
        completed = subprocess.run(
            command,
            cwd=ROOT,
            capture_output=True,
            text=True,
            errors="replace",
            timeout=20,
        )
        output = (completed.stdout or "") + "\n" + (completed.stderr or "")
        if Path(command[0]).name.lower().startswith("cscript"):
            match = re.search(r"\b(\d+\.\d+)\b", output)
            if match:
                return f"Windows Script Host {match.group(1)}"
        return first_line(output)
    except (OSError, subprocess.SubprocessError):
        return "unknown"


def host_info() -> dict[str, object]:
    info: dict[str, object] = {
        "os": platform.platform(),
        "machine": platform.machine(),
        "processor": platform.processor(),
        "cpuCount": os.cpu_count(),
    }
    # This optional probe gives a friendly CPU name on Windows; the harness
    # still works on other platforms if PowerShell is unavailable.
    powershell = which_or(
        "powershell",
        r"C:\Windows\System32\WindowsPowerShell\v1.0\powershell.exe",
    )
    if powershell:
        try:
            result = subprocess.run(
                [
                    powershell,
                    "-NoProfile",
                    "-Command",
                    "(Get-CimInstance Win32_Processor | Select-Object -First 1).Name",
                ],
                cwd=ROOT,
                capture_output=True,
                text=True,
                errors="replace",
                timeout=15,
            )
            name = next((line.strip() for line in result.stdout.splitlines() if line.strip()), "")
            if name:
                info["cpuModel"] = name
        except (OSError, subprocess.SubprocessError):
            pass
    return info


def build_dotnet_benchmark(
    dotnet: str, project: Path, output_dir: Path, assembly: str
) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    dll = output_dir / (assembly + ".dll")
    sources = [project] + list(project.parent.glob("*.cs")) + list(project.parent.glob("*.fs"))
    if dll.is_file() and all(
        source.stat().st_mtime <= dll.stat().st_mtime for source in sources
    ):
        return dll
    completed = subprocess.run(
        [
            dotnet,
            "build",
            str(project),
            "-c",
            "Release",
            "-o",
            str(output_dir),
            "--nologo",
            "--verbosity",
            "quiet",
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
        errors="replace",
        timeout=300,
    )
    if completed.returncode != 0 or not dll.is_file():
        raise RuntimeError(
            f"Failed to build {project}:\n{completed.stdout}\n{completed.stderr}"
        )
    return dll


def languages(args: argparse.Namespace) -> list[Language]:
    result: list[Language] = []
    user_home = Path.home()
    python = sys.executable or "python"
    result.append(
        Language(
            "python",
            "Python",
            ROOT / "benchmarks" / "python" / "bench.py",
            [python, str(ROOT / "benchmarks" / "python" / "bench.py")],
            [python, "--version"],
            set(),
            python,
        )
    )
    lua = which_or(
        "lua",
        str(user_home / "scoop" / "shims" / "lua.exe"),
    )
    if lua:
        result.append(
            Language(
                "lua",
                "Lua",
                ROOT / "benchmarks" / "lua" / "bench.lua",
                [lua, str(ROOT / "benchmarks" / "lua" / "bench.lua")],
                [lua, "-v"],
                set(),
                lua,
            )
        )
    ruby = which_or(
        "ruby",
        str(user_home / "scoop" / "apps" / "ruby" / "current" / "bin" / "ruby.exe"),
    )
    if ruby:
        result.append(
            Language(
                "ruby",
                "Ruby",
                ROOT / "benchmarks" / "ruby" / "bench.rb",
                [ruby, str(ROOT / "benchmarks" / "ruby" / "bench.rb")],
                [ruby, "--version"],
                set(),
                ruby,
            )
        )
    node = which_or("node")
    if node:
        result.append(
            Language(
                "javascript",
                "JavaScript",
                ROOT / "benchmarks" / "javascript" / "bench.js",
                [node, str(ROOT / "benchmarks" / "javascript" / "bench.js")],
                [node, "--version"],
                set(),
                node,
            )
        )
    php = which_or("php", str(user_home / "scoop" / "shims" / "php.exe"))
    if php:
        result.append(
            Language(
                "php",
                "PHP",
                ROOT / "benchmarks" / "php" / "bench.php",
                [php, str(ROOT / "benchmarks" / "php" / "bench.php")],
                [php, "--version"],
                set(),
                php,
            )
        )
    cscript = which_or("cscript", r"C:\Windows\System32\cscript.exe")
    if cscript:
        result.append(
            Language(
                "vbscript",
                "VBScript",
                ROOT / "benchmarks" / "vbscript" / "bench.vbs",
                [cscript, "//nologo", str(ROOT / "benchmarks" / "vbscript" / "bench.vbs")],
                [cscript],
                set(),
                cscript,
            )
        )
    powershell = which_or(
        "powershell",
        r"C:\Windows\System32\WindowsPowerShell\v1.0\powershell.exe",
    )
    if powershell:
        result.append(
            Language(
                "powershell",
                "PowerShell",
                ROOT / "benchmarks" / "powershell" / "bench.ps1",
                [
                    powershell,
                    "-NoProfile",
                    "-ExecutionPolicy",
                    "Bypass",
                    "-File",
                    str(ROOT / "benchmarks" / "powershell" / "bench.ps1"),
                ],
                [
                    powershell,
                    "-NoProfile",
                    "-Command",
                    "$PSVersionTable.PSVersion.ToString()",
                ],
                LANGUAGE_SKIPS.get("powershell", set()),
                powershell,
            )
        )
    dotnet = which_or("dotnet")
    if dotnet:
        csharp_source = ROOT / "benchmarks" / "csharp" / "Program.cs"
        csharp_dll = build_dotnet_benchmark(
            dotnet,
            ROOT / "benchmarks" / "csharp" / "Bench.csproj",
            ROOT / "build" / "csharp",
            "Bench",
        )
        result.append(
            Language(
                "csharp",
                "C#",
                csharp_source,
                [dotnet, str(csharp_dll)],
                [dotnet, "--version"],
                set(),
                dotnet,
            )
        )
        fsharp_source = ROOT / "benchmarks" / "fsharp" / "Program.fs"
        fsharp_dll = build_dotnet_benchmark(
            dotnet,
            ROOT / "benchmarks" / "fsharp" / "Bench.fsproj",
            ROOT / "build" / "fsharp",
            "BenchFSharp",
        )
        result.append(
            Language(
                "fsharp",
                "F#",
                fsharp_source,
                [dotnet, str(fsharp_dll)],
                [dotnet, "--version"],
                set(),
                dotnet,
            )
        )
    yenscriptc = find_yenscript_tool("yenscriptc.exe", args.yenscriptc)
    yenrun = find_yenscript_tool("yenrun.exe", args.yenrun)
    if yenscriptc and yenrun:
        ys_source = ROOT / "benchmarks" / "yenscript" / "bench.ys"
        build_dir = ROOT / "build" / "yenscript"
        build_dir.mkdir(parents=True, exist_ok=True)
        wasm = build_dir / "bench.wasm"
        build = subprocess.run(
            [yenscriptc, "build", str(ys_source), "-o", str(wasm)],
            cwd=ROOT,
            capture_output=True,
            text=True,
            errors="replace",
            timeout=120,
        )
        if build.returncode != 0 or not wasm.is_file():
            raise RuntimeError(
                "Failed to compile benchmarks/yenscript/bench.ys:\n"
                + (build.stdout or "")
                + (build.stderr or "")
            )
        result.append(
            Language(
                "yenscript",
                "Yenscript",
                ys_source,
                [
                    yenrun,
                    "run",
                    str(wasm),
                    "--no-fuel",
                    "--signals-traps",
                    "--max-memory-mib",
                    "512",
                ],
                [yenrun, "--version"],
                set(),
                yenrun,
            )
        )
    # Keep the presentation order independent of discovery order.
    result.sort(key=lambda item: LANGUAGE_ORDER.index(item.key))
    return result


def parse_bench_output(output: str, language: Language) -> dict[str, tuple[int, int]]:
    found: dict[str, tuple[int, int]] = {}
    for line in output.splitlines():
        parts = line.strip().split("\t")
        if len(parts) != 3 or parts[0] not in BENCHMARKS:
            continue
        name = parts[0]
        try:
            elapsed_us = int(parts[1])
            checksum = int(parts[2])
        except ValueError:
            continue
        found[name] = (elapsed_us, checksum)
    expected = set(BENCHMARKS) - language.skip
    missing = expected - set(found)
    if missing:
        raise RuntimeError(
            f"{language.key}: missing benchmark output for {', '.join(sorted(missing))}\n{output}"
        )
    for name, (_, checksum) in found.items():
        if checksum != EXPECTED_CHECKSUMS[name]:
            raise RuntimeError(
                f"{language.key}: {name} checksum {checksum}, expected {EXPECTED_CHECKSUMS[name]}"
            )
    return found


def run_language(
    language: Language,
    runs: int,
    warmups: int,
    timeout: float,
) -> tuple[dict[str, dict[str, object]], list[str]]:
    print(f"running {language.key} ({language.label})...", file=sys.stderr)
    for _ in range(warmups):
        completed = subprocess.run(
            language.command,
            cwd=ROOT,
            capture_output=True,
            text=True,
            errors="replace",
            timeout=timeout,
        )
        if completed.returncode != 0:
            raise RuntimeError(
                f"{language.key}: warmup failed with exit code {completed.returncode}\n"
                + completed.stdout
                + completed.stderr
            )
        parse_bench_output(completed.stdout, language)

    samples: dict[str, list[int]] = {name: [] for name in BENCHMARKS}
    for _ in range(runs):
        completed = subprocess.run(
            language.command,
            cwd=ROOT,
            capture_output=True,
            text=True,
            errors="replace",
            timeout=timeout,
        )
        if completed.returncode != 0:
            raise RuntimeError(
                f"{language.key}: benchmark failed with exit code {completed.returncode}\n"
                + completed.stdout
                + completed.stderr
            )
        values = parse_bench_output(completed.stdout, language)
        for name, (elapsed_us, _) in values.items():
            samples[name].append(elapsed_us)

    result: dict[str, dict[str, object]] = {}
    for name in BENCHMARKS:
        if name in language.skip:
            result[name] = {"skipped": True}
            continue
        elapsed = samples[name]
        result[name] = {
            "medianUs": int(statistics.median(elapsed)),
            "minUs": min(elapsed),
            "maxUs": max(elapsed),
            "runsUs": elapsed,
        }
    return result, []


def format_ms(microseconds: object) -> str:
    if not isinstance(microseconds, (int, float)):
        return "n/a"
    if microseconds == 0:
        return "<0.001"
    return f"{microseconds / 1000.0:.3f}"


def markdown_report(data: dict[str, object]) -> str:
    results = data["results"]
    assert isinstance(results, dict)
    labels = data["languages"]
    assert isinstance(labels, dict)
    host = data["host"]
    assert isinstance(host, dict)
    host_description = (
        f"{host.get('cpuModel') or host.get('processor') or 'unknown CPU'}; "
        f"{host.get('os')}; {host.get('cpuCount')} logical CPUs"
    )

    lines = [
        "# Yenscript benchmark results",
        "",
        f"Generated: {data['generatedAtUtc']}",
        "",
        f"Host: {host_description}",
        "",
        f"Median of {data['runs']} measured runs after {data['warmups']} warmup run(s); "
        "timings are measured inside each process and exclude interpreter startup.",
        "Times are milliseconds; lower is better. `n/a` means the benchmark was "
        "intentionally skipped for that language.",
        "",
        "## Median time (ms)",
        "",
        "| Language | " + " | ".join(BENCHMARKS) + " |",
        "| --- | " + " | ".join(["---:"] * len(BENCHMARKS)) + " |",
    ]
    for key in LANGUAGE_ORDER:
        if key not in results:
            continue
        row = results[key]
        cells = []
        for name in BENCHMARKS:
            value = row.get(name, {})
            cells.append("n/a" if value.get("skipped") else format_ms(value.get("medianUs")))
        lines.append(f"| {labels[key]['label']} | " + " | ".join(cells) + " |")

    lines.extend(
        [
            "",
            "## Versions",
            "",
            "| Language | Version |",
            "| --- | --- |",
        ]
    )
    for key in LANGUAGE_ORDER:
        if key in labels:
            version = str(labels[key].get("version", "unknown")).replace("|", "\\|")
            lines.append(f"| {labels[key]['label']} | {version} |")

    lines.extend(
        [
            "",
            "## Relative speed",
            "",
            "Each cell is the language's median divided by the fastest median among "
            "languages that ran the benchmark in this run. Lower is better.",
            "",
            "| Language | " + " | ".join(BENCHMARKS) + " |",
            "| --- | " + " | ".join(["---:"] * len(BENCHMARKS)) + " |",
        ]
    )
    fastest: dict[str, int] = {}
    for name in BENCHMARKS:
        candidates = [
            row[name]["medianUs"]
            for row in results.values()
            if name in row and not row[name].get("skipped")
        ]
        if candidates:
            fastest[name] = min(candidates)
    for key in LANGUAGE_ORDER:
        if key not in results:
            continue
        row = results[key]
        cells = []
        for name in BENCHMARKS:
            value = row.get(name, {})
            if value.get("skipped"):
                cells.append("n/a")
            elif fastest[name] <= 0:
                cells.append("n/a")
            else:
                cells.append(f"{value['medianUs'] / fastest[name]:.2f}x")
        lines.append(f"| {labels[key]['label']} | " + " | ".join(cells) + " |")

    lines.extend(
        [
            "",
            "## Workloads",
            "",
        ]
    )
    for name in BENCHMARKS:
        lines.append(f"- `{name}`: {WORK[name]}.")
    lines.extend(
        [
            "",
            "Checksums were validated for every language: "
            + ", ".join(f"`{name}={EXPECTED_CHECKSUMS[name]}`" for name in BENCHMARKS)
            + ".",
            "",
            "PowerShell's recursive function-call path is exceptionally slow: "
            "`fib(32)` takes about three minutes in Windows PowerShell 5.1, so it is "
            "omitted from the comparable suite. The PowerShell script keeps the "
            "function for manual testing but runs the other six workloads.",
            "",
            "## Reproduce",
            "",
            "```sh",
            "python run.py --runs 3 --warmup 1",
            "```",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runs", type=int, default=3, help="measured trials (default: 3)")
    parser.add_argument("--warmup", type=int, default=1, help="warmup trials (default: 1)")
    parser.add_argument("--timeout", type=float, default=180.0, help="per-process timeout seconds")
    parser.add_argument("--yenscriptc", help="path to yenscriptc.exe")
    parser.add_argument("--yenrun", help="path to yenrun.exe")
    parser.add_argument("--out-dir", type=Path, default=ROOT / "results")
    args = parser.parse_args()

    if args.runs < 1:
        parser.error("--runs must be at least 1")
    if args.warmup < 0:
        parser.error("--warmup must be non-negative")

    found = languages(args)
    for language in found:
        if not language.source.is_file():
            raise FileNotFoundError(f"missing benchmark source: {language.source}")
    if not found:
        print("No language runtimes were found.", file=sys.stderr)
        return 2

    metadata: dict[str, dict[str, str]] = {}
    results: dict[str, dict[str, dict[str, object]]] = {}
    skipped: dict[str, str] = {}
    for language in found:
        metadata[language.key] = {
            "label": language.label,
            "version": get_version(language.version_command),
            "binary": language.binary,
            "source": str(language.source.relative_to(ROOT)),
        }
        results[language.key] = {}
    for language in found:
        try:
            row, _ = run_language(language, args.runs, args.warmup, args.timeout)
            results[language.key] = row
        except Exception as error:  # keep other languages runnable
            skipped[language.key] = str(error)
            print(f"skipped {language.key}: {error}", file=sys.stderr)

    data = {
        "schemaVersion": 1,
        "generatedAtUtc": datetime.now(timezone.utc).isoformat(),
        "host": host_info(),
        "runs": args.runs,
        "warmups": args.warmup,
        "languages": metadata,
        "benchmarks": WORK,
        "expectedChecksums": EXPECTED_CHECKSUMS,
        "results": results,
        "skipped": skipped,
    }
    args.out_dir.mkdir(parents=True, exist_ok=True)
    (args.out_dir / "results.json").write_text(
        json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    (args.out_dir / "results.md").write_text(markdown_report(data), encoding="utf-8")

    with (args.out_dir / "results.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["language", "benchmark", "median_us", "min_us", "max_us"])
        for key in LANGUAGE_ORDER:
            if key not in results:
                continue
            for name in BENCHMARKS:
                value = results[key].get(name, {})
                if value.get("skipped"):
                    writer.writerow([key, name, "skipped", "", ""])
                elif "medianUs" in value:
                    writer.writerow(
                        [key, name, value["medianUs"], value["minUs"], value["maxUs"]]
                    )

    print(f"wrote {args.out_dir / 'results.md'}")
    return 1 if skipped else 0


if __name__ == "__main__":
    raise SystemExit(main())
