# Cyclic cyclotomic lattices for the rational abc equation

**FP1–FP5 · Astra**

A positive coprime solution to $a+b=c$ gives a cyclic chain of lattices with explicit finite quotients and bounded normalized Arakelov slope spreads. The construction uses the grading and semilinear rotation that motivate an $\mathbb F_1$ approach, and its proofs take place in rational and cyclotomic algebras. Power maps recover the radical through intersections of the finite modifications. A quadratic family distinguishes the radical from the height, and the bounds on a rational dual-lattice minimum isolate a sufficient additional estimate for the stated rational abc target.

## Source and target

The rational target is the proposition recorded at lines 15–18, 28–30, and 40 of `AbcInequalityRationals.lean` in Levent Alpöge’s 41-file Lean statement bundle. Put $T_0(u)=u$ and $T_{j+1}(u)=2^{T_j(u)}$. The proposition asserts that for every $n\in\mathbb N$ and all positive coprime integers $a,b$ with $c=a+b$,

$$
c\le T_3(12n+90)\operatorname{rad}(abc)^{1+1/(n+1)},
\qquad \operatorname{rad}(m)=\prod_{p\mid m}p.
$$

The archive was retrieved on 2026-12-12 with SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`. The rational statement ends with a proof placeholder, and the Lean files were read as source without kernel verification. The published bundle gives no definition of an absolute shtuka. The construction below proves a theorem about ordinary cyclotomic lattices. A comparison with absolute shtukas would require a definition and a comparison theorem. [Original statement bundle](https://alpo.ge/statements_only.tar.gz)

## The graded order

Fix positive coprime $a,b$ and put $c=a+b$. The integers $a,b,c$ are pairwise coprime. Fix an odd integer $N\ge3$, take a primitive $N$th root of unity $q$, and write $K=\mathbb Q(q)$ and $B=\mathbb Z[q]$, its ring of integers. Put $s=b/a$ and $r=s^{1/N}>0$. For a rational prime $p$, set $t_p=v_p(s)$ with $v_p(p)=1$. For every integer $j$, define

$$
D_j=\prod_p p^{\lfloor jt_p/N\rfloor},\qquad d_j=D_{j+1}/D_j.
$$

The products are finite. We have $D_0=1$, $D_{j+N}=sD_j$, and $d_{j+N}=d_j$. In the rational étale algebra and its scalar extension, write

$$
E_N=\mathbb Q[\xi]/(\xi^N-s),\qquad
e_j=\xi^j/D_j,qquad
\mathcal T_N=\bigoplus_{j\bmod N}\mathbb Z e_j,\qquad
E=E_N\otimes_{\mathbb Q}K,\quad L=\mathcal T_N\otimes_{\mathbb Z}B.
$$

The elements $e_j$ are periodic by the identities for $D_j$ and $\xi^N$. Multiplication is given by $e_i e_j=(D_{i+j}/(D_iD_j))e_{i+j}$. At $p$, the exponent in that structure constant is the floor of $\{it_p/N\}+\{jt_p/N\}$, which is either zero or one. Thus $\mathcal T_N$ is a ring and its structure constants divide $\operatorname{rad}(ab)$ and are squarefree.

The grading is the rational decomposition by the lines $\mathbb Q\xi^j$. A homogeneous element $u\xi^j$ with $u\in\mathbb Q$ is integral over $\mathbb Z$ exactly when its $N$th power $u^Ns^j$ is an integer. In one direction this power is a rational algebraic integer, and in the other the element satisfies a monic polynomial over $\mathbb Z$. The condition on its power is $v_p(u)\ge-\lfloor jt_p/N\rfloor$ at every $p$, which is equivalent to $uD_j\in\mathbb Z$. Every graded integral order therefore lies in $\mathcal T_N$. Since $\mathcal T_N$ is a full-rank ring finite over $\mathbb Z$, it is itself integral, hence the unique maximal graded integral order for this grading.

The algebra has $N$ distinct complex points, corresponding to the roots of $X^N-s$. Their sums on any monomial $\xi^j$ vanish unless $N\mid j$. Hence the trace form has entries $\operatorname{Tr}(e_i e_j)=0$ unless $i+j\equiv0\pmod N$. When $i+j\equiv0\pmod N$, the entry is $N\prod_{p:\,N\nmid it_p}p$ by the carry formula. The trace matrix is therefore a diagonal matrix times a permutation matrix. Exactly $N-\gcd(N,t_p)$ rows have $N\nmid it_p$, so

$$
|\operatorname{disc}\mathcal T_N|=N^N\prod_{p\mid ab}p^{N-\gcd(N,t_p)}.
$$

At a rational prime $p\nmid Nab$, all $D_j$ and $s$ are units and $\mathcal T_N\otimes\mathbb Z_{(p)}=\mathbb Z_{(p)}[\xi]/(\xi^N-s)$. The derivative $N\xi^{N-1}$ is a unit there, so the order is étale at $p$.

## FP1. The cyclic chain

On $E$ define $K$-linear operators by

$$
We_j=q^je_j,\qquad Me_j=d_je_{j+1},\qquad U=(1+M)^{-1}W,\qquad V=MU.
$$

The operator $M$ is multiplication by $\xi$. The operator $W$ is the algebra automorphism $\sigma$ fixing $K$ and sending $\xi$ to $q\xi$. Thus $U=(1+\xi)^{-1}\sigma$ is semilinear for $\sigma$ over the total algebra, in the sense that $U(xy)=\sigma(x)U(y)$. The ring $B[T]/(T^N-1)$ also acts on the underlying module through the operator $T=W$. Since $WM=qMW$, the map $M\colon L\to ML$ is semilinear for the ring automorphism $T\mapsto q^{-1}T$ fixing $B$. Here $ML$ is stable under $W$. All three maps $M,U,V$ are $B$-linear on the underlying $K$-vector space. The formulas are over $K$, and the positive real root $r$ will enter only in the metrics.

In fact, write $t_p=Nm_p+u_p$ with $0\le u_p<N$. Then $v_p(d_j)=m_p+\delta_{j,p}$, where

$$
\delta_{j,p}=\lfloor(j+1)u_p/N\rfloor-\lfloor ju_p/N\rfloor\in\{0,1\},\qquad
\sum_{j=0}^{N-1}\delta_{j,p}=u_p.
$$

This gives the elementary divisors of $p^{-m_p}M$ at $p$ in powers of $p$, since $M$ is a diagonal scaling followed by a permutation. There are $u_p$ entries with one power of $p$. At a prime of $B$ above $p$, one power of $p$ has valuation equal to the ramification index.

At each embedding $\tau\colon K\hookrightarrow\mathbb C$, take the Hermitian product obtained by averaging $x(\lambda)\overline{y(\lambda)}$ over the $N$ complex values $\lambda$ with $\lambda^N=s$. In that product $e_i$ and $e_j$ are orthogonal for distinct indices, because the ratio of their root-of-unity factors sums to zero over the roots. Their lengths are

$$
\ell_j=\frac{r^j}{D_j}=\prod_p p^{\{jt_p/N\}},\qquad 0\le j<N.
$$

The lengths are positive, periodic in $j$, and lie between $1$ and $\operatorname{rad}(ab)$. The operator $W$ is unitary. Each $M e_j$ has length $d_j\ell_{j+1}=r\ell_j$, so $M$ is a similarity of ratio $r$ at every embedding. The same averaged product is defined directly on the complexification of $E_N$.

**Theorem.** For $0\le k\le N$, put $L_k=\sum_{i=0}^k U^i L$. Then

$$
L_k/L\simeq (B/cB)^k,\qquad L_N=c^{-1}L,
\qquad L_k/L_{k-1}\simeq B/cB\quad(1\le k\le N).
$$

There is a single $B$-basis of $L_k$ whose basis map from the standard Hermitian free module has all singular values in

$$
\left[2^{-k}c^{-k/N},\quad 2^{N-k}\operatorname{rad}(ab)c^{-k/N}\right]
$$

at every embedding. Its normalized Arakelov slope spread is at most $N\log 2+\log\operatorname{rad}(ab)$, and its normalized log covolume is

$$
\frac12\sum_{p\mid ab}\bigl(N-\gcd(N,t_p)\bigr)\log p-k\log c.
$$

For $\eta=\operatorname{rad}(c)$, the lattice $J_k=L+\eta L_k$ has $J_k/L\simeq (B/(c/\eta)B)^k$ and slope spread at most $N\log 2+\log\operatorname{rad}(abc)$.

### Operator identities

Periodicity gives $M^N=sI$ and $W^N=I$. Define $Q_k(X)=\prod_{i=0}^{k-1}(1+q^iX)$ and $R_k(X)=\prod_{i=k}^{N-1}(1+q^iX)$, with empty products equal to one. The polynomial $Q_k(X)R_k(X)=1+X^N$ because the factors give the roots $-q^{-i}$ and $N$ is odd. Evaluation at $M$ gives $Q_k(M)R_k(M)=(1+s)I$. In particular $1+M$ and every $Q_k(M)$ are invertible. The identity $W M=qMW$ lets us commute $W$ through a rational function of $M$ by replacing its argument by $qM$. Applying this at each multiplication gives

$$
U^k=Q_k(M)^{-1}W^k,\qquad U^{-k}=W^{-k}Q_k(M),\qquad U^N=(a/c)I.
$$

The first identity for $k=1$ also gives $UM=qMU$. Hence $U+V=(1+M)U=W$ and $UV=qVU$. In the product $(MU)^N$ there are $N(N-1)/2$ commutations of $U$ past $M$. As $N$ is odd, $q^{N(N-1)/2}=1$, giving $V^N=M^NU^N=(b/c)I$.

### Integral chain and basis

Use the localizations $B_{(p)}=B\otimes_{\mathbb Z}\mathbb Z_{(p)}$ for rational primes $p$, and denote the localization of a lattice by a subscript $(p)$. Equality of full lattices, and their inclusions, can be checked in all these localizations. Indeed, any two such lattices are commensurable over $\mathbb Z$ and the finite quotients by their intersection are detected at their rational prime divisors.

If $p\nmid a$, then $M$ preserves $L_{(p)}$ because $t_p\ge0$. If also $p\nmid c$, then $1+s=c/a$ is a unit in $B_{(p)}$, and $U$ preserves $L_{(p)}$ by the complementary product formula for $Q_1(M)^{-1}$. If $p\mid a$, then $M^{-1}$ preserves $L_{(p)}$ because $t_p<0$. The polynomial identity for $Q_1R_1$ applied to $M^{-1}$ gives $(1+M^{-1})^{-1}$ integral on $L_{(p)}$, using $1+s^{-1}=c/b$ a unit. Thus $U=(1+M^{-1})^{-1}M^{-1}W$ preserves $L_{(p)}$ there as well. This proves $(L_k)_{(p)}=L_{(p)}$ for $p\nmid c$.

Suppose $p\mid c$. The $d_j$ and $D_j$ are units of $B_{(p)}$ and $U^{-1}=W^{-1}(1+M)$ preserves $L_{(p)}$. Thus $(L_k)_{(p)}=U^k L_{(p)}$. Under the map sending $X^j$ to $M^j e_0=D_je_j$, the lattice $L_{(p)}$ is the $B_{(p)}[X]$-module $B_{(p)}[X]/(X^N-s)$, with $X$ acting by $M$. Applying $U^{-k}$ identifies the quotient $(L_k)_{(p)}/L_{(p)}$ with $L_{(p)}/U^{-k}L_{(p)}$. Multiplication by $W^k$ identifies this last quotient with $L_{(p)}/Q_k(M)L_{(p)}$. The polynomial presentation is

$$
B_{(p)}[X]/(X^N-s,Q_k)=(B_{(p)}/cB_{(p)})[X]/(Q_k),
$$

because $X^N-s=Q_kR_k-(1+s)$ and $a$ is a unit. The leading coefficient of $Q_k$ is a unit, so the quotient is free of rank $k$ over $B_{(p)}/cB_{(p)}$. The calculation does not require the factors of $Q_k$ to remain distinct modulo $p$. The same argument for $U^{-k}U^{k-1}L_{(p)}=U^{-1}L_{(p)}$ gives the successive quotient $B_{(p)}/cB_{(p)}$. The finite quotients are annihilated by $c$, so the Chinese remainder theorem in the rational prime powers dividing $c$ combines these local isomorphisms into the asserted global isomorphisms. At $p\mid c$, the identity $U^N=(a/c)I$ gives $(L_N)_{(p)}=c^{-1}L_{(p)}$. At $p\nmid c$, both localizations equal $L_{(p)}$. Hence $L_N=c^{-1}L$.

To give a basis valid at every embedding, put $H_k=\sum_{i=0}^k M^i L$. If $p\nmid a$ then $(H_k)_{(p)}=L_{(p)}$. If $p\mid a$ then $M^{-1}$ preserves $L_{(p)}$, so $(H_k)_{(p)}=M^k L_{(p)}$. At such primes,

$$
Q_k(M)=q^{k(k-1)/2}M^k\prod_{i=0}^{k-1}(1+q^{-i}M^{-1}).
$$

Each factor in the product preserves $L_{(p)}$ and has an integral inverse from the complementary product for $M^{-1}$ and the unit $1+s^{-1}$. Also $W^{-k}$ preserves $M^k L_{(p)}$ by the commutation relation and its action on $L_{(p)}$. Therefore $U^{-k}L_{(p)}=M^k L_{(p)}$ when $p\mid a$. We can now compare $U^k H_k$ and $L_k$. At $p\mid a$ both localize to $L_{(p)}$. At $p\mid c$ both localize to $U^k L_{(p)}$. At $p\nmid ac$, the operators $U$ and $U^{-1}$ preserve $L_{(p)}$, so both localize to $L_{(p)}$. This proves $L_k=U^kH_k$.

The map $M^k$ sends $e_{j-k}$ to $(D_j/D_{j-k})e_j$, with basis subscripts taken modulo $N$ and the $D_j$ evaluated at integer indices. Thus $H_k$ has basis $h_{jk}e_j$ for $0\le j<N$, where

$$
h_{jk}=\prod_{p\mid a}p^{\lfloor jt_p/N\rfloor-\lfloor(j-k)t_p/N\rfloor}.
$$

The basis has the required localizations at every $p$, which proves the assertion globally. The desired basis of $L_k$ is $U^k h_{jk}e_j$.

### Metric estimates and covolume

The length of the $j$th basis vector of $H_k$ is

$$
h_{jk}\ell_j=a^{-k/N}\prod_{p\mid a}p^{\{(j-k)t_p/N\}}
\prod_{p\mid b}p^{\{jt_p/N\}}.
$$

Consequently its orthogonal basis map has singular values between $a^{-k/N}$ and $a^{-k/N}\operatorname{rad}(ab)$. Set $R=\max(1,r)$. For every embedding each factor $1+q^iM$ has operator norm at most $1+r\le2R$. Since $1+s=c/a$, complementary products give

$$
\|Q_k(M)\|\le 2^kR^k,\qquad
\|Q_k(M)^{-1}\|\le \frac{2^{N-k}R^{N-k}}{c/a}.
$$

The unitary factor $W^k$ leaves the bounds on $U^k$ and its inverse unchanged. As $R^N\le c/a$, the least singular value of the basis map of $L_k$ is at least $a^{-k/N}/(2^k R^k)\ge2^{-k}c^{-k/N}$. Its largest singular value is at most $a^{-k/N}\operatorname{rad}(ab)2^{N-k}R^{N-k}/(c/a)\le2^{N-k}\operatorname{rad}(ab)c^{-k/N}$. The same argument applies to every embedding.

For the volume, the weighted cycle matrix $M$ has characteristic polynomial $X^N-s$, as the determinant has only the identity and full cycle contributions. In particular $\det(1+M)=1+s$. Also $\det W=q^{N(N-1)/2}=1$. Thus $|\det U^k|=(a/c)^k$ at every embedding. For each $p\mid a$, summing the exponents in $h_{jk}$ over $j=0,\ldots,N-1$ gives $kt_p$, because the fractional parts for $j$ and $j-k$ have equal sums over a full period. Hence $\prod_j h_{jk}=a^{-k}$. The absolute determinant of the basis map relative to the $e_j$ is therefore $c^{-k}$. Relative to an orthonormal basis the volume of the wedge of its columns is $c^{-k}\prod_j\ell_j$. For $g=\gcd(N,t_p)$, the fractional parts $\{jt_p/N\}$ take the values $0,g/N,\ldots,1-g/N$, each $g$ times, and sum to $(N-g)/2$. The logarithm of the wedge norm is thus the same at every embedding and equals the stated normalized log covolume.

### Normalized Arakelov slopes

For a Hermitian projective $B$-lattice $F$ of positive rank $m$ let $[K:\mathbb Q]=d$. Give $\det F=\bigwedge^m_B F$ the induced exterior norm at each embedding. For nonzero $v\in\det F$ define the normalized degree by

$$
\widehat{\deg}(F)=\frac1d\left(\log\#(\det F/Bv)-\sum_{\sigma}\log\|v\|_\sigma\right).
$$

Embeddings are counted individually, including both members of each complex-conjugate pair. The degree is independent of $v$. If $w=tv$ for $t\in K^\times$, choose nonzero $u,z\in B$ with $u w=z v$. Multiplication by a nonzero $u\in B$ has index $|\operatorname{N}_{K/\mathbb Q}(u)|$ on $B$, as follows from its determinant over $\mathbb Q$. Comparing the two indices through $Buw=Bzv$ shows that their logarithms differ by $\log|\operatorname{N}_{K/\mathbb Q}(t)|$. This is also the difference of the two archimedean sums. The slope is $\widehat{\deg}(F)/m$. For a free lattice the negative of its degree is the normalized log covolume given by the wedge of a basis. For a finite-index inclusion with the same metrics, at each finite prime the diagonal exponents of the inclusion sum to the valuation of its determinant and to the length of its cokernel. Hence the determinant-line index equals the lattice index. The larger lattice has degree increased by $d^{-1}$ times the logarithm of this index.

The maximal and minimal Harder–Narasimhan slopes are the supremum of slopes of nonzero saturated sublattices and the infimum of slopes of nonzero torsion-free quotients, respectively, including the full lattice. Here a sublattice is saturated when the quotient is torsion-free. We use induced subspace metrics for sublattices and quotient metrics for quotients. Saturated sublattices and torsion-free quotients are projective since $B$ is a Dedekind domain.

For the standard Hermitian free module $B^N$, every sublattice $S$ of rank $m>0$ has degree at most zero. Choose a nonzero exterior coordinate of $\det S\to\bigwedge^m B^N$ and write $I\subset B$ for its image. This coordinate identifies $\det S$ with the ideal $I$. If it takes $v$ to $x\in I$, then $\|v\|_\sigma\ge|\sigma(x)|$ at every embedding, since the coordinate comes from an orthonormal exterior basis. The index $\#(I/Bx)=|\operatorname{N}_{K/\mathbb Q}(x)|/\#(B/I)$ gives $\widehat{\deg}(S)\le-d^{-1}\log\#(B/I)\le0$.

Every torsion-free quotient $P$ of $B^N$ has degree at least zero. The dual $P^\vee$ embeds in the standard Hermitian dual by pullback, isometrically for the dual of the quotient metric. Its degree is nonpositive by the exterior-coordinate argument. To see the sign change for dual degrees, one can compute on the determinant line $I v$ of a lattice, written as a fractional ideal times a nonzero vector. Its dual is $I^{-1}v^\vee$, with $v^\vee(v)=1$. The norms of $v$ and $v^\vee$ are reciprocal at each embedding. The finite terms of their degrees are opposite because the ideal norm is multiplicative and $II^{-1}=B$. Thus $\widehat{\deg}(P^\vee)=-\widehat{\deg}(P)$ and the quotient bound follows.

More generally, suppose the Hermitian norms on a free lattice with a chosen basis lie between $\alpha$ and $\beta$ times the standard norms at every embedding, where $0<\alpha\le\beta$. The same comparisons apply to subspace and quotient norms, the latter by taking the infimum of representative norms. The exterior norm of rank $m$ is then between $\alpha^m$ and $\beta^m$ times the corresponding standard exterior norm. The degree formula bounds each sublattice slope above by $-\log\alpha$ and each torsion-free quotient slope below by $-\log\beta$. Apply this to the basis of $L_k$ above. The whole slope interval is contained in $[-\log\beta,-\log\alpha]$ and has length at most

$$
\log(\beta/\alpha)=N\log2+\log\operatorname{rad}(ab).
$$

Finally, $J_k/L$ is the image of multiplication by $\eta$ on $L_k/L$. Since $\eta\mid c$, multiplication by $\eta$ identifies $B/(c/\eta)B$ with $\eta(B/cB)$, giving the quotient in the theorem. To compare slopes, use $\eta L_k\subset J_k\subset L_k$. Given a saturated sublattice $S$ of $J_k$, the saturation of $S$ in $L_k$ is $S_K\cap L_k$. It has the same subspace metrics and at least as large a degree as $S$. Thus the maximal slope of $J_k$ is bounded above by that of $L_k$. For a torsion-free quotient $P$ of $J_k$ with kernel $S$, the quotient of $\eta L_k$ by $S_K\cap\eta L_k$ embeds in $P$ with finite index and the same quotient metrics. This bounds the minimal slope of $J_k$ below by that of $\eta L_k$. Multiplication by $\eta$ scales each Hermitian norm by $\eta$, so it shifts every slope of $L_k$ by $-\log\eta$. The spread bound for $J_k$ is therefore $N\log2+\log\operatorname{rad}(ab)+\log\eta=N\log2+\log\operatorname{rad}(abc)$, as $a,b,c$ are pairwise coprime.

The log covolume formula records a term $-k\log c$ even with bounded slope spread. The metric bounds control the spread, and their center moves with $\log c$. A bound on $c$ of the form in the rational target would require a further height inequality beyond this chain calculation.

## FP2. Invertible ideals, polynomial bounds, and descent

Denote the localization of $\mathcal T_N$ at a rational prime $p$ by $\mathcal T_{N,(p)}$. Define the rational fractional ideal $\mathcal A_N$ by the local specifications

$$
\mathcal A_{N,(p)}=
\begin{cases}
\xi^{-1}\mathcal T_{N,(p)}&p\mid a,\\
\mathcal T_{N,(p)}&p\nmid a.
\end{cases}
$$

To construct this ideal, take the elements of $E_N$ that lie in every specified local lattice. There is a common integer $d>0$ such that each local lattice lies between the respective localizations of $d\mathcal T_N$ and $d^{-1}\mathcal T_N$. The Chinese remainder theorem on $d^{-1}\mathcal T_N/d\mathcal T_N$ shows the resulting lattice has the specified localizations. The prescriptions are modules over $\mathcal T_N$, and replacing each generator by its inverse gives an inverse ideal by local comparison. At $p\mid a$, the generator $\xi^{-N}=a/b$ generates the same ideal as $a$, and at all other primes $a$ is a unit. Thus $\mathcal A_N^N=(a)$, and the basis calculation above identifies $H_k$ with the scalar extension of $\mathcal A_N^{-k}$.

Put $\mathcal T_{N,B}=\mathcal T_N\otimes_{\mathbb Z}B$, write $\mathcal A_{N,B}$ for the extended ideal, and define $C_i=(1+q^i\xi)\mathcal A_{N,B}$ for $i\bmod N$. At $p\mid a$ the generator $\xi^{-1}+q^i$ is a unit by the complementary product for $\xi^{-1}$ and $1+s^{-1}$. At $p\nmid ac$, the generator $1+q^i\xi$ is a unit by the complementary product for $\xi$ and $1+s$. At $p\mid c$, the local order is $B_{(p)}[\xi]$ with defining polynomial $X^N-s$, and the quotient by $1+q^i\xi$ is evaluation at $\xi=-q^{-i}$, giving $B_{(p)}/cB_{(p)}$. This proves that $C_i$ is integral, invertible, supported over $c$, and has quotient $B/cB$. Globally the evaluation sends $e_j$ to $D_j^{-1}(-q^{-i})^j$ in $B/cB$, since the $D_j$ are rational units there.

The product of the $C_i$ is $(1+s)\mathcal A_{N,B}^N=(c)$. Each $C_i$ represents the class of $\mathcal A_{N,B}$ in the group of invertible ideal classes, so its class is killed by $N$. The automorphism $\sigma$ preserves $\mathcal A_{N,B}$ and sends $C_i$ to $C_{i+1}$. For any $I\subset\mathbb Z/N\mathbb Z$ of size $k$, put

$$
Q_I(X)=\prod_{i\in I}(1+q^iX),\qquad
L_I=Q_I(M)^{-1}H_k=\prod_{i\in I} C_i^{-1}.
$$

Inclusion of index sets gives inclusion of lattices because each $C_i$ is integral. The original $L_k$ is the case $I=\{0,\ldots,k-1\}$: $W^k$ preserves the diagonal lattice $H_k$. For an arbitrary $I$, the local calculation over $c$ gives the quotient $(B_{(p)}/cB_{(p)})[X]/(Q_I)$, with the same argument as for $Q_k$. Its leading coefficient is a unit, so multiplication by its inverse makes the polynomial monic, and the quotient is free of rank $k$. Away from $c$ all $C_i$ are units. Consequently $L_I/L\simeq(B/cB)^k$, the full index set gives $c^{-1}L$, and adding one index gives quotient $B/cB$ by multiplication by the preceding invertible fractional ideal locally. In detail, at a prime over $c$ this ideal is principal with a nonzero-divisor generator, so the addition gives a quotient isomorphic to $C_i^{-1}/\mathcal T_{N,B}$, which in turn is isomorphic to $\mathcal T_{N,B}/C_i$. The Chinese remainder argument gives the global claim.

These ideals are compatible at different odd ranks. If $N\mid M$ with $h=M/N$, the injective map $E_N\to E_M$ taking $\xi_N\mapsto\xi_M^h$ takes $e_{N,j}$ to $e_{M,hj}$ because the two exponents in each $D$ coincide. It preserves the orders and averaged Hermitian metrics, since each complex root at rank $N$ has $h$ preimages at rank $M$. With $q_N=q_M^h$ it commutes with the two automorphisms $\sigma$. Extending $\mathcal A_N$ to $\mathcal T_M$ gives $\mathcal A_M^h$ by the local generators. After extending the cyclotomic coefficients to $\mathbb Z[q_M]$, this gives

$$
C_{N,i}\mathcal T_{M,\mathbb Z[q_M]}=
\prod_{j\equiv i\, (\mathrm{mod}\,N)} C_{M,j}.
$$

Indeed the product of the corresponding $1+q_M^j\xi_M$ is $1+(q_M^i\xi_M)^h=1+q_N^i\xi_M^h$, since $h$ is odd, and the ideal factors on both sides are $\mathcal A_M^h$.

### A nested flag of polynomial distortion

Take $N=3^m$ with $m\ge1$. Order the indices by reversing the $m$ ternary digits, including leading zeroes, of $0,1,\ldots,N-1$. Write $I_k$ for the first $k$ indices in this order. The interval $[0,k)$ is a disjoint union of aligned intervals of sizes $3^s$, with at most two of each size $3^s<N$. This follows by successively subtracting each nonzero ternary digit of $k$ from the largest to the smallest and taking intervals starting at the partial sums. The full interval is a single block of size $N$. Reflection in $N-1$ gives the same conclusion for $[k,N)$. Under digit reversal an aligned interval of size $3^s$ becomes a coset of the subgroup of order $3^s$ in $\mathbb Z/N\mathbb Z$ because the lowest $m-s$ digits are fixed after reversal. Thus $I_k$ and its complement are each unions of at most $2m+1$ such cosets.

For a coset of size $3^s$ represented by $v$, the product of its factors $1+q^iX$ is $1+q^{v3^s}X^{3^s}$. Its operator norm at $M$ is at most $1+r^{3^s}\le2R^{3^s}$. Hence, setting $D=2\cdot4^m$, we have

$$
\|Q_{I_k}(M)\|\le D R^k,\qquad
\|Q_{I_k}(M)^{-1}\|\le \frac{D R^{N-k}}{c/a}.
$$

The inverse bound uses $Q_{I_k}Q_{I_k^c}=1+X^N$. Combining these inequalities with the basis bounds for $H_k$ and $R^N\le c/a$ gives a single $B$-basis of $L_{I_k}$ with singular values between $D^{-1}c^{-k/N}$ and $D\operatorname{rad}(ab)c^{-k/N}$ at every embedding. Its slope spread is at most $2\log D+\log\operatorname{rad}(ab)$ by the determinant comparison in FP1. The factor $D$ is polynomial in $N$ because $4^m=N^{\log_3 4}$. The inclusions of the $I_k$ give the nested flag.

### A rational lattice in every degree

Take $N=35\cdot3^m$ with $m\ge1$. Factor $1+X^N$ over $\mathbb Z$ as $1+X$ and the factors $\Phi_d(-X)$ for $1<d\mid N$, where $\Phi_d$ denotes the $d$th cyclotomic polynomial. All these factors have constant term one and unit leading coefficient. A product of any chosen subset will be called $Q$, with complementary product $Q'$. To obtain any prescribed $\deg Q=k$, observe that the sorted degrees for $N=105$ are $1,2,4,6,8,12,24,48$. Each is at most one plus the sum of its predecessors, so subset sums are all integers up to the total: adding a weight $u\le S+1$ to weights with subset sums $[0,S]$ extends the interval to $[0,S+u]$. Increasing $m$ to $m+1$ adds degrees $2,8,12,48$ times $3^m$. In this order each is at most the preceding total, using $35,37,45,57$ times $3^m$, respectively. Induction therefore gives all degrees $0,\ldots,N$.

For a polynomial $P$, let $\|P\|_1$ be the sum of absolute values of its coefficients. The coefficient counts for the required basic factors are as follows. Changing $X$ to $-X$ leaves the norms invariant.

| $d$ | Coefficients of absolute value 1 | Coefficients of absolute value 2 | $\|\Phi_d\|_1$ |
|---:|---:|---:|---:|
| 1 | 2 | 0 | 2 |
| 5 | 5 | 0 | 5 |
| 7 | 7 | 0 | 7 |
| 35 | 17 | 0 | 17 |
| 3 | 3 | 0 | 3 |
| 15 | 7 | 0 | 7 |
| 21 | 9 | 0 | 9 |
| 105 | 31 | 2 | 35 |

These counts follow by monic long division of $X^d-1$ by the polynomials of the proper divisors. More explicitly, define $p_{d,0},\ldots,p_{d,d}$ as the coefficients of $P_d=\prod_{l\mid d,\ l<d}\Phi_l$, padded by zeroes, with leading degree $u$. Start the remainder array with $x_0=-1$, $x_d=1$, and all other $x_j=0$. For $h=d-u,d-u-1,\ldots,0$, set the quotient coefficient $b_h=x_{h+u}$ and update $x_{h+j}\gets x_{h+j}-b_hp_{d,j}$ for $0\le j\le u$. The resulting counts are reproduced in `check_cyclic.py`.

For $3\mid d$, the identity $\Phi_{d\cdot3^i}(X)=\Phi_d(X^{3^i})$ follows by looking at multiplicative orders: the $3^i$th powers of primitive $(d\cdot3^i)$th roots are primitive $d$th roots, and precisely those roots occur as preimages. Thus each additional layer has the norms for $3,15,21,105$. The coefficient norm is submultiplicative by the triangle inequality for convolution. It follows that

$$
\|Q\|_1\|Q'\|_1\le (2\cdot5\cdot7\cdot17)(3\cdot7\cdot9\cdot35)^m
=1190\cdot6615^m\le N^9,
$$

where the last inequality uses $1190\le35^9$ and $6615\le3^9$.

Over $\mathbb Z$, form the lattice $\Lambda_Q=Q(M)^{-1}\mathcal A_N^{-k}$ in $E_N$, with $M$ acting by multiplication by $\xi$. At $p\mid a$, one may write $Q(M)$ as $M^k$ times the reversed polynomial evaluated at $M^{-1}$. The reversed polynomial has unit constant term, and its product with the reverse of $Q'$ at $M^{-1}$ is $(1+s^{-1})I$. Both reversed factors are integral there. Thus the reversed factor of $Q$ is invertible, and $\Lambda_{Q,(p)}=\mathcal T_{N,(p)}$. At $p\nmid ac$ both $Q(M)$ and $Q(M)^{-1}=Q'(M)/(1+s)$ preserve the local order. At $p\mid c$, the polynomial presentation with $Q$ in place of $Q_k$ gives a quotient isomorphic to $(\mathbb Z_{(p)}/c\mathbb Z_{(p)})^k$. This proves $\Lambda_Q/\mathcal T_N\simeq(\mathbb Z/c\mathbb Z)^k$ by Chinese remaindering, even at primes dividing $N$. The construction chooses a factor for each $k$ independently and makes no nestedness assertion for the rational lattices.

The scalar inequality $\|P(M)\|\le\|P\|_1 R^{\deg P}$ gives the respective bounds for $Q(M)$ and $Q(M)^{-1}=Q'(M)/(c/a)$. The diagonal basis of $\mathcal A_N^{-k}$ has the same length bounds already proved for $H_k$. Hence the basis of $\Lambda_Q$ obtained by applying $Q(M)^{-1}$ has singular values between $c^{-k/N}/\|Q\|_1$ and $c^{-k/N}\operatorname{rad}(ab)\|Q'\|_1$. With the normalized determinant degree over $\mathbb Z$, the slope spread is at most $9\log N+\log\operatorname{rad}(ab)$.

## FP3. Power maps and reduced contact

Fix an odd $N\ge3$ and allow signed coprime integers $a,b$ with $ab(a+b)\ne0$. Initially assume $|a|\ne |b|$. Put $x=-b/a$ and $c_n=a^n-(-b)^n$ for $n\ge1$. Thus every $c_n\ne0$. Form

$$
E_n=\mathbb Q[\xi_n]/(\xi_n^N-x^n),\qquad
D_{n,j}=\prod_p p^{\lfloor jn v_p(x)/N\rfloor},\qquad
e_{n,j}=\xi_n^j/D_{n,j},\qquad
\mathcal T_n=\bigoplus_{j=0}^{N-1}\mathbb Z e_{n,j}.
$$

For all integer $j$, the extension of this formula gives $e_{n,j+N}=\operatorname{sgn}(x)^n e_{n,j}$. The carry formula for integer indices is unchanged, and reduction of an index modulo $N$ contributes the indicated sign. Thus the same proof as for the graded order gives a ring finite and free over $\mathbb Z$. Give it the same averaged Hermitian product over the $N$ complex roots. Define the invertible ideal $\mathcal A_n$ by $\xi_n^{-1}\mathcal T_{n,(p)}$ at $p\mid a$ and $\mathcal T_{n,(p)}$ elsewhere. As before gluing the local generators constructs an invertible ideal. In this case $\mathcal A_n^N=(a^n)$, since $\xi_n^{-N}=(a/(-b))^n$ generates the same ideal locally at $p\mid a$.

After extending to $B$, use the notation $\mathcal T_{n,B}$ and $\mathcal A_{n,B}$. Put $z=q^i\xi_n$ and $C_{n,i}=(1-z)\mathcal A_{n,B}$. At $p\mid a$, its generator is $\xi_n^{-1}-q^i$, an integral unit because its inverse follows from the geometric product and the unit $1-x^{-n}$. At $p\nmid ac_n$, its generator is a unit by the analogous identity for $1-z$ and the scalar $1-x^n$. At $p\mid c_n$, the ideal $\mathcal A_{n,B}$ is the entire local order and the equation $z=1$ gives the quotient $B_{(p)}/c_nB_{(p)}$. Thus $C_{n,i}$ is an integral invertible ideal and its quotient is $B/c_nB$. When $n=1$ and $a,b>0$, substituting $\xi_1=-\xi$ identifies it with $C_i$ from FP2. For $i=0$ the ideal and evaluation are defined over $\mathbb Z$ and the quotient there is $\mathbb Z/c_n\mathbb Z$.

For each positive integer $m$ the power map $\psi_m\colon\mathcal T_{mn}\to\mathcal T_n$ comes from $\xi_{mn}\mapsto\xi_n^m$. It sends $e_{mn,j}$ to $e_{n,mj}$ exactly because $D_{mn,j}=D_{n,mj}$. Its defining substitutions compose by multiplying the powers. If $\gcd(m,N)=1$, the map of complex points $\lambda\mapsto\lambda^m$ is a bijection, since multiplication by $m$ permutes the $N$th roots of unity. Therefore $\psi_m$ is an isometry for the averaged metric in this case. At a rational prime $p\nmid ab$, the local orders are monogenic, and the reductions of the $n$ and $pn$ equations agree because $x^{pn}=x^n$ in $\mathbb F_p$. Under this identification $\psi_p$ is the absolute Frobenius of the common algebra over $\mathbb F_p$. Extending its coefficients to $B$ gives the corresponding base-changed map. The graph equation for the $(mn,mi)$ leg pulls back along the power map to $z^m=1$.

At $p\mid a$ the image of the generator of $\mathcal A_{mn}$ is $\xi_n^{-m}$, and at other primes these ideals are the unit ideal. Consequently extension along $\psi_m$ takes $\mathcal A_{mn}$ to $\mathcal A_n^m$. With $h_m(Z)=1+Z+\cdots+Z^{m-1}$, the factorization $1-Z^m=(1-Z)h_m(Z)$ yields

$$
\psi_m(C_{mn,mi})\mathcal T_{n,B}=C_{n,i}H_{n,m,i},\qquad
H_{n,m,i}=h_m(z)\mathcal A_{n,B}^{m-1}.
$$

The ideal $H_{n,m,i}$ is integral. At $p\nmid a$ this follows from integrality of $z$. At $p\mid a$ its generator is $\xi_n^{-(m-1)}h_m(z)$, a polynomial in $\xi_n^{-1}$ with coefficients in $B$. For $c_nc_{mn}\ne0$, $h_m(z)$ is nonzero at all geometric points, so the ideal is invertible. To compute its index, put $g=\gcd(m,N)$. The powers $(q^i\lambda)^m$ of the complex roots $\lambda^N=x^n$ are the roots of $Y^{N/g}=x^{nm/g}$, each $g$ times. It follows that the determinant of multiplication by $h_m(z)$ over $K$ is $(1-x^{nm/g})^g/(1-x^n)$, since $\prod_{\lambda^N=x^n}(1-q^i\lambda)=1-x^n$. The ideal $\mathcal A_n$ contributes a rational index $|a|^n$: at $p\mid a$ the determinant of multiplication by $\xi_n^{-1}$ has valuation $n v_p(a)$, and $\mathcal A_{n,(p)}$ is the unit ideal at other primes. Thus

$$
\#(\mathcal T_{n,B}/H_{n,m,i})^{1/[K:\mathbb Q]}
=\frac{|c_{nm/g}|^g}{|c_n|}.
$$

For $g=1$ the index formula reduces to $|c_{mn}/c_n|$. The repeated roots matter for the full index. The following contact calculation remains valid for every $g$.

At primes over $c_n$, the quotient by $C_{n,i}$ imposes $z=1$ and $\mathcal A_{n,B}$ is the unit ideal. The image of $H_{n,m,i}$ in the quotient is therefore generated by $h_m(1)=m$. Outside $c_n$ the quotient by $C_{n,i}$ vanishes. It follows that

$$
\mathcal T_{n,B}/(C_{n,i}+H_{n,m,i})\simeq B/(c_n,m)B.
$$

The corresponding contact with an individual cyclotomic factor is also exact. For $d>1$ set $J_{n,d,i}=\Phi_d(z)\mathcal A_{n,B}^{\varphi(d)}$, where $\varphi(d)=\deg\Phi_d$. It is integral by reversing the polynomial at primes dividing $a$. The polynomial factorization $h_m(Z)=\prod_{d\mid m,\ d>1}\Phi_d(Z)$ also gives $\sum_{d\mid m,\ d>1}\varphi(d)=m-1$, so $H_{n,m,i}=\prod_{d\mid m,\ d>1}J_{n,d,i}$. Reducing one factor at $z=1$ gives

$$
\mathcal T_{n,B}/(C_{n,i}+J_{n,d,i})\simeq B/(c_n,\Phi_d(1))B,
\qquad
\Phi_d(1)=\begin{cases}p& d=p^s,\ 1& d\text{ has at least two distinct prime divisors}.\end{cases}
$$

The values follow inductively from $\prod_{d\mid m,\ d>1}\Phi_d(1)=h_m(1)=m$. For a prime power, its proper prime-power divisors contribute $p^{s-1}$. If $m$ has several prime divisors, its proper prime-power divisors already contribute $m$ and the other proper divisors contribute one. This proves the claimed values for all $d>1$. Even when $p\mid N$, the contact for $m=p$ has size $p^{[K:\mathbb Q]}$ if $p\mid c_n$ and size one otherwise. Its log length normalized by $[K:\mathbb Q]$ is therefore $\log p$ or zero, respectively. Summing these normalized log lengths over rational primes gives $\log\operatorname{rad}(|c_n|)$. For $m=p^s$ the contact with the full residual ideal has normalized log length $\min(s,v_p(c_n))\log p$ and recovers the original thickness as $s$ increases.

For $i=0$ the same quotients hold over $\mathbb Z$. Inside $\operatorname{Spec}(\mathbb Z/c_n\mathbb Z)$ the closed contacts with $m=p$ have union $\operatorname{Spec}(\mathbb Z/\operatorname{rad}(|c_n|)\mathbb Z)$: intersect the ideals $(p)$ in $\mathbb Z/c_n\mathbb Z$ for primes dividing $c_n$. With cyclotomic coefficients the union is the pullback of this reduced base, since each contact quotient is $B/pB$ and the rational prime ideals $(p)B$ are pairwise comaximal. In particular there is no assumption of reduced fibers in $B$ at ramified primes. For the original signed triple $(a,b,-c)$ with sum zero, use the pairs $(a,b)$, $(b,-c)$, and $(-c,a)$ at $n=1$. The three outputs have logarithms $\log\operatorname{rad}(c)$, $\log\operatorname{rad}(a)$, and $\log\operatorname{rad}(b)$, whose total is $\log\operatorname{rad}(abc)$.

If $|a|=|b|$ and $a+b\ne0$, coprimality gives $a=b=1$ or $a=b=-1$. At $n=1$ the old leg still has quotient $B/2B$. The polynomials $h_m(z)$ and $\Phi_d(z)$ define integral residual ideals directly, including for $m=2$, and the reduction proof of the contact quotients applies verbatim. If $c_{mn}=0$ the full residual ideal has a zero component and its finite index formula is omitted. This exceptional case still gives the same radical contact.

The contact calculation recovers the radical through power maps on the integral orders. The construction provides no estimate comparing the total log length of these reduced contacts with the height term in FP1, so that comparison remains the additional step needed for the rational target.

## FP4. A quadratic obstruction to a radical-only comparison

Let $s\ge1$, put $m=\lceil s\log4/\log3\rceil$ and $C=2^s$, and let $A,B$ be the two roots of $X^2-CX+3^m$. They are conjugate algebraic integers in an imaginary quadratic field $F$, since $C^2\le3^m<3C^2$. Both complex absolute values satisfy $C\le|A|=|B|=3^{m/2}<\sqrt3\,C$. The ideals $(A),(B),(C)$ are pairwise coprime. A prime ideal dividing any two would divide $A+B=C$ and the product $AB=3^m$, which have coprime rational prime divisors. Modulo 3 the polynomial has distinct roots $0,C$, so 3 splits in $F$. Indeed the discriminant of the polynomial is prime to 3, hence the order generated by $A$ has index prime to 3 in $\mathcal O_F$, and the reduction of that order is $\mathbb F_3\times\mathbb F_3$. At one prime $\mathfrak a$ over 3 the root $A$ has valuation $m$ and $B$ has valuation zero, and at its conjugate $\mathfrak b$ the roles are reversed, by the product $AB=3^m$. Thus $(A)=\mathfrak a^m$ and $(B)=\mathfrak b^m$.

For $y=A/C$, its absolute logarithmic height is

$$
h_F(y)=\log C+\log(|A|/C)=\tfrac12 m\log3.
$$

The first term is the normalized log norm of the denominator ideal $(C)$, since $A,C$ are coprime. The second is the archimedean contribution, because $|A/C|\ge1$ at both embeddings. The nonarchimedean log radical $R_F(y)$ sums $\log \operatorname{N}\mathfrak p/[F:\mathbb Q]$ at prime ideals where $y$ or $1-y=B/C$ has nonzero valuation. Its support is over 2 and 3. For each rational prime $p$, the sum of the residue degrees at primes above $p$ is at most $[F:\mathbb Q]$, so $R_F(y)\le\log6$. The same bound holds in every extension, and the absolute height is unchanged there because local degrees sum to the degree of the extension.

The cyclic construction persists on this family. To verify the integral part, replace the rational $D_j$ by the fractional ideal $D_j=\prod_{\mathfrak p}\mathfrak p^{\lfloor jt_{\mathfrak p}/N\rfloor}$ with $t_{\mathfrak p}=v_{\mathfrak p}(B/A)$. In the algebra $F[\xi]/(\xi^N-B/A)$ use the order $\bigoplus_jD_j^{-1}\xi^j$. The carry ideal for degrees $i,j$ is $D_{i+j}D_i^{-1}D_j^{-1}$, whose exponent at each $\mathfrak p$ is zero or one by the same floor identity. At $\mathfrak p\mid A$, multiplication by $\xi^{-1}$ preserves the order and $1+\xi^{-N}=C/B$ is a unit. At $\mathfrak p\nmid A$, multiplication by $\xi$ preserves it, and $1+\xi^N=C/A$ is a unit away from $C$. At $\mathfrak p\mid C$ all normalization ideals are units and the order is locally monogenic. For a rational factor of degree $k$, polynomial division in these local rings gives the quotient $(\mathcal O_F/(C))^k$. For $Q_I$ it gives $(\mathcal O_{F(q)}/(C))^k$ on the scalar-extended order. Define $\mathfrak A$ by generator $\xi^{-1}$ at $\mathfrak p\mid A$ and generator one elsewhere. Then $\mathfrak A^N=(A)$ by the local generators, so after extension of scalars the leg ideals $C_i=(1+q^i\xi)\mathfrak A$ have classes killed by $N$ and product $(C)$. The local equations and quotients persist upon any further extension of scalars.

For the slope bounds, take the averaged metric on the complex roots at each embedding of $F$. The vector $\xi^j$ has length one and multiplication by $\xi$ is unitary, since $|B/A|=1$. The lattice $\mathfrak A^{-k}$ is an orthogonal direct sum of ideal lines. Its $j$th ideal coefficient has valuations $-\lfloor -(j-k)m/N\rfloor$ at $\mathfrak a$ and $-\lfloor jm/N\rfloor$ at $\mathfrak b$. The normalized degree of that line is therefore

$$
\frac{\log3}{2}\left(\left\lfloor\frac{-(j-k)m}{N}\right\rfloor+\left\lfloor\frac{jm}{N}\right\rfloor\right)
\in\left[\frac{k}{N}h_F(y)-\log3,\frac{k}{N}h_F(y)\right].
$$

Each sublattice of an orthogonal direct sum of ideal lines has slope at most the largest line degree. Indeed a nonzero exterior coordinate sends its determinant into a product of the selected ideal lines, with operator norm at most one. Finite-index monotonicity on the image and the archimedean norm comparison give the bound. Applying the same argument to the dual gives the lower quotient bound by the minimum line degree. The rational factorization in FP2 has operator norms $\|Q(M)\|\le\|Q\|_1$ and $\|Q(M)^{-1}\|\le\sqrt3\,\|Q'\|_1$, using $|C/A|\ge1/\sqrt3$. Transporting the lattice by $Q(M)^{-1}$ therefore gives slope spread at most $\log3+\log(\sqrt3\,\|Q\|_1\|Q'\|_1)\le\tfrac32\log3+9\log N$. For the cyclotomic flags the same inequalities hold with the factor bounds from FP1 or FP2, since multiplication by $q$ is unitary at each embedding.

For the signed power maps, take $x=-B/A$, so $v_{\mathfrak a}(x)=-m$ and $x$ is no root of unity. In degree $n$ use floors with $n v_{\mathfrak p}(x)$. The substitution $\xi_{nu}\mapsto\xi_n^u$ preserves the normalization ideals, since the floor at degree $j$ in sector $nu$ is the floor at degree $uj$ in sector $n$. Locally at $\mathfrak p\mid A$ the extended normalizing ideal has generator $\xi_n^{-u}$. At any prime of $C_n=A^n-(-B)^n$ the local order is monogenic, the normalizing ideal is trivial, and reduction at $q^i\xi_n=1$ sends the residual factors to $u$ and $\Phi_d(1)$ as in FP3. These give the base quotients by $(C_n,u)$ and $(C_n,\Phi_d(1))$. For a rational prime $p$ and a prime $\mathfrak p$ above it, the full residual contact with $u=p$ has local thickness $\min(v_{\mathfrak p}(C_n),v_{\mathfrak p}(p))$. Its support is exactly the part of the old leg above $p$. At a residue field of size $p^f$ where $x$ is a unit, the common monogenic chart identifies with its sector $np^f$ modulo $\mathfrak p$, and the corresponding map is the $f$th iterate of absolute Frobenius. The primitive factor contact gives the reduced support after reducing the base, and at unramified primes already has the reduced thickness. These statements keep the local equations valid also at primes ramified in the base field.

Actual free bases with small metric distortion can be obtained over $F'=F(A^{1/m},B^{1/m})$, with $[F':\mathbb Q]\le2m^2$. In its ring of integers the two roots generate the extended ideals $\mathfrak a,\mathfrak b$: the $m$th powers of the principal ideals equal the $m$th powers of the extended ideals, and fractional ideals have unique prime exponents. All complex absolute values of both roots are $\sqrt3$. The ideal lines of $\mathfrak A^{-k}$ therefore have global generators of lengths between $e^{-kh_F(y)/N}$ and $3e^{-kh_F(y)/N}$ at every embedding, as the exponent calculation above shows. Applying $Q(M)^{-1}$ produces a single free basis with singular values between $e^{-kh_F(y)/N}/\|Q\|_1$ and $3\sqrt3\,e^{-kh_F(y)/N}\|Q'\|_1$. This gives the polynomial distortion bound over the extension even with a literal basis. Adjoining $q$ if needed increases the degree by at most $\varphi(N)$.

Thus in fixed degree two the radical stays bounded and the height tends to infinity despite cyclicity, bounded slope spreads for fixed $N$, torsion leg classes, controlled carry ideals, and the contact formulas. After principalization the same height growth exceeds every fixed power of $1+\log[F':\mathbb Q]$. These data alone cannot give a radical-only inequality with such errors. A discriminant term or a comparison using the rational base is relevant to the rational target.

There is a sharp necessary coefficient for a degree-two inequality involving the discriminant. Write $D_F=[F:\mathbb Q]^{-1}\log|\operatorname{disc} F|$. The discriminant of the polynomial is the field discriminant times an integer square, so $D_F\le\tfrac12m\log3+\log2=h_F(y)+\log2$. If an inequality $h_F(y)\le A_0R_F(y)+B_0D_F+C_0+o(h_F(y))$ held for all quadratic fields with fixed constants, division by $h_F(y)$ along this family would imply $1\le\max(0,B_0)$, hence $B_0\ge1$. The number-field proposition in Alpöge’s bundle, `AbcInequalityFields.lean` lines 45–47 and 68, is the fixed-degree assertion $h_F(y)\le(1+\varepsilon)(R_F(y)+D_F)+C(2,n)$ with $\varepsilon=1/(n+1)$ and $C(2,n)=T_2((5!)^{160}(n+2)^2)$. Its discriminant coefficient $1+\varepsilon$ is compatible with this necessary limit. [Original statement bundle](https://alpo.ge/statements_only.tar.gz)

## FP5. A rational dual-lattice diagnostic

Return to positive coprime $a,b$ and $c=a+b$. Write $R_{abc}=\operatorname{rad}(abc)$ and take odd $N\ge3$ divisible by 3. Put $k=N-2$ and set

$$
Q(X)=\frac{1+X^N}{1-X+X^2}=(1+X)\sum_{i=0}^{N/3-1}(-X^3)^i,
\qquad \Lambda_Q=Q(M)^{-1}\mathcal A_N^{-k}.
$$

The displayed factorization follows from $(1+X)(1-X+X^2)=1+X^3$ and the oddness of $N/3$. In particular the coefficients of $Q$ have absolute values at most one. Define $\eta=\operatorname{rad}(c)$ and the rational dual lattice $\mathcal D=\eta^{-1}\operatorname{Hom}_{\mathbb Z}(\Lambda_Q,\mathbb Z)$ in the dual of $E_N$. For a covector $\ell$ write $\|\ell\|_{\infty,*}=\max_j |\ell(e_j)|/\|e_j\|$. Let $\lambda_N$ be the least value of this norm on $\mathcal D\setminus\{0\}$, attained because $\mathcal D$ is a full lattice. Then

$$
\frac{c^{1-2/N}}{3R_{abc}}\le\lambda_N\le\frac{\max(a,b)}{R_{abc}}.
$$

To prove the lower bound, use the weighted coordinate $\ell^1$ norm $\|\sum_j x_je_j\|_1=\sum_j|x_j|\|e_j\|$. Here $M$ is again a similarity of ratio $r$ because it permutes the weighted basis. Put $R=\max(1,r)$. Since $Q(M)^{-1}=(1-M+M^2)/(c/a)$, its operator norm for this $\ell^1$ norm is at most $3R^2/(c/a)$. Each basis vector $h_{jk}e_j$ of $\mathcal A_N^{-k}$ has length at most $a^{-k/N}\operatorname{rad}(ab)$. Hence each basis column of $\Lambda_Q$ has $\ell^1$ norm at most $3\operatorname{rad}(ab)c^{-k/N}$, using $R^N\le c/a$ and $N-k=2$. A nonzero $\ell\in\mathcal D$ pairs with some basis column by an absolute value at least $1/\eta$. Since $|\ell(v)|\le\|\ell\|_{\infty,*}\|v\|_1$, the lower bound follows.

For the upper bound, one of the dual basis covectors, scaled by $1/\eta$, is $\ell=e_{N-1}^*Q(M)/(\eta h_{N-1,k})$. The weight formula for the last basis vector, with $j-k=1$, gives

$$
h_{N-1,k}\|e_{N-1}\|
=a^{-1+2/N}\prod_{p\mid ab}p^{\{-v_p(ab)/N\}}
\ge a^{-1}r^{-1}\operatorname{rad}(ab).
$$

Here $\{-v/N\}\ge1-v/N$ for positive integers $v$. For any source index $j$, at most one term $M^i$ with $0\le i\le N-2$ contributes to the last row, because the possible shifts are distinct modulo $N$. The similarity identity shows its contribution to $|\ell(e_j)|/\|e_j\|$ is at most $a r^{i+1}/R_{abc}$. If $r\le1$ this is at most $a/R_{abc}$, and if $r\ge1$ it is at most $a r^N/R_{abc}=b/R_{abc}$. This proves the upper bound.

For the rational target at parameter $n$, put $d=(n+1)/(n+2)$, $N=6n+9$, and $K_n=T_3(12n+90)$. A uniform upper bound $\lambda_N\le(K_n^d/3)c^{1/(2(n+2))}$ would yield

$$
R_{abc}\ge K_n^{-d}c^{1-2/N-1/(2(n+2))}\ge K_n^{-d}c^d,
$$

since $2/N\le1/(2(n+2))$. Raising to the power $1/d$ gives the exact rational target $c\le K_n R_{abc}^{1+1/(n+1)}$. The unconditional bounds place the dual minimum in an interval with endpoint ratio at most $3c^{2/N}$. Obtaining the stated conditional upper bound would require a further height input. The lattice minimum already carries the factor $c^{1-2/N}/R_{abc}$.

## Finite checks

The accompanying [`check_cyclic.py`](check_cyclic.py) uses Python’s standard library. Its finite checks include quotient sizes and ranks at ramified cyclotomic primes, rational factor degrees and coefficient norms, signed residual determinants with $\gcd(m,N)>1$, primitive contacts, the quadratic input formulas, and the weighted dual row. Run it with `python3 check_cyclic.py`.
