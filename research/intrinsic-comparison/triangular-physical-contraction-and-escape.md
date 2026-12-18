# Triangular packets under literal contraction, and sharp all-prime rank escape

The [triangular rank packet](gaussian-triangular-rank-packet.md) is not a selector that can be replaced by a scalar half-weight before imposing physical restrictions. We give an exact integral finite parity model where actual unary coordinate restriction and true radix carry both detect the internal selector, although all the displayed tests agree on the uncontracted packet. We also distinguish this model's adapted contractions from a generic Gaussian packet declared transverse to every needed physical subset. Finally a noncommuting shear example saturates the escaping-rank bound, including at every prime and fixed depth.

## 1. An exact finite literal parity model

Take even $n\ge2$ and actual site coordinate vectors indexed by $(a,i)$ and $(b,j)$, where $a,b\in\{0,1\}$ are physical bits and $1\le i,j\le n$ are physical suffix coordinates. Include a two-coordinate private register $w\in\{0,1\}$. The literal old parity is $p=a\oplus b$. For each fixed $(a,i,j)$ the four coordinates indexed by $(p,w)$ form a direct summand. In this summand take the old parity halves $E,O$ as the two $p$-halves, the free target half $G$ to be the graph of the identity between them, and the source mark $X$ to be the literal coordinate half $w=0$ on both parities. This is a supported two-site parity test; the other sites may be appended by tensoring identities.

For fast, use the exact triangular mask $\tau(i,j)=1$ if $i+j<n+1$ or if $i+j=n+1$ and $i\le n/2$. On the odd parity alone exchange $w=0,1$ if $\tau=1$; leave the even parity fixed. The resulting $G_\tau$ is the graph of the private swap if $\tau=1$, otherwise the identity graph. For slow instead take a common independent outside selector of equal copies, applying the odd private swap on all cells of one copy and on none of the other. Both are exact integral conjugacies fixing **every** physical coordinate projector and both literal parity halves, without moving or relabeling the sites.

In each four-coordinate summand the named projection $\pi_{X^\perp}|_{G_\tau}$, with $X^\perp$ the coordinate $w=1$ half (equivalently the quotient by $X$), has unit rank $1+\tau$ over $\mathbb Z$. For $\tau=0$, only the $w=1$ graph vector contributes, giving the primitive diagonal line in $X^\perp$; for $\tau=1$ the two graph vectors project onto the two distinct $w=1$ coordinates. Thus
$$
 \dim(X\cap G_\tau)=1-\tau,\qquad
 \ell_{\mathbb Z/p_0^h}\operatorname{im}(\pi_{X^\perp}|_{G_\tau})=h(1+\tau)
                                                               \tag{1}
$$
for every prime $p_0$ and depth $h\ge1$. All sums with $X$ in this test are primitive, and $G_\tau$ complements both parity halves integrally. Over the entire uncontracted physical grid exactly half the cells are ON in either implementation, so both displayed normalized rank and depth tests agree. This example is finite and exact; it does not assert a Gaussian metric or all unrelated packet incidence tests.

## 2. Genuine unary and carried-parity contractions

Take the actual left site coordinate projector onto $a=0,\ i\le k$ (tensored with the right site and the private register), not a restriction on a hidden copy selector. The relevant graph is adapted to this projection: it pairs the two parity halves only inside a common $(a,i,j)$, so both $P(G_\tau)$ and $G_\tau\cap\operatorname{im}P$ are exactly the native graph on the retained cells. The old source and every phase restrict literally. This is a valid half-flag contraction in its own right, not a recalibration of a covariance.

Fast's ON fraction after contraction is
$$
     f_{n,k}=\frac{kn-k(k+1)/2+\min(k,n/2)}{kn}.
$$
Slow remains $1/2$. For $k=n/2$, the normalized fast ON fraction is $3/4+1/(2n)$, so the absolute gap in the first test of (1), normalized by the **retained** ambient rank, is $1/16+1/(8n)$; the second gap is $h$ times that, for every prime. For $k=1$ the fast ON fraction is 1 and the gap is $1/8$ (depth gap $h/8$). Thus even a physical row whose relative ambient mass tends to zero gives a nonvanishing native restricted comparison. Conversely, a union of complete $(a,i,j)$ summands invariant under simultaneous suffix reversal $(i,j)\mapsto(n+1-i,n+1-j)$ has exactly half fast ON: the reflection switches the two triangular sides and switches the chosen tie half. On these contractions the displayed fast/slow tests still agree at every prime and depth.

