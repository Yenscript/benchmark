FIB_N = 32
LOOP_N = 10_000_000
ARRAY_N = 2_000_000
STRING_N = 20_000
PIECE = "abcdefghij"

def fib(n)
  return n if n < 2
  fib(n - 1) + fib(n - 2)
end

def bench_loop(n)
  total = 0
  n.times do |i|
    total = (total + (i % 97)) % 1_000_003
  end
  total
end

def bench_array(n)
  values = Array.new(n, 0)
  n.times { |i| values[i] = i % 251 }
  total = 0
  n.times do |i|
    value = (values[i] + 1) % 251
    values[i] = value
    total = (total + value) % 1_000_003
  end
  total
end

def bench_string(n)
  text = +""
  n.times { text = text + PIECE }
  text.bytesize
end

def run_benchmark(name)
  started = Process.clock_gettime(Process::CLOCK_MONOTONIC)
  checksum = yield
  elapsed = ((Process.clock_gettime(Process::CLOCK_MONOTONIC) - started) * 1_000_000).round
  puts "#{name}\t#{elapsed}\t#{checksum}"
end

run_benchmark("fib") { fib(FIB_N) }
run_benchmark("loop") { bench_loop(LOOP_N) }
run_benchmark("array") { bench_array(ARRAY_N) }
run_benchmark("string") { bench_string(STRING_N) }
