using System.Diagnostics;

namespace CrossLanguageBenchmarks;

internal static class Program
{
    private const int FibN = 32;
    private const int LoopN = 10_000_000;
    private const int ArrayN = 2_000_000;
    private const int StringN = 20_000;
    private const int DispatchN = 200_000;
    private const int CollectionsN = 100_000;
    private const int RecordsN = 200_000;
    private const string Piece = "abcdefghij";
    private const int Mod = 1_000_003;

    private enum Mode { Idle = 0, Running = 1, Paused = 2 }

    private readonly record struct StepResult(bool Ok, int Value);

    private struct Point
    {
        public int X;
        public int Y;
    }

    private static int Main()
    {
        Run("fib", () => Fib(FibN));
        Run("loop", () => BenchLoop(LoopN));
        Run("array", () => BenchArray(ArrayN));
        Run("string", () => BenchString(StringN));
        Run("dispatch", () => BenchDispatch(DispatchN));
        Run("collections", () => BenchCollections(CollectionsN));
        Run("records", () => BenchRecords(RecordsN));
        return 0;
    }

    private static void Run(string name, Func<int> body)
    {
        var started = Stopwatch.GetTimestamp();
        var checksum = body();
        var elapsed = Stopwatch.GetElapsedTime(started);
        Console.WriteLine($"{name}\t{(long)Math.Round(elapsed.TotalMicroseconds)}\t{checksum}");
    }

    private static int Fib(int n)
    {
        if (n < 2) return n;
        return Fib(n - 1) + Fib(n - 2);
    }

    private static int BenchLoop(int n)
    {
        var total = 0;
        for (var i = 0; i < n; i += 1)
            total = (total + (i % 97)) % Mod;
        return total;
    }

    private static int BenchArray(int n)
    {
        var values = new int[n];
        for (var i = 0; i < n; i += 1)
            values[i] = i % 251;

        var total = 0;
        for (var i = 0; i < n; i += 1)
        {
            var value = (values[i] + 1) % 251;
            values[i] = value;
            total = (total + value) % Mod;
        }
        return total;
    }

    private static int BenchString(int n)
    {
        var text = "";
        for (var i = 0; i < n; i += 1)
            text += Piece;
        return text.Length;
    }

    private static Mode NextMode(Mode mode) =>
        (Mode)(((int)mode + 1) % 3);

    private static StepResult Weigh(Mode mode, int i)
    {
        var value = mode switch
        {
            Mode.Idle => i % 97,
            Mode.Running => (i % 89) + 1,
            Mode.Paused => (i % 83) + 2,
            _ => 0,
        };
        return mode == Mode.Idle && value == 0
            ? new StepResult(false, 0)
            : new StepResult(true, value);
    }

    private static int BenchDispatch(int n)
    {
        var total = 0;
        var mode = Mode.Idle;
        for (var i = 0; i < n; i += 1)
        {
            var result = Weigh(mode, i);
            total = (total + (result.Ok ? result.Value : 1)) % Mod;
            mode = NextMode(mode);
        }
        return total;
    }

    private static int BenchCollections(int n)
    {
        var mapping = new Dictionary<string, int>();
        for (var i = 0; i < n; i += 1)
            mapping["k" + i.ToString(System.Globalization.CultureInfo.InvariantCulture)] = (i * 7) % 1009;

        var total = 0;
        for (var i = 0; i < n; i += 1)
            total = (total + mapping["k" + i.ToString(System.Globalization.CultureInfo.InvariantCulture)]) % Mod;

        var seen = new HashSet<string>();
        for (var i = 0; i < n; i += 1)
            seen.Add("k" + i.ToString(System.Globalization.CultureInfo.InvariantCulture));
        for (var i = 0; i < n; i += 1)
            if (seen.Contains("k" + i.ToString(System.Globalization.CultureInfo.InvariantCulture)))
                total = (total + 1) % Mod;

        for (var i = 0; i < n; i += 1)
            mapping["k" + i.ToString(System.Globalization.CultureInfo.InvariantCulture)] =
                mapping["k" + i.ToString(System.Globalization.CultureInfo.InvariantCulture)] + 3;
        for (var i = 0; i < n; i += 1)
            total = (total + mapping["k" + i.ToString(System.Globalization.CultureInfo.InvariantCulture)]) % Mod;
        return total;
    }

    private static int BenchRecords(int n)
    {
        var points = new Point[n];
        for (var i = 0; i < n; i += 1)
            points[i] = new Point { X = i % 251, Y = (i * 3) % 251 };

        for (var i = 0; i < n; i += 1)
        {
            points[i].X = (points[i].X + 1) % 251;
            points[i].Y = (points[i].Y + 2) % 251;
        }

        var total = 0;
        for (var i = 0; i < n; i += 1)
            total = (total + points[i].X * 3 + points[i].Y) % Mod;
        return total;
    }
}
