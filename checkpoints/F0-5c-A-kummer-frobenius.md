# F0.5c-A — Arithmetic Kummer-character comparison and Frobenius gluing

**Status:** exact comparison construction, integral/metric identities and obstructions proved below, subject to independent review. Global positivity (GP/abc) OPEN. Separate from S021. **Base:** PR #3 head 510a8557271c57db041120dbe5fd3d512d21a7b8, [CP-010 Kummer saturation](CP-010-kummer-character-positivity.md). Task [#4](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/4). The concurrently developed [arithmetic differential quotient, Chapter 18](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/09cb7ae659c6ad88d974ffc07d400de20099dd1d/manuscript/18-arithmetic-differential-lattice.md) and [CP-012 prime-dependent jets](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/09cb7ae659c6ad88d974ffc07d400de20099dd1d/checkpoints/CP-012-prime-dependent-jets.md) already develop the Wronskian/quotient approach. The contribution here is its explicit realization as a comparison on the saturated Kummer character orbit, the carry/weight structure of that orbit, and a precise obstruction to the simplest global Frobenius transport. Do not count the Wronskian inequality as a new Diophantine result.

## A1. Setup: actual metrized objects

Let $a,b,c$ be positive, pairwise coprime integers with $a+b=c$, $c>2$. Put $h=\log c$, $R=\operatorname{rad}(abc)$, $r=\log R$, $u=a/c$, $v=b/c$. Fix a prime $\ell\ge5$ and a fixed number field $F\supset\mu_\ell$. Use the finite etale $F$-algebra

$$A=F[x,y]/(x^\ell-u,y^\ell-v),\quad G=\mu_\ell^2,\quad N=\ell^2.$$

No Kummer independence is assumed. The geometric orbit is a $G$-torsor. Let $M$ be the invertible $A$-module of cotangent fibers on the Fermat curve $C_\ell:X^\ell+Y^\ell=Z^\ell$ at that orbit. The rational frame $\theta=dx/(\ell y^{\ell-1})$ generates $M$; it transforms under $G$ by the character $(1,1)$. Write $d=\ell-3$.

For the exact computations we use the fixed plane-adjunction metric $\omega_{C_\ell}\simeq\mathcal O_{C_\ell}(d)$ with the projective maximum norm at all places. The frame $\theta$ corresponds, up to sign, to $Z^d$ (the residue adjunction isomorphism). Thus in the affine chart $Z=1$ its norm is $\max(1,|x|,|y|)^{-d}$. In particular the normalized height of each cotangent fiber is exactly

$$H=(1-3/\ell)h.$$

At every finite place use the integral lattices in each factor of $A$ and in each cotangent fiber for this model metric; over a factor field they are genuine rank-one lattices. At infinity on the $F$-spaces use normalized mean-square orbit norms (the average of the squared norms over all $N$ geometric embeddings). The intrinsic stable-model/Wolpert metric differs from this fixed metric by a uniformly bounded height and local norm change, supported at finitely many finite primes, for fixed $\ell$ and a fixed stable-reduction field: both are fixed adelic metrics on a fixed proper curve (CP-010 K2/K5, and the intrinsic metric chapters). We only claim exact formulas for the plane metric. The qualitative comparison suffices for the subpower target; no explicit uniform stable-metric constant is obtained here.

Finite valuations $v_p$ on the algebraic closure of $\mathbb Q_p$ extend $v_p(p)=1$. For a prime $\mathfrak p$ of $F$ above $p$, put $e_0=e(\mathfrak p/p)$, so $v_{\mathfrak p}=e_0 v_p$ on $F$. For degrees on $F$-lines the integral lattice convention is $\|\pi_{\mathfrak p}\|=1/N\mathfrak p$, with sum divided by $[F:\mathbb Q]$. This is equivalent to using the extension-normalized $p$-adic norms with weights $e_0 f(\mathfrak p/p)/[F:\mathbb Q]$. All archimedean embeddings, including both complex conjugates, are counted. The saturated character lines are

$$E_{ij}=F x^iy^j,\quad M_{ij}=F x^iy^j\theta,\qquad 0\le i,j<\ell,$$

