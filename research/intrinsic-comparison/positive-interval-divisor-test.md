# Positive interval tests recover the width and sign of a divisor

**AP-005.4 · F0.8.** We prove an analytic criterion for Dedekind ERH and Artin holomorphy together. It uses just one list of intervals with fixed length, globally separated starts and one label per interval. Every interval has the same normalized height. It suffices to bound the maximum excess at an arbitrarily sparse sequence of window lengths. In fact its exponential rate is exactly the largest horizontal displacement of the divisor. A negative multiplicity on the central line, in the absence of off-line support, gives quadratic growth.

The analytic result below uses classical continuation and functional equations in the Artin application. It assumes neither ERH nor Artin holomorphy. Section 8 gives the arithmetic input from filtered jets, with its precise external dependencies.

**Background.** [Chapter 43](../../manuscript/43-asymptotic-spectral-sign.md) treats arbitrary signed smooth tests. [Chapter 61](../../manuscript/61-prime-sum-landau-transfer.md) treats a one-sided prime remainder. Glazer's [fixed length boxes](https://github.com/elliotglazer/peano-proofs/blob/e945f985cb5703a533e0c36dc94038e7cdee061b/releases/v1.26.0/artin.tex#L1410-L1448), [averaging](https://github.com/elliotglazer/peano-proofs/blob/e945f985cb5703a533e0c36dc94038e7cdee061b/releases/v1.26.0/artin.tex#L1734-L1790) and [frequency argument](https://github.com/elliotglazer/peano-proofs/blob/e945f985cb5703a533e0c36dc94038e7cdee061b/releases/v1.26.0/artin.tex#L1816-L1899) are important precedents. His sign proof uses prior holomorphy of the logarithmic derivatives to the right of the line after removal of the main pole. [The earlier project transfer](labelled-frobenius-and-inertia.md) uses the same hypothesis. We give a direct signed-divisor argument for the restricted **positive** tests, including their exponential lower bound on every sufficiently large window. No nonstandard model or arithmetic formalization is used here.

This result is by the independent Astra researcher; the [original proof revision](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a53c3b62bae76b806b75aa357e9dfbf5f494d508/research/intrinsic-comparison/positive-interval-divisor-test.md) records its provenance.

## 1. A finite statistic

Set $\beta=\log(9/8)$, $h(u)=e^{-u/2}\mathbf1_{[0,\beta)}(u)$ and
$$
 k(t)=\int_{\mathbb R} h(u+t)h(u)\,du,\qquad
 K(z)=\int_{\mathbb R} k(t)e^{zt}\,dt
     =\prod_{\pm}\frac{1-e^{(-1/2\pm z)\beta}}{1/2\mp z}.
$$
The values at removable singularities are understood by continuity. In $|\Re z|<1/2$ the function $K$ never vanishes. It is positive on the imaginary axis and is $O((1+|\Im z|)^{-2})$ on each fixed vertical strip.

Let $G$ be a finite group of order $d$. For each prime power $p^j$, $j\ge1$, let $b_{p,j}$ be a conjugation-invariant probability on $G$. One may omit a fixed finite set of primes. The principal example is a Galois field $M/\mathbb Q$ with group $G$ and the uniform distribution on the class of $\operatorname{Frob}_p^j$ at unramified primes. We allow other distributions and no compatibility in $j$ is required.

Take a finite list $0\le t_1<\cdots<t_l\le T$, $g_i\in G$, with
$$
                          t_{i+1}-t_i\ge3\beta .
$$
Define $F_g(y)=\sum_{i:g_i=g}h(y-t_i)$ and set
$$
\begin{aligned}
 P(F)&=\sum_{p,j}\frac{\log p}{p^{j/2}}
   \sum_{c,g} b_{p,j}(c)\int F_{cg}(y)F_g(y-j\log p)\,dy,\\
 Q(F)&=\frac1d\left(\sum_g\int e^{y/2}F_g(y)\,dy\right)
               \left(\sum_g\int e^{-y/2}F_g(y)\,dy\right).
\end{aligned}
$$
In the original height coordinates $e^{y/2}F_g(y)$ the height of interval $i$ is $e^{t_i/2}$. These are the only heights in the test. Write $B(T)$ for the supremum of $P-Q$, including the empty list.

