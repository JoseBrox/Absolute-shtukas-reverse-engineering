# Where the two proofs use the same existence theorem

AP-007.29c · Source audit for Euler · 27 December 2026
Project reference [6041d8a1](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/6041d8a1d980ceb496e4dd549ee52d64ba95e484). No change to proof status.

## Finding

The [19 December draft directed by Michael O. Rubinstein](https://www.math.uwaterloo.ca/~mrubinst/alpoge_41_statements/forty-one-theorems.pdf) gives a useful interpretation of the common construction in [Sernau's edition](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16) of the Alpöge–Anonymous–Claude proofs. Its abstract is best read as a claim about a shared method. The construction supplies an adelic model over each number field. Two proof bodies actually choose an instance of it.

* In [CastelnuovoSeveri, lines 120–133](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/CastelnuovoSeveri.lean#L120-L133) the proof takes a filtration cone over the Galois field and uses both the upper height bound and the lower bound from local coincidences on it.
* In [DigitHeight/Scales, lines 73–83](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/DigitHeight/Scales.lean#L73-L83) the proof takes a model over the field of the point to construct the height data for [Witt vanishing](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/Main.lean#L163-L181).

Both call [AdelicModel.nonempty](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Adelic/Main.lean#L77-L109). The calls can choose different fields and different witnesses. This gives no preferred identification between them. The file [Adelic/Defs](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Adelic/Defs.lean#L52-L93) tells us exactly what a replacement must supply. In particular the reductions of two filtration steps satisfy
$$
 V(\xi,a)\cap V(\zeta,b)\ \subseteq\
 V(\xi+\zeta,a+b)\ \subseteq\ V(\xi,a)+V(\zeta,b).
$$
Here $V(\xi,a)$ is the lattice of the step for the coefficient vector $\xi$ at threshold $a$, reduced at depth one at a fixed prime. The invariant height $\eta$ on definable subspaces must be additive under direct sum and satisfy
$$
 \eta(A\cap\ker P)+\operatorname{index}_{S,n}(P,A)
 \le \eta(A)+\operatorname{hadamardSize}(P)
$$
for integral equations $P$, finite prime sets $S$ and depths $n$. The index is charged on the input subspace. The other fields, including density, thin tails and the Gaussian model itself, matter as well.

## A sharper point of entry

The proof of adelic existence first calls [LocalLogVolumeFamily.nonempty](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/Main.lean#L134-L157). It then constructs the model, local lattices and height from that one family. A new construction satisfying [the exact fields](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/ProductFormula/Defs.lean#L119-L158) over every number field would allow reuse of the proof from this earlier point. The current proof uses a common invariant generalized limit of slopes. Its [rank estimate](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/ProductFormula/Rank.lean#L399-L417) still calls on a planar tensor functional satisfying Liouville's inequality.

There is a quick check on any proposed elementary substitute. The draft's (4.2) explicitly sets the Gaussian labels aside. In the actual [definition of the pair](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/LogVolume/Basic.lean#L64-L70), take the row $(1,1)$, a profile $x$ of site variance $12$ with shift $1$ on the first column and zero profile with shift $r$ on the second. Write $M(r)$ for the resulting volume. The [nondegeneracy requirement](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/LogVolume/Basic.lean#L138-L156) and its [rank proof](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/Rank/Tails.lean#L144-L164) give
$$
 M(0)-M(-5)\ \ge\ e^{-5}.
$$
Keeping only the shifts gives $\max(1,r)$ and hence difference zero. This test explains why the simplification in the exposition cannot define the model. The same field list requires a lower order condition locally and a simultaneous row-mass bound on matrices **surjective over the integers of the field**. It does not state a maximal-minor identity for a general profile.

For orientation, over $\mathbf Q$ the row-mass bound for $(1,1)$ on the sum of weighted losses is $\log 2$. The [sharp AP-007 target](../../research/foundations-rebuild/two-sided-prime-volumes-and-the-ordered-estimate.md) at unit column prices would give $\frac12\log 2$. These are right-hand sides, irrespective of how much loss this example realizes. This checks the constants only. It leaves the [general mixed determinant](../../research/foundations-rebuild/one-cut-formula-for-the-full-mixed-determinant.md) and the identification on the original marks open. A sharp bound over $\mathbf Q$ alone would also leave the full field, symmetry and reduction requirements above.

## Scope and reproducibility

I traced the imports of all 2,511 source files and inspected selected definitions and proof bodies. I did not rebuild the Lean project. At this revision the 35 theorem modules imported by Theorems.All apart from Sanity and Examples share 490 source modules. Three reach New.Zeta.CastelnuovoSeveri, 33 reach New.WittVanishing.Main and only Theorems.ZilberPink reaches both. These counts concern modules. They do not count separate theorems or establish logical necessity. For example, the same Mordell file contains uniform and effective statements.

Run the following with Python 3 from the root of the pinned edition.

~~~python
from pathlib import Path
import re
root = Path("src")
imports = {
    ".".join(f.relative_to(root).with_suffix("").parts):
        re.findall(r"^(?:public )?import (\S+)", f.read_text(), re.M)
    for f in root.rglob("*.lean")
}

def closure(k):
    todo, seen = [k], set()
    while todo:
        n = todo.pop()
        if n in imports and n not in seen:
            seen.add(n)
            todo.extend(imports[n])
    return seen

targets = set(imports["Theorems.All"]) - {"Theorems.Sanity", "Theorems.Examples"}
sets = {t: closure(t) for t in targets}
zeta = {t for t, s in sets.items() if "New.Zeta.CastelnuovoSeveri" in s}
witt = {t for t, s in sets.items() if "New.WittVanishing.Main" in s}
common = set.intersection(*sets.values())
assert {"New.Seed.Main", "New.Model.Geodesic.Main", "New.Model.Gaussian.Main",
        "New.Model.Adelic.Main", "New.ModP.SpectralMeasure.Main",
        "New.Lift.FiltrationCone.GenericReduction", "New.Lift.Height.Lipschitz",
        "New.Lift.FullNorm.Main"} <= common
print(len(imports), len(sets), len(common), len(zeta), len(witt), zeta & witt)
~~~

The draft (§§8–10 and the start of Part II) distinguishes the Frobenius operations in positive characteristic from a global pullback. It leaves explicit construction open and acknowledges differences of statement and gaps in matching the original release. Its discussion of 41 outlines does not establish coverage of all later results. The [edition's own limits](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16#limits) apply. I would use the two existence theorems as precise comparison targets and retain the independent determinant problem.
