# CP-010 — Global positivity attempt: Kummer–Fermat covers and saturated character slopes

**Track:** F0.5c (with F0.5a–b, F0.6). **Initial audited base:** 6a1f573ae4ec98f0cc028ef67655f1f5ad019108. **Topic fork:** 6f1988e73a9f3b05ebc13a2219580358e7a00b9b. **Main reconciliation:** 7d9b1dfc1c4a00f1ac3fcdef86c5414cfb6c0adc. **Status:** elementary/standard geometric reductions and exact character-saturation calculations proved below, subject to independent review; F0.5c OPEN. No proof of abc. No claim of priority for the elementary arguments. This checkpoint does not modify the main plan or shared status ledger. During this investigation main acquired [CP-006](CP-006-intrinsic-metric.md), [CP-007](CP-007-controlled-descent.md), [CP-008](CP-008-global-cornerstone.md), and CP-009. The K7 obstruction below is a rational special case of the concurrently proved GP3 in Chapter 16 (an elementary Schur-based alternative proof); it is not additional new progress relative to the reconciled main. K2 is also consistent with GP1. The specific Kummer orbit saturation, trace index, and base-specialization formulas K3–K6 are the central contribution here.

[Catalogue and global ranking](CP-010-ranking.md): 500 research routes, individually screened. The selected route S001 is a Kummer–Fermat lift, followed by integral character saturation and an attempted reverse slope comparison. It is chosen because the finite arithmetic part is actually calculable, the cover produces the correct limiting coefficient, and there is a specific comparison to test.

## 1. Notation and target

Let $K$ be a number field, $D_K=[K:\mathbb Q]$, $u,v\in K^\times$, $u+v=1$. At a finite prime $\mathfrak p$ let $v_{\mathfrak p}$ have value group $\mathbb Z$ and write $q_{\mathfrak p}=N\mathfrak p$. Set

$$S_K(u,v)=\{\mathfrak p:(v_{\mathfrak p}(u),v_{\mathfrak p}(v))\ne(0,0)\},\qquad r_K=\frac1{D_K}\sum_{\mathfrak p\in S_K}\log q_{\mathfrak p},\qquad d_K=\frac{\log|\operatorname{disc}K|}{D_K}.$$

At infinity sum over all embeddings, counting both conjugate complex embeddings, and use ordinary absolute values. A finite line lattice $R e_0$ has frame norm $\|e_0\|_{\mathfrak p}=1$ and $\|a e_0\|_{\mathfrak p}=q_{\mathfrak p}^{-v_{\mathfrak p}(a)}$. These finite norms are the ideal-norm convention, not the extension-normalized absolute values used in some earlier chapters. The product formula gives the same normalized degree with the appropriate weights.

The original target is $\widehat{\deg}_{\rm norm}(\bar\psi_P)\le(1+\epsilon)(r_K(C,P)+d_K)+C_{\epsilon,g,n,D}$, for a specified stable-model cotangent metric and a bounded field-degree range. Here $r_K(C,P)$ counts the reduced support of bad marked reduction, not node thickness. For the four-marked line this agrees with the support above (Chapter 8). The metric must be fixed intrinsically; changing it by a bounded amount only affects the constant. The concurrent CP-006 specifies the Wolpert metric and its stable continuity, so on this fixed one-pointed curve the height comparison used here applies to that metric. We require stable-model norms at finite places and a positive continuous metric at infinity on the fixed smooth Fermat curve used below. The proof does not cover arbitrary unbounded singular modifications of that metric.

## 2. K1 — Exact tame conductor/discriminant transport (proved)

For a rational prime $\ell\ge5$ set

$$L=K(\mu_\ell,u^{1/\ell},v^{1/\ell}).$$

This is Galois over $K$ with degree dividing $\ell^2(\ell-1)$. Write $e_{\mathfrak p}$ for its local ramification index and $a_{\mathfrak p}$ for the exponent of the local different in the valuation of $L_{\mathfrak P}$. At $\mathfrak p\nmid\ell$:

