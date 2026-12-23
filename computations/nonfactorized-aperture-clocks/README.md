# Replay: nonfactorized aperture clocks

This accompanies [Ordinary clocks on a nonfactorized prime aperture](../../research/foundations-rebuild/ordinary-clocks-on-a-nonfactorized-prime-aperture.md). With Python 3 and SymPy, from this directory run:

~~~sh
{ python3 verify-support.py && python3 verify.py; } | diff -u output.txt -
~~~

The support and price replay uses 27 rational parameter points, including a displacement of the actual terminal mark. It checks 732 signed six-column sectors, 648 original capacity and incidence identities, all 27 one-slot Gram residual identities, and two Gram residual identities for a nonfactorized price array on two slots. It also checks the fixed prime means and the changing third-prime mass at exponent two for the terminal-only pair.

The raw replay independently verifies 27 original left graph Hermite forms with crossed spill, nine paid-axis unions, 16 full original right graph Hermite forms with moving terminal spill, 96 local prime Smith lists, and all 16 signed relative paid-bit cases. Ten genuine compensated parameter points give the exact finite strict gap and relative strict variance. The scripts do not simulate actual Gaussian score admission, prove an iid widened law, or measure any second-order actual cap.
