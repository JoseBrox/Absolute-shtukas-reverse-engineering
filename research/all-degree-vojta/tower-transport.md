# S07-U — Uniform adaptive Fourier transport for the effective tower comparison

Technical appendix to [S07-T](controlled-towers.md). This is the numerical transport argument required in a model of the proof-search theory, where the saving may be infinitesimal and the tower length, relative degrees, and dimensions of finite matrices may be nonstandard. The arithmetic steps use the finite local statements of IR60/67 on their stated packet inputs, not their final qualitative Diophantine estimates.

**Source pins.** [IR60 §§2–6](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/62-fourier-towers.md), [IR67 §§2–4](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/69-mean-height.md), [IR76 §2](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/78-linear-degree.md#2-paying-for-the-generator-heights-only-once), [IR77-U](../independent/79a-uniform-transport.md), [IR78](../independent/80-single-point.md), [IR79a](../independent/81a-transfer-models.md), [IR79b](../independent/81b-simulation-scales.md). The last-prime algebraic identities and tensor exclusion are conditional on the intermediate December results identified in those sources. The finite local bounds below specify the additional Fourier interface used in S07-T.

## 1. Local transport interface, including its tolerance dependence

Fix the Witt length $s$ and its ordinary packet constants $W_0=\binom{s+2}{3}$, $L_0=4s^2$, small aperture bound $a_0$, $q$, projection, normal forms and sections of IR79a §3. Write $\alpha$ for the interpolation aperture, not the global saving. For each interpolation require

$$
 0<\alpha\le1/4,\qquad
 2W_0\alpha/a_0\le1,\qquad q\alpha\ge2W_0+2,\qquad
 \nu=\lfloor\alpha q\rfloor.                                       \tag{U1}
$$

The last inequality will be imposed by the final choice of $T$. Let $C_s$ denote a sufficiently large standard constant in the finite local estimates, independent of $a_0,\alpha,q$, the number field and relative degree. Constants for a fixed $s$ are supplied in the proof-search theory as specified in S07-T §2. Let

$$
 r_0=1+\frac1{8s},\quad
 \mathcal X_A(L)=
 \{g\in\mathrm{UT}_{s+1}(A):|g_{ij}|_\square\le e^{(j-i)L}\},
$$

where $A$ is the relevant integer ring; these are finite *indexed* uniform masks, before evaluations at the last prime. Use row height as in IR60: positive log maximum row sum at infinity and positive log maximum entry norm at finite places, taking maxima over a family before summing local weights.

The local finite Fourier hypotheses used here are the following IR60/67 constructions with their quantitative estimates.

1. **Ordinary expansion.** In one ring, move $\mathcal X_A(L)$ to $\mathcal X_A(r_0L)$, or reverse, using bounded-length elementary words and ordinary additive Hermite sampling. The number of nodes is at most $C_s\alpha^{-2}$, and for

$$
 L\ge C_s(E_K+\log(2/\alpha)),
 \qquad E_K=1+\log(2[K:\mathbb Q])+\delta_K,
$$

   the leakage is at most $C_s(1+a_0^{-1})\alpha$ and the joint row height at most $C_s qL/\alpha$.
2. **Field change.** For $K'=K(\theta)$, $r=[K':K]\ge2,\theta\ne0$, set $Z'=E_{K'}+r h(\theta)$, where $h$ is the absolute Weil height. If the required power-of-two roots of unity already lie in $K$, there is a move from $\mathcal X_{\mathcal O_K}(L)$ to $\mathcal X_{\mathcal O_{K'}}(r_0L)$, and a reverse move, with the same leakage and row height bounds provided

$$
                  L\ge C_s(Z'+\log(2/\alpha)).                    \tag{U2}
$$

   Multiplicative Hermite sampling uses the least power of two $M\ge 8sr L_0/\alpha^2$, with $M\le C_s r/\alpha^2$. The supplementary additive node counts are at most $C_s\alpha^{-2}$. For quadratic root-of-unity steps before these nodes are available, the additive construction of IR60 §4 has the same bounds, since the degree factor is bounded and the generator has house one. A field change followed by the reverse of one ordinary expansion returns to the *same* scale $L$ in the new ring. Either direction is available, with a nonzero common scalar on each cleared block where needed.
3. **Integral and indexed form.** These are block transports on finite lists with exact equal-fiber refinements (each elementary block uses uniform repetitions). They are integral at every place over a simulation prime larger than the ordinary node counts and different from 2, including at a place where a clearing scalar is a nonunit. For the packet comparison use sufficiently large split certificate primes avoiding finitely many nonzero scalars and denominators, after all finite data are fixed. No requirement of an inverse of a nonunit scalar at the simulation primes is imposed.

We explain why these bounds have the asserted tolerance dependence, identifying the local proof interfaces for independent review. IR67 §§2–3 supplies the small relation $f(\theta)=0,\ f'(\theta)\ne0$, of degree less than $2r$, and the actual coefficientwise trace correction $H_v\in\mathcal O_K[X]$ with

$$
 H_v(\theta+T)\equiv \lambda v\pmod{T^s},
 \quad\deg H_v\le4sr,\quad
 h_\square(\lambda)\ll_s Z',\quad
 h_\square(H_v)\le h_\square(v)+O_s(Z').
$$

For nonintegral generators the multiplier is cleared by the same weighted Minkowski element for all powers of the derivative; the proof and formula are IR67 (4)–(7). The construction is over the actual extension, not an arbitrary abstract basis. On the horizontal curves of IR60 (7), the local jet extension has polynomial degree at most $4sr L_0q$ after residue-class extraction. Reserving $\lceil4sr L_0q/\nu\rceil$ of the $M$ nodes costs $O(\alpha)$ of the list, by $M\ge 8srL_0/\alpha^2$ and (U1). Shrinking the enlarged packets costs

$$
 \left(1+\frac{\alpha+W_0/q}{a_0}\right)^{W_0}-1
 \le C_s\,\alpha/a_0.
$$

The bound follows by the binomial theorem and (U1); the constant depends only on $s$. The cyclic coefficient wrap in IR60 §4 loses at most $1/(2\lceil1/\alpha\rceil+1)\le\alpha$. These are the only packet-dependent leakage factors. In particular the degree factor $4sr$ enters the number of nodes, not the leakage constant. This nonlinear packet lemma, including its Teichmüller carry and full-increment argument, is the precise additional finite local interpolation input of S07-T.

The simultaneous matrices (9)–(11) of IR60 and (8) of IR67, after the common scalar clearing for nonintegral $\theta$, have joint row height

$$
 O_s\big(\nu\log(2M)+M\nu h(\theta)+\delta_{K'}\big).
$$

Since $M\nu\le C_s rq/\alpha$ and $\log M=O_s(\log r+\log(2/\alpha))$, this is $O_s(qL/\alpha)$ under (U2). The denominators of the multiplicative change are powers of the 2-power $M$; the common scaling element makes its diagonal entries integral. In particular increasing the multiplicity $\nu$ does not introduce new bad rational primes in that change.

The remaining steps of IR60 §5 visit at most $s(s+1)/2$ positions in decreasing step, use bounded-length elementary words, the old endpoint offsets, and the final box matching. Each strip loss is bounded by

$$
 C_s\exp\big(C_s(E_{K'}+r h(\theta)+\log(2/\alpha))-c_s L\big)
$$

for a fixed $c_s>0$, before increasing the scale constant in (U2). This is the consequence of its covering-radius estimate (4), the offset bound (12), and the step margins $\eta_w=(s+1-w)/(4s)$. More explicitly the coefficient displacement contains a factor $e^{(w-1)r_0 L-wL}$ for a step-$w$ shift, or $e^{-L/(4s)}$ for a previously visited position; $ (s-1)(r_0-1)<1/8$ protects the final insertion in the smaller auxiliary box. The lattice count adds at most the logarithm of the degree and the covering-radius cost $O(E_{K'})$. All node and coefficient counts enter logarithmically in these strips. Increasing the constant in (U2) makes their sum at most $\alpha$. The additive cardinal-polynomial denominator is a power of an ordinary node factorial, and the row estimate of (14) is $O_s(qL/\alpha)$; it clears the reverse direction as well. This gives (1)–(3) above, including the factor $1+a_0^{-1}$ and no hidden factor in $r$. The same proof with scalar one and one full box is the ordinary expansion. The finite word and matching constructions are those of IR60/67; the nontrivial local packet assertions are retained as intermediate hypotheses, not claimed independently fully verified by this appendix.

For completeness the shared indexing can use the common-refinement argument in IR77-U §4: keep all old and newly independent indices (including each coefficient vector, node, multiplicity, intermediate mask and any label multiplicity); pad bounded words by zero moves, and use one common multiple of the finite stage lengths. At an interface, uniform fibers over the same list admit an exact reindexing after uniform repetition. Unmatched injections are completed to permutations with their stated leakage. Even when evaluations coincide, the symbolic indices are not identified. Common stages before the central transport use the identical choices and index order at every label; reverse copies of those stages use the same fixed maps, with the prescribed left translates. This is enough for simultaneous congruences, since the non-inverse cleared scalars occur in common *integral* matrices. Exact inverse permutations and identity congruences are needed only in the later repairs, where these cleared field-changing blocks are not used.

## 2. Numerical choices and the first common matrix

Work at the rational counterexample of S07-T §5, with a presented field $F$, $E=E_F$, and $\mathcal G=\mathcal G(F;\mathfrak t)$. The interval hypotheses (T7) give, for every fixed standard $c>0$,

$$
 \exp(\exp(U^c))=o(A_+),\qquad \mathcal G A_+^c=o(H).
$$

Take the IR78 saving $\sigma=U^{-2}$, $C,B_0,C_*$ sufficiently large standard integers for its fixed geometric bounds, and

$$
 \rho=\frac{\sigma}{150C},\quad
 \zeta=\frac{\sigma}{B_0},\quad H_{\rm obs}=B_0 H,\qquad
 \gamma_{\rm pkt}=\min(1,10^{-4}/(4C_*)),\quad
 a_0=\tfrac14\min(1,\rho\gamma_{\rm pkt}),\quad
 \beta=a_0/L_0,\quad C_{\rm dim}=(2L_0/a_0)^{W_0},\quad
 \kappa=10000/\beta.
$$

All constants in $a_0^{-1},\beta^{-1},\kappa,\zeta^{-1}=O(U^2)$ are standard, and $C_{\rm dim}=O(U^{2W_0})$. Use

$$
 \begin{gathered}
 R_*=U^{10(W_0+s+2)},\quad B=R_*^{1001},\quad
 K=\lceil e^{B^3}\rceil,\quad Q=\text{least power of two}\ge K^2,\\
 n=Q^2,\quad X=nB,\quad
 q=\lfloor T/(\gamma_{\rm pkt} n)\rfloor .
 \end{gathered}                                                    \tag{U3}
$$

Here $K$ is the IR78 digit parameter, not a number field, and $n$ the channel count. Later take $T\ge H_{\rm obs}$ arbitrarily large, with the required divisibilities. Since $\log X=O(B^3)$ is a fixed power of $U$, the interval gives

$$
 e^{cX}=o(A_+),\qquad \mathcal G e^{cX}=o(H)
                         \quad(c>0\ \hbox{standard}).              \tag{U4}
$$

The second estimate follows by multiplying $e^{cX}/A_+$ and $\mathcal G A_+/H$. Thus $H_{\rm obs}>e^{10000X}$, and the IR78 conditions $1/K=o(\sigma), KE=o(\sigma H)$ hold. The chart cost $H_{\rm ch}=o(H/A_+)$ also satisfies $e^{cX}H_{\rm ch}=o(H)$ for every standard $c$. No estimate of $d^{1/u}$, or of any exponent of $d$, is needed.

Use the actual IR78 target and helper probes, as in IR79b §3. Choose $\lceil e^{901X}\rceil$ distinct simulation primes in

$$
 e^{-400X}H_{\rm obs}\le\log\ell\le e^{-399X}H_{\rm obs}.
$$

The excluded set has total log weight $O(dH)$, hence at most $O(d e^{400X})$ primes in the interval. Its cardinality and the required prime count are negligible relative to the elementary Chebyshev lower bound $\exp(e^{-399X}H_{\rm obs}/2)$, since $\log d\le E\le\mathcal G$ and (U4). The elementary proof in IR79b uses the central binomial coefficient and subtracts the number of integers below the lower endpoint. Choose $b_{\rm sim}=\lfloor e^{-10X}T\rfloor$, so $b_{\rm sim}\le\rho T/2$ for large $T$. By IR78 (4), the helper labels and differences satisfy

$$
 h_\square(z_\ell)\le e^{-390X}H_{\rm obs},\qquad
 h_\square(D_{\ell,i})\le e^{-150X}T H_{\rm obs}.
$$

Indeed $\log K= B^3+o(1)=o(X)$, $E+H_{\rm ch}$ is $o(e^{-cX}H)$ for every standard $c$, and $b_{\rm sim}\log\ell\le T e^{-409X}H_{\rm obs}$. Increase $T$ if necessary for the $O(E+\log r_{\rm row})$ term. The target signed sums have log house at most $3H_{\rm obs}/K$, the helper signed sums at most $e^{-389X}H_{\rm obs}$, with the simultaneous congruences modulo $\ell^s$. The number of tags is below $e^{999X}$; the probe row ratio satisfies $\log(r_{\rm row}/d_c)=O(K\log(2K/\rho))\le n$.

Now keep the **integer exterior alphabets** of IR60 and [V] §4, instead of the growing polynomial alphabets of IR77. For the full integer masks there is a fixed $C_1\ge1$ depending on $s$ such that log count at scale $L\ge1$ is at most $C_1 L$. Take

$$
 L_-=B/C_1,\qquad
 L_+=\text{first point of }L_-r_0^{\mathbb N}\text{ at least }U^4B,
 \qquad C_{\rm mask}=r_0 C_1 U^4.
$$

The alphabet bounds are $B,C_{\rm mask}B$. Choose a positive standard $c_2$ sufficiently small compared with the constants in the ordinary local expansion, e.g. smaller than $1/(10C_s)$ as well as $1/(100s^2)$; its exact value is immaterial. Set $\lambda=c_2/(4C_1)$. The common first transport $P_0$ is the ordinary integer expansion from $L_-$ to $L_+$, with $\alpha=e^{-c_2L_-}$ on each step. The ordinary local condition holds for large $B$ because $\log(2/\alpha)\le c_2 L_-+O(1)$. There are $O_s(1+\log U)$ steps. Their total leakage is

$$
 O_s(U^2(1+\log U)e^{-c_2 L_-})\le e^{-\lambda B}.
$$

Their total row height is $O_s(q L_+ e^{c_2 L_-})$ by the geometric sum of scales. Thus it is less than $q\mathcal G e^{B^2/10}$. All dimensions and constants in the maximum required in (A1) of IR79a are bounded by $R_*$: in particular $C_{\rm mask}=O_s(U^4)$, $\lambda^{-1}$ is standard, and the other bounds were given above. This establishes the first common quotient with literal identical input indexing.

## 3. Adaptive Fourier tower

Write the supplied tower of $F$ as in (T1), with $l$ its length, $r_\star=\max(2,\max r_i)$, and put

$$
 D_0=U^4B,\quad c=e^{-D_0},\quad E'=E+D_0,\qquad
 Z_i=E'+r_i h(\theta_i),\quad
 S'=\sqrt{E'}+\sum_i\sqrt{Z_i}.
$$

The letter $D_0$ here is a numerical scale, not a divisor. Choose for each original adjunction

$$
 \alpha_i=\frac c4\left(\frac1{1+l}
                         +\frac{\sqrt{Z_i}}{S'}\right).
                                                                    \tag{U5}
$$

There are no such apertures for an empty tower. These choices satisfy

$$
 \sum_i\alpha_i\le c/2,\qquad
 \alpha_i\ge c/(4(1+l)),\qquad
 \sum_i\frac{Z_i}{\alpha_i}\le\frac4c(S')^2,\qquad
 (S')^2\le(1+D_0)\mathcal G.                                       \tag{U6}
$$

The first two are immediate. For the third, $Z_i/\alpha_i\le4S'\sqrt{Z_i}/c$. The last follows termwise since $E\ge1$. These inequalities are the central gain: a large $Z_i$ no longer has to be paid at every other step. For entirely rational arithmetic one can use the ceilings of these square roots with the same factor bounds up to an absolute constant; the finite checker uses that version. The real choices (U5) are equally legitimate in the local matrix construction, since the actual multiplicities and node counts are obtained by integer floors/ceilings.

Let $N_0=2^{b}$ be the least power of two at least

$$
 \max(4,\ C_s r_\star (4(1+l)/c)^2),
$$

where $C_s$ is increased to cover the multiplicative node bound in §1. This is independent of $T$. It contains all root-of-unity node orders needed in (U5), by the uniform aperture floor. Since $l\le\log_2 d$, $\log r_\star\le W_F$, we have

$$
 b=O_s(E'),\qquad
 E_{\widetilde F}=O_s(E')\quad
          \text{for }\widetilde F=F(\mu_{N_0}).
                                                                    \tag{U7}
$$

For the second assertion use $[\widetilde F:F]\le N_0$ and $\delta_{\widetilde F}\le\delta_F+\log N_0$, as in IR60 (15). The field is totally imaginary, since $N_0\ge4$. All actual relative degrees of original adjunctions over the new base can only decrease, and $h(\theta_i)$ is unchanged. The $Z_i$'s dominate the actual local $Z'$ of (U2) up to a standard factor. Also $\log(2/\alpha_i)\ll_s E'$ by the floor. No uncontrolled field enlargement is hidden here.

### 3.1. Accelerated cyclotomic startup

We adapt the accelerated cyclotomic schedule of IR76 §2 rather than charging all $b$ quadratic steps at the final field scale. Let $C_{\rm node}$ be a standard upper bound constant for the power-of-two node count in §1, and set

$$
 a_{\rm start}=\min\{b,\ 2\lceil\log_2(C_{\rm node}b/c^2)\rceil+6\}.
$$

This is $O_s(1+\log(2+b)+D_0)$. Expand in the integers from $L_+$ to the first grid point $L(a_{\rm start})$ at least $C_s'(a_{\rm start}+D_0)$, with $C_s'$ sufficiently large. On a growing path ending at $L_f$ use the ordinary aperture

$$
                 e^{-c_2L}+c\sqrt{L/L_f}.                         \tag{U8}
$$

The sum of its apertures is $O_s(e^{-c_2L_+}+c)$; the sum of $L/\alpha$ is $O_s(L_f/c)$, by the geometric sum of square roots. The exponential floor ensures the local scale test, since $\log(2/\alpha)\le c_2L+O(1)$. The total leakage carries only the additional factor $O_s(U^2)$ and is smaller than $e^{-(\kappa+10)B}$ with ample margin. This applies to every preliminary path with the same lower scale.

Adjoin successive 2-power roots of unity through level $a_{\rm start}$, all at $L(a_{\rm start})$, by the additive quadratic ring changes and their one ordinary reverse step. Use aperture $c/(1+a_{\rm start})$. The total leakage is $O_s(U^2 c)$; the row height is at most

$$
 O_s\big(q(a_{\rm start}+D_0)(1+a_{\rm start})^2/c\big).
$$

This is $O_s(q(1+D_0)^3(1+b)/c)$: use $a_{\rm start}=O_s(1+\log(2+b)+D_0)$ and $(1+\log(2+b))^3=O(1+b)$. All local scale tests hold with the stated constant because the field complexity is $O(a_{\rm start})$, the generator has height zero, and $\log(2/\alpha)\ll D_0+\log(2+a_{\rm start})$.

If $a_{\rm start}<b$, proceed from level $a$ to $a'=\min(b,\lfloor3a/2\rfloor)$. Use aperture $c\sqrt{a/b}$ and the field change at the first grid point $L(a)\ge C_s'(a+D_0)$, followed by an ordinary expansion to $L(a')$ in the new ring with the same aperture. There are a bounded number of ordinary steps between these successive grid points. The relative degree is $r=2^{a'-a}\le2^{a/2}$. The defining inequality for $a_{\rm start}$ ensures

$$
 C_{\rm node}\frac{r}{c^2(a/b)}
        \le \frac{C_{\rm node} b}{a c^2}2^{a/2}
        \le 2^a.                                                  \tag{U9}
$$

All multiplicative node roots of unity are already in the old field. The complexity and log inverse aperture are $O_s(a)$ since $a\ge a_{\rm start}$ in this nonempty part. The field step is generated by a root of unity, so $r h(\theta)=0$. It costs $O_s(U^2c\sqrt{a/b})$ in leakage and $O_s(q\sqrt{ab}/c)$ in row height. The geometric progression, including its last possibly shorter step, gives sums $O_s(U^2c)$ and $O_s(qb/c)$.

After this startup expand by (U8) to the first grid point $L_E\ge C_s'' E'$, choosing $C_s''$ after the cyclotomic constants so that $L_E\ge L(b),L_+$. The extra row height is $O_s(qE'/c)$. Thus the whole startup, including the ordinary preliminary paths, costs at most

$$
 O_s(U^2(e^{-c_2L_+}+c))\quad\text{in leakage},\qquad
 O_s(q(1+D_0)^3 E'/c)\quad\text{in row height}.                     \tag{U10}
$$

These bounds are uniform even for unlimited $b$; there is no $b^2$ multiplier on the final generator cost.

### 3.2. Excursions at individual generator scales

Adjoin the original generators over the cyclotomic base, dropping trivial adjunctions. Start each step at the same baseline $L_E$, go to the first grid point $L_i\ge\max(L_E,C_s''' Z_i)$, perform the local field change and its one ordinary reverse step, then return to $L_E$ in the new ring. On either excursion use

$$
             e^{-c_2L}+\alpha_i\sqrt{L/L_i}.                        \tag{U11}
$$

On the field change use $\alpha_i$. All ring and field scale tests of §1 hold, by (U7), the aperture floor and the choice of constants. The excursion height, in either direction, is $O_s(qL_i/\alpha_i)$, and its aperture sum $O_s(e^{-c_2L_E}+\alpha_i)$. The field change obeys the same bounds, so summing (U6) gives

$$
 \begin{split}
 \text{row height}&\le O_s\left(q(S')^2/c\right),\\
 \text{leakage}&\le O_s\left(U^2(l e^{-c_2L_E}+c)\right).
 \end{split}                                                      \tag{U12}
$$

Here $l\le O(E)$; increase the standard coefficient in $L_E$ so $l e^{-c_2L_E}\le c$. This handles arbitrarily many excursions without counting each generator at the maximum scale. For a trivial adjunction no excursion is necessary. For an empty tower only the startup is used.

The reverse of all these common paths has the same bounds; it is applied later with the label translation on the left. The common indexed refinement includes every stage and its reverse as in §1. Combining (U10)–(U12), and also the first matrix from §2 for the height, the entire common transport and its later reverse have total joint row height at most

$$
                        q\mathcal G e^{B^2/2},                    \tag{U13}
$$

since $D_0=U^4B=o(B^2)$ and polynomial factors in $D_0$ are absorbed. The leakage **after** $P_0$, for the common tower portion and its reverse, is at most $e^{-(\kappa+10)B}$ after adjusting the margins by fixed constants. Indeed $\kappa=O(U^2)$, whereas $D_0=U^4B$ and $c_2L_+\ge c_2U^4B$. The common first quotient is the one already obtained at $P_0$, not a sum of per-label quotients.

No masks beyond this stage contain the clearing multipliers: we are at the actual full unscaled ring $\mathcal O_{\widetilde F}$ at $L_E$.

### 3.3. Denominators, order of choices and field cost

All the common additive node counts are polynomially bounded in $1+H_{\rm obs}$, with a standard exponent. For the startup this follows from $b=O_s(E+D_0)$ and the minimum apertures $c/(1+a_{\rm start})$, $c\sqrt{a/b}$, and for (U8) from the geometric term and the last scale. For original adjunctions use the floor $\alpha_i\ge c/(4(1+l))$ and $L_i=O_s(Z_i)\le O_s((1+D_0)\mathcal G)$; in (U11) the inverse squared geometric factor costs at most $L_i/L_E$. Each of $l,E,D_0,e^{D_0},L_i$ is at most a fixed power of $H_{\rm obs}$, by (U4) and $\log H_{\rm obs}\gg X\gg D_0$. The same assertion holds for $P_0$. Thus the simulation primes exceed every common ordinary node count, since $e^{-400X}H_{\rm obs}\gg\log H_{\rm obs}$. The multiplicative blocks only have denominator primes over 2. All cleared matrices in §1 are integral over each simulation prime; neither $z_N$ nor $\lambda$ needs to be a unit there.

The following stronger scale inequality will be used in the last path:

$$
                  \mathcal G e^{B^2}=o(e^{-1000X}H_{\rm obs}).      \tag{U14}
$$

It follows from (U4) and $B^2=o(X)$. This also bounds every common maximum scale, including the field presentation and the cyclotomic costs. All data specifying the indices, masks, local aperture values, node counts, fields and simulation primes are finite and independent of $T$ except for the multiplicities and final matrix entries. $T$ may be increased without changing any of the field costs or leakage inequalities.

## 4. Full-ring simulation and the last-prime exclusion

We give the interface with IR79b §5 explicitly. Its proof now uses the actual final ring and the common cost (U13), not the growing formal masks. Use grid points immediately above

$$
 L_{\rm sk}:e^{-388X}H_{\rm obs},\qquad
 L_b:e^{-300X}H_{\rm obs},\qquad
 L_{\rm end}:10H_{\rm obs}/K
$$

for the skeleton start, buffer and central end, respectively. All exceed $L_E$, with $L_{\rm sk}\le L_b/2<L_{\rm end}$, by (U14) and $B^3=o(X)$. Use an independent product of the buffer law and skeleton start law. Expand, perform the exact good-part central match to the signed label shift, reverse with the translate, and remove the buffer as in IR60 §6 and IR77-U §6. The ordinary expansion aperture is

$$
 e^{-c_2 L}+c\sqrt{L/L_f}+\eta,\qquad
 \eta=e^{-X}\ \text{on the reproduced skeleton and zero elsewhere}.
$$

The square-root sums give height $O_s(q L_f/c)$ and leakage $O_s(U^2(e^{-c_2L_E}+c))$; the skeleton extra aperture contributes $O_s(U^2 X e^{-X})$, since the ratio of scales there is at most $e^{500X}$. The central matching loss is bounded by the strip estimate of IR60 §6,

$$
 O_s\!\left(\widetilde d
       (e^{3H_{\rm obs}/K-sL_{\rm end}}+e^{O_s(E')-L_{\rm end}})\right),
$$

and the buffer matchings cost $O_s(\widetilde d\, e^{O_s(E')-L_b/2})$, with $\widetilde d=[\widetilde F:\mathbb Q]$. Both are negligible relative to the allotted leakage, by (U7), (U14) and the scale separation. All shifts in these paths are in the **unscaled** ring; the decoder thus uses the original signed labels. The ordinary node counts still have polynomial bounds in $H_{\rm obs}$, by the square-root term, and no new bad simulation primes occur.

At a helper assigned $\ell$, replace the skeleton masks and shifts by representatives modulo $\ell^s\mathcal O_{\widetilde F}$ using the house covering bound with cost $O(E')$. Their houses have logs at most $s\log\ell+O(E')$. For the replacement shift $t$, original $t_0$, use the matrix

$$
            \sum_{j<b_{\rm sim}}c_j[Z^j]R_{t+Z},
 \quad c_0=1,\quad c_j\equiv(t_0-t)^j\bmod\ell^{b_{\rm sim}}.
$$

The coefficient lifts have log house at most $b_{\rm sim}\log\ell+O(E')$. As in IR79b §5, the matrix is unitriangular in monomial coordinates, integral at all simulation places, and congruent to $R_{t_0}$ at every place over its assigned $\ell$ to the required precision. The Taylor row identity shows the new discrepancy has only the extra last $b_{\rm sim}$ rows per node. The extra leakage is

$$
  C_{\rm dim}b_{\rm sim}/\nu\le e^{-8X}
$$

on the skeleton or a repair block, since $\alpha\ge e^{-X}$, $C_{\rm dim}=O(U^{2W_0})$, $q\asymp T/n$, $n\le X$, and $b_{\rm sim}\le T e^{-10X}$.

On each old matched permutation edge the two unbuffered replacements differ by a group element in $1+\ell^s\mathrm{Mat}_{s+1}(\mathcal O_{\widetilde F})$, including at the endpoints by the congruence of the labels. For a step $w$ split its entry into the product of $w-1$ copies of $\ell$ and the remaining integral quotient by $\ell^{w-1}$, which is still divisible by $\ell$ as $w\le s$. The elementary word is of bounded length. Use corrected blocks with $t_0=0$ and aperture $e^{-X}$, and insert each offset in the independent buffer using the matching $h'\mapsto h'u'e_i(j)(u')^{-1}$ at the intermediate mask $u'$. Complete the good-part injections to permutations, then remove by their **exact inverses**, even on the unmatched portion. This is precisely the repair in IR60 §6/IR77-U §6: every such layer is congruent to the identity on the entire list, not merely the good part. The target uses padded identity layers; repeat the entire common indexed skeleton/buffer list for each added node factor, never a separate label-dependent reindexing of an edge. Old unmatched edges remain the fixed permutations with their original leakage. The repair parameters (not the Taylor matrix coefficient lifts) have log house at most $e^{-370X}H_{\rm obs}$, as in IR79b, because all pre-buffer operations have bounded word length and use only the small representatives, $\log\ell$, the node logs $O(X)$ and the helper signed sums. The strip losses in the buffer are negligible by its scale. The full leakage after $P_0$, including (U13)'s common tower paths, is at most $e^{-\kappa B}$.

These constructions use one common indexed family of transports, with the target matrix the same for every alternative. The common paths use integral matrices at simulation places even if a scalar is a nonunit. Multiplying the congruent skeleton/helper factors by the common matrices, including their common translated reverse paths, preserves the simultaneous congruence. This gives the approximation of the appended target differences in (A1) at every place over the assigned simulation primes, since

$$
             b_{\rm sim}\log\ell\ge e^{-410X}T H_{\rm obs}/2
$$

for the final sufficiently large $T$. No field-changing multiplier is used in the repairs. This distinction between clearing and exact inverse repairs is needed for simultaneous simulation.

By (U13) and the geometric sums of ordinary layer heights, the total joint row height, summed over channels, is at most

$$
 \begin{array}{ll}
 T e^{B^2}(\mathcal G+L_b+H_{\rm obs}/K)
                   &\text{at the target},\\
 T e^{B^2}(\mathcal G+L_b)+O_s(T X e^{-369X}H_{\rm obs})
                   &\text{jointly over the helpers}.
 \end{array}                                                       \tag{U15}
$$

The helper middle contribution uses $O_s(X)$ corrected/repair layers with inverse aperture at most $e^X$, small shifts and $b_{\rm sim}\log\ell_{\max}\le Te^{-409X}H_{\rm obs}$; the maxima over helpers are taken *before* local summation using the same denominators on a layer. In (U15) the first common cost does not multiply by the number of helpers. It is the same matrix on every label. Since $\mathcal G e^{B^2}=o(e^{-1000X}H_{\rm obs})$, $e^{B^2}L_b\ll e^{-200X}H_{\rm obs}$, and $e^{B^2}/K=o(\zeta)$, (U15) meets the required target $\zeta T H_{\rm obs}/4$ and joint helper $e^{-200X}T H_{\rm obs}$ bounds with slack.

The common transport length $D_{\rm tr}$ after uniform indexed refinements satisfies $\log D_{\rm tr}\le C_{\rm data}(1+\log T)$ for a finite constant independent of $T$. Indeed all stage lists and node counts are fixed by the preceding arithmetic data; the only additional length factors involving $T$ are jet multiplicities at most $q$. The helper Taylor lifts affect entries, not the mask counts. The probe row count has the same polynomial-in-$T$ bound for each fixed instance, as in IR78. Take $T$ arbitrarily large to satisfy the divisibilities, all (U1) conditions, and $\log(r_{\rm row}D_{\rm tr})\le e^{-500X}TH_{\rm obs}$. There is no upper bound on $T$ or requirement that it be standard.

Finally take arbitrarily large split certificate primes for the finite fields and all data, excluding the finitely many bad reductions and vanishing clearing scalars. The probe certificate of IR78, polarization and packet decoder of IR79a §3 operate on the original labels in the unscaled final ring. The matrix discrepancy identity

$$
 \Delta(SR)=(S\otimes I)\Delta(R)+\Delta(S)(R\otimes I)
$$

and the literal common $P_0$ give the common-quotient codimension at most $e^{-\lambda B}D_{\rm tr}b_{\rm pkt}$ and individual remaining ranks at most $e^{-\kappa B}D_{\rm tr}b_{\rm pkt}$, where $b_{\rm pkt}$ is the packet dimension. The polynomial bound on the ambient packet dimension and the ratio $C_{\rm dim}$ are those of IR79a. All numerical tests in (A1) have now been met on the stated local inputs. It rules out the rational positive-degree counterexample and proves S07-R, completing the new transport part of S07-T.

## 5. Optimality and remaining limitations

For positive step costs $Z_i$, any schedule with $\sum\alpha_i\le c$ must pay

$$
 \sum_i Z_i/\alpha_i\ge c^{-1}\left(\sum_i\sqrt{Z_i}\right)^2
$$

by Cauchy–Schwarz. Equality occurs without the uniform floor when $\alpha_i$ is proportional to $\sqrt{Z_i}$. Formula (U5) realizes this order within a constant factor while keeping the node orders affordable; the startup cost is separately absorbed. This is optimal for the *additive local-leakage / inverse-aperture-height* model, not an impossibility theorem for different transport methods.

For fixed geometric data and fixed tolerance the same proof with all outer parameters fixed gives the corresponding qualitative obstruction at (T1). The effective proof uses the varying tolerance and explicitly pays for the $U^2$ factor in every leakage; it cannot be obtained just by invoking a fixed-tolerance big-O estimate in a nonstandard model.

The result still relies on the truth of the external packet and numerical matrix exclusion inputs and the uniform finite local Fourier interface of §1. In particular no end-to-end computation of the enormous matrices or formal verification of their packet rank assertions is claimed. The exact finite checker tests the arithmetic allocation and node inclusion, not that full packet proof.

[Main theorem](controlled-towers.md) · [Arithmetic field classes](tower-field-classes.md)