$$e_{\mathfrak p}=\begin{cases}
1,&\ell\mid v_{\mathfrak p}(u),\ \ell\mid v_{\mathfrak p}(v),\\
\ell,&\text{otherwise},
\end{cases}
\qquad a_{\mathfrak p}=e_{\mathfrak p}-1.$$

Indeed, after a finite unramified local extension, roots of unity and $\ell$-th roots of all relevant units exist by Hensel's lemma (the reduction of the root polynomial is separable). Thus the extension is contained in an unramified extension followed by adjoining an $\ell$-th root of a uniformizer. A valuation not divisible by $\ell$ forces ramification index divisible by $\ell$. The other case is unramified. The formula for the tame different is standard.

The tower identity for discriminants and the Galois relation $[L:K]=g_{\mathfrak p}e_{\mathfrak p}f_{\mathfrak p}$ give

$$d_L-d_K=\frac1{D_K}\sum_{\mathfrak p}\frac{a_{\mathfrak p}}{e_{\mathfrak p}}\log q_{\mathfrak p}.$$

Similarly the contribution of a prime in $S_K$ to $r_L(u,v)$ is $\log q_{\mathfrak p}/(D_K e_{\mathfrak p})$. Hence away from $\ell$ the contribution to $d_L-d_K+r_L(u,v)$ is exactly the original contribution to $r_K$, regardless of the depth or whether it is divisible by $\ell$.

At primes above $\ell$ we use

$$a_{\mathfrak p}\le e_{\mathfrak p}-1+e_{\mathfrak p}v_{\mathfrak p}(e_{\mathfrak p}).$$

For completeness, pass first to the maximal unramified local subextension; the remaining totally ramified extension of degree $e$ is generated integrally by a uniformizer with Eisenstein minimal polynomial $f(T)=T^e+\sum_{i<e}a_iT^i$. Its different is generated by $f'(\pi_L)$. The nonzero terms of the derivative have valuations distinct modulo $e$ (the term with exponent $i-1$ has that residue). Thus no cancellation increases the minimum valuation; the leading derivative term bounds this minimum above by $e-1+e\,v_{\mathfrak p}(e)$. The unramified part has trivial different. Since $e$ divides $\ell^2(\ell-1)$, $v_{\mathfrak p}(e)\le2v_{\mathfrak p}(\ell)$ at primes over $\ell$. Also $\sum_{\mathfrak p\mid\ell}v_{\mathfrak p}(\ell)\log q_{\mathfrak p}=D_K\log\ell$ and $\sum_{\mathfrak p\mid\ell}\log q_{\mathfrak p}\le D_K\log\ell$.

Consequently, uniformly in $K,u,v$,

$$\boxed{d_L\le d_K+(1-1/\ell)r_K+3\log\ell},\qquad
\boxed{d_L+r_L(u,v)\le d_K+r_K+3\log\ell}.$$

The second estimate follows from the exact tame identity and the wild estimate; at wild primes $a/e+\mathbf 1_{S_K}/e\le1+v_{\mathfrak p}(e)$. The constant 3 is a safe upper bound, not optimized. These statements concern field discriminants, not discriminants of monomial orders.

## 3. K2 — A fixed-curve reduction with sharp limiting coefficient (conditional only at the height step)

The Fermat curve $C_\ell:X^\ell+Y^\ell=Z^\ell$ is smooth projective of genus $(\ell-1)(\ell-2)/2$. For a positive coprime rational triple $a+b=c$, let $u=a/c$, $v=b/c$, $P=[x:y:1]$, $x^\ell=u$, $y^\ell=v$. We may take a fixed number field $F=F_\ell$ containing $\mu_\ell$ over which the unmarked curve admits stable reduction at every finite prime; existence is the stable reduction theorem applied to this fixed curve. Work over $L=F(x,y)$, of degree at most $\ell^2[F:\mathbb Q]$; K1 gives

