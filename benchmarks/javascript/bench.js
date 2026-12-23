"use strict";

const { performance } = require("node:perf_hooks");

const FIB_N = 32;
const LOOP_N = 10_000_000;
const ARRAY_N = 2_000_000;
const STRING_N = 20_000;
const DISPATCH_N = 200_000;
const COLLECTIONS_N = 100_000;
const RECORDS_N = 200_000;
const PIECE = "abcdefghij";
const MODE_IDLE = 0;
const MODE_RUNNING = 1;
const MODE_PAUSED = 2;

function fib(n) {
  if (n < 2) return n;
  return fib(n - 1) + fib(n - 2);
}

function benchLoop(n) {
  let total = 0;
  for (let i = 0; i < n; i++) {
    total = (total + (i % 97)) % 1_000_003;
  }
  return total;
}

function benchArray(n) {
  const values = new Array(n).fill(0);
  for (let i = 0; i < n; i++) {
    values[i] = i % 251;
  }
  let total = 0;
  for (let i = 0; i < n; i++) {
    const value = (values[i] + 1) % 251;
    values[i] = value;
    total = (total + value) % 1_000_003;
  }
  return total;
}

function benchString(n) {
  let text = "";
  for (let i = 0; i < n; i++) {
    text = text + PIECE;
  }
  return Buffer.byteLength(text, "utf8");
}

function nextMode(mode) {
  return (mode + 1) % 3;
}

function weigh(mode, i) {
  let value;
  switch (mode) {
    case MODE_IDLE:
      value = i % 97;
      return [value !== 0, value];
    case MODE_RUNNING:
      return [true, (i % 89) + 1];
    default:
      return [true, (i % 83) + 2];
  }
}

function benchDispatch(n) {
  let total = 0;
  let mode = MODE_IDLE;
  for (let i = 0; i < n; i++) {
    const [ok, value] = weigh(mode, i);
    total = (total + (ok ? value : 1)) % 1_000_003;
    mode = nextMode(mode);
  }
  return total;
}

function benchCollections(n) {
  const mapping = new Map();
  for (let i = 0; i < n; i++) mapping.set("k" + i, (i * 7) % 1009);
  let total = 0;
  for (let i = 0; i < n; i++) total = (total + mapping.get("k" + i)) % 1_000_003;
  const seen = new Set();
  for (let i = 0; i < n; i++) seen.add("k" + i);
  for (let i = 0; i < n; i++) if (seen.has("k" + i)) total = (total + 1) % 1_000_003;
  for (let i = 0; i < n; i++) mapping.set("k" + i, mapping.get("k" + i) + 3);
  for (let i = 0; i < n; i++) total = (total + mapping.get("k" + i)) % 1_000_003;
  return total;
}

function benchRecords(n) {
  const points = new Array(n);
  for (let i = 0; i < n; i++) points[i] = [i % 251, (i * 3) % 251];
  for (let i = 0; i < n; i++) {
    const point = points[i];
    point[0] = (point[0] + 1) % 251;
    point[1] = (point[1] + 2) % 251;
  }
  let total = 0;
  for (let i = 0; i < n; i++) {
    const point = points[i];
    total = (total + point[0] * 3 + point[1]) % 1_000_003;
  }
  return total;
}

function report(name, elapsedUs, checksum) {
  console.log(`${name}\t${elapsedUs}\t${checksum}`);
}

function run(name, fn) {
  const started = performance.now();
  const checksum = fn();
  const elapsed = Math.round((performance.now() - started) * 1000);
  report(name, elapsed, checksum);
}

run("fib", () => fib(FIB_N));
run("loop", () => benchLoop(LOOP_N));
run("array", () => benchArray(ARRAY_N));
run("string", () => benchString(STRING_N));
run("dispatch", () => benchDispatch(DISPATCH_N));
run("collections", () => benchCollections(COLLECTIONS_N));
run("records", () => benchRecords(RECORDS_N));
