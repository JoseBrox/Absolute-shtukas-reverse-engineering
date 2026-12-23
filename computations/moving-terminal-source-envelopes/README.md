# Replay: moving-terminal source envelopes

This accompanies [Ordinary source envelopes with a moving terminal aperture](../../research/foundations-rebuild/ordinary-source-envelopes-with-a-moving-terminal-aperture.md). With Python 3 and SymPy, from this directory run:

~~~sh
{ python3 verify-moving-terminal-envelope.py && python3 verify-five-box-coefficients.py; } | diff -u output.txt -
~~~

The first replay checks 24 original 54-row finite source cases at 2, 3 and 7, their conductor and common source-envelope inclusions, and 216 exact two-stage ordinary quotient bounds. It also checks the literal moved minus-3 Q generator, including its earlier spill: the generator is admitted at 7, but replacing it by its receiving R-band vector fails.

The second replay uses 32 corners, the baseline and an interior point of the genuine five-parameter mass box. It checks 11,594 original signed sectors, 816 original label-mass and capacity identities, and 34 nonfactorized-price Gram residual identities. The strict rates are \(7/6,1/3,5/6\) in all cases. Neither replay simulates Gaussian source admission or asserts a measured native leak, a log-free bound, or a physical lift norm.