$$d_L\le (1-1/\ell)\log\operatorname{rad}(abc)+d_F+3\log\ell.$$

Here normalized reduced support decreases under base change, so $r_F(u,v)\le r_{\mathbb Q}(u,v)$. The smooth plane model is good outside $\ell$ and a single mark extends to it by properness. Thus the pointed bad support satisfies $r_L(C_\ell,P)\le\log\ell$. This assertion counts bad reduction of the pointed curve, NOT bad reduction of the map $C_\ell\to\mathbb P^1$.

Adjunction gives $\omega_{C_\ell}\simeq\mathcal O_{C_\ell}(\ell-3)$. For the standard absolute projective height the coordinate-wise power map gives exactly $h([x:y:1])=h([a:b:c])/\ell=(\log c)/\ell$. For one mark the generic cotangent line is $P^*\omega_{C_\ell}$. On a stable unmarked model, the forgetful universal curve identifies the cotangent at the extra mark with the unmarked relative dualizing line pulled back to the original point. Locally at a node $XY=t$, that dualizing line is generated by $dX/X=-dY/Y$; if the mark meets the node, the pointed stabilization inserts a rational bridge, with coordinate $z=X/X(P)$ near the mark. The generator pulls back there to $dz/z$, a unit generator at $z=1$. This is the crepant contraction of a two-pointed rational bridge. The metric from the stable model is therefore the model metric on a fixed line bundle on the fixed proper curve. Height comparison with the adjunction isomorphism gives

$$H:=\widehat{\deg}_{\rm norm}(\bar\psi_P)=(1-3/\ell)\log c+O_{\ell,F}(1).$$

One can also take this equality as the explicitly specified metric convention: use the stable-model dualizing metric at finite places, and any fixed positive continuous metric at infinity. Any other such fixed metrics agreeing outside finitely many places have uniformly bounded height difference on the fixed proper curve. No effective bound for the comparison constant is proved here.

If the cornerstone were known just on these fixed one-pointed Fermat curves, uniformly for the indicated degree bound, it would imply

$$\log c\le (1+\eta)\frac{\ell-1}{\ell-3}\log\operatorname{rad}(abc)+O_{\ell,F,\eta}(1).$$

For a desired $\epsilon>0$, choose a fixed prime $\ell>3+4/\epsilon$ and $0<\eta\le\epsilon/(2+\epsilon)$. Then $(1+\eta)(\ell-1)/(\ell-3)\le1+\epsilon$. This proves the **conditional reduction** to ordinary rational abc. It does not derive the height inequality from the discriminant estimate. The Fermat-cover reduction is classical in substance (compare the Vojta/Elkies approach); the exact transport accounting is written out for our normalization.

## 4. K3 — Saturated Kummer character lines have bounded arithmetic degree (proved)

Now let $F$ be any number field containing $\mu_\ell$, $D=[F:\mathbb Q]$, and $u,v\in F^\times$ with $u+v=1$. It is important not to assume Kummer independence. Work with the rank $N=\ell^2$ finite étale $F$-algebra

$$A=F[x,y]/(x^\ell-u,y^\ell-v),$$

which may be a product of fields. Its geometric points form a torsor under $G=\mu_\ell^2$, acting by $x\mapsto\zeta x$, $y\mapsto\xi y$. For $0\le i,j<\ell$, the character line $E_{ij}=F x^i y^j$ has a finite lattice given by intersection with the integral closure $B$ of $\mathcal O_F$ in $A$. At infinity use the normalized trace Hermitian norm: the square of the norm is the mean of the squared absolute values over the $N$ geometric embeddings. The characters are orthogonal.

Write

$$s_{ij,\mathfrak p}=\frac{i v_{\mathfrak p}(u)+j v_{\mathfrak p}(v)}{\ell},\qquad \{s\}=s-\lfloor s\rfloor.$$

