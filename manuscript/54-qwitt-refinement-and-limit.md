# 54 — Nonadjacent q-Witt specializations and loss of ramification in the Frobenius limit

**Status:** exact nonadjacent periodic Tor formulas, quantitative bounds for all iterated Frobenius image indices, and identification of the ordinary prime-power Frobenius inverse limit for local integer rings. The positive Tor systems of a fixed lower specialization are pro-zero under their actual transition maps. No full ramified absolute geometry or trace theorem is claimed. Track F0.7. Independent review pending. This uses Wagner's absolute truncated q-Witt construction and the graph orders of Chapter 47.

## QL1. The tower and its unramified coefficient subring

Let $p$ be any rational prime, $C=\prod_\nu O_{L_\nu}$ the product of the integer rings of finite extensions of $\mathbb Q_p$, and $U=\prod_\nu O_{L_\nu^{\rm ur}}$, where $L_\nu^{\rm ur}$ is the maximal unramified subfield of $L_\nu/\mathbb Q_p$. Put $r=\operatorname{rank}_{\mathbb Z_p} C$, $f=\operatorname{rank}_{\mathbb Z_p} U$ (the sum of the residue degrees), and choose an integer $s\ge0$ such that $p^s\ge \max_\nu e_\nu$, with $e_\nu$ the ramification indices.

Use the notation of HQ1:
$$W_k(C)=q\text{-}W_{p^k}(C),\quad R_k=\mathbb Z_p[q]/(q^{p^k}-1),\quad
D_i(C)=C[q]/\Phi_{p^i}(q),\quad G_k(C)=\prod_{i=0}^k D_i(C).$$
The joint ghost map embeds $W_k(C)$ in $G_k(C)$, and Frobenius $F_p:W_k\to W_{k-1}$ forgets the highest component. Verschiebung $V_p$ multiplies the lower ghost tuple by $p$ and appends zero. For these established facts and the short exact sequence with top ghost, see Wagner, *q-Witt vectors and q-Hodge complexes*, §2.13, Lemmas 2.17 and 2.23; for the perfect Lambda-ring comparison and its compatibility with Frobenius use Corollaries 2.35 and 2.37 and Example 2.38. The indicated statements were checked in the October 8, 2025 PDF, pp.13–14, 20–21 and 28–29.

Write $I_{k,j}=F_p^{k-j}W_k(C)\subset W_j(C)$ for $k\ge j$. All rings and maps are viewed here as actual finite free $\mathbb Z_p$-lattices or their sublattices, not as ordinary Witt restrictions.

**Lemma QL1.**
1. The inclusion of $W_j(U)$ in $W_j(C)$ is saturated, and
$$W_j(C)\cap G_j(U)=W_j(U).$$
2. One has $p^jG_j(C)\subset W_j(C)$.
3. $F_p:W_k(U)\to W_{k-1}(U)$ is onto for every $k\ge1$.

**Proof.** Each $D_i(U)$ is saturated in $D_i(C)$, since $U$ is saturated in $C$ and the cyclotomic polynomial is monic with a free power basis. For a tuple in the intersection of assertion 1, lift its top component using top-ghost surjectivity for $W_j(U)$, then subtract that lift. The remaining tuple has zero top component and lies in the image of $V_p$ from $W_{j-1}(C)$. After division by $p$ the lower coordinates lie in $G_{j-1}(U)$ by saturation of the individual components. Induction, beginning at $j=0$, proves the intersection identity. The same argument, or the identity and saturation of $G_j(U)$ in $G_j(C)$, proves saturation.

For assertion 2 use the graph of HQ1 inductively. Multiplying an arbitrary tuple by $p^j$ makes its lower components lie in $pW_{j-1}(C)$ by the preceding level's assertion, and makes its top reduction modulo $\theta_j=q^{p^{j-1}}-1$ zero (that quotient is killed by $p$). Thus the graph relation holds. The case $j=0$ is equality.

For assertion 3 the unramified ring $U$ has its canonical coefficient Frobenius automorphism at $p$; the other prime Adams operations can be taken as identity since those primes are invertible. This is a perfect Lambda-ring (also the perfect prime-power version suffices). Wagner's comparison identifies $W_k(U)$ with $U[q]/(q^{p^k}-1)$ and its Frobenius maps with reduction of the polynomial quotient, hence they are onto. In ghost coordinates the comparison acts on the $i$-th component by the appropriate coefficient Frobenius power $\varphi_p^i$, as in Chapter 35. These are canonical for the unramified local ring. ∎

