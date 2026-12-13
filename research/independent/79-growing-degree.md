# IR77 — A single subpower error term in the all-degree Vojta inequality

For unrestricted number fields the exponent of the degree in [IR54](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/56-polynomial-masks.md) can be made to tend to zero **within a single estimate**. The exceptional set is still fixed over the base field. The key point is that we can let the number of short generators grow with the degree even though the number of symbols in the tensor comparison also grows.

**Theorem IR77.1 (conditional).** Fix a smooth proper integral variety $Y$ over a number field $k_0$, a reduced normal crossings divisor $D_Y$, a big line $A_Y$ and $\epsilon>0$. Use absolute logarithmic heights, the normalized reduced count outside a fixed finite set $S$, and put

$$
 d=[F:\mathbf Q],\qquad \delta_F=d^{-1}\log|\operatorname{disc}F|,\qquad
 R=1+\log(2d),\qquad L_d=1+\log(2+R),\qquad E=R+\delta_F .
$$

Under the inputs below, there are a proper closed $Z\subset Y$ over $k_0$ containing $D_Y$, an integer $s\ge2$ and constants $C,C'>0$ such that, for **every** finite extension $F/k_0$ and $P\in(Y\setminus Z)(F)$,

$$
\begin{aligned}
 h_{K_Y+D_Y}(P)&\le N_S^{(1)}(D_Y,P;F)+\epsilon h_{A_Y}(P)+C'\Lambda_F ,\\
 \Lambda_F&= E\exp\left(C\frac{R}{L_d^{1/(2s-2)}}\right).
\end{aligned}                                                       \tag{Q1}
$$

Equivalently, with the height, metric and omitted-prime conventions of [IR47](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/49-logarithmic-lines.md) (up to an absorbed bounded term for other fixed height representatives), the marked minus line satisfies

$$
 \widehat{\deg} C^-+\delta_F\le\epsilon h_{A_Y}(P)+C'\Lambda_F .
$$

Here $s$ can be taken to be the largest Witt length used in the finitely many compact comparisons for this pair and tolerance. The locus precedes $S$ and the representatives of the heights. The constants can also depend on these latter choices. There is no algorithm asserted for $Z$ or the constants. The bound is $o(d^\eta(1+\delta_F))$ for every fixed $\eta>0$ as $d$ tends to infinity, uniformly in $\delta_F$. A power of $\log(2d)$ times $1+\delta_F$ would be stronger and remains open for arbitrary fields.

**Inputs.** We use the hypotheses of [IR53 §§1, 7, 9](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/55-uniform-obstruction.md), including the external geometric witnesses, the adelic comparison and the packet results at the [IR51 pin](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/checkpoints/CP-IR51-december-audit.md). Write [W] for the [abc manuscript](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L1863-L3110) and [V] for the [Vojta manuscript](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L1505-L2788). Particularly important are [joint convexity over the residue field](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L4094-L4125) and the [distinguished position argument](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L2279-L2786). We use no final Diophantine inequality from either source. The inputs and the full inherited deduction require independent review. The revised transport proof and its scoped independent audit are in [IR77-U](79a-uniform-transport.md) and [the review](79b-transport-review.md); they do not certify the external manuscripts.

Three changes to IR54 give the quantitative bound. We start with polynomials of total degree at most $w-1$ on a step-$w$ entry, then enlarge their allowed degrees one simple root at a time. We pass to the full ring of integers before the long part of the transport, keeping the number of moves there independent of the number of variables. Finally, a convexity estimate for the actual decoded errors makes the loss from the symbol counts quadratic in the ordinate of the two upper points.

## 1. Parameters and the required uniform estimates