Every extension of the base valuation to a factor of $A$ gives $v(x^iy^j)=s_{ij,\mathfrak p}$ when normalized to restrict to $v_{\mathfrak p}$. Therefore the local integral character lattice over the DVR $R$ with uniformizer $\pi$ is exactly

$$R\,\pi^{-\lfloor s_{ij,\mathfrak p}\rfloor} x^iy^j.$$

This formula for each intersection holds even above $\ell$. At a complex embedding $\sigma$, the normalized trace norm of $x^iy^j$ is $|\sigma u|^{i/\ell}|\sigma v|^{j/\ell}$. Applying the product formula separately to $u$ and $v$ gives the exact degree

$$\boxed{\widehat{\deg}_{\rm norm}(\bar E_{ij})=-\frac1D\sum_{\mathfrak p}\{s_{ij,\mathfrak p}\}\log q_{\mathfrak p}\ \in[-r_F,0].}$$

In fact each fractional part is at most $(\ell-1)/\ell$. This is an unconditional global degree bound in which arbitrarily deep valuations have disappeared. It is for the saturated algebra character lines, NOT for the cotangent line.

There is also a bounded wild defect in assembling the character lines. Let $\Lambda=\bigoplus_{i,j}(E_{ij}\cap B)$. At primes away from $\ell$, $\Lambda=B$ because character idempotents $N^{-1}\sum_{g\in G}\chi(g)^{-1}g$ preserve $B$. At every prime $N B\subseteq\Lambda\subseteq B$ by the same idempotents with denominators cleared. Thus the normalized degree of $B$ differs from the sum of character degrees by a nonnegative lattice-index term at most $2N\log\ell$; after dividing by rank the error is at most $2\log\ell$. Orthogonality ensures that the archimedean determinant norms agree. This bound does not require independence of the Kummer classes.

## 5. K4 — The order-normalization index retains the entire depth (proved)

At a finite prime away from $\ell$, take $v_{\mathfrak p}(u)=k\ge0$, $v_{\mathfrak p}(v)=0$. Over the local DVR $R$, let $A_0=R[x,y]$ in $A$. By K3 its normalization $B_R$ satisfies

$$\operatorname{length}_R(B_R/A_0)=\ell\sum_{i=0}^{\ell-1}\left\lfloor\frac{ik}{\ell}\right\rfloor
=\begin{cases}
\frac{\ell(\ell-1)}2(k-1),&\ell\nmid k,\\
\frac{\ell(\ell-1)}2 k,&\ell\mid k.
\end{cases}$$

The floor sum follows by summing $ik$ and its residues modulo $\ell$: for $\ell\nmid k$ the residues permute $0,\ldots,\ell-1$; otherwise they vanish. This proof includes $k=0$.

Independently the trace Gram matrix of the basis $x^iy^j$ has a single nonzero entry per row: it pairs with the character $(-i,-j)$ modulo $\ell$ and that entry is

$$N u^{(i+i')/\ell}v^{(j+j')/\ell}.$$

Thus its determinant, up to sign, is $\ell^{2\ell^2}u^{\ell(\ell-1)}v^{\ell(\ell-1)}$. Its valuation at the prime in question is $\ell(\ell-1)k$. By the discriminant-index formula the normalized algebra's discriminant valuation is

$$\ell(\ell-1)k-2\operatorname{length}_R(B_R/A_0)
=\begin{cases}\ell(\ell-1),&\ell\nmid k,\\0,&\ell\mid k.\end{cases}$$

This also follows directly from tame inertia in each factor of the étale algebra. For a fixed prime and arbitrarily large $k$, the missing valuation has gone into the index, not vanished. In particular, replacing the discriminant of an actual comparison order by the field discriminant without recording the index is invalid.

## 6. K5 — The cotangent character calculation: exact upper-slope target, but no proof of it

