# Replay: primitive source envelopes

This accompanies [Ordinary tensor overlaps from common primitive sources](../../research/foundations-rebuild/ordinary-tensor-overlaps-from-common-primitive-sources.md). With Python 3 and SymPy, from this directory run:

~~~sh
python3 verify.py | diff -u output.txt -
~~~

The first exact test uses \(p=2\), conductor exponent \(2\), and eight readings of one global marked list on four target rows. It checks the common one-slot source envelope, the distinct residual lines, and the ordinary tensor meets for \(N=1,2,3\) by dual intersection and Hermite normal form. It also checks the all-primitive marked-column version through \(N=2\). These are finite algebraic controls, not Gaussian scored-window tests.

The second test evaluates the exact rank-weighted \((4,9)\) strict depth arithmetic at \(2,3\) through \(N=4\), and checks the fixed coefficient-Gram obstruction by the integer comparison \(6^{18}>97^5\). It uses the original nested-cut masses \(1/10,8/10,1/10\). The article proves the genuine score-window admission and marginal transfer analytically; the replay checks only the strict arithmetic and exact coefficient inequality.