We first prove the compact estimate of [IR53 §1](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/55-uniform-obstruction.md#1-conditional-result) on a smooth projective rational variety over $\mathbf Q$, arguing by contradiction along an arithmetic sequence as there. In this part $s$ denotes the Witt length of that comparison. Letters for the projective coordinates and the tensor parameters are local to the proof. Fix the data of IR53 §§4–7, in particular $s,\gamma,\rho,C_*,\zeta$, and the packet constants $a_0,L_0,W_0,\beta,C_{\rm dim}$ of [V] (4.1). Write $\gamma_{\rm pkt}$ for [V]'s channel constant $\min(1,10^{-4}/(4C_*))$, to distinguish it from the geometric deficit. We use the formulas in [IR54 §3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/56-polynomial-masks.md#3-packets-along-an-algebraic-line), including $\beta=a_0/L_0$. Constants in $O_s$ or $\ll_s$ can depend on all these fixed parameters. They are independent of $u,d,F$ and the later choices unless indicated. Let $u\ge u_0$ be an integer, and write

$$
       V=(1+u)^{s-1},\quad v=\lceil d^{1/u}\rceil .
$$

The lower bound $u_0$ and all the constants denoted by capital letters with subscripts can be chosen independently of $u,d,F$. Fix a sufficiently large constant $D_0$, and set

$$
 L_-=D_0 V,\quad B=C_1 V L_-,\quad
 L_+\in[C_2 B,r_0 C_2 B],\quad C_{\rm mask}=r_0 C_1 C_2 V,
 \quad \lambda=c_1/(C_1 V),\quad J_0=1000,\quad \kappa=10J_0/\beta. \tag{Q2}
$$

Here $r_0=1+1/(8s)$ and $L_+$ is the first point on the grid $L_-r_0^{\mathbf N}$ at least $C_2B$. The integer $C_1\ge1$ bounds the outside log counts divided by $V L_\pm$. Fix the elementary interpolation and strip constants, then $c_2,c_1>0$ sufficiently small, and then $C_2$ sufficiently large for the other leakages. Fix the later aperture constants $C_7,C_8$ **before** choosing the large polynomial-scale constant $C_6$, as in [IR77-U §1](79a-uniform-transport.md#1-inputs-parameters-and-statement). The geometric constants in §5 and $D_0$ are then chosen; finally choose $C_3,C_4,C_5,u_0$ sufficiently large. All these choices precede the varying arithmetic instance. Ceilings of the parameters governing lengths can always be used. The obstruction uses the numerical scales themselves and cardinality bounds, so $B$ can be taken integral by increasing $C_1,D_0$ to integers.

Choose

$$
 k=\lceil\exp(C_3 B)\rceil,\quad Q=\text{least power of two at least } C_4 k,
 \quad n=Q^2,\quad X=nB,\quad q=\lfloor T/(\gamma_{\rm pkt} n)\rfloor .
                                                                    \tag{Q3}
$$

Take $C_4$ large enough for the fixed coordinate counts in §4 and $C_3$ sufficiently large after fixing the transport constants, in particular $C_8$ in §3. We will verify the comparison whenever

$$
        H\big/\{ E v (1+u)^8 (1+R)^3 \exp(C_5 X)\}\longrightarrow\infty           \tag{Q4}
$$

for a sufficiently large fixed $C_5$. In particular one may take $C_5>2000$ and increase it to absorb all fixed constants in the estimates. There is no upper restriction on $T$, and its lower bound may be prescribed for each individual set of data, as in IR53. In estimates of length and height below, $T$ can first be taken as large as needed after the presentation, $H$, and all other parameters are fixed.

## 2. Uniform field presentation and transport lemma

We use [IR77-U, Lemma U](79a-uniform-transport.md#1-inputs-parameters-and-statement), the standalone proof of the transport construction, including the uniform geometric data in its §8. The proof replaces the earlier distributed §§2–4 at this point. It gives the actual matrices of the IR53 interface; we do **not** apply the fixed-generator or fixed-parameter theorem with growing parameters without new estimates.

In the notation of §1, $V_0$ of IR77-U is our $V$. For the polynomial presentation, put $m=\max(32s,u(2v+1))$. There is a tuple of short integers of log house $O(E)$, a nonzero $\tau\in O_F$ and an additive lift $C$ of separate degree at most $m$, with $\phi(C(y))=\tau y$. By [IR77-U §2](79a-uniform-transport.md#2-field-presentation-and-the-improved-common-multiplier-r77-a), the strengthened interpolation bound is
$$
 K_1=C_K((1+u)^2vE+B),\quad
 h_\square(\tau)\le K_1,\quad
 \log^+|C(y)|_c\le h_\square(y)+K_1,\quad
 h_\square(\phi(P))\le\log^+|P|_c+K_1\quad(\deg_i P\le sm).
                                                                    \tag{Q5}
$$
This improves the previous fourth-power generator overhead. Let $l$ be the fixed upper count $l_0$ of IR77-U, so $l=O_s(1+u+\log(2m))$.

The two exterior alphabets are the formal masks at $L_\pm$ with total degree at most $w-1$ on step $w$. Their cardinalities satisfy the bounds $\log m_-\le B,\ \log m_+\le C_{\rm mask}B$. The single first transport $P_0$ is the same indexed matrix for all labels and channels, not merely a transport of the same law. Its leakage is at most $e^{-\lambda B}$. The subsequent paths first expand the polynomial degree profiles and then pass to the full ring. Both use a common finite list refinement.

## 3. Simultaneous matrices, congruences and height

[IR77-U §§3–7](79a-uniform-transport.md) prove all of the following uniformly under (Q4).

* In the final common coordinates all transports have one length $D$ and equal-fiber symbol maps; write $R_{ij}=Q_{ij}P_0$. The first discrepancy factors through the common quotient associated with $P_0$, and the post-$P_0$ discrepancy has individual rank fraction at most $e^{-\kappa B}$. Consequently the two simultaneous rank estimates of IR53 §9 hold. The first is a bound on the codimension of the common kernel over all labels.
* All matrices are integral above every simulation prime and congruent to the target modulo the assigned $\ell^{b_{\rm sim}}$ in the same coordinates. The ring-changing blocks and their reverse are cleared Hermite matrices; they can be scalar multiples of inverse transports, and no inverse of a nonunit interpolation multiplier is used at simulation primes. Only at sufficiently large certificate primes are the nonzero scalar factors units. The final central shift, and the decoder, use the actual unscaled label $y_{ij}$.
* The post-$P_0$ polynomial and ring-changing paths have height $\ll qK_1(1+l)^2\exp(O_s(B))$. For the large-scale buffer and skeleton, use $L_b$ the first grid point at least $e^{-300X}H$, and the remaining scales of IR77-U §6. The channel sums of target and joint helper row heights satisfy
$$
 \begin{split}
 &T\exp(O_s(B))\big(K_1(1+l)^2+L_b\big)+O_s(T e^{C_8B}H/k),\\
 &T\exp(O_s(B))\big(K_1(1+l)^2+L_b\big)+O_s(T X e^{-369X}H).
 \end{split}                                                       \tag{Q10}
$$
The joint helper height takes its maximum inside each local contribution, not a sum over helpers. The constants here are independent of $u,d,\delta_F,H,T$. With the fixed choice of $C_3>C_8+1$ sufficiently large and (Q4), these are bounded by $\zeta TH/4$ and $e^{-200X}TH$.
* All mask counts, stage and padded-word counts and interpolation node counts are fixed before $T$; only the node multiplicities grow as $O(T)$. Thus $\log(rD)=O_{\rm instance}(1+\log(2T))$ for the probe row dimension $r$. Choose $T$ sufficiently large (and a suitable multiple of the fixed witness parameter) to ensure all aperture conditions and
$$
 \log(rD)\le e^{-500X}TH .                                        \tag{Q11}
$$
This does not require any upper bound on $T$. The certificate primes tend to infinity separately for each fixed arithmetic instance.

The common projection and the simultaneous decoder in IR77-U §7 use the actual Witt-packet and polarization inputs of [W]. The low-discrepancy cancellation uses the full discrepancy before splitting it into common and individual parts. In the high-discrepancy stack the rank bound is precisely (U23) of that lemma, with all helper tags accounted for. These facts are what will be used in the activated-error convexity argument below.

## 4. The uniform geometric side

[IR77-U §8](79a-uniform-transport.md#8-uniform-geometric-and-probe-data-the-replacement-for-ir77-4) gives the complete uniform construction of the probes and centers on the inherited polynomial-witness/section hypotheses of IR53, with their actual proof inputs.

The exceptional set is fixed by the bounded-degree witness polynomial argument before $u,d,F$. The two balanced blocks have digit counts at most $k+1$, so $f\le C_4 k\le Q$; the encoded target labels have log house at most $3H/k$. The coefficient estimates after dividing out the common power of the omitted-coordinate product give the prescribed normalized probe saving and full column ranks, with $\log(r/D_{\rm col})\ll k\log(2k)\le n$. They use the actual field product formula, including common ideal content.

The simulation primes in the interval $e^{-400X}H\le\log\ell\le e^{-399X}H$ and the actual helper graph points are chosen before $T$. The prime count, their house bounds $\le e^{-390X}H$ before sign sums and $\le e^{-389X}H$ afterward, the simultaneous congruences of translated probes and the joint helper log-house bound $e^{-150X}TH$ are established there. The Witt-energy reduction preserves the fixed degree constant $C_*$ even as $k$ grows, so the certificate and the decoder of Lemma U apply.

Thus the hypotheses for the conditional tensor comparison at the following placements are available with explicit uniform margins, not an appeal to the fixed-parameter asymptotic statement of IR53.2. The external geometric witnesses, tensor comparison and Witt-packet results remain the named conditional inputs.

## 5. Convexity at the activated errors

For this section use exactly the placed tensors of IR53 §9, or [V] §5. Put

$$
  G_0=2 C_{\rm mask},\quad a_h=1/100,\quad
  A=(-1,0),\quad L=(0,t),\quad M=(a_h,t),\quad T_0=(a_h+G_0,0),
 \qquad t^2=c_3/V,
                                                                    \tag{Q12}
$$

where $c_3>0$ is a sufficiently small fixed constant chosen before $D_0$. In all bounds $G_0\asymp V$, $s_A=|AT_0|\asymp V$, $w\asymp V$, and $e_{\rm gap}=w-s_A\asymp t^2$. The last assertion and the first two detour inequalities of [V] (5.4) follow directly from the quadratic bounds on $\sqrt{a^2+t^2}-a$, as $G_0\ge 2$. We keep $m_*=\lceil e^{100X}\rceil$ and the tag bound $e^{J_0 X}$.

At ordinate $t$ the local approximation and word estimates of IR53 §9 apply. Explicitly, (Q10) and the probe bounds give height $\le5TH$ for the enlarged stack including the Euclidean correction at infinity, using (Q11). For $m\le m_*$ the contribution of the helpers to the signed error log norm is $\le\zeta TH/8$, and the Euclidean correction in the position word is bounded by

$$
 \tfrac12\log m+\tfrac m2(J_0 X+4n\log D+2\log r)\le \zeta TH/8 .
$$

These bounds use (Q11) and $H\ge e^{150X}$, and imply the word estimates of IR53 §9 with $L_c=1+w\log(3/(2^{\alpha_0}-1))=O_s(V)$, $\alpha_0$ as in [V] (5.10). The entropy loss in the preliminary local approximation multiplied by $m_*$ is still less than one since $w\le e^X$. We also have the same ideal lower bound $P_{\rm id}(t)-5e_{\rm gap}X+o(1)$ from [V] (5.7) and the wire identity. Here $P_{\rm id}(z)$ denotes the reference expression at a general ordinate $z$, namely

$$
 P_{\rm id}(z)=\sqrt{1+z^2}\ n\log m_-+a_h n\log D
 +\sqrt{G_0^2+z^2}\ (n\log m_++\log D_{\rm col})
 +s_A n\log b .
$$

In this expression $b$ is the original packet dimension.

For each of the two actual activated error arrays

$$
      \mathcal E=\operatorname{Act}(U),\qquad
      \mathcal E=\operatorname{Act}(C)-C_{\rm id}
$$

use joint convexity on the *same* array over the residue field, by [[W] Corollary 10.3](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L4094-L4125). Use the same integral lift for the three placements of each array. Proposition 9.4 there allows one choice of the residue functional for all the resulting inequalities, including those used in [V] §5. Here $C$ is the padded target with probe $S_1$. Interpolate between $z=0,2$ in the family

$$
 A=(-1,0),\quad L=(0,zt),\quad M=(a_h,zt),\quad
 T_0=(a_h+zG_0,0).
$$

The midpoint is (Q12). The corresponding reference quantity is

$$
 \mathscr P(z)=\sqrt{1+z^2t^2}\ n\log m_-+a_h n\log D
 +z\sqrt{G_0^2+t^2}\ (n\log m_++\log D_{\rm col})
 +(1+a_h+zG_0)n\log b .
$$

In particular $\mathscr P(1)=P_{\rm id}(t)$. All the wire lengths multiplying the potentially unbounded $\log D,\log b,\log D_{\rm col}$ are affine. This is the reason for moving $T_0$ as well as the two upper points.

At $z=0$, start with [V] §5.4's sum of terms with more than $\beta n$ discrepancies, stacked over all helper labels in the first case and using the target alone in the second. Before adding the probes, masks and decoder, this is a matrix between $L$ and $M$ of rank $\le(Db)^n e^{-\beta\lambda X/4}$. Indeed, for a pattern with $u'$ common and $v'$ individual discrepancies, the rank fraction is at most

$$
      e^{-\lambda Bu'}\min(1,e^{J_0 X-\kappa Bv'}).
$$

This uses the common input quotient and the individual bounds separately. Either $u'$ or $v'$ is at least $\beta n/2$, and summing over at most $3^n$ patterns gives the stated bound since $\log4<\beta\lambda B/4$. Send the input packet leg and a copy of the input symbol from $L$ to $A$ at cost $n\log b+n\log m_-$. Since $M=T_0$, the output mask, the probes and the decoder cost zero by local operations. For clarity, the common projection $\pi$ of IR54 §3 kills an individual transport discrepancy $\Delta_{ij}$ because each of the two packet sections splits $\pi$. The decoder annihilates all helper terms with at most $\beta n$ discrepancies. For the target on that range it applies the projection in each channel, leaving precisely $C_{\rm id}$ from the term with none. Here the low-discrepancy expansion uses the full $\Delta_{ij}$ before division into the two rank estimates. Thus

$$
     H_p(\mathcal E;0)\le \mathscr P(0)-a_h\beta\lambda X/4+o(1).
                                                                    \tag{Q13}
$$

At $z=2$ use the ordinary wire construction of the actual stack or target, and then activate by a $d_V^n$-wire between $A,T_0$. Relative to $\mathscr P(2)$ this costs at most

$$
 2\sqrt{G_0^2+t^2}\log(r/D_{\rm col})
 +(1+a_h+2G_0)n\log(d_V/b)
       \le C_9 Vn .
$$

In the second case the ideal term costs at most $\mathscr P(2)$, and the sum rule increases the bound by at most $O_s(V)$. This gives $H_p(\mathcal E;2)\le\mathscr P(2)+O_s(Vn)+o(1)$. The constants are independent of $D_0$. All inequalities apply to nonzero errors, with vanishing errors omitted from any sum. By joint convexity,

$$
  H_p(\mathcal E;1)
       \le P_{\rm id}(t)-a_h\beta\lambda X/8+\tfrac12 t^2 X+O_s(Vn)+o(1).
$$

The strengthened quadratic term follows from the midpoint Jensen bound for $g(z)=\sqrt{1+z^2t^2}$: $g''(z)=t^2(1+z^2t^2)^{-3/2}\le t^2$, hence $(g(0)+g(2))/2-g(1)\le t^2/2$. Multiply by $n\log m_-\le X$. See [R77-B](79b-transport-review.md#3-r77-b--midpoint-curvature-and-the-decoded-error-comparison). Choose $c_4=a_h\beta c_1/(32 C_1)$ and $0<c_3<c_4/100$. Then choose $D_0$ large enough to absorb the $O_s(Vn)$ into $c_4X/V$, as $X/V=C_1D_0 Vn$. Thus

$$
 H_p(\mathcal E;1)\le P_{\rm id}(t)-c_4X/V+o(1),
 \qquad 100e_{\rm gap}<c_4/V .                                    \tag{Q14}
$$

Coalescing points simply groups their indices, as in the proof of [W] Corollary 10.3. The finitely many widths and polynomial dimension bounds in $p$ are all fixed before the certificate-prime limit.

Now test one factor as in [V] §5.5. With $H_0=\mathcal H(U)$ and

$$
       Z=(m_*-1)H_0+P_{\rm id}(t)+s_A\log m_*
$$

the ideal word has price at least $Z+85e_{\rm gap}X+o(1)$. The actual test costs at most

$$
        Z+L_c+n(|MT_0|+s_A\log C_{\rm dim})+o(1).
$$

Group the errors by the tested position and by whether the marked position coincides with it, giving $2m_*$ terms. By (Q14), the word estimate and the sum rule their total costs at most

$$
       Z+L_c-c_4X/V+e_{\rm gap}\log m_*+w\log2+o(1)
           \le Z+O_s(Vn)+o(1).
$$

The final sum rule adds $w\log2+o(1)$, independent of $D_0$. This contradicts the ideal lower bound after letting $p$ tend to infinity, since $e_{\rm gap}X\ge (c_3/6)C_1D_0 Vn$ and $D_0$ can be taken as large as needed after choosing $c_3$.

## 6. Optimization

Take

$$
        u=\max\{u_0,\lfloor\eta L_d^{1/(2s-2)}\rfloor\}.
$$

Since $\log X\ll 1+B\ll 1+u^{2s-2}$, choosing $\eta>0$ sufficiently small gives $X\ll(1+R)^{1/3}$. Also $\log v\le\log 2+R/u$. Hence, for a sufficiently large constant $C$,

$$
     E v (1+u)^8(1+R)^3 \exp(C_5 X)
          \le E\exp\left(C R/L_d^{1/(2s-2)}\right).
$$

Indeed $K_1(1+l)^2\ll_s E v(1+R)^3$ for this choice of $u$ after increasing the fixed constant. An arithmetic sequence violating the assertion with cost (Q1) and unbounded ratio therefore satisfies (Q4), yielding the preceding contradiction. All comparisons use the exceptional set fixed before the arithmetic sequence. This reasoning is conditional on the pinned external inputs of IR53, with precisely the same order of the number-field and residue-field arguments.


To conclude, take the canonical twists of IR53 §1 and apply the [IR48](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/50-one-coordinate.md) passage to the logarithmic pair and the [IR49](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/51-jacobian-minors.md) toroidal transfer, in the order of [IR54 §10](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/56-polynomial-masks.md#10-passage-to-the-logarithmic-determinant). All auxiliary geometric choices are fixed before $F$. Replacing $s$ by the largest of the finitely many lengths only enlarges the bound. The auxiliary extension in IR48 changes $d$ to $8d$ and increases $\delta_F$ by at most a fixed constant. Thus $R$ increases by $\log 8$, $L_d$ increases, and (Q1) changes by at most a fixed factor. The coefficient of the reduced count remains one, including at a simultaneous contact with several components. This proves Theorem IR77.1 under the stated inputs.

**Limitation of this parameter architecture.** [R77-C](79b-transport-review.md#4-r77-c--optimal-order-within-the-current-sufficient-cost-template) proves the matching order of the logarithmic sufficient cost after optimizing over $u$. In particular the desired polylogarithmic field cost cannot be obtained by parameter tuning alone within (Q2)–(Q4). It requires a different transport or comparison estimate. This is not a lower bound for the true Vojta error.

[Original checkpoint](../../checkpoints/CP-IR77-growing-degree.md) · [Standalone uniform transport lemma](79a-uniform-transport.md) · [Independent review and improvements](79b-transport-review.md) · [Revised proof checkpoint](../../checkpoints/CP-S04-IR77-uniform-transport.md)