Return to the fixed smooth Fermat curve over $F=F_\ell$ as in K2, with stable model and invariant metrics. A fixed archimedean metric can be averaged over $G$ at bounded cost. The automorphisms extend uniquely to the stable unmarked model; the pointed cotangent identification above makes the finite norms $G$-invariant. Take the algebra $A$ of the fiber of the cover over $u$, and the $A$-line $M$ of cotangent fibers at its geometric points. The rational differential

$$\theta=\frac{dx}{\ell y^{\ell-1}}$$

is nonzero on the affine part of $C_\ell$ (near $y=0$ use $-dy/(\ell x^{\ell-1})$), and generates $M$ over $A$. Under $(\zeta,\xi)$ it has character $(\zeta,\xi)\mapsto\zeta\xi$. Thus $e_{ij}=x^iy^j\theta$ form the one-dimensional character lines $M_{ij}$ over $F$, with shifted characters.

Define $t_{\mathfrak p}$ to be the valuation of $\theta(P)$ relative to the intrinsic integral cotangent lattice, normalized to the base valuation $v_{\mathfrak p}$: in an extension factor this is the usual integral valuation divided by its ramification index. It is the same at every point of the orbit because $G$ acts transitively on geometric points, transforms $\theta$ by a root of unity, and preserves the metric. The analogous invariance holds for the archimedean norm. Equip $M$ with the finite product lattices and normalized mean-square norm at infinity. Exactly as in K3,

$$M_{ij,\mathfrak p}^{\rm int}=R\,\pi^{-\lfloor s_{ij,\mathfrak p}+t_{\mathfrak p}\rfloor}e_{ij},$$

where the superscript means intersection with the product lattice, not a freely assigned metric. Subtract the product formula contributions for $u,v$ and use the extension normalization of the cotangent degree $H$. This yields

$$\boxed{\widehat{\deg}_{\rm norm}(\bar M_{ij})=H-\frac1D\sum_{\mathfrak p}\{s_{ij,\mathfrak p}+t_{\mathfrak p}\}\log q_{\mathfrak p}.}$$

Outside $S_F\cup\{\mathfrak p\mid\ell\}$ the curve has good reduction, the affine point has $x,y$ units, and $\theta$ is an integral frame; both $s$ and $t$ vanish. Therefore every character line satisfies

$$H-r_F-\log\ell\le\widehat{\deg}_{\rm norm}(\bar M_{ij})\le H.$$

For the absolute-shtuka programme this is the useful precise reduction: a nonzero comparison from even ONE of these cotangent character lines to a Kummer algebra character line, with normalized sum of log operator norms at most $\delta H+C_{\ell,F,\delta}$ for arbitrarily small $\delta>0$, would imply $H\le(r_F+\log\ell+C)/(1-\delta)$, using K3 and the degree identity for line maps. By K2, letting the fixed auxiliary prime grow would give abc. For this variant the limiting coefficient is $1/((1-\delta)(1-3/\ell))$.

The inequality on a comparison map is NOT a proved estimate and must not be imposed as an axiom. An arbitrary rational isomorphism already has its log norm sum determined by the two degrees, so optimizing over unconstrained maps is circular (Chapter 3). The proposed source of new information was a reverse slope comparison via the fixed Fermat cover, Frobenius and integral trace. The following calculation shows exactly where this attempted proof fails.

## 7. K6 — Failure of formation of the saturated character lattice to commute with arithmetic specialization (proved obstruction)

Let $f:C_\ell\to\mathbb P^1_\lambda$ be $\lambda=x^\ell$, finite of degree $\ell^2$, branched at $0,1,\infty$. The pushforward $f_*\omega_{C_\ell}$ splits into character line bundles on the base over $F$. For the rational section $e_{ij}=x^iy^j\theta$, its valuations along the three base branches, divided by the respective ramification indices, are

$$w_0=i/\ell,\quad w_1=j/\ell,\quad w_\infty=(\ell-3-i-j)/\ell.$$

