# CP-IR73 — The minimum colength of a free q-Witt lattice

Independent all-lines experiment on `research/independent-all-bottlenecks` under [issue #20](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/20), [main pin a26553bc](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/a26553bc902baaeecc984869e18ca43cecc0be38). Direct inputs are [IR55](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f3bcdeb37160cb094d38f19b143c85f8e8c29f02/research/independent/57-qwitt-euler.md) (adjacent Frobenius image), [IR56](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/894e4a131297e90bf900c44c476149ab7bbdfe2f/research/independent/58-qwitt-trace.md) (duality conventions), [IR70](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2ab6dc6eb5b0e9c689363c0e5d5f3459f2826db5/research/independent/72-qwitt-filtered-planes.md) and [IR71](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6259b9576340eca1c48ffa724b8e9a06ccec6d1c/research/independent/73-absolute-planes.md) (plane index and trace bound). [Proof](../research/independent/75-free-envelope.md) · [Verification](../computations/CP-IR73/check_envelope.py)

**BN-01, BN-02, BN-09. Unconditional arithmetic statements on the framed construction, pending review.** Write $C/U$ for an extension of local integer rings with $U$ unramified over $\mathbf Z_p$. A free over-lattice of the q-Witt order over the unramified group ring must have colength at least the sum of the lengths of the adjacent Frobenius cofibers. This lower bound is attained whenever the residue field of $U$ has at least three elements. A quadratic unramified scalar extension always suffices. Over $\mathbf Z_2$ itself the minimum can be strictly larger, already for the tame cubic and level four. The proof uses the individual supported-ghost lattices and then two subspaces at each step of the residue filtration.

This exact scalar price bounds the gain for any plane under extension from an unramified source. A single Frobenius orbit line realizes the bound for every extension when the source residue degree exceeds the depth. At two the weighted cofiber bound pays for the gain using at most half the relative different, including wild targets. Consequently the entire normalized degree of IR71 is nonincreasing at **all levels** over fields unramified above two. IR71 still applies without any restriction on the source at levels not divisible by four. The general ramified dyadic source is outside the new argument.

**Checks.** Run `python3 -B computations/CP-IR73/check_envelope.py` from the repository root with Python 3.12 and no third-party packages.

```text
4095 dyadic units, 14 depths, 57330 cofiber tests
All different bounds and tame equalities passed.
Cubic example: common dimension 2, union fills dimension 4.
Cofiber sum 3, simultaneous bases impossible over F_2.
```

The first calculation uses the characteristic-two residue iteration for all binary unit coefficient lists through ramification index twelve. The second uses actual level-four ghost columns and the direct Frobenius matrices from IR55. It computes the union of the three residue subspaces in the obstruction. The general simultaneous-basis result and the sharp plane comparison rely on the proofs.
