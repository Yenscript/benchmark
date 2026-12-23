Option Explicit

Const FIB_N = 32
Const LOOP_N = 10000000
Const ARRAY_N = 2000000
Const STRING_N = 20000
Const DISPATCH_N = 200000
Const COLLECTIONS_N = 100000
Const RECORDS_N = 200000
Const PIECE = "abcdefghij"
Const MODE_IDLE = 0
Const MODE_RUNNING = 1
Const MODE_PAUSED = 2

Function Fib(n)
    If n < 2 Then
        Fib = n
    Else
        Fib = Fib(n - 1) + Fib(n - 2)
    End If
End Function

Function BenchLoop(n)
    Dim total, i
    total = 0
    For i = 0 To n - 1
        total = (total + (i Mod 97)) Mod 1000003
    Next
    BenchLoop = total
End Function

Function BenchArray(n)
    Dim values()
    Dim total, i, value
    ReDim values(n - 1)
    For i = 0 To n - 1
        values(i) = i Mod 251
    Next
    total = 0
    For i = 0 To n - 1
        value = (values(i) + 1) Mod 251
        values(i) = value
        total = (total + value) Mod 1000003
    Next
    BenchArray = total
End Function

Function BenchString(n)
    Dim text, i
    text = ""
    For i = 0 To n - 1
        text = text & PIECE
    Next
    BenchString = Len(text)
End Function

Function NextMode(mode)
    NextMode = (mode + 1) Mod 3
End Function

Function Weigh(mode, i)
    Dim value
    If mode = MODE_IDLE Then
        value = i Mod 97
        Weigh = Array(value <> 0, value)
    ElseIf mode = MODE_RUNNING Then
        Weigh = Array(True, (i Mod 89) + 1)
    Else
        Weigh = Array(True, (i Mod 83) + 2)
    End If
End Function

Function BenchDispatch(n)
    Dim total, mode, i, result, value
    total = 0
    mode = MODE_IDLE
    For i = 0 To n - 1
        result = Weigh(mode, i)
        If result(0) Then
            value = result(1)
        Else
            value = 1
        End If
        total = (total + value) Mod 1000003
        mode = NextMode(mode)
    Next
    BenchDispatch = total
End Function

Function BenchCollections(n)
    Dim mapping, seen, total, i
    Set mapping = CreateObject("Scripting.Dictionary")
    For i = 0 To n - 1
        mapping("k" & i) = (i * 7) Mod 1009
    Next
    total = 0
    For i = 0 To n - 1
        total = (total + mapping("k" & i)) Mod 1000003
    Next
    Set seen = CreateObject("Scripting.Dictionary")
    For i = 0 To n - 1
        seen("k" & i) = True
    Next
    For i = 0 To n - 1
        If seen.Exists("k" & i) Then total = (total + 1) Mod 1000003
    Next
    For i = 0 To n - 1
        mapping("k" & i) = mapping("k" & i) + 3
    Next
    For i = 0 To n - 1
        total = (total + mapping("k" & i)) Mod 1000003
    Next
    BenchCollections = total
End Function

Function BenchRecords(n)
    Dim xs(), ys(), total, i
    ReDim xs(n - 1), ys(n - 1)
    For i = 0 To n - 1
        xs(i) = i Mod 251
        ys(i) = (i * 3) Mod 251
    Next
    For i = 0 To n - 1
        xs(i) = (xs(i) + 1) Mod 251
        ys(i) = (ys(i) + 2) Mod 251
    Next
    total = 0
    For i = 0 To n - 1
        total = (total + xs(i) * 3 + ys(i)) Mod 1000003
    Next
    BenchRecords = total
End Function

Sub Report(name, elapsedSeconds, checksum)
    WScript.StdOut.WriteLine name & vbTab & CLng(elapsedSeconds * 1000000) & vbTab & checksum
End Sub

Sub Main()
    Dim started, checksum
    started = Timer
    checksum = Fib(FIB_N)
    Report "fib", Timer - started, checksum

    started = Timer
    checksum = BenchLoop(LOOP_N)
    Report "loop", Timer - started, checksum

    started = Timer
    checksum = BenchArray(ARRAY_N)
    Report "array", Timer - started, checksum

    started = Timer
    checksum = BenchString(STRING_N)
    Report "string", Timer - started, checksum

    started = Timer
    checksum = BenchDispatch(DISPATCH_N)
    Report "dispatch", Timer - started, checksum

    started = Timer
    checksum = BenchCollections(COLLECTIONS_N)
    Report "collections", Timer - started, checksum

    started = Timer
    checksum = BenchRecords(RECORDS_N)
    Report "records", Timer - started, checksum
End Sub

Main