At 0 and 1, use $x$ and $y$ as local parameters on the cover. At infinity use $z=Z/X$, $s=Y/X$, where $1+s^\ell=z^\ell$; then $x=1/z$, $y=s/z$ and

$$\theta=-z^{\ell-3}\frac{dz}{\ell s^{\ell-1}},$$

with the final factor an integral nonzero differential in characteristic zero (and over every prime away from $\ell$). The cover is finite flat on the affine charts since the two root equations are monic. At any other base point the frame has valuation zero.

The intersection with the integral pushforward over the base DVR at a branch with parameter $\tau$ is generated by $\tau^{-\lfloor w\rfloor}e_{ij}$. Consequently the character line bundle on the geometric base has degree

$$n_{ij}=\left\lfloor\frac{\ell-3-i-j}{\ell}\right\rfloor\in\{0,-1,-2\}.$$

This is initially encouraging: the ordinary base character bundles all have nonpositive degree, and their fixed continuous metrizations have heights bounded above on the projective base. However, the actual cotangent orbit lattice is the normalization AFTER arithmetic specialization, not the mere evaluation of the pushforward line. At a prime $\mathfrak p\nmid\ell$ where $\tau(u)$ has valuation $k>0$, the evaluated base generator has scalar valuation $-k\lfloor w\rfloor$ relative to $e_{ij}$, whereas saturation permits $-\lfloor kw\rfloor$. The local index is exactly

$$\boxed{\Delta_{ij,\mathfrak p}=\lfloor kw\rfloor-k\lfloor w\rfloor=\lfloor k\{w\}\rfloor.}$$

The same formula follows directly in the tame integral model using the two monic root equations and the displayed local frames, so it is not just a generic characteristic-zero assertion. In addition, the natural archimedean trace norm may degenerate at a branch; it is not automatically a continuous positive metric on the base eigenbundle. Thus neither the ordinary degree nor a freely chosen continuous metric on the base line bounds the specialized saturated degree.

There is no choice of character that makes all three floor defects bounded in $k$. Indeed

$$\{w_0\}+\{w_1\}+\{w_\infty\}=(\ell-3)/\ell-n_{ij}\ge(\ell-3)/\ell>0.$$

At least one fractional weight is at least $(\ell-3)/(3\ell)$. For every fixed tame prime, one can approach the corresponding branch with arbitrary arithmetic depth, e.g. by taking a rational cross-ratio approaching $0,1$ or $\infty$ in that local field. For the $\infty$ branch, positive triples can still be used by choosing a cross-ratio in $(0,1)$ at infinity with arbitrarily negative valuation at the chosen finite prime. The defect can grow even when $\ell$ divides $k$, in which case that extension is unramified.

The analogous calculation for $\omega^{\otimes m}$ replaces $\ell-3$ by $m(\ell-3)$ and gives $\sum \{w_i\}=m(\ell-3)/\ell-n_{ij}^{(m)}$. Whenever the base character line has nonpositive geometric degree, at least one fractional weight is positive. If all fractional weights vanish, its degree is instead $m(\ell-3)/\ell>0$. Thus tensor powers do not circumvent the tradeoff between nonpositive base degree and bounded specialization loss.

### Why the naive trace duality does not repair it

For any fixed monomial frame $x^r y^s\theta$ with $r,s\in\mathbb Z$, the three unrounded weights are $r/\ell$, $s/\ell$, $(\ell-3-r-s)/\ell$. Their sum is positive, so one is positive. The reverse map obtained by dividing by this frame and taking trace to $F$ has an operator norm growing at least like $q_{\mathfrak p}^{\lfloor kw\rfloor}$ at the corresponding branch of depth $k$: apply the map to the integral eigenvector $\pi^{-\lfloor kw\rfloor}x^r y^s\theta$, which maps to $N\pi^{-\lfloor kw\rfloor}$, and $N$ is a unit at a tame prime. Taking a normalized trace instead changes nothing at those primes. This is a genuine failure of the proposed reverse bound, not a failure of trace integrality for the normalized algebra.

