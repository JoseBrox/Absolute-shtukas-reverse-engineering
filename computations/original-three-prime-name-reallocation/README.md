# Exact original-name reallocation at 2, 7 and 2221

This calculation accompanies the [positive original-name graph](../../research/foundations-rebuild/original-512-name-reallocation-at-two-seven-and-2221.md) and [the parity and mixed-line companion](../../research/foundations-rebuild/parity-capacity-and-mixed-lines-on-the-original-physical-sheets.md) in the equation-first route.

The positive replay reconstructs all 512 ordinary primitive integer rows from the exact selected address strings, verifies every literal physical raw row in its original integral target basis, and checks all nine determinants at the three declared primes. It also checks the unchanged all-M clip at the original score and its own independent rank-two target, integrally. The companion checks the actual Hamming seat encoding, both parity span caps, the eight simultaneous zero-surplus spans, the odd-pair matching margins, and the uncut-only coordinate recoding. Neither replay uses an optimizer. The accompanying result does not assert all-prime uncut equality or a real cost bound.

From the repository root in Bash:

~~~bash
set -euo pipefail
d=computations/original-three-prime-name-reallocation
python3 -I -B "$d/verify.py" . | diff -u "$d/expected-output.txt" -
python3 -I -B "$d/verify.py" . --dump-coefficients |
    diff -u <(cat "$d/expected-output.txt" "$d/ap27fj-original-512-name-reallocation-at-two-seven-and-2221-coefficients.txt") -
python3 -I -B "$d/verify-parity-capacity.py" . |
    diff -u "$d/expected-output-parity-capacity.txt" -
~~~

The accepted positive summary is 923 UTF-8 bytes. The dump is exactly that summary followed by the 12,862-byte coefficient file (512 lines, with final newline), or 13,785 bytes total. The companion summary is 395 bytes. The literal coefficient file is data, not a separately chosen graph: it is emitted byte-for-byte by the accepted positive checker. The immutable stock inspected by both checkers is commit d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e; it must be available in the checkout used for replay.
