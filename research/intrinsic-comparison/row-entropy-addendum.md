# A2-R19: fixed cutoffs and product fibres

**Scope and attribution.** [Artuskg's contribution #57](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6deaeaf9a1655b923f0ba33370a0180f9d9059f5/research/intrinsic-comparison/serious-row-entropy.md) adapts his [Serious Integers theorem (J), including the local test and the prefix argument](https://github.com/artuskg/serious-integers-public/blob/e0f784767c6e51ad5a09518d9b71bd225f0f069a/attacks/wave-24/affine_cube_entropy.txt), CC BY 4.0. We retain that coupling and stopping theorem, with the following changes to its parameters and allowable arithmetic inputs. The sparse-support condition is a hypothesis, not a conclusion of a size threshold. The supplementary product-fibre bound below does not use this hypothesis. Neither result proves the general Row 19 problem. Paper proof.

## 1. Conditional row entropy at fixed cutoffs

Let $F$ be any number field. Let $x(e)=z+\sum_{i=1}^r u_i e_i$ map $\{0,1\}^r$ injectively into $F^\times$, and use independent fair bits. Put $A=\operatorname{im}x$, $\nu_v=\min_{a\in A}v(a)$, with integer-normalized valuations, and assume $r\ge 2^{88}$. At any finite set of finite places, **including places over two**, choose positive integer cutoffs $c_v$ such that at most six $i$ satisfy $v(u_i)-\nu_v<c_v$. Set $c_v=0$ at other places. Record as $Z$ the vector of all $(v(x)-\nu_v-c_v)_+$ and the following archimedean data for every embedding: $b=\lfloor\log_2|\sigma x|\rfloor$ and the half-open side-$1/2$ square containing $2^{-b}\sigma x$ in $[-2,2)^2$. Thus a zero cutoff records the *entire* valuation up to its fixed offset. The cutoff and label never change during further conditioning.

For every fixed coordinate subset and every assignment to it,
$$
H(e\mid Z,e_U=\varepsilon)\le (.2846+1/24576)r .
$$
Entropies are in bits. There is no degree threshold, and the cutoffs need not be quantiles. The assertion includes the original popular cutoffs at large primes if their last supports satisfy the stated condition, leaving the smaller places as zero-cutoff entries.

**Separation.** Normalize $x$ locally by a uniformizer to the power $-\nu_v$. All increments are integral by subtraction of two rows. At depth $j\le c_v$ let $g_j$ be the normalized residue modulo $\mathfrak p_v^j$, $f_j=1_{g_j=0}$. For unequal rows with the same label, $|\sigma(x-y)|<|\sigma x|$ at every embedding. For a common positive tail, both valuations agree above the cutoff and all levels contribute $1-1=0$. For a common zero tail, the number of agreements through $c_v$ is at most $v(x-y)-\nu_v$, and the number of hits is $v(x)-\nu_v$. At a zero cutoff the valuations agree. The principal-ideal norm formula therefore gives
$$
\sum_{v,j}\log_2 N\mathfrak p_v\,(1_{g_j(x)=g_j(y)}-f_j(x))<0.
$$
This remains true after dropping constant levels, whose contributions are nonnegative. It uses no lower bound on the probability of hitting a level.

**Local test.** Use artuskg's coupling (A) with $t=991/20000$ in place of $1/20$. Its noise $1/2-\sqrt{t(1-t)}$ is less than $p_0=.283$, since $t(1-t)>(217/1000)^2$. The collision lower bound at $p_0$ in (F) thus remains valid by his Fourier monotonicity argument. The following extension of its fair hit test justifies using every finite place.

**Finite abelian local bound.** Let $G$ be any finite abelian group, $1\le a\le6$, and $g(b)=w+\sum_{i\le a}v_i b_i$ with each $v_i\ne0$. Let $B$ be uniform on the Boolean cube, and let $D$ have independent Bernoulli-$.283$ coordinates independently of $B$. Then
$$
\Pr[g(B)=g(B\oplus D)]-\max_{x\in G}\Pr[g(B)=x]>1/1250 .
$$
Denote the two probabilities by $C_G$ and $A_G$. If some $v_i$ has order 2, put $H=\langle v_i\rangle$. Its fair bit gives uniform convolution on $H$, so $A_G=A_{G/H}/2$. On the quotient drop all zero increments. Character orthogonality gives
$$
C_G=\frac{1}{|G|}\sum_{\chi\in\widehat G}\prod_i (1-p_0+p_0\operatorname{Re}\chi(v_i)).
$$
The characters trivial on $H$ contribute $C_{G/H}/2$, and the others contribute at least $(1-2p_0)^a/2$. By induction on the number of active bits the quotient gap is nonnegative (zero active bits have $A=C=1$). The asserted gap follows since $(1-2p_0)^6/2>1/1250$.

If there is no order-two increment, apply artuskg's fair hit/collision table (F), with the following checks and changes for small orders. Increments in a common class agree up to sign. Fair flips of input bits permit coherent orientations without changing the maximum point mass or the collision probability.

- For one class of order $\ge7$, no binomial weights wrap. At order 4, 5 or 6, reduce the binomial weights modulo the order: for $a\le6$ the maximum is still $\binom a{\lfloor a/2\rfloor}$. At order 3 the same holds through four bits; at five and six bits the maxima are 11 and 22. In those last cases its exact noise collision is $[1+2(1-3p_0/2)^a]/3$ by the three-point Fourier formula, greater respectively than $11/32+1/1250$ and $22/64+1/1250$.
- For a triple of inequivalent classes, a collision requires a signed relation on all three. Two distinct such relations up to global sign can be made to differ in exactly one sign, forcing an increment of order 2, excluded. For a triple $u,u,v$ with $v\ne\pm u$, the two three-point lists at $0,u,2u$ and at their translates by $v$ intersect at most once: two intersections at $v=\pm2u$ would force $4u=0$, making $v$ order two. Thus the original two-equal and three-inequivalent triple lists still apply.
- The all-equal triple of order 3 has multiplicities $(3,3,2)$ instead of $(3,3,1,1)$. In the five-bit $4+1$ test its top-four sum is still at most 8. For six-bit $5+1$ the other triple consists of two of this order-three class and one inequivalent increment; its exceptional case $v=\pm2u$ cannot occur, since $2u=-u$. The decreasing-list bound is at most $3\cdot2+3\cdot2+2\cdot1=14\le15$. In $4+1+1$ the other triple is inequivalent, so the bound is at most $3\cdot2+3+2=11$. These exhaust uses of the all-equal triple in mixed classes.
- In the six-bit $3+3$ case, if both opposite-role triples are exceptional, $v=\pm2u$ and $u=\pm2v$ with $u,v$ inequivalent up to sign. This forces order 5 (order 3 would give equivalent classes). The decreasing-list bound is then 14 rather than 12. The base collision $B(3,3)\ge13.234/64$ omits disjoint balancing events in which exactly two $u$ bits change in the same direction and one $v$ bit compensates, or the reverse. These add $36(p_0/2)^3(1-p_0)^3>0.037$, more than enough for $14/64+1/1250$. The separate $4+2$ case retains the source's correction.

All other cases follow its proof: distinct pairs have distinct four subset sums; a signed relation with two specified inequivalent classes requires the third to be one of at most two classes; and intersecting the two sorted multiplicity lists bounds any single target. The argument applies after any true prefix; constant levels are deleted instead of applying the positive gap to them.

**Dimension and stopping.** In the diagonal bound (E) project onto weights $\le u r$ with $u=1239/25000$. Here $u-t=1/100000$ and $h_2(u)<.28456$, equivalently the integer inequality $25000^{25000}<2^{7114}1239^{1239}23761^{23761}$. On a class of at least $2^{.2846r}$ words the resulting diagonal mass is at most $2\cdot2^{-r/25000}+5\cdot10^9/r<1/5000$ (Chebyshev for the tail, using variance at most $r/4$). Together with the local mean gap $1/1250$, the source's centered prefix and stopping estimates (I)–(K) apply with class cutoff $.2846r$. Their extra entropy divided by $r$ is bounded by
$$
670000(1+\ln r)\sqrt{2\ln(r+1)/r}<1/24576 .
$$
The left side decreases for $\ln r\ge3$ by logarithmic differentiation, and at $2^{88}$ is below $670000\cdot63\cdot12/2^{44}$. This proves the claimed bound. It controls $H(e\mid Z)$ and does not by itself control $H(Z\mid x(e)c)$.

## 2. A product bound with prescribed valuation variation

Now $r\ge1$ is arbitrary and $d=[F:\mathbf Q]$. Let $S$ be any finite set of prime ideals. Put $M=2(r+1)\log_2(4(r+1))$. Each finite-place valuation $v(x)$ takes at most $M$ values; at each embedding the level-and-square label above takes at most $128M$ values.

Indeed, choose one vector $(1,e)$ at each distinct valuation. These vectors have distinct subset sums: otherwise cancel common indices, apply $x$ as a linear functional, and the term of strictly least valuation in the resulting signed relation cannot cancel. For an embedding choose one vector from each attained dyadic level of a single parity. Each successive magnitude is more than twice the preceding one, so the largest term cannot cancel in a signed relation. A collection of $k$ binary vectors in $r+1$ coordinates with distinct subset sums satisfies $2^k\le(k+1)^{r+1}$. This gives $k\le M$: $\log_2(k+1)/k$ decreases, and $M+1\le (4(r+1))^2$. Both parities and the 64 squares give the claimed count.

For any finite nonempty $C\subset F^\times$, let $V_{S^c}(c)=(v(c))_{v\notin S}$ and take $c$ uniform in $C$, independently of $e$. Write $Y=x(e)c$. Given $Y$, $V_{S^c}(c)$, the inside-$S$ valuations of $x$ and its archimedean labels, the row is unique. Indeed two candidates $x,x'$ have identical valuations at all finite places. If different, $(x-x')/x$ would be a nonzero algebraic integer with absolute value strictly below one at every embedding, impossible by its norm. Hence
$$
H(e\mid Y)\le H(V_{S^c}(c)\mid Y)+|S|\log_2 M+d\log_2(128M).
$$
Since $H(Y)=r+\log_2|C|-H(e\mid Y)$ and $H(Y)\le\log_2|AC|$, this yields a product lower bound without any cutoff, sparse-support or dimension-threshold assumption. For instance, for $C$ in a single coset of the $S$-unit group,
$$
|AC|\ge\frac{|A||C|}{M^{|S|}(128M)^d}.
$$
More generally one may subtract the valuation entropy displayed above. This does not control arbitrary $C$ at large degree or large $|S|$. For unrestricted $C$, part 1 instead gives the conditional estimate $H(e\mid Y)\le H(Z\mid Y)+(.2846+1/24576)r$ when its hypotheses hold: the extra label entropy remains an input.

