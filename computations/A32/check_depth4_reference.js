"use strict";
const { test } = require("../check_even_dyadic_mixed_A28.js");
let certificates = 0;
for (const k of [32, 64, 96]) {
  for (const sign of [0, 1]) {
    const result = test(k, 4, 1, sign, 1);
    if (result.ok || !result.plane) throw Error("Unexpected depth-four order");
    certificates += 2;
  }
}
console.log(certificates + " first-step reference certificates");
