# CP-S19-E. Norms from slope bounds and Gaussian base change

16 December 2026 · Support/S · F0.7a / F0.7b · [Checkpoint](../../checkpoints/CP-S19-arithmetic-shtukas.md) · Proposed proofs for Main/D

These statements address Remark 7.5 and Problem 12.2 in Ulam.ai, *Arithmetic shtukas over Spec Z*. They apply **separately** to arithmetic categories without generic completeness, and to complete ranked fibres without integral models for every subobject. This separation matters in view of [CP-S19-N](ulam-bounded-torsion.md). We improve Theorem 7.4(e) under its polarisation hypothesis. We do not import the existence of a numerical object.

## 1. Sharp slope test for regularity, even at ramified primes

Assume Z1–Z4, let $L$ be **any** number field of degree $d$ with integers $O$, and let $S\subset W_O^m$ be saturated and $O$-stable. Forget scalars and write $r=\operatorname{rk}(eS)$ in $W^{dm}$. For a prime ideal $P\mid p$ let $f_P,e_P$ be residue degree and ramification index, and set $t_P=\ell_p(S/PS)/f_P$. For $0\ne a\in O$ let $g_a$ be the integral matrix of multiplication repeated on the $m$ blocks, in a fixed integral basis. Its saturation on $eS$ is $eS$, since a nonzero integer multiple of $a^{-1}$ is integral. Write $H(a)=\max_{\sigma:L\to\mathbb C}|\sigma a|$.

We have the following **optimal coefficient**:
$$
 \boxed{\quad\limsup_{H(a)\to\infty}
       \frac{I(g_a,eS)}{\log H(a)}=d\sup_P t_P.\quad}                \tag{1}
$$
In particular the following are equivalent for this $S$.

* All $t_P=r/d$.
* For every $a\ne0$, $I_p(g_a,eS)=(r/d)v_p(|N_{L/\mathbb Q}a|)$ for all $p$.
* $I(g_a,eS)\le r\log H(a)+o(\log H(a))$ as $H(a)\to\infty$.

**Proof.** The local identity of Theorem 6.2(e) uses no Galois hypothesis. For clarity, separate the primary components by CRT and filter each quotient by powers of $P$. The layers $P^j S/P^{j+1}S$ are copies of $S/PS$. Choose $\pi\in P^j$ with valuation exactly $j$ and $\rho\notin P$ with $\rho P^{j+1}\subseteq\pi P$, by ideal factorisation. Multiplication by $\pi$ is onto the layer because $\pi O+P^{j+1}=P^j$. A preimage of $P^{j+1}S$ under $\pi$ lands in $PS$ after multiplying by $\rho$, by cancelling the monomorphism $\pi$. As $\rho$ is invertible modulo $P$, this proves injectivity on $S/PS$. Therefore
$$
  I(g_a,eS)=\sum_P t_P v_P(a)\log NP,\qquad
  \sum_{P\mid p}e_P f_P t_P=r.                                     \tag{2}
$$
The second equality takes $a=p$ and uses Z4. For the upper bound in (1), $|N a|\le H(a)^d$ and $t_P\le r$.

For any nonzero ideal $J$ take coefficient vectors with entries from $0$ to $\lfloor(NJ)^{1/d}\rfloor$ in the fixed basis. There are more than $NJ$ such vectors. Subtract two agreeing modulo $J$ to obtain $0\ne a\in J$ with $H(a)\le C_L(NJ)^{1/d}$, where $C_L$ is the sum of the basis houses. For $J=P^k$ we also have $H(a)\ge(NP)^{k/d}$ and $I(g_a,eS)\ge k t_P\log NP$. Let $k$ increase, then take the supremum over $P$. This proves (1). The third condition gives $t_P\le r/d$, so the weighted average in (2) forces equality at every place. The other implications follow directly from the norm factorisation. ∎

