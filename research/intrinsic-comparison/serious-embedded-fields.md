# CP-S18-CF. Counting embedded fields with prescribed support

16 December 2026 · Support · [Original note](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/34ca5f277db074f30787729f53ee217f60adce68/research/intrinsic-comparison/serious-embedded-fields.md) · [Main audit and scope](../../checkpoints/CP-118-small-primes-and-crossings.md) · [ClassGroupsAndFields on Main](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/b7a8103a0985a4290571d5ad05059b3da0ba1f63/README.md#L373)

**Recommendation.** Keep one conditional counting input and derive the other clauses. Two gains are available without strengthening the hypothesis. Use all primes already charged to the support in the radical count. For composite torsion use only fields of relative prime degree at a rescaled exponent. Sections 3–4 give further exact counts, including a way to count all primitive solvable extensions of prime power degree.

Sources at the [external pin](https://github.com/artuskg/serious-integers-public/tree/409f91fc2a2aef60c1a58abe2122811afc4a897c) are the [statement-only file](https://github.com/artuskg/serious-integers-public/blob/409f91fc2a2aef60c1a58abe2122811afc4a897c/statements_only/statements_only/ClassGroupsAndFields.lean), [wave 24, equations (2)–(30)](https://github.com/artuskg/serious-integers-public/blob/409f91fc2a2aef60c1a58abe2122811afc4a897c/attacks/wave-24/embedded_fields.txt), the [audit scope](https://github.com/artuskg/serious-integers-public/blob/409f91fc2a2aef60c1a58abe2122811afc4a897c/attacks/wave-20/ACTIVE_ERRATA.md#L627-L630), and the earlier [one-clause reduction](https://github.com/artuskg/serious-integers-public/blob/409f91fc2a2aef60c1a58abe2122811afc4a897c/attacks/wave-17/astra_w17_bmy_slope1_sharpmordell_abc_and_isdualising_unification.md#L174-L197) and [review](https://github.com/artuskg/serious-integers-public/blob/409f91fc2a2aef60c1a58abe2122811afc4a897c/attacks/wave-18/opus_audit_w18_6p1_and_6p2.md#L49-L54). The mathematical deductions below can be checked without relying on those audits. The statement file ends in a placeholder. No Lean verification is claimed here.

We count actual subfields of one algebraic closure, including all distinct conjugates. Ramification support refers to **finite** primes. Use the ordinary class group with real places split in its class field. Standard inputs are [Milne, Algebraic Number Theory, v3.08](https://www.jmilne.org/math/CourseNotes/ANT.pdf), Theorems 3.35, 4.4, 5.1, 8.42 and the decomposition and inertia groups in Chapters 7–8, and [Milne, Class Field Theory, v4.03](https://jmilne.org/math/CourseNotes/CFT.pdf), Theorem 0.4 and the Kummer appendix, Propositions A.1–2 and Theorem A.3. We use Galois correspondence and Dirichlet's unit theorem in their ordinary number field setting.

## 1. The exact count and the gain from support

Fix $K$ of degree $d$, $D=|\operatorname{disc}K|$, $S=\operatorname{rad} D$, a rational prime $p$, $M=\operatorname{lcm}(S,p)$, $\nu=r_1+r_2$, $\epsilon=\mathbf1_{\mu_p\not\subseteq K}$ and $T=|\mathrm{Cl}(K)[p]|=p^t$. Let $B$ be any subset of the primes of $K$ over $M$. Define
$$
 V_B=\{a\in K^\times: p\mid v(a)\text{ for every finite } v\notin B\}/K^{\times p},
 \qquad
 j_B=|B|-\dim_{\mathbf F_p}\langle[v]:v\in B\rangle_{\mathrm{Cl}(K)/p}.
$$
Here $[v]$ is the class of the corresponding prime ideal and $\mathrm{Cl}(K)/p$ means reduction modulo $p\,\mathrm{Cl}(K)$. The map given by valuations in $B$ modulo $p$ has kernel $V_\varnothing$ and image precisely the relations on these ideal classes. Indeed $\prod_{v\in B}v^{c_v}$ represents a $p$-multiple in the class group exactly when multiplying it by the $p$th power of a fractional ideal makes it principal. Taking the $p$th root of the principal ideal of a representative of $V_\varnothing$ gives a surjection onto $\mathrm{Cl}(K)[p]$ with kernel the units modulo $p$th powers. Units contribute $\nu-1$ free directions and $1-\epsilon$ from roots of unity. Hence
$$
                 m_B=\dim V_B=\nu-\epsilon+t+j_B .
$$

**CF1.** The union of the degree-$p$ radical fields from $V_B$ and all ordinary unramified cyclic degree-$p$ fields over $K$ has cardinality
$$
 f_B=\frac{(p^{\nu+j_B}+\epsilon)T-(1+p\epsilon)}{p-1}.       \tag{1}
$$
Every member has absolute degree $dp$ and finite support dividing $M$.

Indeed set $F=K(\mu_p)$ and $e=[F:K]\mid p-1$. Restriction of classes to $F$ is injective by the norm. Kummer theory there separates projective lines and gives degree $p$, which forces degree $p$ already over $K$. Powers prime to $p$ and multiplication by $p$th powers leave the family of fields from a line unchanged. For $e>1$ the $p$ choices of root yield distinct fields, since two roots in the same field would put $F$ in an extension of degree prime to $e$. All are nonnormal. For $e=1$ the line gives one cyclic field. Outside $B$ and the primes over $p$, divide out a local $p$th power to get a unit radicand. The resulting polynomial has unit discriminant. At $p$ this argument fails and we charge that prime.

The class field contribution is $(T-1)/(p-1)$ by counting index-$p$ subgroups. For $e>1$ this contribution is disjoint from the radical fields. For $e=1$ it is already included, since a Kummer generator of an unramified extension has radicand with every valuation divisible by $p$. When $p=2$ splitting at the real places additionally selects positive radicands in this subclass. This proves (1).

**Audit and refinement.** Setting $B=\varnothing$ recovers the proposed formula, including partial cyclotomic intersections. The two support bounds in wave 24 follow by solving (1) at $M$ or using just the class field contribution at $S$. The latter may be preferable when counts at $M$ are expensive. For its optional primitive element claim, $x\mapsto ax^p$ on $K$ has invertible derivative at $1$ over $\mathbf Q$, so the preimage of any proper subfield lies in a proper algebraic subset. Avoid the finitely many such subsets. The local test at $p$ concerns the whole algebra, so all roots must lie in the maximal unramified extension.

Taking $B$ to consist of **all** primes over $M$ improves (1) at the same support. Each rational prime $\ell\mid M$ with some $p\nmid e(v/\ell)$ gives a nonzero valuation vector from $\ell$, independent of the others by disjoint support. Thus $j_B\ge1$ if $p\nmid D$, and $j_B\ge\omega(M)$ if $p\nmid d$. For $K=\mathbf Q$ and odd $p$, the original formula counts zero, whereas allowing the prime above $p$ gives all $p$ conjugates of $\mathbf Q(\sqrt[p]p)$.

For $k=d/|\operatorname{Aut}_{\mathbf Q} K|$ conjugate bases, any field counted for two distinct bases $K_i,K_j$ must equal $K_iK_j$ by prime relative degree. The correction to $kf_B$ is the sum of $b_L-1$ over **distinct** repeated fields of multiplicities $b_L$. It is at most $\binom k2$, so the conjugate-base deductions of wave 24 also follow, using a conjugation-invariant choice of $B$. There is no overlap for **any** family of relative degrees $p^r$ if $p>(k-1)|\operatorname{Aut}_{\mathbf Q}K|$, or if $p\ge k$ and $p\nmid|\operatorname{Aut}_{\mathbf Q}K|$. Indeed $[K_iK_j:K_i]$ would be a nontrivial $p$-power. It is the orbit size of the inclusion of $K_j$ under automorphisms fixing $K_i$. The orbit on image subfields has size at most $k-1$, with equal fibres of size dividing $|\operatorname{Aut}_{\mathbf Q}K|$ by the action of the setwise stabilizer on $K_j$.

## 2. A stronger conditional statement at the printed constants

Let $T_0(x)=x$, $T_{i+1}(x)=2^{T_i(x)}$, $C(n,g)=T_5(2^{7(n+4)^4}(g+1)^6)$ and $\theta=1/(g+1)$. Write $\mathcal N(n,m)$ for the absolute degree-$n$ count with support dividing $m$.

**CF2.** Assume only the refined support clause $\mathcal N(n,m)\le C(n,g)m^\theta$ for all positive $n,m$ and integers $g\ge0$. This implies the full printed conjunction with the following improvements.

1. For the torsion of every positive order $l$ one can use **$C(dl,g)$** in place of $C((d+1)l,g)$.
2. With minimum nonzero permutation index at least $a\ge1$, the bound at discriminant at most $X\ge1$ is $C(d,g)X^{(1+\theta)/a}$. If a fixed squarefree $W$ divides the product of the wildly ramified rational primes, this improves to $C(d,g)(X/W)^{(1+\theta)/a}/W$.
3. For the coarse clauses with $d\le g$ and, for torsion, $l\le g$, the common tower can be reduced from $T_6((g+2)^{27})$ to $T_6((g+2)^9)$.

Conversely the original conjunction contains the refined support clause. Thus the equivalence in wave 17 survives. This reduction gives no independent proof of the support bound.

**Torsion.** For prime $p$ and the enlarged $B$ of §1 set $A=p^{\nu+j_B}+\epsilon$, $b=1+p\epsilon$, $q=M/S$. By (1),
$$
 AT\le(p-1)C(dp,g)q^\theta S^\theta+b .
$$
If $q=1$ then $A\ge p+\epsilon$. If $q=p$ then $j_B\ge1$ so $A\ge p^2+\epsilon$. In both cases $A-(p-1)q^\theta\ge1$. Since $C(dp,g)\ge p+1$, this proves $T\le C(dp,g)S^\theta$, including $g=0$.

For composite $l$ put $m=\Omega(l)$ counting prime factors with multiplicities, $Q$ its largest prime factor and $g'=m(g+1)-1$. Multiplication by $p$ on the $p^b$-torsion of a finite abelian group has kernel its $p$-torsion and image in its $p^{b-1}$-torsion. Consequently
$$
 |\mathrm{Cl}(K)[l]|\le\left(\prod_{p^b\parallel l} C(dp,g')^b\right) S^\theta
                     \le C(dQ,g')^m S^\theta \le C(dl,g)S^\theta .
$$
For the last step let $u,v$ be the seeds of $C(dl,g), C(dQ,g')$. As $Q\le l/2$,
$$
 u/v=2^{7((dl+4)^4-(dQ+4)^4)}m^{-6}\ge2^{896l}m^{-6}\ge2
$$
by the derivative lower bound $4\cdot4^3$ and $m\le l$. Hence $u\ge v+m$, and $T_5(x+1)\ge T_5(x)^2$ gives the result. Order one is trivial. The argument needs support estimates only at degrees $dp$ for $p\mid l$, with the indicated larger second parameter. It also works for an abstract number field after choosing an embedding.

**Malle and wild primes.** At a ramified prime $\ell$, take the inertia group of the normal closure acting on the embeddings. Its orbits above each $v\mid\ell$ have size $e_v$ and number $f_v$ because the decomposition group acts transitively on the $e_v f_v$ embeddings for that completion and the stabilizer's inertia has index $e_v$ by the tower law. A nontrivial inertia element acting on the embeddings lifts to the absolute group. Its permutation index is $d$ less the number of cycles including fixed points, by the cycle-type definition in the statement file. This is at least $a$ and at most $d-\sum_v f_v$ since its cycles refine inertia orbits. Reduce the matrix of the embeddings of an integral basis at the chosen prime of the normal closure. Rows in each inertia orbit agree. The trace pairing on the integral basis has matrix $X^t X$ for that embedding matrix $X$, so orbits of size divisible by $\ell$ contribute zero after reduction. Rank modulo $\ell$ is therefore at most $\sum_{\ell\nmid e_v} f_v$. Smith form shows
$$
 v_\ell(D)\ge d-\sum_{\ell\nmid e_v} f_v
              \ge a+\sum_{\ell\mid e_v}f_v.
$$
This avoids any tame hypothesis. Thus $S^a W\mid D$ and $W\mid S$. Sum the support bound over multiples of $W$ up to $Y=(X/W)^{1/a}$. There are at most $Y/W$ such integers, each costing at most $C(d,g)Y^\theta$. This proves 2. Take $W=1$, and $a=1$ for the nearly linear bound. Fixed discriminant multiplicity follows by taking support $S$ directly.

**Coarse constants.** For $g\ge1$ all first arguments are now at most $g^2$. The base-two logarithm of the largest seed is at most $7(g^2+4)^4+6g\le(g+2)^9$. In the difference the constant coefficient is $-1280$, the linear coefficient is $2298$ and all higher coefficients are positive by expansion. There are no degree-zero fields and the remaining $g=0$ coarse cases are empty. This proves 3.

## 3. Simultaneous radical and unramified directions

Write $G_p(n,a)$ for the Gaussian coefficient counting $a$-planes in $\mathbf F_p^n$, zero outside $0\le a\le n$. For integers $r\ge1$ let $f_{B,r}$ count the degree-$p^r$ fields over $K$ generated by any number of roots from $V_B$ and ordinary unramified cyclic $p$-extensions. We allow either family alone.

**CF3.** There is an exact formula
$$
 f_{B,r}=
 \begin{cases}
 G_p(m_B,r),&\epsilon=0,\\[2mm]
 \displaystyle\sum_{a+b=r} p^a G_p(m_B,a) G_p(t,b),&\epsilon=1,
 \end{cases}                                                     \tag{2}
$$
where $a,b$ are nonnegative. It follows that
$$
 T\le p^{r-\nu-j_B}\max(1,\mathcal N(dp^r,M))^{1/r}.
$$
This takes a root of a count in **higher** degree. When comparing bounds, keep the dependence on that degree.

For $e=1$ the result follows from Kummer theory and the overlap in §1. Otherwise work over $F=K(\mu_p)$. On a chosen $a$-plane in $V_B$ the Galois group of the radical extension over $F$ is the dual with values in $\mu_p$. Conjugation by $\operatorname{Gal}(F/K)$ acts via the nontrivial cyclotomic character, by the root pairing. On the other hand, for an elementary abelian unramified extension of rank $b$ over $K$ this action on its group after base change to $F$ is trivial, by coprimality. There are $G_p(t,b)$ choices by the ordinary class group. The two extensions intersect trivially over $F$, since any common Galois quotient would carry both actions.

Over $K$ the $a$ chosen independent roots and this unramified field therefore generate degree at least $p^{a+b}$ by base change, and at most that by construction. The two chosen subspaces are recovered after adjoining $F$ by separating the character components and using the Kummer pairing and class field correspondence. This can be done in the full compositum over $F$ for $V_B$ and the maximal ordinary unramified elementary abelian extension. Each of the $p^a$ choices of roots of the same basis gives a different field, since two choices in one field would force $F$ inside it. Any dependent radicands contribute only products of the chosen roots and elements of $K^\times$, up to a $p$th root of unity which must equal one in a $p$-power degree field when $e>1$. This proves (2). For $m_B\ge r$ the pure radical term is at least $p^{r(m_B-r+\epsilon)}$ by counting graphs of linear maps in a fixed splitting. For $m_B<r$ the bound follows from $m_B=\nu-\epsilon+t+j_B$.

There is also a discriminant refinement for $B=\varnothing$. A field in (2) with $a$ radical directions and $b$ unramified directions ($a=r$ when $e=1$) satisfies
$$
                   |\operatorname{disc} L|\mid D^{p^r}p^{d a p^r}.
$$
Over each completion of the unramified intermediate field, scale the chosen radicands to units by local $p$th powers. The algebra of these $a$ roots is the tensor product of the monogenic algebras by the degree computation. Each monomial order has discriminant a unit times $p^p$. Tensoring trace Gram matrices gives an order of relative discriminant a unit times $p^{a p^a}$. The maximal order discriminant divides it by the square of the index. Take norms, using that the intermediate extension over $K$ has degree $p^b$ and is unramified at finite places.

## 4. Counting all solvable fields of prime degree and primitive extensions

Here fix any finite set $\Sigma$ of finite places of $K$, with no requirement that it contain the primes over $p$. For a finite extension $B/K$ write $\Omega_B$ for the maximal elementary abelian $p$-extension of $B$ unramified outside the places over $\Sigma$, and $P_B=\operatorname{Gal}(\Omega_B/B)$ with $\mathbf F_p$ coefficients. In this section $B$ denotes a field. This group is finite by finiteness of the degree-$p$ extensions of given support, since the elementary extensions are generated by their cyclic subextensions. If $B/K$ is Galois with group $H$, then $\Omega_B/K$ is Galois and conjugation gives an $H$-action on $P_B$.

For an explicit description set $F=B(\mu_p)$. Form the Kummer space in $F^\times/F^{\times p}$ of classes with valuations divisible by $p$ outside $\Sigma$ and the primes over $p$. At every remaining prime over $p$ **outside** $\Sigma$ also require a $p$th root in the maximal unramified local extension. Call the resulting space $V$. At primes away from $p$ the valuation condition is necessary by the tower law and sufficient by the unit argument of §1. The local condition at $p$ is exact since $F$ contains $\mu_p$. Hence
$$
 P_B \ \simeq\
 \operatorname{Hom}(V,\mu_p)_{\operatorname{Gal}(F/B)} ,
$$
where the subscript means coinvariants, equivalently invariants by averaging. Indeed every elementary extension from $B$ base changes into this Kummer extension with trivial conjugation by $\operatorname{Gal}(F/B)$. Conversely take the largest quotient of the Kummer group with trivial conjugation. The resulting group over $B$ is a central extension of the cyclic prime-to-$p$ group by that quotient. It is abelian, generated by a lift of a generator and the central kernel, and splits into primary factors. Its $p$-part gives the desired elementary extension of $B$. Even if $F/B$ ramifies outside $\Sigma$, inertia over $B$ there has order dividing $[F:B]$, so acts trivially on the $p$-extension. The identification respects the $H$-action, since the root pairing is equivariant and the descent uses canonical quotients.

**CF4a.** The count of all embedded **solvable degree-$p$ extensions** of $K$ unramified outside $\Sigma$ is
$$
 \frac{p^{\dim P_K}-1}{p-1}
 +p\sum_{B}\ \sum_{\chi:H\hookrightarrow\mathbf F_p^\times}
          \frac{p^{\dim (P_B)_\chi}-1}{p-1}.                        \tag{3}
$$
Here $B$ runs over the nontrivial cyclic extensions of $K$ of degree dividing $p-1$ unramified outside $\Sigma$, $H=\operatorname{Gal}(B/K)$ and $(P_B)_\chi$ is the $\chi$-eigenspace. Solvable refers to the group of the normal closure. For $p=2,3$ this counts **every** field of that degree over $K$. For cubic fields the summand for each quadratic $B$ uses $\dim(P_B)_-=\dim P_B-\dim P_K$ by the same prime-to-three descent. For instance over $\mathbf Q$ at support $\{3\}$ the only quadratic choice is $B=\mathbf Q(\sqrt{-3})$ by quadratic discriminants. Here $\dim P_B=2$ by §1 with the unique prime above $3$ allowed, since the Eisenstein integers are Euclidean by rounding the two coefficients in their lattice basis (squared distance at most $3/4$). The roots of unity and the class of $3$ span the Kummer space. The former direction has cyclotomic character and the latter is fixed. Dualizing into $\mu_3$ gives $\dim P_{\mathbf Q}=1$ and one negative direction. Thus (3) gives four cubic fields, one cyclic and three conjugate.

**Proof and generalization CF4b.** A primitive field here means one with no proper intermediate field over $K$. The following procedure counts every embedded primitive solvable extension of degree $p^r$ unramified outside $\Sigma$, including the cases in which $p$ divides the order of the point stabilizer.

1. Run through Galois $B/K$ unramified outside $\Sigma$ with solvable group $H$ admitting a faithful irreducible representation of dimension $r$ over $\mathbf F_p$. Include the trivial group for $r=1$. The search is finite by Hermite–Minkowski and the local different bound at the fixed allowable primes, since $|H|\le|\mathrm{GL}_r(\mathbf F_p)|$.
2. For each such $B$ and each isomorphism class of faithful irreducible $r$-dimensional $H$-modules $A$, form $D_A=\operatorname{End}_H(A)$ and $m_A=\dim_{D_A}\operatorname{Hom}_H(P_B,A)$. Count
$$
                  c_A\,\frac{|D_A|^{m_A}-1}{|D_A|-1},
   \qquad c_A=\begin{cases}1&H=1,\\p^r&H\ne1.\end{cases}
$$
Sum the resulting counts. Indeed $D_A$ is a division ring by simplicity. Every nonzero map is surjective, and two surjections have the same kernel $U$ precisely when related by an automorphism of $A$.

**Why every such quotient splits.** This removes the need to compute extension classes even for $p\mid |H|$. In $G=\operatorname{Gal}(\Omega_B^U/K)$ the kernel of projection to $H$ is $A=P_B/U$. The case $H=1$ is immediate. Otherwise choose a minimal nontrivial normal subgroup $N$ of the solvable group $H$. It is elementary abelian of some prime exponent $\ell$. If $\ell=p$, its action on $A$ has a nonzero fixed vector by counting orbits modulo $p$. As $N$ is normal the fixed space is $H$-invariant. This contradicts irreducibility and faithfulness. Thus $|N|$ is invertible on $A$ and $A^N=0$.

The inverse image of $N$ has a complement $J$ to $A$, and all such complements are conjugate by unique elements of $A$. Here is an explicit proof. For a normalized set section $s$ on $N$, write $\alpha(x,y)=s(x)s(y)s(xy)^{-1}$ additively in $A$. By associativity and averaging over $z$ in
$\alpha(x,y)+\alpha(xy,z)=x\alpha(y,z)+\alpha(x,yz)$, one has
$\alpha(x,y)=b(x)+x b(y)-b(xy)$ with $b(x)=|N|^{-1}\sum_z\alpha(x,z)$. Replacing $s(x)$ by $-b(x)s(x)$ in the notation of a kernel translation followed by the section makes it multiplicative. The difference $c$ of two multiplicative sections satisfies $c(xy)=c(x)+xc(y)$, so averaging over $y$ gives $c(x)=a-xa$ with $a$ the average of $c$. This is conjugation by $a$, unique since $A^N=0$.

The normalizer of $J$ in $G$ maps onto $H$ by that conjugacy and has kernel $A^N=0$. Hence it is a complement over $H$. Conversely every such complement normalizes its intersection with the inverse image of $N$, so arises in this way. There are exactly $|A|=p^r$ choices. This proves the claimed multiplier without an additional splitting hypothesis.

**Exhaustion.** The Galois group of the normal closure of a primitive solvable field acts faithfully and primitively on the embeddings. Any minimal nontrivial normal subgroup is elementary abelian, by its derived series, primary decomposition and subgroup of elements killed by a prime. It is transitive, since the orbits give a block system. As it is abelian, any point stabilizer in it fixes all points and is trivial. Thus it is a regular group $A$ of order $p^r$. Its centralizer in the permutation group is itself, since a commuting permutation is determined by the image of one point and translations commute. Two distinct minimal normal subgroups would commute. Hence $A$ is unique and the point stabilizer $H$ acts faithfully and irreducibly, as a proper nonzero invariant subspace gives a system of cosets. The full group is $A\rtimes H$. The fixed field of $A$ is therefore a uniquely determined $B$ of step 1. Its support is allowed since unramifiedness is preserved under conjugation and compositum at every excluded prime. The closure over $B$ lies in $\Omega_B$ and determines $U$.

Conversely each complement fixes a field of degree $p^r$ in $\Omega_B^U$. Its action on the cosets is the faithful affine action by translations and the given linear representation, so the normal closure is all of $\Omega_B^U$. Any subgroup between the complement and the whole group is generated by the complement and an invariant subspace of $A$. Irreducibility gives primitivity. Uniqueness of the minimal normal subgroup recovers $B$, then the closure recovers $U$, and distinct complements give distinct embedded fields. This proves the procedure.

For $r=1$ every prime degree extension is primitive. The possible nontrivial $H$ are cyclic of order dividing $p-1$. Their actions diagonalize since the roots of $X^{|H|}-1$ are distinct in $\mathbf F_p$. For a faithful character the number of quotient lines is the corresponding projective count in (3). Every lift of a generator to $G$ has $|H|$th power fixed in $A$, hence zero in additive notation, so all $p$ lifts give distinct complements. For trivial $H$ the complement is unique. This gives (3).

**Boundary.** These counts replace a subset by a larger controlled family, and give equality for the stated classes. They give no unconditional subpower estimate for fields of given support. In (3) the number of resolvents and the sizes of their eigenspaces must still be bounded uniformly. In CF4b one must in addition bound the number of faithful irreducible quotients. The construction provides no estimate for the harmonic four-cut problem.
