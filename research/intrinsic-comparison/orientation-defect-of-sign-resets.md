# The orientation defect of a sign reset on a primitive row

This note is a **test and a classification of false positives** for the sign-reset controls of the [controlled three-cycle obstruction](sixteen-letter-controlled-cycle-obstruction.md). It states which coordinate sign resets of a mixed integral row are harmless, which are not, and which finite computation detects the difference. It does not construct the missing marked isomorphism of that note, does not close any requirement of the [first priority](../../MASTER_PLAN.md#sixteen-letter-foundation), and uses no property of absolute shtukas.

Status: Theorems 1 and 3 and the integral part of Theorem 2 are proposed as **proved here** (elementary integer linear algebra; independent review outstanding). The rational part of Theorem 2 is **known** (§3). Two short statements are kernel-checked in Lean (§7). The finite replay (§8) is a test, not a proof.

## 1. Scope and sources

All upstream citations are at the pinned main `a2dac12d2334279304c16b7b2ff3ab3bec0abee5`.
- [`sixteen-letter-controlled-cycle-obstruction.md`](sixteen-letter-controlled-cycle-obstruction.md), section "Exact all-pair, mod-2, scalar-valuation and sign-reset controls on this actual carrier" (the rows $A_\pm$, their pair projections, Gram matrix, joint Smith form $(1^{2r},2^r)$ and lengths).
- [`MASTER_PLAN.md`](../../MASTER_PLAN.md#sixteen-letter-foundation), §1, requirement "Common objects and transition maps" (composition around the three descriptions).
- The notes `two-orientations-*.md` in this directory, examined in §6.

**Identification with the upstream row.** Fix the original $f_i$ and identify the three output lattices with copies of $J$, as the upstream note does. Then the image of $A_+(x,y)=(x,y,x+y)$ is
$$L=\{(x,y,x+y)\}\subset J^3,$$
the reset is $D=\mathrm{diag}(1,1,-1)$ blockwise, and $DL$ is the image of $A_-$. With $J\cong\mathbf Z^r$ after a basis of $J$, $L$ is primitive in $\mathbf Z^{3r}$: $J^3/L\cong J$ by $(u,v,w)\mapsto w-u-v$. For $r=1$ the theorems below give the upstream Smith form $(1,1,2)$, determinantal divisors $\Delta_k=2^{\max(0,k-2)}$ and image length $3d-\min(d,e)$ at depth $d$ over a DVR with $e=v_\pi(2)$ (Corollary 4, Remark 5).

## 2. Setting

Let $L\subset\mathbf Z^n$ be **primitive** (saturated: $\mathbf Z^n/L$ torsion free) of rank $m$, $L=A\mathbf Z^m$ with $A\in\mathbf Z^{n\times m}$ of rank $m$. For $N\subset\{1,\dots,n\}$ let $P$ be the coordinate projection onto $N$ and $D=1-2P$, the sign reset on $N$. Since $\mathbf Z^n/L$ is free of rank $n-m$, $P$ induces
$$\bar P:L\to\mathbf Z^n/L,\qquad x\mapsto Px \bmod L .$$
Let $s_1\mid\dots\mid s_k$ be the nonzero invariant factors of $\bar P$ (for any bases), $k=\operatorname{rank}\bar P$. The **row matroid** $M(A)$ is the matroid on $\{1,\dots,n\}$ of the rows of $A$ over $\mathbf Q$; equivalently the matroid of $V=L\otimes\mathbf Q\subset\mathbf Q^n$ in the sense of [Denham, §2.4](#references). Let $c$ be its number of connected components.

## 3. Statements and proofs

**Theorem 1 (joint Smith invariant).** The nonzero invariant factors of the joint matrix $[A\mid DA]$ are
$$(1^m,\,2s_1,\dots,2s_k).$$
Equivalently $\mathbf Z^n/(L+DL)\cong\mathbf Z^{\,n-m-k}\oplus\bigoplus_i\mathbf Z/2s_i$.

*Proof.* Since $DA=A-2PA$, column operations give $[A\mid DA]\sim[A\mid -2PA]$. As $L$ is saturated it is a direct summand, so there is $U\in GL_n(\mathbf Z)$ with $UA=\begin{bmatrix}I_m\\0\end{bmatrix}$. Write $UPA=\begin{bmatrix}B\\C\end{bmatrix}$; the lower block $C$ is the matrix of $\bar P$ in the basis $Ae_j$ of $L$ and the basis of $\mathbf Z^n/L$ given by the last $n-m$ vectors of $U^{-1}$. Column operations with the columns of $\begin{bmatrix}I_m\\0\end{bmatrix}$ clear $-2B$:
$$U[A\mid -2PA]\sim\begin{bmatrix}I_m&0\\0&-2C\end{bmatrix},$$
whose invariant factors are $1^m$ and twice those of $C$. $\square$

**Theorem 2 (harmless resets).** For primitive $L$ the following are equivalent:
1. $DL=L$;
2. $PL\subset L$;
3. $\bar P=0$;
4. $L=(L\cap\mathbf Z^N)\oplus(L\cap\mathbf Z^{N^c})$;
5. $N$ is a separator of $M(A)$, i.e. a union of connected components.

Hence the harmless resets form the subgroup $H\cong(\mathbf Z/2)^c$ of resets constant on each component, $D'L=DL$ if and only if $DD'\in H$, and the **orientation classes** form $(\mathbf Z/2)^n/H\cong(\mathbf Z/2)^{n-c}$.

*Proof.* (2)⇔(3) is the definition of $\bar P$. (2)⇒(1): $Dx=x-2Px\in L$, so $DL\subset L$, and $L=D(DL)\subset DL$. (1)⇒(2): $2Px=x-Dx\in L$ and $Px\in\mathbf Z^n$, so $Px\in L$ **by saturation**. (2)⇔(4): $x=Px+(1-P)x$. (4)⇒(5): over $\mathbf Q$, $V=V_N\oplus V_{N^c}$ with $V_N\subset\mathbf Q^N$, so the ranks of $N$ and $N^c$ in $M(A)$, which are $\dim\pi_N V$ and $\dim\pi_{N^c}V$, add up to $m$. (5)⇒(2): $V\subset\pi_NV\oplus\pi_{N^c}V$ and both sides have dimension $m$, so $PV=\pi_NV\subset V$; then $PL\subset V\cap\mathbf Z^n=L$, **again by saturation**. The group statements follow because $D'L=DL$ iff $(DD')L=L$. $\square$

*Known part.* The equivalence of (5) with $V=V_N\oplus V_{N^c}$ is the linear form of matroid direct sums [Denham, §2.5]; the rational statement "$DV=V$ iff $D$ is constant on components" is the set of $\pm1$ points of the torus stabilizer $\mathrm{stab}_{T^n}(V)\cong(k^\times)^c$ [Denham, Prop. 2.12]. What is added here is the integral version, which needs saturation twice (§5), and Theorem 1, which measures the failure.

**Theorem 3 (blind spots).** For every $D$, the following data agree for $A$ and $DA$:
- the real Gram matrix: $(DA)^{\mathsf T}DA=A^{\mathsf T}D^2A=A^{\mathsf T}A$;
- the Smith forms of the two presentations separately: $D\in GL_n(\mathbf Z)$;
- the reduction modulo 2: $D\equiv1\pmod 2$, so $L$ and $DL$ have the same image in $(\mathbf Z/2)^n$;
- the projection to any $S$ with $\pi_S(L)=\mathbf Z^S$: $\pi_S(DL)=D_S\,\pi_S(L)=\mathbf Z^S$.

So a nonharmless reset (Theorem 2) passes all four tests, and is detected by the joint invariant of Theorem 1.

**Corollary 4 (circuit rows).** Let $L_n=\{(x_1,\dots,x_{n-1},x_1+\dots+x_{n-1})\}\subset\mathbf Z^n$, $n\ge3$. It is primitive, every projection to $n-1$ coordinates is unimodular, and $M(A)$ is the connected uniform matroid $U_{n-1,n}$. Hence only $D=\pm1$ is harmless, and for every other $D$ the joint Smith form is $(1^{n-1},2)$: the reset is invisible on every proper family of arms and is detected by the joint matrix.

*Proof.* Delete row $j<n$: the remaining rows $e_i$ ($i\ne j$) and $(1,\dots,1)$ have determinant $\pm1$; deleting row $n$ leaves $I_{n-1}$. With the quotient map $u\mapsto u_n-\sum_{i<n}u_i$, $\bar P(x)=[n\in N]\sum_{i<n}x_i-\sum_{i\in N,\,i<n}x_i$. If $\emptyset\ne N\ne[n]$, some $x_j$ has coefficient $\pm1$, so $\bar P$ is onto $\mathbf Z$ and $k=1$, $s_1=1$. $\square$

For $n=3$ and the upstream row, $L=L_3\otimes J$ and the joint Smith form is $(1^{2r},2^r)$; $L+DL=\{(u,v,w):w-u-v\in2J\}$, as in the upstream note.

**Remark 5 (lengths and primes).** Over a DVR $\mathcal O$ with uniformizer $\pi$ and $e=v_\pi(2)$, the image of $[A\mid DA]$ in $(\mathcal O/\pi^d)^n$ has length
$$md+\sum_{i=1}^k\bigl(d-\min(d,\;e+v_\pi(s_i))\bigr).$$
On $\mathbf Z/2^d$ this is $(m+k)d-\sum_i\min(d,1+v_2(s_i))$; with $m=2r$, $k=r$, $s_i=1$ it is the upstream $3dr-r\min(d,e)$ at $e=1$. The images of $L$ and $DL$ modulo $p^d$ coincide exactly when $d\le v_p(2s_i)$ for all $i$. For circuit rows $s=1$: they agree modulo 2, differ modulo 4, and differ already modulo every odd prime, as upstream. In general the $s_i$ can carry odd primes, which delay detection there: for $L=\mathbf Z(1,3,0)$ and $N=\{2\}$ the joint Smith form is $(1,6)$, and $L$, $DL$ agree modulo 3 but not modulo 9.

## 4. The upstream row

| Row (upstream) | Explicit integer matrix | Primitive | Components of $M(A)$ | Harmless resets | Orientation classes |
| --- | --- | --- | --- | --- | --- |
| $A_+$, controlled three-cycle with $r>0$, arm-level resets $(\varepsilon_0,\varepsilon_1,\varepsilon_2)$ | yes, $(x,y,x+y)$ on $J^2\to J^3$ | yes | each arm block meets every component | $\{\pm(1,1,1)\}\cong\mathbf Z/2$ | 4 |
| same row, coordinate resets after a basis of $J\cong\mathbf Z^r$ | yes | yes | $r$ components $\{x_i,y_i,w_i\}$ | $(\mathbf Z/2)^r$ | $(\mathbf Z/2)^{2r}$ |

For $r>0$ the upstream reset of the third arm is in a nontrivial class, with defect $\bar P$ of Smith form $(1^r)$. The second line depends on the chosen basis of $J$; only the arm-level line uses data intrinsic to the upstream construction. If $J=0$ at the tested stage, all eight formal arm resets leave the zero lattice unchanged, so there is one arm-orientation class.

## 5. Two counterexamples without primitivity

- $L=\langle(1,1),(1,-1)\rangle$ (index 2), $N=\{2\}$: $DL=L$ but $(0,1)\in PL\setminus L$. So (1)⇏(2).
- $L=\langle(1,1),(0,4)\rangle$, $N=\{2\}$: both coordinates are coloops of $M(A)$, so $N$ is a component, yet $(1,-1)\in DL\setminus L$; the joint Smith form is $(1,2)$ against $(1,4)$ for $A$. So (5)⇏(1).

## 6. Rows examined in the `two-orientations` notes

The notes [two-orientations-literal-adjacent](two-orientations-literal-adjacent.md), [two-orientations-literal-three-star](two-orientations-literal-three-star.md), [two-orientations-literal-all-six](two-orientations-literal-all-six.md), [two-orientations-adjacent-standalone-parity](two-orientations-adjacent-standalone-parity.md), [two-orientations-three-star-standalone-parity](two-orientations-three-star-standalone-parity.md) and [scalar-other-orientation-literal-star-obstruction](scalar-other-orientation-literal-star-obstruction.md) specify row ledgers by masses, residual vectors and checkers. None of them displays an explicit integer matrix of a mixed row together with a sign reset of one of its arms. The criteria are therefore **not applicable** to them as written; no row is reconstructed here.

## 7. Lean

[`computations/formal/orientation-defect/OrientationDefect.lean`](../../computations/formal/orientation-defect/OrientationDefect.lean), Lean `v4.34.0-rc2`, Mathlib `85e3a25e006c35636f0e53b0e9296caca2685bc0` (the upstream pin), 106 lines:
- `mem_sup_iff`, `index_sup`: for $r=1$, the images of $A_+$ and $A_-$ in $\mathbf Z^3$ sum to $\{(u,v,w):2\mid w-u-v\}$, the kernel of a surjection onto $\mathbf Z/2$, of index 2; `plus_ne_sup`: the image of $A_+$ alone is not that sum.
- `map_D_eq_of_P_le`: $PL\subset L\Rightarrow DL=L$ for every sublattice; `P_le_of_map_D_eq`: $DL=L\Rightarrow PL\subset L$ when $L$ is 2-saturated. This is (1)⇔(2) of Theorem 2; Theorem 1 and the matroid criterion are not formalized.

`#print axioms` reports only `propext`, `Classical.choice`, `Quot.sound` for all five declarations. Three mutants in [`mutants/`](../../computations/formal/orientation-defect/mutants/) must fail and do: the modulus 2 replaced by 4; the middle arm removed (row $(x,x+y)$ in $\mathbf Z^2$, same parity claim); and $D=-1$ in place of the third-arm reset.

## 8. Finite replay

[`computations/check_orientation_defect_of_sign_resets.py`](../../computations/check_orientation_defect_of_sign_resets.py) (Python 3.14.4, python-flint 0.9.0, numpy 2.6.0, sympy 1.14.0; about 10 s on one core) replays the preregistered test in exact integer arithmetic: 400 primitive lattices, $3\le n\le7$, all $2^n$ resets, 18,952 cases. It checks Theorem 1 (Smith forms by FLINT, $\bar P$ by an independent integer reduction), Theorem 2 (components by fundamental circuits over $\mathbf Q$), Theorem 3 (projections on a sample of six unimodular subsets per reset), Corollary 4 for $n=3,\dots,6$, the lengths of Remark 5 by enumeration on $\mathbf Z/2^d$ ($d\le3$, 8,952 counts), the two counterexamples of §5, the odd-prime example and the table of §4 for $r=1,\dots,4$. All checks pass; it exits nonzero on any failure. Two mutated copies (factor 2 replaced by 4 in Theorem 1; $1+v_2$ replaced by $v_2$ in the lengths) fail.

The preregistration, its two dated addenda written before any output, the frozen original script and its result, including a recorded incident (a pure-Python Smith routine that looped and was replaced by FLINT before any result), are in [`computations/orientation-defect-of-sign-resets/`](../../computations/orientation-defect-of-sign-resets/). The round was not blind: the proofs were written before the test. Limits: small random lattices; sampled projections; enumeration only for $m\le2$, $n\le5$, $d\le3$.

## 9. Scope

- No marked isomorphism of the controlled cycle is constructed, nor a common integral model on sixteen letters; the gluing requirement of the first priority is unchanged.
- Nothing is assumed about the unpublished definition of absolute shtukas.
- This is a test and a classification of false positives, not the closure of a requirement.
- Theorem 1 and the full integral equivalence in Theorem 2 assume $L$ primitive; §5 gives counterexamples without it. The blind spots in Theorem 3 do not require primitivity.
- The mathematics is elementary. The rational part of Theorem 2 is known; no statement of Theorem 1 was found in a short search (§10). A specialist may regard it as a lemma; its use here is as the general statement of which the upstream control is a case.
- Section 4 classifies coordinate resets of the displayed row only; other marked maps, labels or metrics are not covered.

## 10. Literature search

Searched: torus stabilizers of linear subspaces and matroid components; matroid separators for represented matroids; signings and sign patterns with Smith normal form; sublattices invariant under diagonal sign changes; decompositions of integer matrices. Found: [Denham, Prop. 2.12 and §2.5] (used above); [Marijuán–Ojeda–Vigneron-Tenorio] characterize decomposable integer matrices through the Hermite normal form, a related integral decomposition question that does not treat sign resets or the joint Smith form. No source was found for Theorem 1 or for the role of saturation in Theorem 2.

## References

- G. Denham, *Toric and tropical compactifications of hyperplane complements*, arXiv:1306.3519 (lecture notes), §§2.4–2.6, Prop. 2.12.
- C. Marijuán, I. Ojeda, A. Vigneron-Tenorio, *On decomposable and reducible integer matrices*, arXiv:2003.01453.

## AI assistance

The statements, proofs, replay and Lean file were drafted with AI assistance (Claude, Anthropic). A second model family is asked to recheck the proofs, rewrite the replay in another system and add Lean mutants; its verdict is recorded with the pull request. Independent mathematical review under [WORKFLOW.md](../../WORKFLOW.md) is outstanding.
