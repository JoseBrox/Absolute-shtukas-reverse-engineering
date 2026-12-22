# Two exact controls for nonnested original restrictions

From this directory run `python3 overlapping-price-flags-exact.py` (Python 3 with SymPy) or `python3 overlapping-price-flags-replay.py` (standard-library Python 3), and compare with the respective saved output.

The first replay builds the actual [three physical sites](../../research/foundations-rebuild/three-site-overlapping-native-lift-flag.md), which share a site between two adjacent cuts. The second checks the [three disjoint physical pairs](../../research/foundations-rebuild/disjoint-pair-original-prices-and-depth-tradeoffs.md), where price predicates share the middle pair. Their raw lattices and sharp optimization claims are different.
