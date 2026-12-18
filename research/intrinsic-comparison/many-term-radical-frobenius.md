# The many-term radical as a residue-Frobenius rank

F0.7a / P2 · D-019 · [Further-theorems check record](https://math.mit.edu/~drew/alpoge-anon-claude/further/index.html#manytermabc)

**Scope and source.** We identify one term of the standalone ManyTermAbc statement in Sutherland's independently checked readable edition, not prove its inequality. At [readable pin 91ea0fd, statement lines 22–44](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/further/statements/ManyTermAbc.lean#L22-L44), the radical counts a finite place precisely when two of the marked absolute values differ, weighting it by the logarithm of the residue cardinality divided by the field degree. The [bridge](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/further/bridges/ManyTermAbcProved.lean#L6-L22) identifies the copied definitions and invokes the [source proof with a computable witness](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/11-abc-roth-subspace-class-groups/src/P/AbcPolynomialMethod/SubspaceTheoremEstimates/CCComputable.lean#L311-L320); the challenge file is deliberately unproved. Readable CCComputable corresponds to [archived M12257, lines 311–320](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M12257.lean#L311-L320). These files were checked as source, not replayed locally in Lean. The check record reports all eight checks passing. This is one of the edition's standalone further theorems, not one of the 41 announced statements.

## Recover the marked radical on the actual residue algebra

Let $K$ have degree $d$ and let $(x_i)_{i=1}^m$ be a finite nonempty tuple of nonzero elements of $K$. Choose a nonzero common scalar making all $a_i$ integral and put $I=(a_1,\ldots,a_m)$, $J=(\prod_i a_i)I^{-m}$. At each finite place $w$,
$$
 v_w(J)=\sum_i v_w(a_i)-m\min_i v_w(a_i)\ge0 .
$$
Thus $J$ is integral, independent of the chosen common scalar, and its positive orders are exactly the places marked by the radical. The order test is equivalent to the absolute-value test under the [pinned finite-place normalization](https://github.com/leanprover-community/mathlib4/blob/d13f23b723b8a846827a245b89c10fc7d3f11612/Mathlib/NumberTheory/NumberField/Completion/FinitePlace.lean#L509-L513).

For each rational prime $p$, let $B_p=\mathcal O_K/(J+p\mathcal O_K)$ and let $r_p\ge0$ satisfy $p^{r_p}\ge d$. Then
$$
 \operatorname{logRadical}_K(x)=\frac1d\sum_p(\log p)
 \operatorname{rank}_{\mathbf F_p}(\mathrm{Frob}_p^{\,r_p}:B_p\longrightarrow B_p).
$$
Indeed, the reduced algebra of $B_p$ is the product of the residue fields at the marked places above $p$. Its nilradical is killed by this Frobenius power: its nilpotence index is at most the dimension of the nonzero Artinian algebra, which is at most $d$. Frobenius is bijective on the reduced algebra, so its stable image maps isomorphically to that algebra and has dimension $\sum_{w\mid p,\,v_w(J)>0} f_w$. The zero algebra contributes zero, and only finitely many primes contribute.

## Base change and a control at two

For a finite extension $L/K$, let $S$ be the marked places of $K$. For each $v\in S$, all places above it remain marked. The identity $\sum_{w\mid v}e(w/v)f(w/v)=[L:K]$ gives
$$
 \operatorname{logRadical}_K(x)-\operatorname{logRadical}_L(x)
 =\frac1{[L:\mathbf Q]}\sum_{v\in S}\log Nv\sum_{w\mid v}(e(w/v)-1)f(w/v).
$$
This is nonnegative and is at most $\delta_L-\delta_K$, where $\delta_E=\log|\operatorname{disc}(E)|/[E:\mathbf Q]$: the tower different formula gives the difference of discriminants, and the local different exponent is at least $e-1$. The lower equality holds precisely when there is no ramification over marked places. The upper equality holds precisely when there is no ramification outside $S$ and the marked ramification is tame. This is a finite-place comparison, not an estimate for the marked height.

For the tuple $(1,1,-2)$ one has $I=\mathcal O_K$ and $J=(2)$. In both $\mathbf Q(\sqrt 2)$ and $\mathbf Q(\sqrt 5)$ the additive inclusion $(2)\subseteq\mathcal O_K$ has Smith factors $(2,2)$. The two residue algebras are nevertheless $\mathbf F_2[\epsilon]/(\epsilon^2)$ and $\mathbf F_4$: at two the first field is ramified and the second inert. Stable Frobenius ranks are one and two, so the radical values are respectively $\log 2/2$ and $\log 2$. Thus the additive Smith profile of this marked ideal alone does not read the source radical. The actual residue multiplication and absolute Frobenius do. This does not supply the arithmetic transport, prime selection or the ManyTermAbc height inequality.
