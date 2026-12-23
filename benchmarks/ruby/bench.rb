require "set"

FIB_N = 32
LOOP_N = 10_000_000
ARRAY_N = 2_000_000
STRING_N = 20_000
DISPATCH_N = 200_000
COLLECTIONS_N = 100_000
RECORDS_N = 200_000
PIECE = "abcdefghij"
MODE_IDLE = 0
MODE_RUNNING = 1
MODE_PAUSED = 2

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

def next_mode(mode)
  (mode + 1) % 3
end

def weigh(mode, i)
  case mode
  when MODE_IDLE
    value = i % 97
    [value != 0, value]
  when MODE_RUNNING
    [true, i % 89 + 1]
  else
    [true, i % 83 + 2]
  end
end

def bench_dispatch(n)
  total = 0
  mode = MODE_IDLE
  n.times do |i|
    ok, value = weigh(mode, i)
    total = (total + (ok ? value : 1)) % 1_000_003
    mode = next_mode(mode)
  end
  total
end

def bench_collections(n)
  mapping = {}
  n.times { |i| mapping["k#{i}"] = (i * 7) % 1009 }
  total = 0
  n.times { |i| total = (total + mapping["k#{i}"]) % 1_000_003 }
  seen = Set.new
  n.times { |i| seen.add("k#{i}") }
  n.times { |i| total = (total + 1) % 1_000_003 if seen.include?("k#{i}") }
  n.times { |i| mapping["k#{i}"] = mapping["k#{i}"] + 3 }
  n.times { |i| total = (total + mapping["k#{i}"]) % 1_000_003 }
  total
end

def bench_records(n)
  points = Array.new(n) { [0, 0] }
  n.times do |i|
    points[i][0] = i % 251
    points[i][1] = (i * 3) % 251
  end
  points.each do |point|
    point[0] = (point[0] + 1) % 251
    point[1] = (point[1] + 2) % 251
  end
  total = 0
  points.each { |point| total = (total + point[0] * 3 + point[1]) % 1_000_003 }
  total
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
run_benchmark("dispatch") { bench_dispatch(DISPATCH_N) }
run_benchmark("collections") { bench_collections(COLLECTIONS_N) }
run_benchmark("records") { bench_records(RECORDS_N) }
