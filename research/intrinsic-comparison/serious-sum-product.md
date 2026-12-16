# CP-S18-SP. Truncated growth and product fibres

16 December 2026 · Support · A2 / ES1–3 · [Original note](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/34ca5f277db074f30787729f53ee217f60adce68/research/intrinsic-comparison/serious-sum-product.md) · [Main audit and scope](../../checkpoints/CP-118-small-primes-and-crossings.md)

[Main ES1–3](../../consequences/sum-product.md) · [External statements](https://github.com/artuskg/serious-integers-public/blob/409f91fc2a2aef60c1a58abe2122811afc4a897c/statements_only/statements_only/ErdosSzemeredi.lean#L43-L63) · [Descent](https://github.com/artuskg/serious-integers-public/blob/409f91fc2a2aef60c1a58abe2122811afc4a897c/attacks/lean_direct/row19_core/Descent.lean#L86-L208) · [Trimmed decoder](https://github.com/artuskg/serious-integers-public/blob/409f91fc2a2aef60c1a58abe2122811afc4a897c/attacks/lean_direct/Row19_GM_CellDecoder.lean#L188-L220)

**Decision.** ES1 already contains the forward implication. The external proof gives another derivation and uses a larger auxiliary exponent denominator. Below we improve the two forward denominators, identify exactly what the proposed trimming certificate requires and prove its existence on a family with no height bound on the generators. The full ThreeSets problem remains open in this argument. These are consequences and tests for A2. There is no assumption of a general tensor comparison or any transfer of the announced result into the project foundations.

## 1. Conditional forward and reverse bounds

Let $b=n+1$, $T_j$ denote $j$ iterations of $x\mapsto2^x$ and $U_d(q)=T_9(10^9q^2+d)$. Work over a number field of degree at most $d$. For finite nonempty $A,B,C$ of sizes $\le N$ with $0\notin A,C$, the ThreeSets assertion at denominator $q\ge1$ and $N\ge U_d(q)$ is
$$
 |A+B|>|A||B|N^{-1/q}\quad\text{or}\quad
 |AC|>|A||C|N^{-1/q}.
$$
All sum and product powers use repetitions. Put $M_h(A)=\max(|hA|,|A^{(h)}|)$ for $h\ge2$.

**Audit.** In [Tuples](https://github.com/artuskg/serious-integers-public/blob/409f91fc2a2aef60c1a58abe2122811afc4a897c/attacks/lean_direct/row19_core/Tuples.lean) and Descent, write $a=|A\setminus\{0\}|>0$. They use $N=a^h$, $q=h(h-1)b$. If $N$ is large enough, one failed additive growth step forces good growth at **all** multiplicative steps. Each input size is at most $N$. Telescope from $a$ to get $a^{h-1/b}$. In the small case the multiplier absorbs $a^h$. Zero, including $A=\{0\}$, is handled separately, using $2^h$ and the next tower seed. The equivalence with the conjunction then follows. This checks the arithmetic and quantifiers of the implication. Main ES1 and [wave 18 §4](https://github.com/artuskg/serious-integers-public/blob/409f91fc2a2aef60c1a58abe2122811afc4a897c/attacks/wave-18/astra_w18_analytic_6file_and_nongeom_pillar_collapse.md#L124-L145) already reach $q=(h-1)^2 b$. This audit is by reading and proof. The linked statement file at line 63 ends with a placeholder in the theorem asserting the conjecture. The two descent sources invoke the definitions and a ThreeSets hypothesis. No kernel replay or archive authentication is claimed.

**SP1. Truncate the input to each step.** Assume ThreeSets at denominator $q$. For fixed $A$ of size $a$ avoiding zero and fixed admissible $N$, one operation works for every admissible second input by the independent quantifiers on $B,C$. It then works on *arbitrarily large* finite second inputs at the price of capping their size by $N$ in the bound. Indeed choose a subset of size $N$ when needed. For the selected operation, with $s_i$ the size of its $i$th power and $r=aN^{-1/q}$,
$$
 s_1=a,\qquad s_{i+1}>r\min(s_i,N),\qquad
 s_h>\min(a r^{h-1},Nr).
$$
The last inequality follows by induction if $r\ge1$. For $r<1$, $ar^{i-1}\le N$ always. This holds for every $h$ with that same choice of operation.

Put $\ell=h-1$ and $u=\ell q/(q+\ell-1)\ge1$. Choose $N=\max(U_d(q),\lceil a^u\rceil)$. Since $a^u\le N\le U_d(q)a^u$, the two bounds give
$$
 a^{h-\ell^2/(q+\ell-1)}
 < U_d(q)^{\ell/q}M_h(A).
$$
In particular the auxiliary denominator
$$
              q=\ell^2 b-\ell+1
$$
suffices for the exponent $h-1/b$. Restoring zero gives a multiplier $2^h U_d(q)^{\ell/q}$ for arbitrary nonempty $A$, including the singleton case by inspection. This fits $T_9(10^9 q^2+d+1)$ since $q\ge\ell$ and $T_8(x+1)\ge2T_8(x)$ for $x=10^9q^2+d\ge h$. The seed is strictly smaller than Main ES1's for $h>2$. This saves precision even when the proof of ThreeSets has yet to be supplied.

**SP2. Reverse with a changed threshold.** Suppose only $|A|^{h-1}\le c(h,d,0)M_h(A)$ holds for the indicated fields and sets, with $c\ge1$. If both strict inequalities at denominator $b$ fail, [Plünnecke's inequality, Petridis Theorem 1.1](https://arxiv.org/pdf/1101.3507#page=1) in the additive group with $B$ and in the multiplicative group with $C$ gives
$$
 |hA|\le |B|(aN^{-1/b})^h,\qquad |A^{(h)}|\le |C|(aN^{-1/b})^h.
$$
Indeed each enlarged set with the nonempty subset supplied by Plünnecke contains a translate of the corresponding power. Retaining the actual sizes gives $N^{h/b}\le a\max(|B|,|C|)c(h,d,0)$. Thus $h=2b+1$ suffices for the universal threshold $1+\lfloor c(2b+1,d,0)^b\rfloor$. With the printed many-term constant this improves the wave 18 choice $h=3b$ for $b>1$ because the smaller tower seed absorbs the power $b$. Explicitly $2^{x'-x}\ge b$ for the seeds $x'$ at $3b$ and $x$ at $2b+1$, so $T_8(x')\ge bT_8(x)$. The reverse bound still exceeds the printed ThreeSets threshold. At $b=1$ the additive inequality alone follows for $N\ge2$ from $|A+B|\ge |A|+|B|-1$ by lexicographically ordering the field in a rational basis, with the singleton checked directly.

## 2. A lower bound on the old price and an exact replacement criterion

Write $a=|A|$, $c=|C|$, $X=N^{1/b}$ and $f_U(t)=|\{(x,z)\in U\times C:xz=t\}|$ for $U\subseteq A$. Both sets avoid zero. In [the proposed certificate](https://github.com/artuskg/serious-integers-public/blob/409f91fc2a2aef60c1a58abe2122811afc4a897c/attacks/lean_direct/Row19_Core_Kernel.lean#L19-L36), [Marks](https://github.com/artuskg/serious-integers-public/blob/409f91fc2a2aef60c1a58abe2122811afc4a897c/attacks/lean_direct/row19_core/Marks.lean#L11-L66) gives a set $V\subseteq A$ of size $>3a/4$ by a union bound over $s>0$ exceptional sets of size $<a/(4s)$. For every $(x,z)$ there are at most $P=(8s(2b)^2M^3)^s$ candidate labels for $w$ in products $xz=yw$ with $y\in V$. Each coordinate has at most $M$ choices for the added shift and $8s(2b)^2M^2$ choices for the subtracted mark. Each [compatible bin](https://github.com/artuskg/serious-integers-public/blob/409f91fc2a2aef60c1a58abe2122811afc4a897c/attacks/lean_direct/row19_core/Decoder.lean#L17-L23) contains at most $r(z)$ such second factors. Since $w$ determines $y$,
$$
 8P\sum_{z\in C}r(z)
 \ \ge\ 8\sum_{z\in C}\max_{x\in A} f_V(xz)
 \ \ge\ 8\max_t f_A(t)(f_A(t)-a/4)_+ .
$$
For the last inequality each of the $f_A(t)$ distinct second factors can select its own first factor, and deleting a row erases at most one pair at $t$. If $C$ contains a scaled copy of $A^{-1}$ the price is strictly above $6a^2$. Thus the failure extends to arbitrary such sets whenever $cX\le6a^2$ and the other hypotheses hold.

The [shifted reciprocal example](https://github.com/artuskg/serious-integers-public/blob/409f91fc2a2aef60c1a58abe2122811afc4a897c/attacks/wave-24/row19_supply.md) works for every $b\ge2$ at the printed cutoff over $\mathbb Q$. Take $A=B=m+\{1,\ldots,N\}$ with any integer $m\ge N^2$, and $C=A^{-1}$. Then $2N-1\le N^{3/2}\le N^2/X$ for $N\ge3$. In a ratio collision, $m(i+l-k-j)=kj-il$ has right side of modulus $<m$. Thus $i+l=k+j$ and $il=kj$. Only diagonal ratios repeat, so $|AC|=N^2-N+1>N^2/X$ at the cutoff (where $X>2$). This refutes the proposed Supply. ThreeSets survives. The strict comparison with $N^{3/2}$ in the external example also holds for $N\ge2$ since $(N^2-N+1)^2-N^3=(N-1)(N^2(N-2)+N-1)>0$ there.

**SP3. Eliminate the labels.** Allow the label and budgets in the linked trimmed decoder to be chosen. Put $L=\lfloor5X/8\rfloor$. Its hypotheses are jointly satisfiable exactly when
$$
 \exists V\subseteq A,\qquad 4|V|>3a,\qquad
                 \sum_{t\in AC}(f_V(t)-L)_+\le ac/8.                 \tag{1}
$$
In fact the decoder requires at most $ac/8$ deleted pairs in $A\times C$, a cell bound $k$ for each (label, product) among all survivors, and at most $P$ labels per product on surviving rows in $V$, with $Pk\le L$. Thus each such fibre keeps at most $L$ pairs. Conversely delete precisely the excess in each $V$-fibre, keep all rows outside $V$, use the identity label on $C$, and take $k=1$, $P=L$. The label and product determine the first factor, and the occupied labels give the candidates. These choices prove sufficiency. More than $5ac/8$ pairs in $V\times C$ survive, hence $|AC|>ac/X$. This proves the trimmed implication directly. The geometric-mean version uses the same counting with weights $1/(D c_i)$ per pair for a product with $D$ occupied labels and cell sizes $c_i$. Each product contributes one. AM–GM on reciprocal weights gives the stated bound. This audit does not make the trimmed hypotheses necessary for product growth itself.

Criterion (1) is exact as long as there is no further restriction on the labels. In the reciprocal example one may take $V=A$, deleting $\max(0,N-L)$ pairs over $1$ only, at most $N^2/8$ for $N\ge8$ and $L\ge1$. This solves the suggested test of the replacement on that example.

## 3. A sufficient condition and its converse obstruction

For a finite nonempty subset $U$ of an abelian group, let $\mathcal E_h(U)$ be the sum of squares of the ordered $h$-fold representation counts, divided by $|U|^h$. Let $E(U,D)$ be the **unnormalized** sum of squares for one factor in $U$ and one in $D$. Superscripts $+,\times$ distinguish the groups. We use a mixed moment argument as in [wave 3](https://github.com/artuskg/serious-integers-public/blob/409f91fc2a2aef60c1a58abe2122811afc4a897c/attacks/wave-03/webui_audit_w3_06_07_carbon.md#L74-L104). Here is a direct proof valid also with torsion.
$$
            E(U,D)\le |U||D| \big(|D|\mathcal E_h(U)\big)^{1/h}.    \tag{2}
$$
In counting measure take convolution $T$ by the indicator of $U$, $G=T^*T$, $v=1_D$, and $m_j=\langle v,G^jv\rangle$. These moments are log-convex by Cauchy–Schwarz, using the inner product of $G^{(j-1)/2}v,G^{(j+1)/2}v$ for odd $j$ and of $TG^{j/2-1}v,TG^{j/2}v$ for even $j$. By commutativity $m_h=\|T^hv\|_2^2\le |D|^2|U|^h\mathcal E_h(U)$ by the triangle inequality. Now $m_1=E(U,D)$ and $m_1^h\le m_0^{h-1}m_h$.

**SP4.** At the stated parameters put $Z=10^9 b^2+d$ and take $2\le h\le Z$. Suppose at least $15/16$ of **either** factor $S=A$ or $S=C$ splits into
$$
          m\le (5/128) X N^{-3/(2h)}
$$
disjoint nonempty pieces $U_j$, each with $\mathcal E_h^\times(U_j)\le N^{1/2}$. Then (1) holds with $V=A$, with no additive assumption. First delete pairs meeting the uncovered part of $S$. Writing $D$ for the other factor, the triangle inequality for the convolution of the union with $1_D$, followed by Cauchy–Schwarz and (2), bounds the remaining energy by
$$
             m\sum_j E^\times(U_j,D)
                 \le m ac N^{3/(2h)}\le (5/128)acX .
$$
Delete all pairs whose remaining product fibre has size above $5X/8$. This costs at most $ac/16$ additional pairs by dividing the energy bound by $5X/8$. Thus (1) follows.

For a converse obstruction choose $h=4b$ and $J=\lfloor(5/128) X^{5/8}\rfloor\ge1$ at the printed cutoff. If both $|A+B|\le a|B|/X$ and failure of (1) hold, there is $R\subseteq A$ with $|R|>a/16$ such that **every** $U\subseteq R$ of size at least $a/J$ satisfies
$$
 \mathcal E_h^\times(U)>N^{1/2},\qquad
 \mathcal E_h^+(U)\ge (128/5)^h N^{1/2}.
$$
Repeatedly remove any such large $U$ with small enough multiplicative moment. There are at most $J$ removals, so SP4 forces a remainder of the stated size. For the additive assertion use $E^+(U,B)\ge |U|^2|B|^2/|A+B|$ in (2), giving $\mathcal E_h^+(U)\ge (|U|X/a)^h/|B|$. No sufficiency of this necessary condition is claimed.

## 4. A height-independent family at the printed cutoff

**SP5.** Let $N\ge T_9(Z)$, $Z\ge10^9$, and $2\le h\le Z$ all integers. Suppose $U\subset\mathbb C^\times$, $1\le |U|\le N$. Up to a common nonzero scalar, let its members be values at **one** point $x\in\mathbb C^s$, $s\le Z$, of integer polynomials of total degree at most $Z$ and coefficient $\ell^1$ norm at most $N^Z$. Then every ordered $h$-fold product has at most $N^{1/2}$ representations. Thus $\mathcal E_h^\times(U)\le N^{1/2}$. The scalar, point and polynomials may be chosen separately on each piece of SP4. There is no bound on the height or degree of $x$.

This includes subsets of an affine progression with at most $Z-1$ generators and coefficients of modulus $\le N^{Z-1}$, with arbitrary translates and steps, by using one variable for the translate. It also permits nonlinear evaluations. As a precedent [M. Chang, *Factorization in generalized arithmetic progressions*, Proposition 3 and Remark 1](https://math.ucr.edu/~mcc/paper/110%20Factor.pdf) gives a sharper asymptotic representation bound for nonzero products in fixed-rank progressions, including complex generators. Polynomial images here also lie in progressions generated by monomials. The point of the following direct proof is a uniform calculation with explicit parameters, including rank, moment and cutoff. We need no implicit constant from a progression theorem.

### Compression preserving zero patterns

We give details to control cases of algebraic dependence, multiple roots and arbitrary generator heights. Use $\lg=\log_2$. Choose one polynomial for each element after removing the common scalar. Record these polynomials, all their differences and all differences of products of $h$ of them. Preserving which vanish preserves distinctness, nonvanishing and every product fibre. Initially the number of polynomials and their norms are at most $N^{L_0}$ and their degrees at most $L_0$, where $L_0=4Z^2$. This uses submultiplicativity of the coefficient norm. A dummy variable is harmless if $s=0$.

For a current bound $l\ge2$ of the same kind, project away the last variable $t$. Include all coefficients of the polynomials in $t$. For each possible pivot polynomial $p$ and each $1\le m\le l$, truncate it at degree $m$ in $t$ and denote this truncation by $p_m$. In the monomial basis of degrees $0$ to $m+l-1$ include all square minors of the coefficient matrix with columns
$$
 t^j p_m\quad(0\le j<l),\qquad
 t^j q\quad(0\le j<m)
$$
where $q$ runs through all current polynomials and their $t$-derivatives. Bounds at the next level hold with $l'=32l^2$. Indeed the degree of any minor is at most $2l^2$ and its norm is at most $(2l)!(lN^l)^{2l}$. There are at most $2l$ rows and $3lN^l$ columns. An upper bound for the count, including coefficients and pivot choices, is
$$
 (l+1)N^l+lN^l(2l)(6l^2N^l)^{2l}\le N^{32l^2}.
$$

Any new base point with the same projected zero pattern admits a lift with the required zero pattern. Identically zero specialized polynomials and degrees are fixed by the coefficients. If any nonzero specialized polynomial was required to vanish, choose one as pivot of actual degree $m$. Modulo this pivot the first columns span the kernel of reduction. The remaining columns for any subfamily of $q$ span its ideal in $\mathbb C[t]/(p)$, since the residue basis has degrees $<m$. Thus the codimension of the combined span equals the degree of the gcd of the pivot and that subfamily. These degrees are fixed by the minors. To count distinct common roots of any family containing the pivot, subtract from its gcd degree that obtained by adjoining the derivatives of **every** member, including the pivot. At a common root the minimum multiplicity falls by exactly one. Inclusion–exclusion now preserves the number satisfying all required vanishings and avoiding the forbidden ones. It is positive. If no pivot is needed, choose an integer from $0$ through $lN^l$ avoiding the roots of all specialized nonzero polynomials. This proves lifting, with no assumption that a generic specialization works.

Set $L=L_s$ for $L_{j+1}=32 L_j^2$, $D=L^s$, $B_*=(16DL)^s$. Lift from zero variables back to $s$. Each adjoining root has degree at most $L$ over the current field, so the final degree is at most $D$. We claim the new point $y$ has a common positive integer denominator $d_0\le N^{B_*}$ such that $d_0 y_i$ are algebraic integers with all conjugates of modulus at most $N^{B_*}$.

Start with denominator one and exponent $B=1$. At each lift the old denominator $d_0$ to power $L$ clears all coefficients of the chosen polynomial, with integral conjugates bounded in modulus by $N^{L(B+1)}$. If its leading coefficient after clearing is $u\ne0$, its absolute field norm $w$ is a positive integer $\le N^{DL(B+1)}$. The product of $u$ with a root is integral by substitution, and $w/u$ is integral by the characteristic polynomial. Each conjugate of the root has modulus at most $1+N^{DL(B+1)}$ by the elementary polynomial root bound and the lower bound on $|u|$ from the norm at every embedding. Use denominator $d_0 w$ and replace $B$ by $8DL(B+1)$. This also covers the free integer choice above with $w=1$. The exponent is multiplied by at most $16DL$ at each lift, proving the claim.

### Counting the factors

Multiply the specialized values by $d_0^Z$. We have preserved the representation counts in a number field of degree at most $D$, using nonzero algebraic integers with all conjugates bounded by $Y=N^{Z(B_*+1)}$. Write
$$
       \Lambda=h D Z(B_*+1),\qquad Q=h^{4\Lambda},\qquad x_0=\lg N .
$$
For a represented product the absolute norm is at most $N^\Lambda$. Use unique factorization of nonzero ideals of the ring of integers. At a prime ideal of norm at least $Q$, the number of ways to allocate exponent $e$ to the $h$ ordered factors is at most $h^e$. Their combined contribution is at most $N^{1/4}$. At smaller prime ideals use $(1+\Lambda x_0)^h$ per prime. There are at most $DQ$ such prime ideals because each lies over a rational prime below $Q$, with at most $D$ primes above each.

For a fixed principal ideal, its allowed generators have each conjugate of modulus between $Y^{-(D-1)}$ and $Y$, by integrality of the nonzero norm. Partition each embedding into modulus intervals of ratio $5/4$ and 16 equal angular sectors. Two generators in all the same boxes have quotient a unit whose difference from one has every conjugate of modulus at most $1/4+5\pi/32<1$. The norm forces that difference to vanish. Thus there are at most $[16(2+4D\lg Y)]^D$ choices per ideal. Combining these estimates bounds the representation count by
$$
                    N^{1/4}(100\Lambda x_0)^{2hDQ}.
$$

For clarity, $L\le T_2(5Z)$ by $\lg(32L)=2^s\lg(32 L_0)$. Hence $D\le T_2(6Z)$, $B_*\le T_2(8Z)$, $\Lambda\le T_2(9Z)$ and $Q\le T_3(10Z)$ by substitution, using $s,h\le Z$ and $Z\ge10^9$. In particular $100\Lambda,2hDQ\le T_3(11Z)\le T_4(Z)$. Since $x_0\ge T_8(Z)$, we have $T_4(Z)\le x_0^{1/4}$ and $2\lg x_0\le x_0^{1/4}$. Thus the log base two of the second factor is at most $\sqrt{x_0}\le x_0/4$. This proves SP5.

**Scope.** For $h=4b$ the allowable number of pieces in SP4 grows as $\lfloor(5/128)N^{5/(8b)}\rfloor$. On these inputs one gets an actual trimmed certificate at the printed threshold. This does not force such a cover from a small sumset, or prove that every admissible input has a suitable low-moment decomposition. The remaining general target for this approach is to deduce (1) under the additive failure hypothesis, possibly by other means.