## QL2. Quantitative contraction to unramified coefficients

For every $x\in C$ and $n\ge0$ one has
$$x^{p^n}\in U+p^{\max(0,n-s)}C.$$
To see this in each factor choose the multiplicative Teichmüller lift of the residue of $x$ in $U$, denoted $\zeta$ (zero for residue zero). If $x$ is a unit, write $x=\zeta(1+w)$, with normalized $p$-adic valuation $v_p(w)\ge1/e_\nu$. Expansion gives
$$v_p((1+w)^p-1)\ge\min(1+v_p(w),p\,v_p(w)).$$
After $s$ steps this valuation is at least one: induction gives the lower bound $\min(1,p^n/e_\nu)$ until then. Subsequently each power increases the valuation by at least one. If $x$ is a nonunit, its $p^n$-th power has valuation at least $p^n/e_\nu$, which is at least $n-s$ when $n\ge s$. This proves the claimed approximation with $\zeta^{p^n}$ in the unit case and zero otherwise.

**Theorem QL2.** Set $h=k-j$. In the actual lattice $W_j(C)$ one has
$$
W_j(U)+p^h W_j(C)\ \subset\ I_{k,j}\ \subset\
W_j(U)+p^{\max(0,h-s-j)} W_j(C).
$$
Consequently,
$$
\boxed{(r-f)p^j\max(0,h-s-j)\ \le\
\operatorname{length}_{\mathbb Z_p}(W_j(C)/I_{k,j})\
\le\ (r-f)p^j h.}
$$

**Proof.** The lower inclusion follows from $F_p^h V_p^h=p^h$ and QL1(3), applied to the unramified subring. For the upper inclusion, the top ghost surjection and kernel description express any element of $W_k(C)$ as an additive sum of terms
$$q^\ell V_p^a\tau_{p^{k-a}}(x),\qquad 0\le a\le k,\quad x\in C,\quad \ell\ge0.$$
Indeed first lift the polynomial in the top ghost by Teichmüller lifts of its coefficients, then express the lower kernel by Verschiebung and repeat. The $i$-th ghost of such a term vanishes if $a>k-i$; otherwise its coefficient is $p^a x^{p^{k-i-a}}$, times the appropriate power of $q$. By the power approximation, this belongs to
$$D_i(U)+p^{\max(0,k-i-s)}D_i(C).$$
For each $i\le j$ this is contained in $D_i(U)+p^{\max(0,h-s)}D_i(C)$. Hence the low tuple of an element of $I_{k,j}$ is within $p^{\max(0,h-s)}G_j(C)$ of $G_j(U)$. If $h-s\ge j$, QL1(2) makes that error belong to $p^{h-s-j}W_j(C)$; subtract it and apply the intersection identity of QL1(1). If $h-s<j$ the asserted upper inclusion is simply containment in $W_j(C)$. This proves the inclusions. The quotient by $W_j(U)$ is free over $\mathbb Z_p$ by saturation, of rank $(r-f)p^j$, using HQ1 for the ranks. The length inequalities follow. ∎

In particular for fixed $j$, the length of the Frobenius cokernel grows as $(r-f)p^j(k-j)+O_{C,j}(1)$ if there is ramification. The actual surviving image is not the whole ramified coefficient ring.

There is an exact special case at the bottom. If every $e_\nu\le p$, then
$$I_{k,0}=U+p^k C.$$
In fact $x^p\bmod p$ is a residue-field constant in every factor: in the ring $\mathbb F_{p^{f_\nu}}[t]/(t^{e_\nu})$ all positive powers of $t$ vanish after raising to $p$. Lift this constant from $U$. The binomial congruence $(u+p^a b)^p\equiv u^p\bmod p^{a+1}$ for $a\ge1$ then proves $x^{p^n}\in U+p^n C$ for every $n$. Applying the additive ghost description at $i=0$ gives the upper inclusion with no error; the lower one is QL2.

## QL3. Derived specialization to an arbitrary lower cyclotomic stage

