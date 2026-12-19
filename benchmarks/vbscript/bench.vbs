Option Explicit

Const FIB_N = 32
Const LOOP_N = 10000000
Const ARRAY_N = 2000000
Const STRING_N = 10000
Const PIECE = "abcdefghij"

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
End Sub

Main
