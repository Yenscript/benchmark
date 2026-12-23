local FIB_N = 32
local LOOP_N = 10000000
local ARRAY_N = 2000000
local STRING_N = 20000
local DISPATCH_N = 200000
local COLLECTIONS_N = 100000
local RECORDS_N = 200000
local PIECE = "abcdefghij"
local MODE_IDLE = 0
local MODE_RUNNING = 1
local MODE_PAUSED = 2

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

local function next_mode(mode)
  return (mode + 1) % 3
end

local function weigh(mode, i)
  if mode == MODE_IDLE then
    local value = i % 97
    return value ~= 0, value
  elseif mode == MODE_RUNNING then
    return true, i % 89 + 1
  else
    return true, i % 83 + 2
  end
end

local function bench_dispatch(n)
  local total = 0
  local mode = MODE_IDLE
  for i = 0, n - 1 do
    local ok, value = weigh(mode, i)
    total = (total + (ok and value or 1)) % 1000003
    mode = next_mode(mode)
  end
  return total
end

local function bench_collections(n)
  local mapping = {}
  for i = 0, n - 1 do
    mapping["k" .. i] = (i * 7) % 1009
  end
  local total = 0
  for i = 0, n - 1 do
    total = (total + mapping["k" .. i]) % 1000003
  end
  local seen = {}
  for i = 0, n - 1 do
    seen["k" .. i] = true
  end
  for i = 0, n - 1 do
    if seen["k" .. i] then total = (total + 1) % 1000003 end
  end
  for i = 0, n - 1 do
    mapping["k" .. i] = mapping["k" .. i] + 3
  end
  for i = 0, n - 1 do
    total = (total + mapping["k" .. i]) % 1000003
  end
  return total
end

local function bench_records(n)
  local points = {}
  for i = 0, n - 1 do
    points[i] = { x = i % 251, y = (i * 3) % 251 }
  end
  for i = 0, n - 1 do
    local point = points[i]
    point.x = (point.x + 1) % 251
    point.y = (point.y + 2) % 251
  end
  local total = 0
  for i = 0, n - 1 do
    local point = points[i]
    total = (total + point.x * 3 + point.y) % 1000003
  end
  return total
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
run("dispatch", function() return bench_dispatch(DISPATCH_N) end)
run("collections", function() return bench_collections(COLLECTIONS_N) end)
run("records", function() return bench_records(RECORDS_N) end)