Let $k>j\ge0$, $h=k-j$, and abbreviate $a(q)=q^{p^j}-1$, $b(q)=(q^{p^k}-1)/a(q)$. Let
$$J_{k,j}=\operatorname{pr}_{i>j} W_k(C)\subset \prod_{i=j+1}^k D_i(C),\qquad
H_{k,j}=W_k(C)\cap (0\times\prod_{i=j+1}^k D_i(C))$$
where $H_{k,j}$ is identified with its high tuple. Write $q_{k,j}=\operatorname{length}(W_j(C)/I_{k,j})$.

**Theorem QL3.** There is an exact sequence
$$0\longrightarrow H_{k,j}/aJ_{k,j}\longrightarrow
 W_k(C)\otimes_{R_k} R_j\longrightarrow I_{k,j}\longrightarrow0,$$
in which the first term is precisely the $\mathbb Z_p$-torsion. For $n\ge1$,
$$
\operatorname{Tor}^{R_k}_n(W_k(C),R_j)\simeq
\begin{cases}
 W_j(C)/I_{k,j},& n\ {\rm odd},\\
 H_{k,j}/aJ_{k,j},& n\ {\rm even}.
\end{cases}
$$
Both positive Tor parities and the degree-zero torsion have length $q_{k,j}$ and are killed by $p^h$. These identifications are natural under coefficient-ring automorphisms.

**Proof.** By iteration of the top-ghost kernel calculation, the sublattice supported only on the low components $i\le j$ is exactly $V_p^h W_j(C)$, represented there by $p^h W_j(C)$. The polynomial $a$ acts by zero on low components and regularly on the high ones. The polynomial $b$ acts by $p^h$ on low components and zero on high ones. Therefore $\ker(a)=p^h W_j(C)$ in the low tuple, $\operatorname{im}(b)=p^h I_{k,j}$ in that tuple, $\ker(b)=H_{k,j}$ in the high tuple, and $\operatorname{im}(a)=aJ_{k,j}$. The exact sequence follows by low projection. The two monic factors $a,b$ of $q^{p^k}-1$ give the alternating periodic free resolution of $R_j=R_k/(a)$, by the annihilator calculation of HQ2. Tensoring it with $W_k(C)$ proves the formulas.

For the length of the high quotient, the simultaneous projections of a lattice in a direct sum give the canonical common quotient
$$I_{k,j}/p^hW_j(C)\simeq J_{k,j}/H_{k,j}.$$
Indeed choose the other component of any lift in the lattice; changing that lift changes the other component by precisely the corresponding intersection. Its length is $h r p^j-q_{k,j}$. On each high rational component $D_i(C)$ multiplication by $a$ has determinant of $p$-adic valuation $r p^j$: the cyclotomic resultant is
$$|\operatorname{Res}(q^{p^j}-1,\Phi_{p^i}(q))|=p^{p^j}\quad(i>j),$$
since $\Phi_{p^i}$ evaluates to $p$ at each $p^j$-th root. The determinant valuation is independent of the full lattice used, so $\operatorname{length}(J_{k,j}/aJ_{k,j})=h r p^j$. Subtract the common quotient length to obtain $\operatorname{length}(H_{k,j}/aJ_{k,j})=q_{k,j}$. The lower quotient is killed by $p^h$ by QL2. For the high quotient use $b\equiv p^h\bmod a$: on high components $b=0$, so $p^h J_{k,j}\subset aJ_{k,j}$. The low image $I_{k,j}$ is torsion-free; the kernel in degree zero is finite, proving the torsion assertion. The ghost and multiplication maps commute with coefficient automorphisms throughout. ∎

At $k=j+1$ these are exactly the kernel and cokernel of HQ2, with their actual inertia actions. In particular as the gap $h$ grows both Tor lengths grow linearly in $h$ for fixed ramified $C,j$. This is an integral correction, not yet a comparison to continuous inertia cohomology.

## QL4. Actual transitions, not arbitrary identifications of the Tor groups

The Frobenius map between stages induces the natural derived comparison
$$W_k(C)\otimes^L_{R_k}R_j\longrightarrow W_{k-1}(C)\otimes^L_{R_{k-1}}R_j$$
for $k-1>j$, using the quotient map of base rings. On the displayed periodic resolutions of $R_j$, a chain map lifting the identity augmentation is reduction from $R_k$ to $R_{k-1}$ multiplied in degree $n$ by $p^{\lfloor n/2\rfloor}$. This follows because $a$ reduces to the same $a$, while $b$ reduces to $p$ times the lower complementary factor. Thus on tensoring with the coefficient modules the chain map is $F_p$ multiplied by that same factor in each degree. It represents the actual derived comparison, not a separately chosen morphism of the calculated cohomology modules.

