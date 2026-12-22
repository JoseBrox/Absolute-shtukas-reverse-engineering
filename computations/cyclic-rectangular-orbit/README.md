# Exact coefficient checks for the cyclic rectangular orbit

From the repository root, run:

~~~sh
python3 computations/cyclic-rectangular-orbit/verify.py
~~~

The script uses only the Python 3 standard library. Its exact output is saved in [output.txt](output.txt). It checks the original six-row signed coefficient array, the sector determinants and prime valuations, and all six-row partitions in the weighted Gram comparison. The finite deletions are deliberate algebraic controls; they are not Gaussian supporting cuts. See the [proof](../../research/foundations-rebuild/cyclic-rectangular-orbit-common-minors.md) for the actual two-threshold Gaussian orbit, retained word profile, and assembly theorem.