## 3. Which valuation information is actually needed?

Let $V_A=\{v:\max_A v>\min_A v\}$, a finite set intrinsic to the cube. In part 2 the vector $V_{S^c}(c)$ can always be replaced by its coordinates on $V_A\setminus S$: outside $V_A$ the valuation of $x$ is already known. In particular the elementary multiplicity bound with factor $M^{|S|}(128M)^d$ applies when $S$ is just the set of places whose valuations vary on *both* $A$ and $C$, without any constraint on the primes varying only on $C$.

There is a different bound which need not pay for every place where both valuations vary. For $r\ge 2^{88}$ and $v\in V_A$, put
$$
m_v=\max_A v-\nu_v,\qquad c_v^*=\min\{m_v,\text{seventh smallest of the }v(u_i)-\nu_v\}.
$$
Use $c_v^*=0$ elsewhere and put $T=\{v\in V_A:c_v^*<m_v\}$. This cutoff is admissible (strict inequality defines the support, including ties), and is the largest admissible cutoff up to $m_v$. Only coordinates of $T$ have nonconstant tails. For any $S\subseteq T$, conditioning on $Y$ and the valuations of $c$ on $T\setminus S$ determines the tails outside $S$; each remaining tail takes at most $M$ values. Therefore part 1 gives
$$
H(e\mid Y)\le (.2846+1/24576)r+
 d\log_2(128M)+|S|\log_2 M+
 H\big((v(c))_{v\in T\setminus S}\mid Y\big).
