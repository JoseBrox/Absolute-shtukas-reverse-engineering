# IR79b — Separation and simulation at different height scales

This appendix proves the compact estimate used in [IR79](81-effective-degree.md). We work in any countably saturated model of the theory of [IR79a](81a-transfer-models.md). Constants called fixed or standard do not grow with the internal field. The proof uses the explicit tests of that appendix, [IR77-U's standalone transport construction](79a-uniform-transport.md) and the [revised IR78](80-single-point.md). The [independent audit](81c-review-and-refinements.md) records the variable-tolerance checks.

## 1. An interval of scales

Write $J$ for an internal number field, $d_J$ for its absolute degree, $R_J=1+\log(2d_J)$, $E_J=R_J+\delta_J$ and $H$ for the height scale. Use an unlimited positive integer $u$, and real numbers $1\le A_-< A_+$ and $R\ge1$ such that

$$
\begin{gathered}
 R_J\le R+O(1),\qquad
 U=u+\lceil A_-\rceil,\qquad
                \exp(\exp(U^c))=o(A_+) \quad\text{for every standard }c>0,\\
  E_J(1+R)^c \exp(2R/u)\, A_+^c=o(H)
                                      \quad\text{for every standard }c>0 .
\end{gathered}                                                      \tag{B1}
$$

These hypotheses are stable under increasing the field by bounded degree with bounded additional log root discriminant. Put

$$
       k_+=\{z\in J:h(z)=o(H/A_+)\},\qquad
       k_-=\{z\in J:h(z)=o(H/A_-)\}.
$$

These are external fields, with $k_+\subset k_-$. Larger $A$ means a smaller field. Each is relatively algebraically closed in $J$, by the height bound for a root of a polynomial of standard degree. Here and below we use the field of internal elements as an ordinary external field when taking transcendence degrees.

**Lemma IR79b.1.** Let $X/k_+$ be a smooth projective rational variety of positive standard dimension $r$. At any $x\in X(J)$ generic over $k_-$ of embedding height $O(H)$ one has

$$
                              h_{K_X}(x)\le o(H).                    \tag{B2}
$$

All bundles, maps and equations in this geometric statement have standard presentations. The meaning of the upper bound is that the positive part is $o(H)$. It suffices that the height have the specified bound for one projective embedding.

The two fields have different roles. The chart coefficients must be small compared with the cost of reproducing one probe at many primes. The absence of relations of small height gives a lower bound for the savings in the one-point correction. There is no assumption that these two costs are comparable.

## 2. A hypothetical positive degree

If (B2) fails, take a very ample $H_X$ and then a standard integer $d_1$ large enough that $h_{H_X}-d_1 h_{K_X}\le-\gamma_0 H$ for some fixed $\gamma_0>0$. Use the geometric construction of [IR79a §4](81a-transfer-models.md#4-a-geometric-implication-with-supplied-numerical-parameters). The flag and $d_2$ precede the two embeddings, which can be obtained by tensoring both sides of the difference $\mathcal L=d_2(H_X-d_1K_X)$ with the same sufficiently ample bundle. Choose all coordinate sections nonzero. The resulting heights are $O(H)$ and have difference $\le-\gamma H$ for some fixed $\gamma>0$ by the height identities over $k_+$, justified in [IR79 §2](81-effective-degree.md#2-height-conventions-in-a-model). Choose $\delta$ as in IR78 and all remaining geometric integers as in IR79a. In particular the Witt length $s$, $A$, $\ell_0$, $b_Y,b_Z$ and the elimination degree $e$ are standard. We can use a homogeneous rational parameter on the chart. Its affine ratios are independent over $k_-$ and have height $O(H)$ by birationality and the coefficient bounds.

For the height of the chart in (4) of IR78, clear denominators of each fixed coefficient tuple by balancing the tuple with an extra coordinate one, as in IR53 §3. This gives integral coefficients of log house

$$
                     H_{\rm ch}=o(H/A_+)
$$

since $E_J=o(H/A_+)$. Scaling a block only changes its projective representative. Use the corresponding parametrization in the geometric data. Nonvanishing conditions can be cleared the same way.

Apply the finite avoidance lemma of [IR78 §6](80-single-point.md#6-choosing-the-homogeneous-parameter) with $H_1=H/A_-$ and use

$$
                    \sigma=U^{-2}.
$$

The fixed-degree avoidance count chooses a homogeneous parameter in $J$ satisfying (2) of IR78, since $\sigma H=o(H/A_-)$ and the number of elimination monomials is standard. All coefficients at height $8\sigma H$ belong to $k_-$, so every nonzero polynomial considered has a nonzero specialization in the homogeneous scaling variable. No saturation is needed for this finite choice. The implicit constants for the heights of the scaled parameter, its bounded-degree monomials, combining rows and the scalars in (5) of IR78 can all be taken standard. This uses the fixed length $N$ of the elimination vector, which is independent of the arithmetic parameters chosen next. In particular the transference loss $N\log(d_J N)$ is $O(E_J)$ with a standard constant.

## 3. Uniform choices in the arithmetic argument

The following generous exponents make the estimates independent of any rates of convergence of the numerical constants in IR77. Use $C,B_0,C_*$ from IR78, taking standard integers large enough for its fixed degree and height bounds, and put

$$
 \rho=\sigma/(100C),\qquad \zeta=\sigma/B_0,\qquad
 H_{\rm obs}=B_0H,\qquad V=(1+u)^{s-1},\qquad v=\lceil d_J^{1/u}\rceil .
$$

Here $V$ is the polynomial count parameter of IR77, distinct from a packet space. Set

$$
 \begin{gathered}
 W_0=\binom{s+2}{3},\qquad L_0=4s^2,\qquad
 \gamma_{\rm pkt}=\min(1,10^{-4}/(4C_*)),\qquad
 a_0=\tfrac14\min(1,\rho\gamma_{\rm pkt}),\\
 \beta=a_0/L_0,\qquad C_{\rm dim}=(2L_0/a_0)^{W_0},\qquad
 \kappa=10000/\beta .
 \end{gathered}
$$

Thus $a_0^{-1},\beta^{-1},\kappa,\zeta^{-1}=O(U^2)$ and $C_{\rm dim}=O(U^{2W_0})$. The constants in these bounds are standard. Take

$$
 \begin{gathered}
 R_*=U^{10(W_0+s+1)},\qquad B=R_*^{1001},\quad
 K=\lceil\exp(B^3)\rceil,\qquad Q=\text{least power of two at least }K^2,\\
 n=Q^2,\qquad X=nB,\qquad
                      q=\lfloor T/(\gamma_{\rm pkt}n)\rfloor .
 \end{gathered}                                                      \tag{B3}
$$

The letter $X$ in the numerical estimates below denotes $nB$. We may take $T$ any sufficiently large multiple of the denominator of $\rho$ after all these choices. In particular $Q$ covers the $O(K)$ label coordinates, $\log(r_{\rm row}/D_{\rm col})\le n$ and $\gamma_{\rm pkt}nq\le T\le2\gamma_{\rm pkt}nq$. In the row count $r_{\rm row}$ is the $r$ of IR78. A crucial consequence of (B1) is

$$
         e^{cX}=o(A_+)\qquad\text{for every standard }c>0.            \tag{B4}
$$

Indeed $\log X=O(B^3)$ is bounded by a fixed power of $U$. In particular (3) of IR78 holds, and $(E_J+H_{\rm ch})e^{cX}=o(H)$ for every standard $c>0$. Also $H_{\rm obs}>e^{10000X}$.

Choose $\lceil e^{901X}\rceil$ rational simulation primes in the interval

$$
         e^{-400X}H_{\rm obs}\le\log\ell\le e^{-399X}H_{\rm obs}.
$$

The excluded primes in IR78 number $O(d_J e^{400X})$ in this interval. The elementary Chebyshev bounds give at least $\exp(e^{-399X}H_{\rm obs}/2)$ primes before exclusions, more than enough by (B1) and (B4). Only an elementary bound for the number of primes is needed here. For example $\binom{2m}{m}\ge4^m/(2m+1)$, while the contribution of each prime to it is at most $2m$ by the factorial formula. Subtract the number of integers below the lower endpoint from the resulting lower bound at the upper endpoint.

Take $b_{\rm sim}=\lfloor e^{-10X}T\rfloor$. By (4) of IR78 the helper labels have log house at most $e^{-390X}H_{\rm obs}$ and the differences at most $e^{-150X}T H_{\rm obs}$, since $\log K=O(B^3)=o(X)$, $b_{\rm sim}\log\ell\le e^{-409X}T H_{\rm obs}$ and $\log r_{\rm row}=O(K\log(2KT))$. The signed target and helper sums of the polarization have log houses at most $3H_{\rm obs}/K$ and $e^{-389X}H_{\rm obs}$, respectively. The number of all tags is below $\exp(999X)$ because $2ab$ is fixed. Apply the proof of IR78 inside the model. Its elementary inequalities, including the $O(P)$ estimates with the base treated separately from all digits, have standard constants by the explicit fixed degree recursion and charts. The identity at the split primes comes from IR79a. We have one certificate with the degree and jet bounds of [IR54 §3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/56-polynomial-masks.md#3-packets-along-an-algebraic-line).

We verify the arithmetic transport estimates in the next two sections. It would not suffice simply to apply IR77 for a fixed tolerance, since $\rho$ and $\zeta$ are now infinitesimal.

## 4. Polynomial masks with the varying tolerance

Use the elementary construction of [IR77-U §§2–6](79a-uniform-transport.md), not its fixed-tolerance parameter lemma with a growing tolerance. The common indexed refinement, full-ring change, cleared reverse paths and buffered repair identities are exactly the ones proved there. We give their variable-tolerance parameter and leakage estimates with the following choices. Write $r_0=1+1/(8s)$. Let $C_1$ be a standard integer large enough to bound the outside log counts by $C_1 V L$ at scale $L\ge1$. Set

$$
 \begin{gathered}
 L_-=\frac{B}{C_1 V},\qquad
 L_+=\text{first point of } L_- r_0^{\mathbf N}\text{ at least }U^4B,\qquad
 C_{\rm mask}=r_0 C_1 V U^4,\\
 c_2=1/(10^5 s^2),\qquad c_1=c_2/4,\qquad
                        \lambda=c_1/(C_1 V).
 \end{gathered}                                                      \tag{B5}
$$

There are at most $\binom{u+w-1}{w-1}$ coefficients on an outside entry of step $w$. This verifies the choice of $C_1$ directly and gives the two alphabet bounds. Also $R_*$ in (B3) bounds all entries in the maximum of (A1) of IR79a. We distinguish the interpolation aperture $\alpha$ from the saving $\sigma$ in IR78. Use node multiplicity $\nu_{\rm int}=\lfloor\alpha q\rfloor$ and $b_{\rm int}=\lceil 3 L_0/\alpha^2\rceil$ nodes. Increasing the number of nodes to this bound only reduces the fraction reserved for interpolation. The estimates in IR54 §3 and [V §4.3](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L1751-L1868) give

$$
 \begin{aligned}
 \mathrm{leakage}&\le(2+8W_0/a_0)\alpha=O(U^2\alpha),\\
 h_{\rm row}&\ll_s (q/\alpha)\big(\log(2+b_{\rm int})+
                         h_\square(\text{shifts})\big)
 \end{aligned}                                                       \tag{B6}
$$

on a block diagonal layer, with the common finite denominators. The constants left in $\ll_s$ may depend on $s$ and the standard degree bounds only. All apertures below satisfy $2W_0\alpha/a_0\le1$, $\alpha\le1/4$. The condition $q\alpha\ge2W_0+2$ can be imposed at the last choice of $T$ since the apertures are independent of $T$.

Here is a detailed check of the losses. All counts of words, coefficients and products in these estimates are the explicit ones in IR77. Use its formal-to-integral determinant (Q5), with

$$
 m=\max(32s,u(2v+1)),\quad
 K_1=C_s\big((1+u)^2v E_J+U^4B\big),\quad
                 l\le C_s(1+u+\log(2m)).
$$

The quadratic dependence in this bound is [R77-A](79b-transport-review.md#2-r77-a--quadratic-generator-overhead-in-the-interpolation). The constant $C_s$ can be standard by the determinant expansion in IR77-U. Indeed the relation rectangle has $(2v+2)^u$ entries, each norm bounded by the central section argument of [IR52 §3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/54-field-interpolation.md#3-short-equations-and-the-tangent-test), followed by $u$ divided differences in each term and at most $u!$ terms. In particular no estimate of the form $d_J^{c}$ with fixed $c>0$ is used. Increasing the scale term to $U^4B$ allows for the node logarithms below.

* For the common first transport $P_0$, take $\alpha=\exp(-c_2 L_-)$. As in (Q6) of IR77, the first transition uses at most $C_s(1+u)^s$ simple moves. The prefix estimate on a step-$w$ conjugated offset uses at most $w-1$ first-step factors besides the offset. The final matching changes a coefficient by at most a fixed polynomial in $1+u$ times $e^{-(r_0-1)L}$ of the width. Hence the total loss over the first transition, the fixed-degree expansions and the reversed transition is bounded by

$$
  U^{O_s(1)}\big(e^{-c_2 L_-}
          +(1+e^{2c_2 L_-})e^{-L_-/(32s)}\big)\le e^{-\lambda B}.
$$

Here $U^{O_s(1)}$ includes the factor $O(U^2)$ in (B6), the $O_s(1+\log U)$ layers and the coefficient counts. The height is at most $q K_1 e^{O_s(B)}$. The partial permutations use a common set of indices independent of helper or target, giving the same common input quotient as in IR77.
* Return from the outside law at $L_+$ to full step-$w$ degree $w$ and expand to scale $L_*\asymp C_6K_1$ on the grid, with $C_6$ a sufficiently large standard constant chosen after fixing the aperture schedules, including the coefficient $U^4B$ in the exponents and the bound on node logarithms below. Use

$$
     \alpha_L=e^{-c_2 L}+e^{-c_2 L_+}\sqrt{L/L_*}
$$

and only the first term on the initial transition. The boundary strips at a scale $L$ cost at most $U^{O_s(1)}(1+e^{2c_2 L})e^{-L/(32s)}$ as above. The sum of the square roots is bounded in terms of $s$. These losses and the interpolation losses sum to at most $e^{-(\kappa+10)B}$ since $\kappa=O(U^2)$ and $L_+\ge U^4B$. On the unchanged-degree steps use monomial offsets for monomial moves to keep the height per layer controlled by the size of the integer digit. The sum from (B6) is at most $q K_1 U^{O_s(1)}e^{c_2 L_+}$ by the reciprocal square-root bound. This includes the cost $E_J$ of the first transition, without multiplying that cost by the number of layers.
* Use the cyclic degree increases, rectangular expansions and the passage to $O_J$ from IR77, counting all changes and returns in $l$, with

$$
                        \alpha=\frac{e^{-U^4B}}{1+l}.
$$

On a cyclic step only one simple root allowance increases. A conjugated scalar offset removes at least one degree on the relevant interval, and cyclic distribution of occurrences respects the $32s$ individual cap per root. On rectangular steps the inequality $(w-1)r_0\le w$ protects the offset degrees. These are the degree tests of IR77 §2. The word lengths are bounded by $\exp(O_s(1+u))$ per layer and the boundary cost summed over the layers before passing to $O_J$ is at most

$$
  l(1+b_{\rm int})\exp\big(O_s(u\log(2m))-L_* /(32s)\big).
$$

In the transition to $O_J$ the formal matching uses $\tau j$ offsets with the determinant $\tau$ of (Q5) of IR77 and the polynomial representatives of entries of $jPE_{i,i+1}P^{-1}$ there, with $P$ now the prefix. The relative coefficient displacement is at most $\exp(-3L_*/4+O_s(E_J+K_1+\log(2+b_{\rm int})+u\log(2m)))$. For the final matching the volume estimate in the full ring is at most $O_s(d_J\exp(O_s(K_1)-(r_0-1)L_*))$. Since $\log(2+b_{\rm int})\le O_s(1+U^4B+\log(2+l))$ and $\log d_J\le E_J$, a standard $C_6$ absorbs all these costs. With (B6), the total leakage at the degree changes and this transition is at most $e^{-(\kappa+10)B}$. Use the scalar-cleared matrix (Q9) of IR77 in both directions. The same nonzero scalar is common within the transition, so multiplies a discrepancy without changing its rank at sufficiently large certificate primes. The row height includes the cost of clearing since $h_\square(\tau)\le K_1$.

Consequently all the paths up to the full ring and their reversals have combined height bounded by

$$
                        q K_1(1+l)^2 e^{B^2/2}.                    \tag{B7}
$$

In fact the extra exponential factors are bounded by $\exp(O_s(U^4B+1+u))U^{O_s(1)}$, which is smaller. The degree changes are elementary finite operations. Every estimate above involves only sums and products of the indicated lengths, with no invocation of an asymptotic claim at a fixed nonstandard number of variables.

## 5. The simulation and the last prime

We spell out the remaining uniform estimates because the small saving affects both the interpolation and the final comparison. With $L_A=r_0L_*$ the full-ring scale, use the grid points immediately above

$$
 e^{-388X}H_{\rm obs},\qquad e^{-300X}H_{\rm obs},\qquad
                              10H_{\rm obs}/K
$$

as $L_{\rm sk},L_b,L_{\rm end}$, respectively. All three are far above $L_A$. In fact $\log v\le R/u+O(1)$, $\log(2m)\ll_s1+\log(1+u)+R/u$ and $U^c=o(A_+)$ for each standard $c$, so by (B1) and (B4)

$$
    K_1(1+l)^2 e^{B^2}\ll e^{-1000X}H_{\rm obs}.                    \tag{B8}
$$

Use the full-ring construction of [IR77-U §6](79a-uniform-transport.md#6-large-scales-simultaneous-congruences-and-quantitative-bounds), with the full shared-list refinement, padded target identities and exact inverse repair permutations of that proof. The following bounds account explicitly for the varying aperture constants. For a chain ending at $L_{\rm last}$ use

$$
     \alpha_L=e^{-c_2 L}+e^{-U^4B}\sqrt{L/L_{\rm last}}+\eta ,
$$

where $\eta=e^{-X}$ on the path between $L_{\rm sk}$ and $L_{\rm end}$ that is reproduced at the helpers, and zero otherwise. The elementary word length in the full ring depends only on $s$. The boundary estimates sum by the bounds $b_{\rm int}\ll_s e^{2c_2 L}$ and

$$
     O_s\left(d_J(1+b_{\rm int})\exp(O_s(E_J)-L/(32s))\right)
$$

per layer, using the covering radius as in IR77. The two nonconstant aperture terms sum to $O_s(e^{-c_2 L_A}+e^{-U^4B})$. The additional leakage from $\eta$ is $O_s(U^2 X e^{-X})$ by (B6) because the ratio of end and starting scales on that part is below $e^{500X}$. All node logarithms are $O_s(1+U^4B+\log(2+l)+\log(2+H_{\rm obs}))$ by the square-root terms and are below $\log\ell$ by (B1)–(B4). On the part with $\eta$ the node logs are $O_s(1+X)$.

At each helper replace the starting entries and shifts by representatives modulo $\ell^s O_J$ with log house at most $s\log\ell+O(E_J)$. Lift the Taylor correction coefficients modulo $\ell^{b_{\rm sim}}O_J$ with bound $b_{\rm sim}\log\ell+O(E_J)$ and constant coefficient one. The matrix correction at an elementary move costs extra leakage at most

$$
             C_{\rm dim} b_{\rm sim}/\nu_{\rm int}
              \ll_s U^{2W_0} n e^{-9X}\le e^{-8X}
$$

and gives the required congruence modulo $\ell^{b_{\rm sim}}$ as in [V §4.3](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L1814-L1868). The corrected and repair parameters before insertion into the independent buffer at scale $L_b$ have log house at most $e^{-370X}H_{\rm obs}$. Indeed each old matched edge has difference after replacement in $I+\ell^s\mathrm{Mat}_{s+1}(O_J)$, so split a step-$w$ difference using $w-1$ copies of $\ell$ and the quotient by $\ell^{w-1}$. Each factor is divisible by $\ell$. All operations before the buffer are sums and products of bounded length in the lifts, node indices and signed helper sums at these scales. The offset permutations and their inverses preserve the matrix congruence exactly. Their strip losses in the buffer are $O_s(d_J e^{O_s(E_J)-L_b/2})$ per move. Central matching at the target costs at most $O_s(d_J(e^{3H_{\rm obs}/K-sL_{\rm end}}+e^{O_s(E_J)-L_{\rm end}}))$, and buffer matchings use the separation $L_b\ge2L_{\rm sk}$. The leakage after the common first transport, summed over all these paths with those of §4, is at most $e^{-\kappa B}$, as $X/B$ exceeds every fixed power of $U$.

For clarity, a correction coefficient is used in the **matrix** and does not enter the mask bound just used for the repairs. As in (Q10) of IR77, (B6) summed with the reciprocal square-root bound and (B7) give the following upper bounds after summing the channels:

$$
\begin{aligned}
  &T e^{B^2}\big(K_1(1+l)^2+L_b+H_{\rm obs}/K\big)
                                  &&\text{at the target},\\
  &T e^{B^2}\big(K_1(1+l)^2+L_b\big)
           +O_s(T X e^{-369X}H_{\rm obs})
                                  &&\text{jointly for the helpers}.
\end{aligned}
$$

For the last term there are $O_s(X)$ corrected and repair layers with $\alpha\ge e^{-X}$ and $b_{\rm sim}\log\ell\le T e^{-409X}H_{\rm obs}$. The maximum is taken before summing over places, using the same denominators on each layer. By (B3) and (B8) these expressions are at most $\zeta T H_{\rm obs}/4$ and $e^{-200X}T H_{\rm obs}$ respectively. In particular $e^{B^2}/K=o(\zeta)$ even for the varying saving.

The list lengths in the transports are finite before taking $p$. Their logarithms are at most $C_{\rm data}(1+\log(2T))$ with an internal finite $C_{\rm data}$ independent of $T$ by the node choice in §4. Only the multiplicities on otherwise fixed lists require $T$. Thus one can take $T$ to satisfy the divisibilities and all lower bounds above and $\log(r_{\rm row}D)\le e^{-500X}T H_{\rm obs}$, where $D$ is the transport length. This last choice can be internal and arbitrarily large.

Take the coefficient field $J(i)$ for the comparison. The joint heights and congruences on the original field pull back with unchanged normalized sums. At each required place above $\ell$, the congruences give the simultaneous approximation in IR79a since $b_{\rm sim}\log\ell\ge e^{-410X}T H_{\rm obs}/2$. The common discrepancy acts through the same input quotient in each channel because the first matrix $P_0$ and its index ordering are literally common. Each individual remainder has the stated rank bound by subadditivity and the exact discrepancy composition formula in IR77-U. Clearing the ring-changing matrices has no effect on those ranks at the good certificate primes; no inverse of a nonunit scalar is used at simulation places. At arbitrarily large split primes the polynomial of IR78 and [IR79a §3](81a-transfer-models.md#3-finite-identities-at-the-last-primes) give the decoding identities. The dimension ratio is at most $C_{\rm dim}$ and the ambient packet dimension is polynomial in $p$ with all preceding data fixed. The matrix exclusion (A1) now gives a contradiction. This proves Lemma IR79b.1.

[Quantified inputs](81a-transfer-models.md) · [Passage to the marked determinant](81-effective-degree.md)
