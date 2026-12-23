# Replay: critical-depth ordinary meets

This accompanies [Critical-depth meets on the original compensated pair](../../research/foundations-rebuild/critical-depth-meets-on-the-original-compensated-pair.md). With Python 3 and SymPy, from this directory run:

~~~sh
{ python3 verify.py && python3 verify-hnf.py; } | diff -u output.txt -
~~~

The first replay checks 30 original paired cells, including the two original generator blocks, basis units, scaled row ideals and ordinary indices. It builds the rational joint clock, checks its moments, and checks the exact tensor cap recurrence through \(N=8\).

The independent HNF replay checks 16 literal right graph presentations with nonzero common terminal spill, then tests 23 distinct localized lattice pairs on genuine primitive atom types. It computes 311 ordinary tensor-product meets; 1,222 exact finite tests compare ordinary-then-reduced to direct intersections of the reduced strict images in the stated pair. The two replays give the same one-slot joint clock and the same displayed finite-depth caps. The HNF replay also checks the nearby native stable-\(H_{12}\) transition \(01\to10\), where the ordinary and fresh depth-one caps are 2 and 1, respectively. That check is outside the stated \(0\)-to-\(u\) pair and concerns a strict atom, not Gaussian scored admission.

The selected-source concentration and the deterministic cap comparison for the actual score windows are analytic; neither replay estimates an actual correction or a physical norm.