For degree $2d+1$ the lower quotient identification of QL3 converts this map into multiplication by $p^{d+1}$ followed by the natural quotient map
$$W_j(C)/I_{k,j}\longrightarrow W_j(C)/I_{k-1,j}.$$
Indeed the low representative has an additional factor $p^{k-j}$ at the source, rather than $p^{k-1-j}$ at the target. For every even positive degree $2d$ the induced map has the explicit factor $p^d$ in the high ghost tuple. Consequently for every fixed $j$ and positive degree, this tower of Tor groups is **pro-zero**: for any fixed receiving stage $k_0>j$, sufficiently many transitions contain a power at least $p^{k_0-j}$, and the receiving group is killed by that power. At adjacent even stages the same calculation is valid with the natural projections on the high tuples. This result is independent of the growth of the individual lengths. In particular replacing the true odd transition by an unscaled quotient map would give the wrong inverse-system behavior.

## QL5. The ordinary Frobenius inverse limit forgets all ramification

**Theorem QL5.** The natural map is an isomorphism of rings
$$
\boxed{\varprojlim_{F_p} W_k(U)\ \xrightarrow{\sim}\ \varprojlim_{F_p} W_k(C).}
$$
Via the unramified comparison of QL1(3), this is the completed group algebra $\varprojlim_k U[q]/(q^{p^k}-1)$ of the procyclic group $\mathbb Z_p$ with coefficients in $U$. If the factors come from a Galois local extension, its inertia acts trivially on this limit.

**Proof.** Fix any level $j$. QL2 and saturation of $W_j(U)$ give
$$\bigcap_{k\ge j} I_{k,j}=W_j(U),$$
because the quotient $W_j(C)/W_j(U)$ is a finite free separated $\mathbb Z_p$-module and the upper inclusions tend to zero in that quotient. Every compatible element of the inverse limit consequently has its level-$j$ coordinate in $W_j(U)$ for all $j$. Functoriality and injectivity give the asserted ring equality. The stated group-algebra description follows from the actual perfect Lambda-ring comparison, which intertwines the Frobenius transition with the quotient map. Inertia fixes the maximal unramified subfield, hence fixes every level of this inverse limit. ∎

Moreover no $\lim^1$ of the underlying additive static tower restores the lost information: every $W_k(C)$ is finite free over $\mathbb Z_p$ and therefore compact in its $p$-adic topology. Given $(y_k)$ in the product, the equations $x_k-F_p(x_{k+1})=y_k$ have simultaneous solutions for each finite prefix (solve backwards). These solution sets are closed in the compact product of the $W_k(C)$ and have the finite intersection property. Hence the product difference operator is onto. The usual countable-tower formula for derived inverse limits gives $R^1\lim=0$ and no higher positive derived limits in abelian groups. This observation concerns the specified tower of static additive lattices, not all derived cohomological refinements, alternate transitions, or all possible absolute coefficient geometries.

The finite-stage wild information of RG4/HQ2 is real, but the naive Frobenius limit of these static orders loses it. Even the positive derived specialization corrections to a fixed lower stage are pro-zero under their actual transitions. A ramified realization must keep genuinely different data (for example the finite-stage systems, a different filtered/derived operation, or an independently justified inertia complex). These facts do not identify the required replacement or its global trace.

## Exact checks

The [check_qwitt_refinement.py](../computations/check_qwitt_refinement.py) script calculates the actual bottom ghost image modulo $p^k$ for small rings $C=\mathbb Z_p[t]/(t^e-p)$, by enumerating every possible residue in the summands $p^a x^{p^{k-a}}$, $0\le a<k$. The omitted $a=k$ term is zero modulo $p^k$ and $p^k C$ is in the image. Integer modular elimination gives the exact index length, and the code checks monotonicity and the inequalities of QL2, including equality for $e\le p$. All 35 complete residue-enumeration cases passed for the stated four primes and bounded levels/degrees. This is not a computation of the whole infinite tower or its Tor comparison maps; those statements follow from the proofs above.

**Remaining obligation:** construct the ramified absolute geometric realization and its refinement-compatible trace with the actual inertia corrections. Neither global arithmetic positivity nor unrestricted spectral positivity follows from this tower analysis.
