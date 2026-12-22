# Exact replay: original addresses and omitted faces

From the repository root run `node computations/native-face-separators/gray.js` and `node computations/native-face-separators/faces.js`. Compare with the matching output files. Tested with Node.js 24.24.0, using built-in BigInt only.

The first script expands the actual unit-entry merger and verifies the pair minors and full determinant in the original reflected address order for two to six bits. The second reconstructs the six-bit cubical face example, including all thirty removals, from its original named oriented squares. It checks the integer minors, the actual order-two relation and the unchanged embedded output modulo two. These checks complement the proofs; they do not supply joint scalar laws or a general mixed determinant estimate.