with finite lattice intersections and the indicated trace metrics. Indices on monomials may be any integers, with exponents reduced modulo $\ell$ using the scalar $u,v$ factors. The actual character of $M_{ij}$ is $(i+1,j+1)$.

## A2. A nonzero tuple-dependent arithmetic comparison (proved)

For each prime $p\mid abc$ choose an integer $z_p$ and define, on positive rational numbers,

$$L(n)=\sum_{p\mid abc}\frac{z_p}{p}v_p(n),\qquad D(n)=n L(n).$$

This respects the Leibniz rule but is not assumed to be additive in general. Impose just the one additive equation

$$aL(a)+bL(b)=cL(c),\qquad W=L(a)-L(b)\ne0.$$

This is the arithmetic derivative of Pasten (2022), not an ordinary $F$-derivation. Such an integer vector always exists when $c>2$: take $n=a$ if $a>1$, otherwise $n=b>1$. Choose primes $p\mid n$ and $q\mid c$. Set $A_0=n v_p(n)/p$, $C_0=c v_q(c)/q$, $g=\gcd(A_0,C_0)$, $z_p=C_0/g$, $z_q=A_0/g$, other coordinates zero. The additive identity holds and $W\ne0$, by disjoint supports. This construction is not a small-norm construction.

The additive identity implies

$$L(u)=vW,\qquad L(v)=-uW.$$

Define tangent values on the entire Kummer orbit by

$$\dot x=\frac{x}{\ell}L(u),\qquad
\dot y=\frac{y}{\ell}L(v).$$

They are values of an actual tangent vector at every point: $\ell x^{\ell-1}\dot x+\ell y^{\ell-1}\dot y=uL(u)+vL(v)=0$. This is not a derivation on the finite etale algebra over $F$; the differential is taken in the ambient Fermat curve before evaluation. Nonzero $W$ ensures that the vector never vanishes on the orbit. Under the group action the tangent vectors are equivariant. Contraction of cotangent fibers with these vectors is an $A$-linear isomorphism over the generic field

$$T:M\longrightarrow A,\qquad T(\theta)=\frac{xy}{\ell^2}W.$$

In particular there is an actual nonzero, globally specified comparison for each character:

$$\boxed{T_{ij}:M_{ij}\longrightarrow E_{i+1,j+1},\qquad
x^iy^j\theta\longmapsto \frac{W}{\ell^2}x^{i+1}y^{j+1}.}$$

This construction uses all three members of the arithmetic tuple and a single global vector satisfying their additive relation. It is not a fixed lower-degree family map, so GP3/K6 does not exclude it.

The same construction works for any three rational numbers $l_a,l_b,l_c$ in $R_a^{-1}\mathbb Z,R_b^{-1}\mathbb Z,R_c^{-1}\mathbb Z$, respectively, where $R_n=\operatorname{rad}(n)$, with $a l_a+b l_b=c l_c$ and $W=l_a-l_b\ne0$. Replace $L(u),L(v)$ by $l_a-l_c,l_b-l_c$. This accommodates the prime-dependent jet directions of the concurrent CP-012 without requiring their extension to an honest multiplicative logarithmic function. The following norm analysis uses only these weaker hypotheses.

## A3. The finite-place distortion really is truncated (proved)

At a rational prime $p\mid abc$ write $k=v_p(abc)$, so only one of $a,b,c$ has positive valuation. By the denominator condition, $v_p(W)\ge-1$ at $p\mid ab$, and $v_p(W)\ge0$ at $p\nmid abc$. At $p\mid c$ the equality $aW=c(l_c-l_b)$ gives the stronger bound $v_p(W)\ge k-1$.

Let $\nu_p$ be the valuation of the contraction relative to the integral cotangent and target frames, measured using $v_p(p)=1$. From A1 and A2,

$$\nu_p=v_p(W)-2v_p(\ell)+v_p(xy)-v_p(\theta).$$

Here $v_p(\theta)$ is the metric valuation, not the valuation of a rational function. At $p\mid a$ or $p\mid b$, $v_p(xy)=k/\ell$, $v_p(\theta)=0$. At $p\mid c$, $v_p(xy)=-2k/\ell$, $v_p(\theta)=dk/\ell$. These formulas hold also at $p=\ell$ for the specified plane-adjunction metric. Therefore