There is also a literal *carry* restriction, not a renamed packet tag. Encode the two site labels as $na+i-1$ and $nb+j-1$ modulo $2n$. The carry from the low suffix digits is $c_{\rm car}={\bf1}_{(i-1)+(j-1)\ge n}$, and the high parity of their sum is $q=(a+b+c_{\rm car})\bmod2$. Thus the carry sector is the literal projector
$$
       P_{\rm car}=P_{p=0}P_{q=1}+P_{p=1}P_{q=0}
$$
built from the two distinct marked parity masks. The graph pairs the two parities also for $q$ inside every cell: carry merely reverses which of its graph ports has that label. Every phase fixes both parity projectors. Contracting onto the carry sector retains complete graph summands. On every such cell the fast triangle is OFF (it only uses $i+j\le n+1$), whereas slow is half ON. Hence (1) has normalized rank gap $1/8$ and depth gap $h/8$ on this genuine carry contraction. In the no-carry sector the fast ON fraction is $n/(n+1)$, not the unconditional half. This elementary finite example shows exactly which conditioning invalidates replacing the moving triangle by its global scalar fraction.

## 3. Why this is not a conflicting generic Gaussian contraction theorem

The preceding graph is deliberately adapted to $P$; it is not transversely generic against the **whole** $P$ subspace. In the Gaussian triangular construction, an arbitrary-coordinate-subset control can instead explicitly prescribe minimal intersection of the global free prefix $Y$ with $P$ and with $P^\perp$. In that case a different exact obstruction applies. In a rank-$N$ free integral lattice let $Y$ be a primitive rank-$s$ prefix, and $P$ the rank-$r$ image of a coordinate projector, with $P^\perp$ its coordinate complement. Assume the pair sums with both are primitive and have the minimal-intersection ranks. Then
$$
      \operatorname{rank}(Y\cap P)=(s+r-N)_+,\qquad
      \operatorname{rank}(P(Y))=\min(s,r)
                                                               \tag{2}
$$
and these ranks are exact over every residue field and multiplied by $h$ for the respective primitive depth-$h$ modules. Primitivity of the sums ensures intersection commutes with base reduction; it also ensures that the projected image is primitive in $P$ (identify its quotient via $Y+P^\perp$). For a nonzero proper physical restriction and a half prefix, neither value in (2) is its naively expected native fractional rank $r/2$. More generally the respective defects compared to $br$ for $b=s/N$ are $\min(br,(1-b)(N-r))$ and $\min(b(N-r),(1-b)r)$. A conjugacy commuting with the literal physical projector transports each contraction but cannot change either numerical obstruction. In particular the full arbitrary-subset generic witness is not also an adapted half-flag on all physical restrictions. A new native-flag construction after restriction is a different operation from literal intersection or projection of the old free prefix.

## 4. Escape rank: independent all-prime and fixed-depth check

For an integral automorphism $U$ of a free lattice, let $r=\operatorname{rank}_{\mathbb Q}(U-I)$ and let $Y$ be a primitive flag term. Then $W=Y\cap UY$ is primitive in both $Y$ and $UY$ and has codimension at most $r$ in each. Over any field the dimension theorem with $\ker(U-I)$ gives the ordinary mixed intersection bound $r$, and over $\mathbb F_{p_0}$ the rank of $\overline U-I$ is no larger than $r$ by minors. Primitivity of $W$ follows by intersection of rational subspaces and saturation; using its split inclusion in both flags gives a direct fixed-depth estimate **without** assuming reduction commutes with the entire intersection. For any fixed integral map $F$ (e.g. a named coordinate projection or the quotient by a fixed primitive flag),
$$
 \left|\ell_{p_0,h}\operatorname{im}(F|_{UY})
              -\ell_{p_0,h}\operatorname{im}(F|_Y)\right|\le hr .
                                                               \tag{3}