The forward evaluation map from a fixed space of holomorphic differentials to the cotangent orbit module has the opposite sign. An integral map with bounded archimedean norm gives a lower bound for the target degree. Passing to its dual also bounds the NEGATIVE cotangent degree above, not the positive degree. A bounded reverse lifting of values would be a new theorem, not a consequence of surjectivity or saturation.

For an explicit illustration of the lifting issue, use the pullback of $\mathcal O_{\mathbb P^1}(1)$, identified with $\mathcal O_{C_\ell}(\ell)$. Its invariant evaluations are generated by $X^\ell,Y^\ell,Z^\ell$, giving $a/c,b/c,1$ in the affine frame over a rational triple. The generated lattice over $\mathbb Z$ is $(1/c)\mathbb Z$ because the triple is primitive. Lifting its generator to integer coefficients requires a Bezout relation $A a+B b+C c=1$; existence of this relation does not bound its coefficients. In particular the integral surjectivity of a basepoint-free evaluation map is not an Archimedean bounded splitting. Using the full coordinate ring or higher pluriform powers similarly requires control of the inverse evaluation rather than its rank.

## 8. K7 — Fixed-algebraic-dual-section obstruction (rational special case of concurrent GP3)

This lemma rules out an entire class of proposed shortcuts, including many fixed-coefficient dual formal leaf constructions. It does NOT rule out arithmetic-dependent maps, genuine global cancellation, or analytic estimates coupling different places.

The stable four-marked projective line has base $\overline M_{0,4}\simeq\mathbb P^1_\lambda$, with distinguished mark $0$ and other marks $1,\lambda,\infty$. Its stable cotangent line $\psi$ is $\mathcal O(1)$. For example, take the product projective line with these four sections and blow up the three collisions over $\lambda=0,1,\infty$. Only the blowup at the distinguished section over 0 changes its relative cotangent; in the chart $t=\lambda z$ near that section, $dt=\lambda\,dz$. Thus the rational frame $dt$ has divisor $[0]$ on the base. This gives the standard model metric away from any fixed exceptional primes.

**Lemma.** For $m\ge1$, no nonzero fixed rational section of $\psi^{-m}$ can have uniformly bounded finite norm for every rational cross-ratio in its domain at every prime outside a fixed finite set. The bound at a fixed prime may be arbitrarily large but must be independent of the cross-ratio. More strongly, a fixed finite menu of such nonzero rational sections cannot provide a choice with those uniform bounds for every cross-ratio in $(0,1)\cap\mathbb Q$.

