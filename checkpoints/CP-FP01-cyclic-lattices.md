# CP-FP01 — Cyclic cyclotomic lattices for the rational equation

Independent experiment, branch `research/independent-all-bottlenecks`, scope [issue #20](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/20). Experiment main pin `a26553bc902baaeecc984869e18ca43cecc0be38`, reviewed predecessor CP-082 at `a8adec04d058dcc97df31891845b288eeced5bef`, and experiment checkout pin `417f46b5f4ffa246029ddca24f0b5f259001ab9e` at packaging. [CP-082](CP-082-dual-digit-excision-and-exceptional-grid.md) · [Experiment mandate](../INDEPENDENT_RESEARCH.md)

**FP1–5, proved here in the stated algebraic and metric scopes.** FP1 gives a cyclic lattice chain for positive coprime $a+b=c$, exact successive quotients and slope bounds. FP2 gives invertible leg ideals compatible across ranks, polynomial distortion for a ternary flag, and separate rational lattices in every degree at the specified ranks. FP3 computes the power-map residual indices and identifies the radical by the finite contacts. FP4 gives a varying quadratic family with growing height and bounded radical where the cyclic and metric controls persist, forcing a discriminant coefficient of at least one in that scope. FP5 bounds the rational dual-lattice minimum and gives a sufficient additional uniform upper bound for the stated rational abc inequality. The required upper bound and the rational abc theorem remain open. [Standalone article](../research/independent/first-principles/cyclic.md)

**Earlier project calculation.** A10/A52 realizes normalized Legendre addition by $Y=(1-X)S_0$, $YX=\zeta XY$, $(X+Y)^n=1$, and proves a linear-height finite cost for its canonical scalar eigenprojection. Its shared input with FP1 is the root-of-unity commutation of multiplication and rotation. FP1–5 study the cyclic modifications of a graded order, their ideals and contacts, and the associated rational lattice minimum. [A10/A52 at `f4c39faba170616c45e276a5998f92b8fc37a407`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f4c39faba170616c45e276a5998f92b8fc37a407/checkpoints/F0-5c-A10-nonabelian-tower.md#a52-independently-bounded-central-operations-and-a-quantum-addition-obstruction)

The article records the public statement-source archive SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`. The rational and quadratic statements specify the comparison targets. The proofs are written mathematics and the finite checks are exact Python; Lean kernel verification was outside this calculation. [Public statement source](https://alpo.ge/statements_only.tar.gz)

The two standalone files were copied byte for byte. Run `python3 -B research/independent/first-principles/check_cyclic.py` from the repository root. Python 3.12.14 with the standard library passed all five check groups, covering the quotient and trace calculations, ternary and rational factor bounds, signed contacts, quadratic family and weighted dual row. [Checker](../research/independent/first-principles/check_cyclic.py)

| File | SHA-256 |
| --- | --- |
| `cyclic.md` | `9c693ab8dc596e36d92780e5d9284034aefe67d0d1ec2dc169894199152491ac` |
| `check_cyclic.py` | `daee3926fb0545dec9d990149c6cc72dd2fe6dff21fb31e91dc977cfbf3e8a53` |

1. Seek the FP5 uniform upper bound on the actual rational dual minimum, or a comparison controlling the height independently of the reduced contacts.
2. Any proposed link to the project's marked comparisons must specify the base, the integral comparison of lattices, and the finite and archimedean costs. The original marked comparison gates remain open.
