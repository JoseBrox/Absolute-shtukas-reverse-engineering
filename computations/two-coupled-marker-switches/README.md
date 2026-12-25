# Exact replay: two coupled original marker switches

These standard-library Python 3 scripts accompany two score windows on the original array:

- [Two coupled original marker switches](../../research/foundations-rebuild/two-coupled-original-marker-switches.md): the full nine-row centered target, where both mixed pairs pass. The ordinary common lattice has seven unit factors and two factors of 3; it has no factor of 9.
- [A two-digit clock on a coupled original marker line](../../research/foundations-rebuild/a-two-digit-clock-on-a-coupled-original-marker-line.md): exactly two endpoint readings, no common switch pair, and a fixed primitive target line. The ordinary common-target intersection is zero, but the ambient-reduced and direct fresh common images meet the target in its product annihilator.

No external input is required. From this directory run:

```sh
set -o pipefail
{
  printf '%s\n' '=== Centered full-array window ==='
  python3 verify-centered.py &&
  printf '%s\n' '=== Two endpoints, fixed marker line ===' &&
  python3 verify-two-endpoints.py
} | diff -u output.txt -
```

The centered replay checks the rational margins, integer indices 3, 3 and 9 of the endpoint and common lattices, independent enumeration of first-depth reachability at 3, and 2,400 higher prime-depth membership/representative checks. The index 9 is the product of two factors of 3. The second replay checks the strict score margins and 37,300 target residues in 160 prime-depth cases. Both scripts check exact finite calculations. The articles supply the genuine primitive physical score frames, the arbitrary-source upper tests and the ordinary-to-fresh interpretation.