P2 on these injective endomorphisms suffices. The two degrees cancel, the row sparsity allowance is bounded independently of $a$, and $\|g_a\|_\infty\le C'_L H(a)$ by the fixed coordinate map on $L\otimes\mathbb R$. Thus **every polarised arithmetic category is regular along every number field**. No class-group, unit or distribution theorem is needed. Example 6.5 correctly shows that Z1–Z4 alone need not suffice. Its unequal split weights force a linear excess in (1), forbidding this weaker endomorphism test. The quantitative version with coefficient $r+\varepsilon$ gives $t_P-r/d\le\varepsilon/d$, with the opposite bound obtained by averaging the other places over $p$ in (2).

**Scope for our project.** The proof only needs nonnegative local weights with (2) and the displayed slope upper bound. This also applies if these identities are verified directly at the level of packets. For a finite-expression core stable under matrix operations the proof works on that core. For a fixed $a$ the map $g_a$ has an integral inverse up to the fixed multiplier $|N a|$, so the finite-depth calculation at $h=v_p(|N a|)$ gives its full charge for stable subspaces at that prime, and the charge is zero outside those primes. By [D §1](ulam-depth-completion.md) the **same formula** passes to the rank closure of stable core subspaces. No charge can escape upwards in depth for this special family. The density argument below gives such approximants when the base core is dense and closed under the required linear operations. Merely knowing an average over split primes does not give (2) for arbitrary powers of $a$.

## 2. Midpoints are preserved under exact rank embeddings

Let an exact functor of ranked categories preserve ranks and the generator. More generally use a map of subobject lattices preserving bounds, finite joins, meets and ranks. Existing countable monotone limits with converging ranks are preserved by faithfulness. For flags of finite second moment, **every existing midpoint remains a midpoint against all new test flags**. This applies also to the weighted interpolation with coefficients $1-t,t$ for $0\le t\le1$.

Here are details addressing the new-test issue. For two finite flags $Y,Z$ form $C$ whose step at $s$ is the sum of all intersections $Y^a\cap Z^b$ with $(1-t)a+tb\ge s$, over their values. Its law is the corresponding weighted score under the two-flag law. Indeed for any union of upper rectangles retain only incomparable corners and sort by increasing first coordinate. A new rectangle meets the previous sum in precisely its intersection with the immediately preceding rectangle, by the two chain inclusions. This proves the rank formula by modularity, including after adjoining any extra cut. See [CP-S17-I §2](ulam-disjoint-heights.md).

For a subobject $A$, $A\cap C$ dominates the weighted construction on $A\cap Y,A\cap Z$, since the latter uses sums of intersections inside $A$. Its total score on $A$ is therefore at least the weighted sum of restricted total scores, with equality on the whole object. Expand any finite test $R$ by its bottom value and positive jumps. This gives
$$
   \langle R,C\rangle\ge(1-t)\langle R,Y\rangle+t\langle R,Z\rangle.
$$
The norm of $C$ from its law now gives
$$
 d(R,C)^2\le(1-t)d(R,Y)^2+t d(R,Z)^2-t(1-t)d(Y,Z)^2.             \tag{3}
$$
It holds for every square-integrable test by quantizing and truncating that test in the pair laws. This proof works in either lattice and does not split a general modular lattice.

For general $Y,Z$ quantize both as in CP-S17-I and form $C_n$ by the same finite formula. If $M$ is an existing interpolant in the source, put $R=M$ in (3) for the rounded inputs. The limiting right side is at most zero by testing $M$ against $Y$ and $Z$, giving $d(Y,M)\le t d(Y,Z)$ and $d(Z,M)\le(1-t)d(Y,Z)$. Thus $d(C_n,M)\to0$ also in the target. For clarity, for every fixed target test $R$ of finite second moment this implies $d(R,C_n)^2\to d(R,M)^2$ directly. Indeed
$$
 \int\Delta(C_n^s,M^s)\,ds=\mathbf E|c_n-m|\le d(C_n,M)
$$
by the pair law. Intersecting with any fixed subobject changes the ranks by at most the integrand. Thus the restricted first moments converge, giving convergence of pairings with finite tests, then with $R$ by Cauchy–Schwarz and the bounded second moments. Norm convergence follows from the same pair law. Pass to (3) in the target. Infinite-second-moment tests have infinite distances to all these square-integrable flags and add no condition. For applications it is cleaner to specify the square-integrable component from the outset.

