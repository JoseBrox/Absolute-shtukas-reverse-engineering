"use strict";
const assert = require("node:assert/strict");
const A = 1000n, B = 2197n;      // s = A/B
const sameSigns = A * B * B - (B - A) ** 3n;
const firstHalf = 40n * A - 18n * B;
const secondHalf = 36n * A * A + 4n * A * B - 9n * B * B;
const rounded = 453803n * 130n ** 3n - 1000n * 999n ** 3n;
assert.deepEqual([sameSigns, firstHalf, secondHalf, rounded],
  [3111736627n, 454n, 1346719n, 2192000n]);
assert.ok(13n ** 2n < 7n * 10n ** 2n);
assert.ok(999n === 13n * 10n + 13n ** 2n + 7n * 10n ** 2n);
console.log("Verified CP409 sign, half-interval and exact covering bounds.");
