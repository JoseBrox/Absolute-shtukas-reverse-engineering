# Canonical left zero-phase conductor

Run the exact primary replay from this directory:

~~~sh
python3 verify.py
~~~

Python 3.8+ and the standard library suffice. No input files or network access are required. See [the proof](../../research/foundations-rebuild/canonical-left-conductor-from-one-original-mod-three-projection.md).

The verifier constructs finite integral opposite-flag controls and the literal weighted left columns \(e_1,e_2,e_1+e_2,e_1+3e_2\). It compares the ordinary 3-adic index with the unit-comparator index, using exact unit-pivot elimination after a common phase shift. It independently computes the predicted original depth-one projection, with the **moving** upper and central anchors; the two upper halves are tested as a sum, not presumed disjoint after projection.

Expected output:

~~~text
1712 weighted original left q=3 versus unit phase cases; 80 positive projection terms in controls
0 overlap confirmations among upper halves in these finite controls (zero allowed).
~~~

The last count is only a fact about the selected finite controls. It does not assert disjointness of the two images on the canonical Gaussian carrier. The replay verifies the phase formula, not that carrier's unresolved projection ranks, the full two-end tilt, or a fixed-separated actual-anchor estimate.

## Independent Smith check

Optionally run:

~~~sh
python3 verify-smith.py
~~~

This version requires SymPy. It generates 52 integral opposite flags with a fixed seed, constructs the weighted unit and paid lattices independently by Hermite normal form, then computes the Smith form of their **actual relative inclusion**. It compares all phase lengths to the original mod-three projection formula.

Expected output:

~~~text
10140 phase checks, 425 positive cross terms; all relative Smith factors precisely 1 or 3 (52 independently generated opposite integral flags)
~~~

This is a distinct verifier, not a second run of the primary script. Both use finite integral controls; neither evaluates the unresolved canonical Gaussian projection numerically.