$$
Indeed the reduced image of $W$ is a common submodule, and each image modulo that submodule is a quotient of at most $r$ cyclic generators of depth $h$. This works all primes simultaneously. For a product of gates, $\operatorname{rank}(U_1\cdots U_m-I)\le\sum_j\operatorname{rank}(U_j-I)$ by telescoping, with no commutativity. If all gates fix one common coordinate complement pointwise, the stronger bound by its codimension applies even to the noncommuting product. These bounds are for named ranks and fixed-depth lengths, not for the summed prime cost.

**Sharp noncommuting witnesses.** Take four independent rank-$r_0$ packets $A,B,C,D$ and possible identity padding to ambient rank $N$. Put $X=Y=A\oplus\{b+D_b:b\in B\}$, with fixed basis identification $B\to D$. These are equal packet marks at the initial configuration, not a mandated common physical projector. Let $U$ be the shear adding $dA$ to $B$ and $V$ the shear adding $eB$ to $C$, where $d,e\ne0$ are integers. Both are integral unipotents of rank-$r_0$ defect; they act inside the same chosen physical cell, so literal physical projectors can remain fixed. They do not commute. The quotient by $X$ is primitively identified with $B\oplus C$ via $D_b\mapsto-b$. In the domain basis $A,\{b+D_b\}$, the projected $VU(Y)$ has block template
$$
       \begin{pmatrix}dI&0\\ edI&eI\end{pmatrix}
       =\begin{pmatrix}I&0\\ eI&I\end{pmatrix}
          \begin{pmatrix}dI&0\\0&eI\end{pmatrix}.              \tag{4}
$$
Hence $VU-I$ has rank $2r_0$ and the mixed intersection drops by $2r_0$ over $\mathbb Q$. At every $p_0$ the rank drop is exactly $\operatorname{rank}_{\mathbb F_{p_0}}(\overline{VU}-I)=r_0({\bf1}_{p_0\nmid d}+{\bf1}_{p_0\nmid e})$. The raw named image has depth length $r_0[(h-v_{p_0}(d))_++(h-v_{p_0}(e))_+]$. If $d=e=1$, the projected image is primitive, and the normalized forms of (3) and of the two-term rank escape bound are simultaneously sharp at every prime/depth. Also the first named flag $A\subset Y$ distinguishes the order: the raw $C$ projection of $VU(A)$ is $ed\,\mathbb Z^{r_0}$, while that of $UV(A)$ is zero. For units this is a primitive rank-$r_0$ arithmetic witness at all primes and depths.

For scaled $d,e$ the raw image and its saturation must not be conflated. The two entries of (4) give total normalized positive Smith cost $r_0(\log|d|+\log|e|)/N$ relative to their saturated image. Taking $r_0=1,\ d=1,\ e=p_N^{N^2}$ with distinct primes $p_N$ gives normalized rational-rank error and every fixed-depth error tending to zero, but normalized summed prime cost $N\log p_N$ unbounded. This is an actual named integral obstruction, not a failure of the all-prime fixed-depth bound: stronger control requires an additional height/torsion budget.

**Exact criterion for simultaneous native section and projection.** For an integral primitive prefix $Y$ with respect to a coordinate decomposition $L=P\oplus P^\perp$, suppose both $Y\cap P$ and $P(Y)$ are required to have the same native rank $b\operatorname{rank}P$ (when integral). Since $Y\cap P\subset P(Y)$ and $Y\cap P$ is saturated inside $P$, equality of these ranks already gives integral equality $P(Y)=Y\cap P$. Equivalently the prefix splits as $(Y\cap P)\oplus(Y\cap P^\perp)$, with the prescribed rank in the first component. The converse is immediate, and the split is exact at all primes. Thus a simultaneous section/projection interpretation is not merely a dimension compression of a generic free flag: it forces the flag to be adapted to that literal projector. Also, changing a generic-minimum prefix by a small rank-perturbation gate cannot achieve this adaptation across a positive-density physical block: the necessary increase in $\dim(Y\cap P)$ is $\min(br,(1-b)(N-r))$, which lower-bounds the rational rank of the required perturbation by the mixed intersection estimate. This finite lower bound is independent of any choice of the triangular fast selector.

[Exact checker](../../computations/check_triangular_physical_contraction_and_escape.py).
