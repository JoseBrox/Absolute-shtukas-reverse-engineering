# Exact replay for the two- and three-factor projection tests

Run `node computations/marked-projector-primes/check.js` from the repository root and compare the result with `output.json`. The checker uses integer arithmetic and has no dependencies or external inputs. Tested with Node.js 24.24.0.

It derives the actual coefficient vectors and their paired residue coordinates, exhausts the sixteen allowed two-factor allocations at scalar rank one, and checks their determinant valuations and total-index comparison. For three factors it checks the original allowed incidences in the thirty-two parity blocks and the three local rank tests. The proof in the [equation-first manuscript](../../research/foundations-rebuild/three-factor-projector-obstruction.md) uses these rank constraints for arbitrary scalar rank. The program does not exhaust three-factor sections, optimize the higher-factor total index, or establish a general comparison of matrices.