**Proof.** Each rational section of a line of negative degree has a pole at some closed point. For a rational pole, choose any prime outside a finite exceptional set and approximate that pole arbitrarily closely in the corresponding local field (use the reciprocal chart at infinity). For a nonrational pole, take its irreducible polynomial over $\mathbb Q$, clear denominators, and choose a prime of simple reduction with a root. There are infinitely many such primes: a nonconstant integral polynomial $f$ has infinitely many prime divisors of its nonzero values (Schur's elementary argument: after translating so $f(0)\ne0$, if all prime divisors belonged to a finite set with product $M$, then $f(f(0)Mk)/f(0)$ would be an integer congruent to 1 modulo each of them, yet unbounded as $k$ varies). Exclude primes dividing the discriminant, leading coefficient, denominators, and the prescribed exceptional set. A simple residue root lifts by Hensel to a root in $\mathbb Q_p$. In a local trivialization of the fixed model line, the section has a pole at that root; arbitrarily close rational approximants have norms tending to infinity. Avoid the finitely many points where a section is undefined.

For a finite menu, choose one pole and a distinct such prime for each section, then apply weak approximation on $\mathbb Q$ to choose a rational point simultaneously as close to each pole at its assigned prime as desired, while lying in $(0,1)$ at the real place. Weak approximation here is the elementary Chinese remainder/real approximation statement for finitely many places. Each section then violates its own bound at its assigned prime. This proves both assertions. $\square$

In particular bounds $p^{A_m}$ at bad primes and $1$ at good primes, uniform in the cross-ratio, are impossible for a fixed rational inverse-cotangent coefficient or a fixed finite menu. Ordinary algebraic maps $\psi^m\to\mathcal O$ with such finite bounds are ruled out. An arithmetic construction could vary with the entire tuple and use nonlocal constraints; that is exactly the additional structure required. No assertion is made for infinite-dimensional or arithmetic-dependent formal families.

## 9. Remaining proof obligation and next experiment

The Kummer algebra itself supplies the desired conductor-sensitive slope inequality (K3), and its wild defect is bounded. But the cotangent-twisted algebra character degrees are shifted by the unknown height (K5). K6 gives the precise obstruction to the obvious strategy of using nonpositive base geometric degrees and then specializing: the floor defect grows linearly with thickness. K7 shows why simply replacing the reverse trace by a fixed algebraic dual differential cannot work.

The missing mechanism must actually couple places. Ordinary derivations of a finite étale $F$-algebra into itself over $F$ vanish, so an ordinary Kodaira–Spencer or logarithmic derivative on that algebra cannot supply the reverse map. A promising continuation is to use the project's integral cyclotomic layer gluing to construct a genuinely arithmetic (non-$F$-algebraic) comparison on the saturated character lattices, compatible with the local Frobenius actions and an independently defined archimedean norm. The exact formulas above are stringent unit tests for that construction; mere existence of the comparison is insufficient.

1. Construct an explicit nonlocal comparison on the Kummer character orbit, not an arbitrary frame or map chosen from a finite atlas. First treat $\ell=5$ and the three branch weights.
2. Prove a new norm/slope statement using the actual comparison and the additive relation $x^\ell+y^\ell=1$. The sum of log operator norms in K5 is the quantity to bound; a local-only truncation is impossible by K6–K7.
3. Alternatively (route S021), construct a truly arithmetic nonalgebraic formal leaf whose capacitary tangent has the dual sign. Algebraization criteria can force rigidity once its global norms are established; those criteria do not construct the required leaf. The finite-menu lemma tests proposed coefficients.
4. Only after an independently proved upper-slope bound, return to the general marked-curve comparison and ramified metric descent. Track effectivity, field-degree dependence, and the separate spectral foundations. No promotion of F0.5c is warranted here.

## 10. Verification and references

The arithmetic calculations are proved above. Exact finite sanity checks (not a proof or independent review) were run with Python standard-library integers and fractions: 37,673 cases for primes 3, 5, 7, 11, 13, depths 0 through 100 inclusive and all pairs of characters; 20 trace determinant checks for primes 3, 5, 7, 11 and five pairs of nonzero integers. Reproduction: see [computations/check_kummer_character.py](../computations/check_kummer_character.py).

Background references for context: classical abc-to-Vojta curve reduction via Belyi functions (M. van Frankenhuysen, *The ABC Conjecture Implies Vojta's Height Inequality for Curves*, J. Number Theory 95 (2002), 289–302, https://doi.org/10.1006/jnth.2001.2769); Deligne–Mumford stable reduction and the forgetful universal curve (the standard moduli-of-stable-curves results); local field different of a monogenic extension and tame different formula (Serre, *Local Fields*); Bost, *Algebraic leaves of algebraic foliations over number fields*, Publ. Math. IHES 93 (2001), 161–221, https://doi.org/10.1007/s10240-001-8191-3; Bost and Chambert-Loir, *Analytic curves in algebraic varieties over number fields*, https://arxiv.org/abs/math/0702593. The Bost criteria motivate S021, not an invoked theorem proving any height bound here. The proofs rely on ordinary Kummer theory, the product formula, local different theory, adjunction, stable-model geometry and standard height comparisons, not on any announced absolute-shtuka consequence. No Lean kernel verification or exhaustive literature search was performed.
