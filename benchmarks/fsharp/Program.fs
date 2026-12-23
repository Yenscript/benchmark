module CrossLanguageBenchmarks

open System
open System.Collections.Generic
open System.Diagnostics

let fibN = 32
let loopN = 10_000_000
let arrayN = 2_000_000
let stringN = 20_000
let dispatchN = 200_000
let collectionsN = 100_000
let recordsN = 200_000
let piece = "abcdefghij"
let modulo = 1_000_003

type Mode =
    | Idle = 0
    | Running = 1
    | Paused = 2

[<Struct>]
type Point =
    { mutable X: int
      mutable Y: int }

let run name (body: unit -> int) =
    let started = Stopwatch.GetTimestamp()
    let checksum = body ()
    let elapsed = Stopwatch.GetElapsedTime(started)
    printfn "%s\t%d\t%d" name (int64 (Math.Round(elapsed.TotalMicroseconds))) checksum

let rec fib n =
    if n < 2 then n else fib (n - 1) + fib (n - 2)

let benchLoop n =
    let mutable total = 0
    for i in 0 .. n - 1 do
        total <- (total + (i % 97)) % modulo
    total

let benchArray n =
    let values = Array.zeroCreate<int> n
    for i in 0 .. n - 1 do
        values[i] <- i % 251
    let mutable total = 0
    for i in 0 .. n - 1 do
        let value = (values[i] + 1) % 251
        values[i] <- value
        total <- (total + value) % modulo
    total

let benchString n =
    let mutable text = ""
    for _ in 0 .. n - 1 do
        text <- text + piece
    text.Length

let nextMode (mode: Mode) =
    enum<Mode>(((int mode + 1) % 3))

let weigh (mode: Mode) (i: int) : Result<int, string> =
    let value =
        match mode with
        | Mode.Idle -> i % 97
        | Mode.Running -> i % 89 + 1
        | _ -> i % 83 + 2
    if mode = Mode.Idle && value = 0 then Error "idle-zero" else Ok value

let benchDispatch n =
    let mutable total = 0
    let mutable mode = Mode.Idle
    for i in 0 .. n - 1 do
        let value =
            match weigh mode i with
            | Ok value -> value
            | Error _ -> 1
        total <- (total + value) % modulo
        mode <- nextMode mode
    total

let benchCollections n =
    let mapping = Dictionary<string, int>()
    for i in 0 .. n - 1 do
        mapping["k" + string i] <- (i * 7) % 1009
    let mutable total = 0
    for i in 0 .. n - 1 do
        total <- (total + mapping["k" + string i]) % modulo
    let seen = HashSet<string>()
    for i in 0 .. n - 1 do
        seen.Add("k" + string i) |> ignore
    for i in 0 .. n - 1 do
        if seen.Contains("k" + string i) then total <- (total + 1) % modulo
    for i in 0 .. n - 1 do
        mapping["k" + string i] <- mapping["k" + string i] + 3
    for i in 0 .. n - 1 do
        total <- (total + mapping["k" + string i]) % modulo
    total

let benchRecords n =
    let points = Array.init n (fun i -> { X = i % 251; Y = (i * 3) % 251 })
    for i in 0 .. n - 1 do
        points[i].X <- (points[i].X + 1) % 251
        points[i].Y <- (points[i].Y + 2) % 251
    let mutable total = 0
    for i in 0 .. n - 1 do
        total <- (total + points[i].X * 3 + points[i].Y) % modulo
    total

[<EntryPoint>]
let main _ =
    run "fib" (fun () -> fib fibN)
    run "loop" (fun () -> benchLoop loopN)
    run "array" (fun () -> benchArray arrayN)
    run "string" (fun () -> benchString stringN)
    run "dispatch" (fun () -> benchDispatch dispatchN)
    run "collections" (fun () -> benchCollections collectionsN)
    run "records" (fun () -> benchRecords recordsN)
    0
