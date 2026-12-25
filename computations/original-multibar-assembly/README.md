# Exact replay: original multibar assembly and the shared-metric pair test

This same-landing bundle accompanies **Assembly and ordered spill on original W terminal bars** and **Pairwise physical tolerance need not extend to four original terminal bars**. Run in this directory with Python 3 and SymPy installed, using Bash for the exact transcript comparisons:

```bash
set -o pipefail
python3 verify.py | diff -u output.txt -
python3 verify-pairwise.py | diff -u output-pairwise.txt -
```

The two stdout files are byte-identical to their accepted replays. The assembly script checks 112 local selector identities, 112 paid-lattice controls, 112 ordered products, and exact tolerance inequalities. The companion checks the pair certificates and two-column finite raw controls under the same range calibration. These are finite linear-algebra checks. The articles separately justify actual W score admission and the original crossing maps; neither computation supplies an exact finite physical realization of the W table.
