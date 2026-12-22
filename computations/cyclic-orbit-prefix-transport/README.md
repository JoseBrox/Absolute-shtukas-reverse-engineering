# Exact replay: the cyclic orbit's prefix transport

Run python3 computations/cyclic-orbit-prefix-transport/verify.py from the repository root with SymPy installed. Compare the output with [output.txt](output.txt).

The replay checks the original strict right determinants, the twelve original left/right coefficient blocks, and their exact ordinary Smith forms. It then verifies finite exact-type word lists under a common prefix–tail permutation and each visible cumulative scaled axis. The chosen finite tolerance is for coefficient bookkeeping. The proof gives the original two-threshold, positive primitive high slice and the actual supporting type class. See the [incidence proof](../../research/foundations-rebuild/cyclic-orbit-prefix-transport.md) for the distinction between the labelled sublist obstruction and the full orbit.