$$
For example, if all elements of $C$ have identical valuations on $T$, one may take $S=\varnothing$: the lower bound is $|A||C|/[2^{(.2846+1/24576)r}(128M)^d]$. There is **no** restriction on $C$ at the other places. If $T$ is empty, the bound is unconditional for that cube and every finite $C$. The denominator-three product alternative follows whenever the exponent and logarithm of the polynomial factor sum to less than $r/3$. For general $C$ the residual valuation entropy on $T$ is not bounded by this argument.

**Signature refinement.** Let $r_1,r_2$ be the real and complex place counts, counting a conjugate pair once. In parts 1–3 one may replace the archimedean squares by the coarser-in-cardinality following label, and the factor $(128M)^d$ by $(4M)^{r_1}(32M)^{r_2}$. At a real place record the dyadic level and sign. At a complex place record the dyadic level, its two half-levels cut at the geometric midpoint, and one of eight half-open angular sectors. Each place has at most $2M$ dyadic levels. At a real place two representatives have positive ratio less than 2. At a complex place their modulus ratio $s$ is less than $\sqrt2$ and their angular separation is less than $\pi/4$, so $s<2\cos\theta$, equivalently $|1-se^{i\theta}|<1$. This gives exactly the strict norm separation used throughout, also at the conjugate embedding.

In the elementary reconstruction bound of part 2 only, all finite valuations of $x$ will be available to the decoder. The norm $|N_{F/\mathbf Q}(x)|$ is then known too. Fix any archimedean place $w_0$. With the other dyadic levels known, the norm formula restricts $\log_2|x|_{w_0}$ to an interval of length at most $(d-d_{w_0})/d_{w_0}$, where $d_{w_0}=1$ (real) or 2 (complex). There are at most $1+\lceil(d-d_{w_0})/d_{w_0}\rceil$ possible integer parts. Hence in that elementary bound one factor $2M$ may be replaced by the smaller of $2M$ and this number. In particular no power of $M$ is needed for units of an imaginary quadratic field or of $\mathbf Q$. One must not use this last saving when conditioning only on truncated valuations without the full norm.
