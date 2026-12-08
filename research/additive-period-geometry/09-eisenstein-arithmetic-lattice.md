# AP19–AP20 — Independent higher Eisenstein classes and their arithmetic lattices

**Status:** applications of Kings's published elliptic polylogarithm and theta-moment comparison, with explicit arithmetic specialization and lattice estimates proved below. Independent expert review and priority verification pending. No all-place Hodge metric or AP4 inequality is obtained.

Use the primitive positive triple $a+b=c$, $x=a/c$, $h=\log c$, and the Legendre curve $E:y^2=z(z-1)(z-x)$. Put $d_p=v_p(abc)$ and $d'_p=\max(0,d_p-4{\bf1}_{p=2})$. The exact j formula of AP4 shows that the potentially multiplicative places are precisely those with $d'_p>0$, and their normalized Tate length is $v_p(q)=2d'_p$. We use $v_p(p)=1$, also after local extensions. For the other dyadic cases reduction is potentially good. The three channels $a,b,c$ have disjoint supports. A channel is called active if some prime dividing its member has $d'_p>0$.

## AP19a. Rational higher classes and local arithmetic tests

The essential reference is Guido Kings, *Eisenstein classes, elliptic Soulé elements and the l-adic elliptic polylogarithm*, [arXiv:1304.7161v2](https://arxiv.org/abs/1304.7161), §§2.2.5–7, 3.3, Definition 4.2.2, Theorem 4.7.1, Lemma 4.7.2, §5.1 and Corollary 5.2.3. We use **his normalization**, including the nominal level factor, throughout; other Eisenstein-symbol conventions can differ by factorial and level factors. Fix nominal level $N=4$ and use the three rational nonzero 2-torsion points of $E$. Each is a nonzero section of $E[4]$, and Kings's definition is valid over the rational base without a chosen full level-4 structure. A full level is used only over auxiliary local fields or the formal cusp to calculate a residue. No new number-field discriminant is charged.

For a prime $\ell$ let $H_\ell=T_\ell E\otimes\mathbb Q_\ell$ be the covariant Tate module. For every even $k\ge2$ there are actual classes
$$
E_{k,i}^{(\ell)}=\mathrm{Eis}^k_\ell(T_i)\in H^1(G_{\mathbb Q},V_{\ell,k}),\qquad V_{\ell,k}=\operatorname{Sym}^kH_\ell(1).
$$
Here we order the points as $T_1=(1,0),T_0=(0,0),T_x=(x,0)$ and index them by $a,b,c$, respectively. These are the established higher elliptic polylogarithm classes, not powers of the AP11 symbol. We do not assert a new construction of the motivic polylogarithm. Odd $k$ at these order-two points give zero by the involution; this restriction is essential.

At an active prime, pass locally to a field where $E$ is split Tate (an extension of degree at most two suffices). The weight quotient $T_\ell E\to\mathbb Z_\ell$ of its Tate uniformization induces $V_{\ell,k}\to\mathbb Q_\ell(1)$. Apply local restriction, this quotient, Kummer theory, and the valuation $v_p(p)=1$ on the resulting completed multiplicative group. Call the resulting linear functional $\rho_{p,k}$. This is an arithmetic cohomology test, including when $\ell=p$. The possible sign ambiguity of the Tate uniformization disappears for even $k$. Further finite field extension leaves the normalized valuation unchanged.

The isolated root in the Tate model corresponds to $-1$ and the other roots to $\pm\sqrt q$. Indeed the usual Tate X-coordinate series is
$$
X(u)=\frac{u}{(1-u)^2}+\sum_{n\ge1}\left(\frac{q^nu}{(1-q^nu)^2}+\frac{q^n/u}{(1-q^n/u)^2}-\frac{2q^n}{(1-q^n)^2}\right).
$$
For $r=\sqrt q$ one has $v_p(X(-1))=-2v_p(2)$, whereas the two moving roots have positive valuation. Their difference is $4r$ times a unit: expand the denominators at $u=\pm r$; odd powers contribute with the factor 4, and all subsequent powers have strictly greater valuation after that factor is removed. Thus its valuation is $v_p(q)/2+2v_p(2)$, and each difference from the isolated root has valuation $-2v_p(2)$. The Legendre coordinate is an affine transform of this coordinate preserving the origin at infinity. The small cross-ratio contact is therefore $v_p(q)/2+4v_p(2)=d_p$. At the three active channels the isolated point is respectively $T_1,T_0,T_x$, including at 2. See Silverman, *Advanced Topics in the Arithmetic of Elliptic Curves*, V §3, for the Tate uniformization.

## AP19b. Exact specialization of the Bernoulli residues

Write $B_n=B_n(0)$ for Bernoulli numbers and put
$$
b_k=-\frac{4^k B_{k+2}}{2k!(k+2)},\qquad r_k=2^{-k-1}-1,\qquad
A_k=b_k\big((1-r_k)I_3+r_k{\bf1}{\bf1}^{t}\big).
$$
The arithmetic identity is
$$
\boxed{\rho_{p,k}(E_{k,j}^{(\ell)})=d'_p(A_k)_{ij}\quad\text{if }p\text{ is in active channel }i.}
$$

Here is the specialization check, which cannot be replaced merely by nonvanishing of a geometric cusp residue. In Kings's normalization the formal Tate cusp with parameter $Q=q^{1/4}$, and torsion exponent $a_0/4$, has residue $-4^k B_{k+2}(a_0/4)/(k!(k+2))$ (Corollary 5.2.3). The two possibilities here are $a_0=0,2$. We check that the arithmetic weight-quotient valuation is this residue times $v_p(Q)$, even at the residue characteristic and at 2.

Use the finite-level construction of the smoothed theta-unit moment in Kings §3.3 and §4.7. Take $C=5$ or $13$, whichever is prime to $\ell$, so $C\equiv1\bmod4$, and put $M=\ell^r$. Above the given torsion point the division points have representatives $P=q^{a/(4M)}\zeta_{4M}^{b}$, with $a\equiv a_0\bmod4$ and the analogous condition on $b$. There are $M$ choices of each exponent. The quotient moment of $[4]P$ in the Tate weight quotient of the divided symmetric tensor has coefficient $a^k\bmod M$. This exponent is Galois invariant modulo $M$ after the level-4 base change. Valuation of a norm is the sum of the normalized valuations over its geometric points. Thus projection of the finite-level trace/moment is the sum of the theta-unit valuations with these coefficients; one can group by Galois orbit (or by exponent) before reducing modulo $M$.

The theta product formula of Kings, Theorem 3.3.1 and Corollary 3.3.2, has leading q-power
$$
q^{(C^2B_2(\{a/(4M)\})-B_2(\{Ca/(4M)\}))/2}.
$$
The remaining factors are roots of unity and factors $1-\zeta q^\alpha$, whose positive and negative exponents have the valuations given by their formal q-orders. The analytic product identity specializes at every $|q|_p<1$ by its convergent Tate expansion (its coefficients lie in the appropriate cyclotomic field). At zero exponent a cyclotomic factor need not be a unit in the arithmetic field. But this occurs only for $a=0$ in the indicated representatives, since $C$ is coprime to $4M$; that entire term is killed by the positive moment $a^k=0$. This explains why one cannot just assert the formal-to-arithmetic equality for weight zero or ignore wild cyclotomic factors. Over a local field with full level 4, grouping the exponents gives the exact formal sums multiplied by the integer valuation of $Q$. Consequently the projected arithmetic congruences in the smoothed class agree with the formal residue congruences of Kings §5.1 at every level. Passing to the limit, convert the raw numerical moment to the ordinary symmetric-power moment by dividing by $k!$ as in Kings Lemma 5.1.6 and the proof of Theorem 5.2.2. Applying Theorem 4.7.1 (the nonzero smoothing scalar for this fixed point is $-4(C^2-C^{-k})$) gives the claimed factor $v_p(Q)$. The Bernoulli matrix above already incorporates this factorial; see the AP29 normalization erratum in AP30a. Division by the local ramification degree gives our normalized $v_p$. The isolated point has exponent 0 and the other two exponent 2. Finally $v_p(Q)=d'_p/2$ and $B_{k+2}(1/2)=r_kB_{k+2}$.

The eigenvalues of $A_k/b_k$ are $1-r_k,1-r_k,1+2r_k$. They are nonzero for the indicated even weights; $B_{k+2}\ne0$ by the usual Bernoulli/zeta formula. This proves an arithmetic rank statement at a fixed rational fiber, not just at a generic point.

Define $\gamma_{k,j}^{(\ell)}=\sum_i E_{k,i}^{(\ell)}(A_k^{-1})_{ij}$. Restrict $j$ to active channels. Then $\rho_{p,k}(\gamma_{k,j}^{(\ell)})=d'_p\delta_{ij}$. Choosing one active prime per channel proves linear independence over every $\mathbb Q_\ell$. Different even weights are put in a direct sum of distinct coefficient systems, not identified with a single Hodge line. If $s_x$ is the number of active channels, through even weight $K$ we obtain $s_x\lfloor K/2\rfloor$ independent arithmetic directions. For $c>32$, both $c$ and the larger of $a,b$ exceed 16, so $s_x\ge2$ (a positive integer without active primes is at most 16). If all three members exceed 16 then $s_x=3$. For empty active support we make no independence claim.

## AP20. Two-sided arithmetic cohomology lattice and growing-rank covolume bounds

Let $\mathcal T_{\ell,k}=\operatorname{Sym}^k T_\ell E(1)$. Let $D_k^1$ be the least common denominator of entries of $A_k^{-1}$ and define
$$
D_k^0=4k!(5^{k+2}-1)(13^{k+2}-1),\quad D_k=D_k^0D_k^1,\quad D=\prod_{\substack{2\le k\le K\\ k\ {\rm even}}}D_k.
$$
The integral theta moments just used belong to cohomology of divided symmetric tensors. The conversion to ordinary symmetric tensors is integral up to the factor $k!$ (the composite of symmetrization and projection is multiplication by $k!$). The smoothing comparison with $C=5$ or $13$ clears the scalar $4(C^2-C^{-k})$ using $D_k^0$. This yields $D_k\gamma_{k,j}^{(\ell)}$ in the image of $H^1(G_\mathbb Q,\mathcal T_{\ell,k})$ for **every** $\ell$, including 2, without relying on ordinarity.

The inverse matrix is explicitly
$$
A_k^{-1}=b_k^{-1}\left(\frac{I}{1-r_k}-\frac{r_k{\bf1}{\bf1}^t}{(1-r_k)(1+2r_k)}\right).
$$
Its rational height is $O(k\log(2+k))$: for instance the elementary formula $B_n=\sum_{i=0}^n(-1)^ii!S(n,i)/(i+1)$ for Stirling numbers gives denominator dividing $\operatorname{lcm}(1,\ldots,n+1)$ and numerator log-size $O(n\log(2+n))$, since $i!S(n,i)\le i^n$. Inverting a nonzero rational preserves height. Thus $\log D=O(K^2\log(2+K))$.

Take the common rational coefficient space $U=\mathbb Q^d$, $d=s_x\lfloor K/2\rfloor$, with the indexed classes as basis via the proven injections into the direct sum of rational cohomology at every prime $\ell$. Put $\Lambda_\ell$ equal to the inverse image of the image of the integral cohomology groups above. This defines the actual integral cohomology lattice on this span, not merely a formal choice of all local bases. Set
$$
M'=\operatorname{lcm}_{p:d'_p>0}d'_p
$$
(with empty lcm 1). The AP13 argument applies directly since $\sum_p d'_p\log p\le3h$, giving $\log M'=O(\sqrt{1+h})$.

For an integral class, restriction to a split Tate field of degree at most two and projection to integral Kummer cohomology give integral values for that field's integer valuation. If its ramification index is $e$, the value of the normalized test times $e$ is in $\mathbb Z_\ell$. Apply the diagonal identity of AP19 to one prime per active channel. Each coordinate of an integral class thus belongs to $(2M')^{-1}\mathbb Z_\ell$. The lower inclusion follows from the smoothing denominators. In particular
$$
\boxed{D\mathbb Z_\ell^d\subseteq\Lambda_\ell\subseteq(2M')^{-1}\mathbb Z_\ell^d.}
$$
This argument does not require the entire ambient Galois cohomology group to be finitely generated. It proves that the indicated intersection is a full lattice and standard away from the finite support of $2M'D$. The rational intersection is a full global lattice and has these completions, by the Chinese remainder theorem between the two displayed bounding lattices.

Choose the ordinary Euclidean norm on the common indexed coefficient space at infinity. This is an explicitly fixed coefficient metric, **not** a Hodge or real regulator comparison. For $d>0$ its independent covolume estimate is
$$
(2M')^{-d}\le\operatorname{covol}(\Lambda)\le D^d.
$$
Its minimum quotient slope is at least $-\log D$: for a rank-$r$ quotient select $r$ independent images of the vectors $D e_i$ in the quotient lattice; their lengths are at most $D$, so Hadamard gives the assertion. The sum of positive log norms of the identity from standard lattices to these actual cohomology lattices is at most $\log D$, and of the inverse at most $\log(2M')$. The collected rational residue map with coordinates indexed by $(p,k)$ has disjoint column supports and entries $d'_p$, hence archimedean norm at most $h/\log2$. Its finite log-positive norm sum from $\Lambda$ is at most $\log(2M')$. Adjoining the standard depth divisions $M'^{-1}e_i$ to $\Lambda$ costs at most $\log(2DM')$ in the reverse comparison (operator norm); the enlarged source contains the standard lattice and has nonnegative minimum quotient slope in the coefficient metric.

In particular for the growing even-weight cutoff obtained by taking all even $k\le\max(2,\lfloor(1+h)^{1/5}\rfloor)$, the rank tends to infinity uniformly as $h\to\infty$ and
$$
\log D+\log(2M')=O(\sqrt{1+h}).
$$
This is a two-sided sublinear **global arithmetic lattice** comparison for genuinely independent classes on the original rational base. The lower covolume estimate is independent of abc. It is not the lower covolume of a Hodge-biased twist family with a negative main term proportional to $h$, nor an estimate for the actual Hodge metrics. In particular integral étale cohomology is not asserted to imply integral syntomic or Hyodo–Kato comparison at $\ell=p$. Higher class real regulator comparisons and the reduced-support Hodge map remain open.

See [AP21–23](10-wild-monodromy-and-saturation.md) for the intrinsic monodromy mechanism and its distinction from the split Higgs columns. Exact finite checks and priority decision are recorded in [CP-C05](../../checkpoints/F0-5c-C05-eisenstein-monodromy.md).
