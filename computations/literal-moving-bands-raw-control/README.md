# Replay: selected coefficient lattices on the moving band

These support [the literal moving-band calculation](../../research/foundations-rebuild/literal-moving-bands-raw-control.md). They use the displayed original signed columns, not Gaussian simulation.

From this directory, run:

    python3 moving-band-determinantal-control.py | diff -u moving-band-determinantal-output.txt -
    python3 moving-band-native-control.py | diff -u moving-band-native-output.txt -

The first is standard-library fraction-free determinantal-divisor verification. The second requires SymPy and independently checks the signs, Smith factors and the 63 nonempty named row projections of each leaf pair at primes 2, 3 and 7 and depths 1, 2 and 3.
