local FIB_N = 32
local LOOP_N = 10000000
local ARRAY_N = 2000000
local STRING_N = 20000
local PIECE = "abcdefghij"

local function fib(n)
  if n < 2 then
    return n
  end
  return fib(n - 1) + fib(n - 2)
end

local function bench_loop(n)
  local total = 0
  for i = 0, n - 1 do
    total = (total + (i % 97)) % 1000003
  end
  return total
end

local function bench_array(n)
  local values = {}
  for i = 0, n - 1 do
    values[i] = i % 251
  end
  local total = 0
  for i = 0, n - 1 do
    local value = (values[i] + 1) % 251
    values[i] = value
    total = (total + value) % 1000003
  end
  return total
end

local function bench_string(n)
  local text = ""
  for _ = 1, n do
    text = text .. PIECE
  end
  return #text
end

local function run(name, fn)
  local started = os.clock()
  local checksum = fn()
  local elapsed = math.floor((os.clock() - started) * 1000000 + 0.5)
  print(string.format("%s\t%d\t%d", name, elapsed, checksum))
end

run("fib", function() return fib(FIB_N) end)
run("loop", function() return bench_loop(LOOP_N) end)
run("array", function() return bench_array(ARRAY_N) end)
run("string", function() return bench_string(STRING_N) end)