$$\boxed{\nu_p\ge k/\ell-1-2v_p(\ell)\quad (p\mid abc),\qquad
\nu_p\ge-2v_p(\ell)\quad (p\nmid abc).}$$

In fact at large depth the contraction is small, not merely integral.

To pass to individual saturated $F$-character lattices, fix $\mathfrak p\mid p$ and let

$$s=\frac{i v_{\mathfrak p}(u)+j v_{\mathfrak p}(v)}{\ell},\quad
s'=\frac{(i+1)v_{\mathfrak p}(u)+(j+1)v_{\mathfrak p}(v)}{\ell},\quad
t=e_0 v_p(\theta).$$

By the intersection calculation K3/K5, the source lattice has generator $\pi^{-\lfloor s+t\rfloor}x^iy^j\theta$ and the target lattice has generator $\pi^{-\lfloor s'\rfloor}x^{i+1}y^{j+1}$. The scalar valuation of $T_{ij}$ between these actual generators is

$$n_{ij,\mathfrak p}=v_{\mathfrak p}(W/\ell^2)+\lfloor s'\rfloor-\lfloor s+t\rfloor
=e_0\nu_p+\{s+t\}-\{s'\}\in\mathbb Z.$$

Since the fractional difference has absolute value less than one, and $e_0 k/\ell>0$ at a bad prime, the integer $n_{ij,\mathfrak p}$ is at least $-e_0(1+2v_p(\ell))$ there. Outside the support $s=t=s'=0$, so $n_{ij,\mathfrak p}\ge-2e_0v_p(\ell)$. Thus **every** comparison $T_{ij}$ satisfies

$$\frac{1}{[F:\mathbb Q]}\sum_{\mathfrak p}\log\|T_{ij}\|_{\mathfrak p}
\le r+2\log\ell.$$

There is no hidden floor-index loss proportional to $k$. This bound is unconditional, includes split etale algebras and wild primes, and is for the actual saturated lattices. With the stable metric one adds a bounded fixed-curve error. It answers the finite-norm portion of the construction problem.

At infinity, each character norm ratio is exactly

$$\|T_{ij}\|_\sigma=(ab/c^2)^{1/\ell}|W|/\ell^2.$$

The ordinary trace norm gives this because $|x|,|y|$ are constant on the complex orbit, and $\|\theta\|=1$. Thus the remaining archimedean cost is precisely the size of the transverse arithmetic derivative $W$, not a lost floor index.

## A4. Averaging the characters gives exact cancellation (proved)

At any finite prime, the multiset of fractional residues $s$ on the $\ell^2$ characters is either entirely zero (if both valuations are multiples of $\ell$), or uniformly distributed on $\{0,1/\ell,\ldots,(\ell-1)/\ell\}$. In the first case $t$ is integral for the plane metric. In the second case $t$ is a multiple of $1/\ell$, and adding $t$ permutes the uniform residues. Adding $(1,1)$ to the monomial label also permutes the characters. Hence

$$\sum_{i,j}\{s+t\}=\sum_{i,j}\{s'\},\qquad
\frac1N\sum_{i,j}n_{ij,\mathfrak p}=e_0\nu_p.$$

This holds at every prime, including $\ell$, for the exact plane metric; it does not assert an integral decomposition at the wild prime. The comparison of full orbit modules also works directly via determinants of the product lattices, without character idempotents. The determinant degree difference is $NH$ by the product formula for the contraction scalar in each etale factor and the equality of all cotangent heights. Equivalently, on the character lines the mean normalized log operator norm sum equals $H$ exactly by the displayed cancellation and K3/K5.

Sum the stronger local inequality in A3, using the archimedean norm and then the cancellation of $\ell$ factors:

$$
\begin{aligned}
H
&\le r-\ell^{-1}\log(abc)+2\log\ell
+\log|W|+\ell^{-1}\log(ab/c^2)-2\log\ell\\
&=r+\log|W|-(3/\ell)h .
\end{aligned}
$$

Since $H=(1-3/\ell)h$, this recovers precisely

$$\boxed{h\le r+\log|W|.}$$

This is the arithmetic Wronskian bound, classical in substance from Pasten's method. Our purpose is the exact compatibility with the actual Kummer character geometry: the potentially bad rounding cancels in the full orbit, and the desired leading coefficient survives.

For the original prime-coefficient construction, $|W|\le \max_p|z_p|\,\log(ab)/(2\log2)$. A bound $\max|z_p|\le c^\delta$ up to a constant for every fixed $\delta>0$ (outside harmless exceptional cases) would imply abc. Pasten studies precisely the missing small-derivatives phenomenon.

For the relaxed three-value lattice one can see the exact remaining obstruction even more sharply. Necessarily $W\in(c/R)\mathbb Z$, by the valuation bounds in A3. Conversely $W=c/R$ is attained: choose $l_a=m/R_a,l_b=n/R_b$ with $mR_b-nR_a=c/R_c$ by Bezout. Set $l_c=(a l_a+b l_b)/c$. The numerator is integral and divisible by $c/R_c$ (at each $p\mid c$ use $aW=c(l_c-l_b)$ or directly $c l_b+aW$). Thus $l_c\in R_c^{-1}\mathbb Z$. The exact minimum of $|W|$ for this relaxed comparison is $c/R$. The independently developed Chapter 18/CP-012 already obtains the corresponding obstruction. The Kummer realization does not improve the minimum, nor does choosing the best character or increasing $\ell$. A uniform subpower bound for this minimum is equivalent to abc.

## A5. A genuine carry cocycle and its Frobenius compatibility (proved)

There is an exact algebraic structure on the low-degree target which a future comparison can exploit. For the monomial label $\chi=(i,j)$, put $f_\chi=\{s_\chi\}$ at a prime. Multiplication of saturated character lines gives a map $E_\chi\otimes E_\eta\to E_{\chi+\eta}$ with local image index exponent

$$C(\chi,\eta)=\lfloor f_\chi+f_\eta\rfloor\in\{0,1\}.$$

This follows by comparing the floor-normalized generators, including the scalar factors $u,v$ from reducing labels. It is an actual lattice inclusion at every finite place and an isometry at infinity. Associativity is the exact cocycle relation $C(\chi,\eta)+C(\chi+\eta,\xi)=C(\eta,\xi)+C(\chi,\eta+\xi)$. All nonzero local indices are supported on the reduced conductor, with no restriction on valuation depth.

For $m\ge1$ the power multiplication $E_\chi^{\otimes m}\to E_{m\chi}$ has index exponent $C_m(\chi)=\lfloor m f_\chi\rfloor$. The power cocycle reads

$$C_{mn}(\chi)=nC_m(\chi)+C_n(m\chi).$$

After dividing by $m$ its index budget is at most $r$. This is compatible with prime-power multiplication and is not the independent-layer gluing of arbitrary maps. It is only a target-algebra cocycle, not an absolute coefficient-Frobenius construction.

One can extend the formula to $L_{n,\chi}=F x^iy^j\theta^n$, $n\in\mathbb Z$, using fraction $\{s_\chi+nt\}$. Multiplication adds the cotangent weight $n$ and has the same carry formula. In particular ratios $M_\chi\otimes M_\eta^\vee\to E_{\chi-\eta}$ are genuine comparisons with local pole of order at most one (the floor of the difference of the two fractions) and archimedean norm one. The degree of each $L_{n,\chi}$ equals $nH$ minus its bounded fractional remainder. Thus every weight-neutral comparison loses the common cotangent slope.

This identifies a structural insufficiency: if all that is used is these weight-preserving/additive multiplication identities, one can shift the common archimedean cotangent metric by a factor $\exp(-T)$, making each weight-$n$ degree larger by $nT$ while leaving all these operator norms, carries and relations unchanged. This is a symmetry of the proposed system of identities, not an allowed change of the intrinsic metric in GP. It shows that those identities alone cannot bound the common slope; an independent geometric norm estimate for a weight-changing operation (such as A2) is needed.

## A6. Transport under powers: exact isometry before enforcing addition (proved)

Allow arbitrary nonzero $u,v$ temporarily on the two-dimensional torus. For $m\ge1$ prime to $\ell$, the map

$$A(u^m,v^m)\longrightarrow A(u,v),\qquad X\mapsto x^m,\quad Y\mapsto y^m$$

is an $F$-algebra isomorphism. Indeed if $mn=1+\ell q$, then $x=X^n u^{-q}$ and similarly for $y$ under this map. It maps integral closures isomorphically and permutes geometric embeddings, so it identifies normalized trace metrics isometrically, also on the corresponding permuted saturated character lines. These isomorphisms compose exactly. If $\ell\mid m$, the map instead has image $F$ and is not full rank. For $\gcd(m,\ell)=1$ this gives genuine global transport, but no degree gain.

On the additive locus $u+v=1$, the torus power map has to be followed by the normalization

$$S_m=u^m+v^m,\qquad u_m=u^m/S_m,\quad v_m=v^m/S_m.$$

For positive rational $u,v$ and $m$ prime to $\ell$, transport of the full Kummer orbit is possible after adjoining $z$ with $z^\ell=S_m$: send $X$ to $x^m/z$, $Y$ to $y^m/z$. On the diagonal-invariant subalgebra (labels with $i+j=0\bmod\ell$), no such extension is necessary: the ratio $x/y$ is raised to the $m$th power, and the corresponding algebras and saturated trace metrics are isomorphic already over $F$. This quotient has underlying rational geometric coordinate $t=x/y$. On that coordinate the only nonzero rational differential eigenvectors of pullback under $t\mapsto t^m$, $m>1$, are multiples of $dt/t$: write $g(t)dt/t$ and compare degrees of the rational functions $g(t^m)$ and $g(t)$. A nonconstant $g$ cannot satisfy $m g(t^m)=\alpha g(t)$ for a scalar $\alpha$. The invariant logarithmic direction alone is therefore not a regular cotangent transfer on the Fermat curve (it has poles at $x=0,y=0$).

## A7. The cost of restoring addition: a linear-height obstruction (proved)

The seemingly natural solution of making the normalized power map an honest Frobenius step on marked arithmetic points introduces new support. The loss is not uniformly sublinear, even for one fixed odd $m>1$, $\gcd(m,\ell)=1$.

Write $c_m=a^m+b^m=cQ_m(a,b)$ with $Q_m(A,B)=(A^m+B^m)/(A+B)$ integral. The new primitive triple $(a^m,b^m,c_m)$ retains every old bad prime. There exist infinitely many new rational primes $p$ and positive triples with $a=1$, $p\le b<3p$, $p\nmid abc$, $v_p(c_m)=1$. To prove this, use $Q_m(1,X)$, a nonconstant integral polynomial with constant 1. Its values have infinitely many prime divisors: if the finite set of such primes had product $P$, the unbounded values $Q_m(1,Pn)$ would all be congruent to 1 modulo each of them, a contradiction. Exclude primes dividing $m$, $\ell$, 2 or the fixed field discriminant. A root $b_0$ modulo $p$ of this polynomial is neither 0 nor $-1$ (the value at $-1$ is $m$), and is simple because $1+X^m$ has simple roots modulo $p$. Among $b_0+p,b_0+2p$ at least one has $v_p(1+b^m)=1$. Choose it. These choices give $h=\log(b+1)\le\log p+\log4$.

Then at every $\mathfrak p\mid p$ of $F$, $S_m=(1+b^m)/(1+b)^m$ has valuation one. The field $F(z)$ with $z^\ell=S_m$ is totally tamely ramified of degree $\ell$ locally, contributing $(1-1/\ell)\log p$ to the normalized different over $F$. The new reduced support at those primes contributes $(1/\ell)\log p$ after this extension. In fact L3, applied to the new support, gives the general lower bound

$$d_{F(z)}+r_{F(z)}(u_m,v_m)-(d_F+r_F(u,v))\ge\log p\ge h-\log4.$$

Here the original and new supports are those of the cross-ratios, not of the fixed auxiliary curve, and $F$ is unramified at the selected $p$. Further field extension cannot remove this combined budget (L3). Thus this specific moving-point Frobenius normalization is not a uniform $o(h)$ overhead. This does not exclude a genuinely new cancellation in a cohomological construction which never charges all the intermediate marked points, or a more sophisticated orbit.

## A8. A single supported derivative cannot be strictly additive along the infinite power orbit (proved)

Return to the multiplicative logarithmic function $L$ of A2, supported only on the primes dividing $abc$. It has $L(n^m)=mL(n)$, exactly as power transport requires. One could try to require it to be additive not just at the initial tuple but on all Frobenius transforms.

**Obstruction.** If the same $L$ is additive on $a^m+b^m=c_m$ for an unbounded set of positive odd $m$ coprime to $c$, then $L(a)=L(b)=L(c)=0$.

For each such $m$, no prime dividing $ab$ divides $c_m$, and for $p\mid c$, the factor $Q_m(a,b)$ is a unit modulo $p$ (its reduction is $m a^{m-1}$, since $b=-a$ and $m$ is odd). Thus $v_p(c_m)=v_p(c)$ and $L(c_m)=L(c)$. Additivity would give

$$m(a^m L(a)+b^m L(b))=(a^m+b^m)L(c).$$

Assume $b>a$, which holds up to interchange when $c>2$. Divide by $m(a^m+b^m)$ and take the limit: $L(b)=0$. The displayed identity then gives $L(c)=\lim m\,a^m L(a)/(a^m+b^m)=0$, whence $L(a)=0$. So the nonzero comparison A2 vanishes. The proof uses no norm hypothesis. A genuine gluing must allow coherent additive defects or extra directions, rather than demanding exact additivity of a single original-support derivative at every transformed tuple.

## A9. What is now constructed, and what remains

A2–A4 solve the existence and finite norm parts of a tuple-dependent weight-changing comparison in the rational four-pointed test, and realize the known arithmetic derivative/prime-dependent jet obstruction in the actual Kummer orbit. A5–A6 give exact low-degree target operations, but A7–A8 rule out straightforward moving-point Frobenius gluing with no new cost. In particular the construction does not yet satisfy the global archimedean norm inequality required by CP-010. The quotient minimum $c/R$ remains exactly the missing scale.

Next steps:
1. Use the divided Taylor jets of concurrent CP-012 as input values in A2, with their actual prime-dependent directions. Construct a global comparison complex with the carry cocycle of A5 and a coherent (nonzero) additive defect, rather than following the normalized marked power orbit of A7.
2. Seek an independently proved norm estimate for the induced *weight-changing* operation, not a weight-neutral ratio or a freely selected derivative. It must imply $\log|W|\le\delta h+C_\delta$ (or an equivalent small normalized determinant) for arbitrary $\delta>0$; merely rephrasing the minimum $c/R$ is circular.
3. Test any proposed cancellation against A7's new-prime family, A8's strict-additivity obstruction, and the exact floor formulas. Only then attempt descent to varying higher-genus curves and effectivity.
4. Keep the S021 capacity route independent for now. None of these identities establishes GP, abc, or spectral positivity.

## Verification and references

Exact finite checks were run locally using Python 3.13.5 standard-library integers and fractions: 978 primitive ordered triples with $1\le a,b\le40$, excluding $(1,1)$; 14,064 prime/auxiliary-prime checks, 1,853,088 character valuation/averaging checks in both valuation conventions, 12,996 power/carry identities, and 244 simple new-ramification examples with $m\in\{3,5,7,9\}$ and primes $p<250$. All passed. See [check_kummer_frobenius.py](../computations/check_kummer_frobenius.py). These are tests of the exact arithmetic identities, not tests of the global conjecture. No Lean verification or independent proof review yet.

H. Pasten, *Arithmetic derivatives through geometry of numbers*, Canadian Mathematical Bulletin 65 (2022), 906–923, DOI https://doi.org/10.4153/S0008439521000990, https://arxiv.org/abs/2106.16165. The public abstract and proof of the Wronskian inequality in the full-text publication were checked; the connection to small derivatives is established prior work, not a priority claim. See also the concurrent repository Chapter 18 and CP-012 for the exact quotient obstruction. Other dependencies are the elementary Kummer and trace calculations of CP-010, the product formula, and L3. All proofs here are written out; no announced target is used as a premise.
