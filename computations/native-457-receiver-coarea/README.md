# Exact replay: the primary signed cross pairing and literal receiver coarea

This verifier reproduces the [receiver coarea calculation](../../research/foundations-rebuild/coarea-of-the-literal-457-receiver-border.md) for the released primary core and its literal receiver border. It does not reconstruct the core from scores or run the separate 458 comparison. The input is the original pinned native release, not a checked-in copy of its matrix or basis arrays.

Use Node.js with BigInt support (tested with **Node.js v24.24.0**). There are no package dependencies. From the repository root:

```sh
node computations/native-457-receiver-coarea/verify.js . > reproduced.json
diff -u computations/native-457-receiver-coarea/output.json reproduced.json
```

An unpacked copy of the replay folder may also be run from anywhere with `node /path/to/verify.js /path/to/checkout`. The required checkout layout is `research/intrinsic-comparison/` containing the released `sixteen-letter-fixed-UW-integral-signed-second-head.js`, at Git blob `759be211f6c56c283e7ea868634e2ea6fff217f1`, and the nine source files listed and checked by that release's `pins` table. No other computations or repository folders are required. The verifier derives the matrices from these files and keeps them in memory. Its output contains only compact spectral counts and exact rational receiver values.

The two receiver solves are checked by multiplication in the actual old source and target bases. The exact componentwise word Grams check the spectrum of the **signed cross pairing**, not the spectrum of the unit comparison. The known old squared Jacobian is included as a normalization check. The reported rank-456 volume for the literal 457 border assumes the explicitly declared **orthogonal unit** positive metric extension on the added scalar lines. The theorem's kernel–image coarea formula also applies to any independently supplied positive border metrics. The 457 top determinant is still zero.