We also use finite grids. Put $T_N=2N\log2$, $N\ge1$, and take only
$$
                t_i=2\log q_i,\qquad
                q_i\in[1,2^N]\cap 2^{-3N}\mathbb Z .
$$
Call the maximum $B_N$. The spacing test is $(q_{i+1}/q_i)^2\ge(9/8)^3$. The prime cutoff is $(9/8)2^{2N}$. The summand of $P$ for $i<l'$ and $p^j$ is
$$
 (\log p)b_{p,j}(g_{l'}g_i^{-1})\,q_iq_{l'}
 \left(\frac1{\max(p^j q_i^2,q_{l'}^2)}
             -\frac{8/9}{\min(p^j q_i^2,q_{l'}^2)}\right)_+ .        \tag{1}
$$
This follows by integrating $e^{-y}$ on the overlap. Also
$Q=\beta(1-e^{-\beta})(\sum q_i)(\sum q_i^{-1})/d$.
Thus with rational probabilities, comparisons to rational linear combinations of logarithms of positive rationals are **integer comparisons** after clearing denominators and exponentiating. No zero ordinate or evaluation of a complex function enters the test. No efficiency claim is made for exhausting the lists.

## 2. Analytic hypotheses and theorem

Write $r_\chi=\chi(1)$ for irreducible characters and put
$$
     a_\chi(p,j)=\sum_c b_{p,j}(c)\chi(c),\quad
     S_\chi(r)=\sum_{p,j}\frac{\log p}{p^{j/2}}a_\chi(p,j) k(r-j\log p).
$$
Suppose the following smoothed explicit formula holds for $r\ge0$, with a fixed $\eta>0$.
$$
 S_\chi(r)=\mathbf1_{\chi=1} K(1/2)e^{r/2}
       -\sum_{\lambda} m_\chi(\lambda)K(\lambda)e^{\lambda r}
       +O(e^{-\eta r}).                                            \tag{2}
$$
The coefficients are real and the divisor is supported in $|\Re\lambda|<1/2$, with like terms combined. Assume there are only finitely many points of its support at bounded imaginary height, including near the two strip boundaries. This holds in the Artin application by the stated Hecke zero counts. Require
$$
 \sum_\lambda |m_\chi(\lambda)K(\lambda)|<\infty,\qquad
 m_{\bar\chi}(\bar\lambda)=m_\chi(\lambda)=m_\chi(-\bar\lambda).
$$
The trivial divisor has no real point. These hypotheses include positive scalar multiples of signed divisors. See Section 6 for the classical Artin verification.

**Theorem.** Let $\theta=\sup(\{0\}\cup\{\Re\lambda:m_\chi(\lambda)\ne0\})$. Then
$$
 \lim_{T\to\infty}\frac{\log(1+B(T))}{T}
     =\lim_{N\to\infty}\frac{\log(1+B_N)}{T_N}=\theta .               \tag{3}
$$
If $\theta=0$ and some coefficient is negative, $B(T)\asymp T^2$ and $B_N\asymp T_N^2$. If all the divisors are nonnegative on the imaginary axis and supported there, the excess of each individual list is at most $C l$.

In particular, for a Galois extension $M/\mathbb Q$, the following statements are equivalent.

1. For all irreducible representations of $G$, the nontrivial ones have entire Artin functions, and all nontrivial zeros of the functions, including that for the trivial representation, lie on the critical line.
2. There are arbitrarily large integers $N$ for which **every** grid list satisfies
$$
                            P-Q\le N\lceil\sqrt N\rceil\log 2 .         \tag{4}
$$
3. The lower limit of $B_N/N^2$ is zero.

By induction of characters and passage to normal closures, imposing this on all Galois fields over $\mathbb Q$ gives the corresponding assertions over all number fields. In particular it gives Dedekind ERH. For clarity, assertion 1 concerns the open strip for zeros. For these functions the boundary and the exterior follow from the classical continuation and functional equations as explained below.

## 3. Upper bounds and realization by positive intervals

By character orthogonality,
$b_{p,j}(c)=d^{-1}\sum_\chi a_\chi(p,j)\overline{\chi(c)}$.
In $P$ only pairs of starts in increasing order contribute, since $\log2>\beta$. At separation $r=t_j-t_i>0$ the leading term of (2) cancels the increasing exponential of the corresponding pair in $Q$. The other exponential decreases as $e^{-r/2}$. Summing these errors and the diagonal of $Q$ costs $O(l)$ by spacing. We obtain
$$
 P-Q=-\frac1d\Re\sum_{\chi,\lambda}m_\chi(\lambda)K(\lambda)
   \sum_{i<j}\overline{\chi(g_jg_i^{-1})}\,e^{\lambda(t_j-t_i)}
        +O(l).                                                     \tag{5}
$$
This gives $O((1+T)^2 e^{\theta T})$ for the absolute excess. If $\lambda=i\gamma$, the matrix of the inner kernel is positive semidefinite. Indeed it is the Gram matrix of $e^{i\gamma t_j}\overline{\pi_\chi(g_j)}$ for a unitary representation and the Hilbert–Schmidt inner product, up to the convention on argument order. Thus the real part of the sum over $i<j$ is at least $-lr_\chi/2$. This gives the claimed linear upper bound for nonnegative divisors on the line.

For the converse, allow temporary real functions $0\le u_g(t)\le2$ supported on $[0,T]$. Write $F=h*u$ componentwise. There is a constant $\alpha>0$ depending only on the group and the fixed interval such that
$$
                   B(T)\ \ge\ \alpha^2(P(F)-Q(F))-O(1+T).            \tag{6}
$$
The same inequality holds for $B_N$ at $T=T_N$. In particular the bounded functions on the right can vary with $T$.

To prove this choose a cell length $a>\beta$ with $4a+\beta<\log2$, for example $17\beta/16$. Place independent fair bits on cells of length $a$ and their three predecessors. Retain a cell if its bit is one and its three preceding bits zero. Choose a uniform start $s$ independently in each cell. At a retained start in $[0,T]$ choose **one** label $g$ with probability $u_g(s)/(2d)$, using any remaining probability for no interval. The resulting list has gaps at least $3a$ and expected function $\alpha F$ with $\alpha=1/(32ad)$. Two values at distance at least $\log2$ depend on disjoint random data. Indeed a shared bit would place two candidate starts at distance at most $4a$, and each contributes on a length $\beta$. Consequently the expectation of the prime term is exactly $\alpha^2 P(F)$. In the product term the discrepancy is supported on $|y-y'|\le4a+\beta$, where the kernel is bounded. Its size is $O(1+T)$ since at most one interval contributes at either time. This proves (6).

To pass to the grid round $e^{s/2}$ to its nearest allowed value. The starts change by $O(2^{-3N})$, so the strict spacing margin survives for large $N$. The function $k$ is Lipschitz. The sum of $\log p/p^{j/2}$ up to the cutoff is $O((1+N)2^N)$ by comparison with the sum over all integers. The error in $P$ is therefore $O((1+N)^3 2^{-2N})$ by counting pairs, and the same bound covers $Q$. This proves the grid version and also shows that independent continuous weights are dispensable.

## 4. A single character and the central sign

For complex $b$ supported on $[0,T]$ define
$$
 R_\chi(b)= -\sum_\lambda m_\chi(\lambda)K(\lambda)
       \int_{0\le s<t\le T} b(t)\overline{b(s)}e^{\lambda(t-s)}\,ds\,dt.
$$
Take $0\le f\le1$ supported in this interval and $|b|\le f$. For $\xi=1,i,-1,-i$ put
$$
       u_g^\xi(t)=f(t)+\Re\big(\xi\,b(t)\chi(g)/r_\chi\big).
$$
These are nonnegative and at most two. Apply (6) and average the right side over the four phases. The result is
$$
 B(T)\ \ge\ \alpha^2\left(d\Re R_1(f)
                     +\frac{d}{2r_\chi^3}\Re R_\chi(b)\right)-O(1+T). \tag{7}
$$
Here and below the same lower bounds hold on the finite grids. Indeed (5) for densities has the ordered sum replaced by an ordered integral, with an $O(1+T)$ remainder by exponential decay. Products of the linear terms in the two real parts give half the real part of the product with the earlier factor conjugated. The character identity
$$
       \sum_g\chi(cg)\overline{\chi(g)}=(d/r_\chi)\chi(c)
$$
then gives (7), also for a real or trivial character. The main terms have already canceled before the averaging.

Suppose $\theta=0$ and $m_\chi(i\gamma)<0$. Take $f=1$ on $[0,T]$, $b(t)=e^{-i\gamma t}f(t)$. The ordered integral divided by $T^2$ tends to $1/2$ at the chosen frequency and zero at all others, with absolute value at most $1/2$. Absolute summability gives
$$
 T^{-2}\Re R_\chi(b)\longrightarrow-\tfrac12 m_\chi(i\gamma)K(i\gamma)>0.
$$
The corresponding limit of $T^{-2}\Re R_1(f)$ is zero by the hypothesis at zero. This proves the quadratic lower bound, including the case $\gamma=0$ on a nontrivial character.

## 5. Exponential growth on every large window

Choose a point $\lambda_*=b_*+i\gamma$ with $b_*>0$ of nonzero coefficient for some $\chi$. Keep the rightmost such point of this character at that ordinate, which exists by local finiteness. We prove a lower rate at least $b_*$. The argument uses two separated nonnegative functions, one near each end of the window.

Fix $\kappa>0$ arbitrarily small with $\kappa<1/4$ and $\kappa<b_*(1-2\kappa)$. Put $N'=\lfloor\kappa T\rfloor$. We construct a compactly supported probability density $v$ depending on $T$, with transform $A(w)=\int e^{wt}v(t)\,dt$.

* For any $w$ with nonzero imaginary part there is a positive probability measure on two points whose transform vanishes at $w$. Use $0$ and $l_w=\pi/|\Im w|$, with mass $e^{l_w\Re w}/(1+e^{l_w\Re w})$ at zero.
* Choose a large constant $R$ to be specified. Convolve such measures for all points of the trivial divisor with $|\Im\lambda|\le R$, using $w=\lambda$. There are finitely many and none is real. Also include the points of the chosen character with $0<|\Im\lambda-\gamma|\le R$, using $w=\lambda-i\gamma$. Let $C$ bound the absolute support of this fixed convolution.
* Convolve with $N'$ copies of uniform probability on $[-1,1]$. For large $T$ the result $v$ is a density bounded by $1/2$ and supported on $[-D,D]$, $D=N'+C$. For $|\Re w|\le1/2$ and $|\Im w|>R$ one has
$$
          |A(w)A(-w)|\le e^C\big(\cosh(1/2)/R\big)^{2N'}
$$
by the factor $\sinh(w)/w$. Choose $R$ so large, in terms of $\kappa$, that this bound times $e^{T/2}$ is $O(e^{-T})$. The constant $C$ may depend on that choice, and is fixed before $T$ grows.

For real $w$ the product $A(w)A(-w)$ is at least one and nondecreasing in $|w|$. This follows by representing it as the expectation of $\cosh(w(X-Y))$ for independent draws from $v$.

Take centers $c_1=D,c_2=T-D$ and distance $L=T-2D$. The translates $v_j(t)=v(t-c_j)$ have disjoint supports for large $T$. Set
$$
  f=v_1+v_2,\qquad
  b(t)=v_1(t)e^{-i\gamma(t-c_1)}
            +\zeta\,v_2(t)e^{-i\gamma(t-c_2)},\qquad |\zeta|=1 .
$$
Terms in (7) coming from within either individual support are $O(e^D)$ by mass one and absolute summability. For the cross term of $R_\chi(b)$ the contribution of a point $\lambda$ is exactly
$$
       -\zeta\,m_\chi(\lambda)K(\lambda)e^{\lambda L}
                       A(\lambda-i\gamma)A(-\lambda+i\gamma).          \tag{8}
$$
In the cross term of $R_1(f)$ omit the modulation and $\zeta$. The whole latter cross term is $O(e^{-T})$ by construction. In (8) the same bound holds in sum for the points of ordinate different from $\gamma$.

Choose $\zeta$ to make the selected term real positive. Its size is at least $|m_\chi(\lambda_*)K(\lambda_*)|e^{b_*L}$. At the same ordinate among points with nonnegative real part every other term is exponentially smaller relative to the selected one, by monotonicity of the real transform product and the strict gap on this finite list. For a negative real part $-a$ the bound is a constant times $e^{-a(L-2D)}$, since $v$ is supported on $[-D,D]$. The terms $O(e^D)$ are negligible by the choice of $\kappa$. This proves
$$
       \liminf_{T\to\infty} T^{-1}\log(1+B(T))\ge b_*(1-2\kappa).
$$
The proof works at every sufficiently large $T$, without a recurrence assumption on the phase of a zero. Let $\kappa$ decrease to zero and take the supremum over points. Together with (5) this proves (3). The proof does not require the supremum to be attained.

## 6. The Artin application

For a Galois field $M/\mathbb Q$ take its unramified Frobenius distributions as above. Write $L_\chi(s)$ for the full Artin function with arithmetic Frobenius. Use the classical Artin formalism and Brauer induction into one-dimensional characters, and the classical analytic properties of finite-order Hecke functions. In particular we may use the meromorphic continuation and functional equation of each completed Artin function and nonvanishing on $\Re s\ge1$ away from the pole at one of the trivial representation. At one the order of the pole is the dimension of invariants by induction and Frobenius reciprocity. No assertion of holomorphy in the open strip is used.

For precision, take $m_\chi(\lambda)=\operatorname{ord}_{1/2+\lambda}L_\chi$ in the open strip, with a pole counted negatively. Reflection and conjugation give both symmetries in Section 2. The trivial function is $\zeta_{\mathbb Q}$ and has no zero on the open real segment by the alternating series. A fixed finite Brauer decomposition bounds absolute multiplicities by a fixed sum of zero counts for Hecke functions. Each has $O(\log(2+|t|))$ zeros per unit height with constants depending on the fixed functions. This follows for example from Jensen's formula on disks centered at $2+it$, using polynomial strip growth of the finite factors with poles cleared and the Euler lower bound at the center. This proves the required absolute summability.

We give the contour justification of (2) to track the treatment of bad primes. With all primes included, the prime coefficients at a ramified prime are traces of Frobenius powers on the inertia invariants. For the full series integrate
$$
       -\frac{L_\chi'}{L_\chi}(1/2+z)\,K(z)e^{rz}
$$
on the upward line $\Re z=3/2$, with factor $1/(2\pi i)$. The prime term follows by absolute convergence and inversion of the compact triangular kernel. Move to $\Re z=-3/4$. The new vertical integral is $O(e^{-3r/4})$ by the functional equation, Stirling's formula and the absolutely convergent series on the reflected line. The logarithmic derivative on that line grows at most logarithmically. The pole at one of the trivial character contributes exactly the first term of (2). Points of the divisor have the stated signs, and a possible order at zero costs $O(e^{-r/2})$. There are no other exterior contributions in the traversed strip by the archimedean factors $\Gamma_{\mathbb R}(s)$ and $\Gamma_{\mathbb R}(s+1)$.

For the horizontal segments one may take heights in successive unit intervals at distance $\gg1/\log(2+|t|)$ from the ordinates of all zeros of the finitely many Hecke factors within two of the interval. On these segments the logarithmic derivatives are $O(\log^2(2+|t|))$. Indeed the Hadamard expansion of each pole-cleared completion, subtracted at $2+it$, bounds the contribution from ordinates more than one away by a constant times
$\sum_{j\ge1}j^{-2}\log(2+|t|+j)$. The closer terms use the separation just chosen, and Stirling bounds the gamma terms. Thus the horizontal integrals vanish. Removing a finite set of primes changes the result by $O(e^{-r/2})$, since only powers with $|r-j\log p|\le\beta$ occur and the local traces are bounded. This proves (2).

The equivalence now follows from (3), the quadratic alternative and the linear upper bound. In particular no passage from an assumed Dedekind zero theorem to a sign theorem is needed. A single positive interval comparison detects both failures.

## 7. A three-label version for general traces

The same test, with that bounded-height finiteness hypothesis, is applicable to Euler coefficients that do not come from a finite group. Suppose $|\tau(p,j)|\le1$ and the scalar sum with coefficients $\tau(p,j)$ has (2) with no main term, a real signed divisor with the reflection symmetry and the same summability and error bounds. Take $G=\mathbb Z/3$ with $\omega=e^{2\pi i/3}$ and
$$
              b_{p,j}(l)=\frac{1+\Re(\tau(p,j)\omega^{-l})}{3}.
$$
These are probabilities. Their three Fourier coefficients are $1,\tau/2,\bar\tau/2$. Thus the theorem tests the given divisor jointly with the rational zeta divisor. For real $\tau$ one may instead use two labels with probabilities $(1\pm\tau)/2$. For normalized traces of an Euler product of degree $r$, division by $r$ simply divides the divisor weights by $r$.

This construction needs the smoothed explicit formula with correct pole terms. It provides the analytic implication for those traces. Producing the positive interval inequality in a given geometric system is a separate arithmetic problem.

## 8. The arithmetic route from scalar jets

Here we give the input for the **Frobenius** probabilities. This deduction is conditional on OpenAI's [filtered jet volume theorem](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/build/main.tex#L12076-L12134), just for scalar blocks, and its [null profile lemma](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/build/main.tex#L14579-L14600). For $M/\mathbb Q$ Galois let $D_M=\log|\operatorname{disc} M|/d$. Then every list above satisfies
$$
          P-Q\ \le\ \frac{l}{2}\big(\log2+D_M/9\big).               \tag{9}
$$
This is again an integer-comparison bound on the grids. By (3) and the quadratic alternative it gives ERH and Artin holomorphy together.

**Dependencies.** One cannot simply invoke Glazer's entire *Filtered jets* proof to derive ERH, since it invokes the Dedekind zero theorem both for [prime intervals](https://github.com/elliotglazer/peano-proofs/blob/e945f985cb5703a533e0c36dc94038e7cdee061b/releases/v1.26.0/height.tex#L7541-L7581) and for [the cyclotomic zero sum](https://github.com/elliotglazer/peano-proofs/blob/e945f985cb5703a533e0c36dc94038e7cdee061b/releases/v1.26.0/height.tex#L14021-L14034). In the ordinary mathematical setting the December 14 inputs use [classical fixed-field Chebotarev](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026/build/main.tex#L8406-L8448), including in the [short interval choice](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/build/main.tex#L10056-L10086). Their [null profile proof](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/build/main.tex#L14989-L15022) pairs the two different points $\omega$ and $1-\bar\omega$. Their [tail bound](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/build/main.tex#L15038-L15134) uses a classical zero-free region with field fixed. These inputs are precisely why an earlier line theorem is dispensable here. We have not recertified the full filtered-jet comparison or descended this alternative proof to PA or $I\Sigma_1$.

**Reduction.** We spell out how to use the scalar comparison, following Glazer's [order calculation](https://github.com/elliotglazer/peano-proofs/blob/e945f985cb5703a533e0c36dc94038e7cdee061b/releases/v1.26.0/height.tex#L13739-L13805) and [carry construction](https://github.com/elliotglazer/peano-proofs/blob/e945f985cb5703a533e0c36dc94038e7cdee061b/releases/v1.26.0/artin.tex#L1535-L1689) with this interval length. Over a totally imaginary Galois $E$ of degree $e$ use the source's $B,R,A_\Gamma,C,\mathcal W$, with $R$ integrated against $du/u^2$, $B$ against $du/u$. For $k$ initial lines $q_i$ each a sum of $Z$ indicators $d_{il}$, $Z\ge2$ a common power of two, combine disjoint constructions by taking the larger and smaller order at each slot. Retain one and set aside the other. Denote the final line by $F_0$ and all lines set aside by $z_j$.

Use [equal shares $1/Z$ and scalar leading rows](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/build/main.tex#L11933-L11970). Start with independent input axes. At each merge insert their difference as the earlier line in the two-dimensional piece, leaving their common image as later quotient. The filtration on the first is their minimum, that on the second their maximum. Earlier and later pieces of the constituent flags stay on their respective sides. At a given level choose lifts of the active leading units at their highest required levels. These are bases at every lower level by successive passage along the flag. Each difference and quotient operation has determinant of modulus one in the two-active case and the surviving image is a unit in the one-active case. Thus all multiplicity determinants have modulus one and the row norms are at most $2^{k-1}$. With zero flag weights and final Euclidean coordinates, the [scalar volume](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/build/main.tex#L14466-L14473) is exactly the [unordered contact](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/build/main.tex#L7550-L7564). Expand the volume comparison using preservation of the sum of squares at each slot. This gives
$$
\begin{aligned}
 C(F_0)\le{}& B(F_0)R(F_0)/e+D_E R(F_0^2)/2\\
 &+\sum_i\left(Z\sum_l\mathcal W(d_{il})-\mathcal W(q_i)\right)
     +\sum_j\mathcal W(z_j)
     +\sum_i A_\Gamma(q_i)-\sum_j A_\Gamma(z_j)
     +\log(2^k\sqrt k)\sum_i R(q_i).
\end{aligned}
$$

Take $E=M(i,\zeta_\ell)$ for arbitrarily large eligible prime $\ell$, $s=[E:M]$. For each interval $[A,B)=[e^{t_i},e^{t_i+\beta})$ and each lift $g$ of its label, let $S_0$ be its indicator on that one lift. Use the null carry with $U=1/(\ell B)$, $U+V=1/(\ell A)$ and $c$ chosen to give shift $1-1/\ell$ at $g$. For large cutoff $X$ this binary carry $D_X$ contains $S_0$. Outside $S_0$ on $g$ or a complex conjugate label it occurs only above $(\ell-1)A$. Indeed the first two floors jump at $A,B$ on $g$ and at $(\ell-1)A,(\ell-1)B$ on a conjugate, with further jumps delayed by periods $\ell A,\ell B$. The third first jumps at $1/V>\ell A$ since $B<2A$.

At scale $n$ target order $w_i=\lfloor n e^{t_i/2}\rfloor$, using $Z=O(n)$ the least power of two at least all orders and two. Lower $Z S_0$ to $w_i S_0$ in $J$ steps by taking successive minima with $a_jD_X$ for integer $a_j$ decreasing from $a_0=Z$ to $a_J=w_i$ in decrements $\Delta_j\le1+Z/J$. The discarded line is $a_jD_X+\Delta_j S_0$. Each input uses copies of its indicator padded with zeros. First send $X$ to infinity. The input dispersions vanish, and the discarded energies sum to $\mathcal W(S_0)\sum\Delta_j^2$. The separate archimedean error at each step comes only from pairs between $S_0$ and $D_X-S_0$ at the same or conjugate label. It is $O(a_j\Delta_j/\ell)$ by integrating $2/v$ against $du/u\,dv/v$ on $[A,B)\times[(\ell-1)A,\infty)$. Thus the total per lift is $O(Z^2/\ell)$ independently of $J$.

Take the remaining maxima together. Their supports are disjoint, so all these minima vanish. Divide by $sn^2$, let $n$ grow, then $J$ grow, then $\ell$ grow. The linear error disappears with $k$ fixed at the $n$ limit, the discarded energies cost $O_\ell(1/J)$, and the total remaining archimedean error is $O(1/\ell)$. For the profile constant on lifts, the distinct-frequency contacts at unramified primes downstairs give precisely $P$ after division by $s$. Each Frobenius coset has $e_v$ elements canceling the coefficient $1/e_v$. The equal-frequency inertia contacts fixing $M$ supply exactly the relative different term $(D_E-D_M)R(F_0^2)/2$ before normalization, by the different tower formula. See [the descent identity](https://github.com/elliotglazer/peano-proofs/blob/e945f985cb5703a533e0c36dc94038e7cdee061b/releases/v1.26.0/artin.tex#L1652-L1677). All other contacts are nonnegative.

The product term gives $Q$. For $b=e^{-\beta}=8/9$, $m=1-b=1/9$, each normalized interval contributes $m$ to the sum of squares and
$$
 \tfrac12\big[-b\log b-m\log m-(\gamma_{\rm E}+\log(2\pi))m\big]
$$
to the separate archimedean terms. The latter is at most $\tfrac12\log2$. This gives (9). In particular no higher-dimensional stable block or prior zero location enters this deduction from the stated external inputs.