## 3. Base change and density

For a complete ranked $k$-category with generator $V$ and a finite field extension $L/k$ of degree $d$, take $L$-module objects with generator $V_L=V\otimes_k L$ and rank equal to underlying rank divided by $d$. This is abelian by creation of kernels and cokernels, and every module object is a quotient of the induced object on its underlying one by the action map. Subobjects of $V_L^m$ are precisely stable subobjects in $V^{dm}$. Monotone bounds in the underlying category are stable, by continuity of images in rank distance or by applying each invertible scalar and its inverse. This also gives completeness on subquotients. Any lattice action commuting with base matrices preserves this description, including all $L$-matrix operations.

Extension of scalars on base subobjects amounts to $d$ component copies. It is exact and rank preserving. Section 2 gives the sums required by G4 and G5, even against new stable flags. All remaining conditions of G1–G5 follow from the pair laws and equivariance. No separability assumption is needed.

If base constructibles are dense, approximate the underlying $eS$ of a stable $S$ by a constructible $B\subset V^{dm}$. Take $\widehat B$ to be the image of $B_L$ by the $L$-matrix multiplying the blocks by their basis elements and adding (the action counit). It is constructible over $L$ and the same map sends $(eS)_L$ onto $S$, by stability and the unit. Thus
$$
               \Delta_L(\widehat B,S)\le\Delta_k(B,eS).
$$
This follows by isometry of extension and contraction of matrix images. Under restriction the new constructible is again constructible, by expanding matrices in the basis. In the integral case the same stable generic subobjects identify with saturated $O$-stable models **where these exist**, by taking inverse images under each integral scalar. For number fields a basis can be chosen integral.

This proves the Gaussian and density parts of Remark 7.5 in the sense of Definition 2.5. Ulam explicitly omits the replication axiom O7 on p. 6. We do not infer that additional axiom from G1–G5.

## 4. Optional transfer of independent products to new coefficients

For a number field there is a separate way to pass S2, if one has a stable constructible core as above, Z1–Z4 on its diagrams, the endomorphism tests of §1 and independence for the marked prime-field reductions at all but finitely many primes. Require that the basic marks over $L$ be the extensions of marks over $\mathbb Q$, with the stipulated reductions. No simultaneous good set for infinitely many diagrams is assumed.

Fix finite expressions $A,B$ on disjoint supports over $L$, including the expression for their row-column intersection $A\boxtimes B$. Outside finitely many rational primes these diagrams commute with reduction at every $P$ above them. To see it, clear denominators and exclude ramification. Each image in a new saturated model has a quotient killed by a fixed integer by Z2. Away from its divisors reduction of the image is the desired saturated image. For a kernel use the kernel–image sequence, with torsion-free image, then exclude the primes of the torsion of the cokernel of that image inclusion. Such torsion is bounded by presenting the cokernel as a subquotient and saturating its denominator. This also handles preimages through quotients and intersections as kernels of differences. Direct sums handle joins. Passing to the $P$-summand modulo $p$ is exact by CRT. There are finitely many operations and §1 gives the correct normalized ranks of **all** the results.

Choose one remaining $P$ of residue degree one. Indeed take an integral primitive element and exclude primes of the index of its order. Its nonconstant minimal polynomial $f$ has a root modulo some prime outside any finite list. Translate to have $c=f(0)\ne0$, let $M$ be divisible by the listed primes, and use $f(cMt)/c\equiv1\bmod M$ of absolute value greater than one for large $t$. A prime factor gives such a root. Reduction of the order at this prime equals reduction of $O$, hence the required $P$. Now the **same** reduced expressions are prime-field constructibles, with disjoint supports. Apply independence there and read ranks back. This gives the desired rank product over $L$. It avoids the incorrect inference from a product averaged over conjugate coefficient blocks to the product on each block.

The good-reduction hypothesis here is effectively a finite-diagram assumption. For limiting packets with infinitely many nonzero residue errors it must be proved or replaced. Gaussian base change in §3 did not use this hypothesis.
