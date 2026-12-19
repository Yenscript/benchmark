"use strict";

const { performance } = require("node:perf_hooks");

const FIB_N = 32;
const LOOP_N = 10_000_000;
const ARRAY_N = 2_000_000;
const STRING_N = 10_000;
const PIECE = "abcdefghij";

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
