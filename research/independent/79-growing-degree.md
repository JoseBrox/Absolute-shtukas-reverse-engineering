# IR77 — A single subpower error term in the all-degree Vojta inequality

For unrestricted number fields the exponent of the degree in [IR54](56-polynomial-masks.md) can be made to tend to zero **within a single estimate**. The exceptional set is still fixed over the base field. The key point is that we can let the number of short generators grow with the degree even though the number of symbols in the tensor comparison also grows.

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

Equivalently the [marked minus line of IR47](49-logarithmic-lines.md) satisfies

$$
 \widehat{\deg} C^-+\delta_F\le\epsilon h_{A_Y}(P)+C'\Lambda_F .
$$

Here $s$ can be taken to be the largest Witt length used in the finitely many compact comparisons for this pair and tolerance. The locus precedes $S$ and the representatives of the heights. The constants can also depend on these latter choices. There is no algorithm asserted for $Z$ or the constants. The bound is $o(d^\eta(1+\delta_F))$ for every fixed $\eta>0$ as $d$ tends to infinity, uniformly in $\delta_F$. A power of $\log(2d)$ times $1+\delta_F$ would be stronger and remains open for arbitrary fields.

**Inputs.** We use the hypotheses of [IR53 §§1, 7, 9](55-uniform-obstruction.md), including the external geometric witnesses, the adelic comparison and the packet results at the [IR51 pin](../../checkpoints/CP-IR51-december-audit.md). Write [W] for the [abc manuscript](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L1863-L3110) and [V] for the [Vojta manuscript](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L1505-L2788). Particularly important are [joint convexity over the residue field](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L4094-L4125) and the [distinguished position argument](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L2279-L2786). We use no final Diophantine inequality from either source. Both the inputs and this deduction require independent review.

Three changes to IR54 give the quantitative bound. We start with polynomials of total degree at most $w-1$ on a step-$w$ entry, then enlarge their allowed degrees one simple root at a time. We pass to the full ring of integers before the long part of the transport, keeping the number of moves there independent of the number of variables. Finally, a convexity estimate for the actual decoded errors makes the loss from the symbol counts quadratic in the ordinate of the two upper points.

## 1. Parameters and the required uniform estimates

We first prove the compact estimate of [IR53 §1](55-uniform-obstruction.md#1-conditional-result) on a smooth projective rational variety over $\mathbf Q$, arguing by contradiction along an arithmetic sequence as there. In this part $s$ denotes the Witt length of that comparison. Letters for the projective coordinates and the tensor parameters are local to the proof. Fix the data of IR53 §§4–7, in particular $s,\gamma,\rho,C_*,\zeta$, and the packet constants $a_0,L_0,W_0,\beta,C_{\rm dim}$ of [V] (4.1). Write $\gamma_{\rm pkt}$ for [V]'s channel constant $\min(1,10^{-4}/(4C_*))$, to distinguish it from the geometric deficit. We use the formulas in [IR54 §3](56-polynomial-masks.md#3-packets-along-an-algebraic-line), including $\beta=a_0/L_0$. Constants in $O_s$ or $\ll_s$ can depend on all these fixed parameters. They are independent of $u,d,F$ and the later choices unless indicated. Let $u\ge u_0$ be an integer, and write

$$
       V=(1+u)^{s-1},\quad v=\lceil d^{1/u}\rceil .
$$

The lower bound $u_0$ and all the constants denoted by capital letters with subscripts can be chosen independently of $u,d,F$. Fix a sufficiently large constant $D_0$, and set

$$
 L_-=D_0 V,\quad B=C_1 V L_-,\quad
 L_+\in[C_2 B,r_0 C_2 B],\quad C_{\rm mask}=r_0 C_1 C_2 V,
 \quad \lambda=c_1/(C_1 V),\quad J_0=1000,\quad \kappa=10J_0/\beta. \tag{Q2}
$$

Here $r_0=1+1/(8s)$ and $L_+$ is the first point on the grid $L_-r_0^{\mathbf N}$ at least $C_2B$. The integer $C_1\ge1$ bounds the outside log counts divided by $V L_\pm$, as in §2. Choose $c_1>0$ sufficiently small for the first common leakage, then $C_2$ sufficiently large for the other leakages. The constants determining the geometry in §5 are chosen next. Finally take $D_0$ sufficiently large for §5 and $u_0$ large enough for the estimates below. Ceilings of the parameters governing lengths can always be used. The obstruction uses the numerical scales themselves and cardinality bounds, so $B$ can be taken integral by increasing $C_1,D_0$ to integers.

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

## 2. Small outside alphabets and degree expansion

Write $h_\square$ for the log of the maximum of one and the house, and $|\cdot|_c$ for maximum absolute coefficient. Use the algebraic integers $\xi_i$, $1\le i\le u$, of IR54 §9, with $K=\mathbf Q$, no pre-existing generators, and separate monomial degrees $\le v$. Their log houses are $O(E)$, uniformly in $u$, by the integral grid $0,\ldots,dv$ there. Write $\phi$ for evaluation at this tuple. Put $M_0=32s$. The [IR52 determinant](54-field-interpolation.md#4-a-single-determinant-for-all-traces-and-jets) with the rectangle of [IR54 §9](56-polynomial-masks.md#9-a-field-presentation-with-separate-degree-bounds) gives a nonzero $\tau\in O_F$ and lifts

$$
 C(y)\in\mathbf Z[X_1,\ldots,X_u],\quad \phi(C(y))=\tau y,\qquad
 \deg_i C(y)\le m=\max(M_0,u(2v+1)).
$$

With $K_1=C_s((1+u)^4 v E+B)$ for a sufficiently large fixed $C_s$, we have

$$
 h_\square(\tau)\le K_1,\qquad
 \log^+|C(y)|_c\le h_\square(y)+K_1,\qquad
 h_\square(\phi(P))\le\log^+|P|_c+K_1
                                                                    \tag{Q5}
$$

when $\deg_i P\le s m$. Indeed $N=(2v+2)^u$, $\log N=O(u+R)$, every monomial in the relation rectangle has log house $O(u v E)$, and the relation norm bound is $\sqrt2 N\exp(O(u v E))$ by the central section estimate. The trace determinant uses $u!$ products of $u$ divided differences, each of coefficient norm at most $(2v+1)N$ times the relation bound, with evaluation of an additional rectangle at $\xi$ costing $O(u v E)$ per factor. The trace costs at most $\log d$. Finally $s u m\max h_\square(\xi_i)+u\log(1+sm)\ll_s(1+u)^3 v E$. This proves (Q5) with no hidden dependence on $u$.

A mask is in $G=\mathrm{UT}_{s+1}$ with polynomial entries. Independently sample every allowed integer coefficient on step $w$ uniformly in $[-e^{wL},e^{wL}]\cap\mathbf Z$. First use the **outside lists** with total degree $\le w-1$. They contain $\binom{u+w-1}{w-1}$ coefficients per such entry, so the log size is $\le C_1 V L$ for $L\ge1$. These lists at $L_-,L_+$ are the two exterior alphabets, with log sizes $\le B,C_{\rm mask}B$.

### The first transition

From an outside list at $L$ reach a full polynomial list at $r_0 L$, where $r_0=1+1/(8s)$, initially allowing total degree $\le w$ on step $w$. Use the independent destination mask, its commutator word and the offset and final matchings of IR54 §5. For this transition use ordinary integer offsets on every move. Split the target degree-$w$ monomials individually, distributing their at most $w$ variable factors among the $w$ simple roots. Use the same $w$-digit base expansion of the scalar coefficient as in IR54 §4. Thus there are at most $C_s(1+u)^s$ simple moves, of degrees at most one and log coefficient sizes $\le r_0 L+O_s(1)$. In a step-$k'$ entry of a conjugated offset at most $k'-1$ such degrees occur. Multiplication by the old mask thus preserves the outside bounds, because a product involving a positive old step $j$ has degree at most $(j-1)+(k'-j-1)$. The final left matching respects the full degree bounds. These matchings are the same partial permutations as in IR54.

Precisely, summing over all the simple moves and the final matching gives leakage at most

$$
 C_s(1+u)^{C_s}
       \big(\sigma+(1+b)\exp(-c_s L)\big),                         \tag{Q6}
$$

where $b\le C_s/\sigma^2$ is the node count and $c_s>0$ is fixed. To see the coefficient costs uniformly, a prefix or its inverse on step $j$ expands into at most $(2C_s(1+u)^s)^j$ products, each with $j$ factors of the stated size. The offset comparison on step $k'$ has at most $k'-1$ first-step parameters in addition to the integer offset, and the final matching has at least one old positive step. Their relative coefficient displacements are at most a fixed power of $1+u$ times $b e^{-3L/4}$ and $e^{-(r_0-1)L}$, respectively, by the offsets and convolution calculation of IR54. Sum the boundary strips over a polynomial number of coefficients and moves. The interpolation height per transition is

$$
       C_s(1+u)^{C_s}q\sigma^{-1}
                    (L+E+\log(2+1/\sigma)).                       \tag{Q7}
$$

Here the extra $E$ comes from evaluating monomials of degree one, using ordinary offsets. This cost occurs only in a common prelude.

### The common first transport

Join the two full lists between $r_0 L_-$ and $r_0 L_+$ by ordinary expansions at unchanged degrees $w$, then reverse the first transition at $L_+$. At unchanged degree (Q6)–(Q7) still hold. Choose $\sigma=e^{-c_2 L_-}$ for all these steps, with $0<c_2<c_s/4$. There are $O_s(1+\log(2V))$ steps, so total leakage is $\le e^{-c_1 L_-}=e^{-\lambda B}$ for fixed sufficiently small $c_1$, taking $u_0$ large. The total joint height is at most $q E\exp(O_s(B))$. This constructs $P_0$ with equal exterior fibres, since all the operations retain the product of the uniform indices. It is common to the labels and channels. The reverse transition at the upper end is needed here to return to the smaller set of monomials.

### Increasing the degree

Start again from the outside law at $L_+$ with the first transition. Increase the coefficients at the unchanged full degrees to a grid scale $L_*\asymp C_6 K_1$ sufficiently far above $L_+$, where $C_6$ is a large fixed constant. An increase of the constant in $K_1$ suffices to ensure that the desired upper end lies above $r_0 L_+$ for all $u$ under consideration in §6. Use

$$
  \sigma_L=e^{-c_2 L}+e^{-c_2 L_+}\sqrt{L/L_*}.
$$

At the first transition one may just use $e^{-c_2 L_+}$. The interpolation leakage and the boundary errors sum to at most $e^{-(\kappa+6)B}$ by (Q6), choosing $C_2$ large. Indeed the square roots sum geometrically, $b\ll_s e^{2c_2 L}$, and all powers of $1+u$ are absorbed by the margin in the exponent. If $E$ is large in the early part of the expansion, the $E$ term in (Q7) can be removed on the **unchanged full degree** steps by using monomial offsets $j X_i$ for monomial moves instead. For each degree-one parameter use its own monomial as the offset scale, which restores the degree bound $k'$ instead of $k'-1$ and leaves the coefficient displacement unchanged. Each such Hermite shift then uses only the integer digit. These estimates give total height $\le q K_1\exp(O_s(B))$ by summing the reciprocal square-root bound against $L$. The unscaled first transition still satisfies this estimate by (Q7).

Next use degree profiles indexed by simple roots. Initially give every simple root a degree allowance $m_j=1$. At a matrix entry whose interval of simple roots is $I$, of length $w$, allow total degree $\le\sum_{j\in I} m_j$ and every individual degree $\le w M_0$. Increase the allowances one at a time in rounds from $1$ to $uM_0$, keeping them pairwise within one of each other. For each destination monomial in the entry on $I$, place the variable occurrences in a string grouped by variable. Assign the string cyclically to the $w$ simple roots of $I$, ordering the roots by decreasing new allowance. The counts at these roots are balanced and do not exceed their respective allowances. Every one variable occurs at most $M_0$ times at any root, by the cyclic assignment and its total multiplicity bound $w M_0$. This splits the monomial into $w$ suitable factors. Split each integer coefficient into $w$ digits as before, and use one nested commutator per digit and monomial. The total word length is at most $\exp(O_s(1+u))$, since the individual cap allows at most $(sM_0+1)^u$ monomials.

In the offset conjugation on an interval $I$, the moving root is occupied by a scalar offset. Consequently the total degree is at most the sum of the **new** allowances on $I$ minus one. This is at most the sum of the **old** allowances, as only one root increased. The separate cap on every variable is immediate. The final left matching preserves the new limits. At the end every allowance is $u M_0$, so the total bounds are redundant and the result is the ordinary rectangular profile with first-step degrees $M_0$.

Then use the IR54 rectangular expansions from $M_0$ to $m$ in all coordinates, with ratios at most $r_0$. The bounded word in IR54 §4 has length $\le C_s s^{u+1}$ here. On the round steps and rectangular steps always go from $L_*$ to $r_0 L_*$, then reverse one same-degree coefficient expansion at the destination to return to $L_*$. There are

$$
                  l\le C_s(1+u+\log(2m))
$$

degree changes and returns. In each, use ordinary offsets and

$$
     \sigma=\frac{\exp(-C_7 B)}{1+l},
$$

with $C_7$ sufficiently large. The sum of the interpolation leakages is $\le e^{-(\kappa+6)B}$, since there are at most $\exp(O_s(u))$ moves per step. The prefix expansions in an entry of step $w$ have at most $\exp(O_s(u))$ products, each with at most $s$ factors. Every convolution count is at most $(1+sm)^{O_s(u)}$. Thus the total boundary cost is at most

$$
            l(1+b)\exp(O_s(u\log(2m))-c_s L_*),
$$

also $\le e^{-(\kappa+6)B}$ by (Q5) and the large scale constant. The term $B$ in $K_1$ absorbs the node logarithm in this estimate. Evaluation of each first-step parameter costs at most its log coefficient bound plus $K_1$ by (Q5). The total height is

$$
             \le q K_1(1+l)^2\exp(O_s(B)).                         \tag{Q8}
$$

To retain a bound linear in $1+\delta_F$, note that $l$ depends on $d,u$ alone, whereas the potentially long coefficient expansion preceding the degree changes used the geometric sum.

## 3. Returning to the whole ring and constructing the matrices

Use the full order $O_F$ as the destination at $r_0L_*$, starting with the terminal formal law at $L_*$. The law in $O_F$ has an independent house ball of radius $e^{w r_0 L_*}$ on each step $w$. Use its ordinary bounded word of first-step shifts $t$ of log house at most $r_0L_*+O_s(E)$, by the digit and coset construction of IR53 §3. For each shift use offsets $\tau j$ and the cleared matrix

$$
                    \tau^{b\nu-1} R_{t/\tau},\qquad
                    \nu=\lfloor\sigma q\rfloor .                  \tag{Q9}
$$

Here $b$ is the node count in the ordinary interpolation and we use the $\sigma$ of the last degree changes, counting this transition in $l$. For a prefix $P$, the conjugated offset is $I+\tau j P E_{i,i+1}P^{-1}$. Apply $C$ to the entries of $jPE_{i,i+1}P^{-1}$ above the diagonal. The resulting translating matrix in the formal ring has exactly the desired evaluation. Its step-$w$ entries have separate degrees $\le m$, and log coefficient norm bounded by

$$
       (w-1)r_0 L_*+O_s(E+K_1+\log(2+b)).
$$

Multiplication on the right respects the old formal degree limits. For fixed destination and node this is right multiplication by a fixed unitriangular polynomial matrix, hence injective. For a step-$w$ coefficient of the product the displacement divided by the width is at most

$$
 \exp\big(-3L_*/4+O_s(E+K_1+\log(2+b)+u\log(2m))\big).
$$

Indeed each summand involving a step-$j$ entry of the translation uses at most $j-1$ destination parameters and a step-$(w-j)$ entry of the old mask. Convolution and the number of boundary strips are absorbed by the $u\log(2m)$ term. The same match applies at both ends of the move. For the final match the evaluated old mask has log house $\le w L_*+K_1$ on step $w$ by (Q5). Multiplication on the left changes each new coefficient by a fraction $\le\exp(O_s(K_1)-(r_0-1)L_*)$ of its own width. The boundary estimate for $O_F$, from [IR60 §2](62-fourier-towers.md), is $O(d(\delta+\exp(O(E)-L_*)))$ for a relative displacement $\delta$. This is the volume comparison using the covering bound of IR53 §3. Hence (Q8) and the preceding leakage bounds include this additional step, increasing constants if needed.

The entries of $R_Z$ have degrees $\le b\nu-1$ in $Z$ with denominators dividing $(b!)^{2\nu}$, so (Q9) has no denominators at simulation primes above $b$. By [W] Lemma 7.3 its row height bound is $O_s(q(L_*+\log(2+b))/\sigma)$, since $h_\square(\tau)\le K_1$. For the reverse path take the same scalar times $R_{-t/\tau}$. Both are invertible at sufficiently large certificate primes, and multiplication by the nonzero scalar does not change the rank of the discrepancy. These steps occur in the common paths outside the label-dependent simulations. In the reverse direction the scalar is the same at every index, so the resulting discrepancy is a scalar multiple of that for the inverse. Neither a unit condition on $\tau$ at the simulation primes nor an exact inverse in (Q9) is needed.

Now apply the construction of [IR60 §6](62-fourier-towers.md#the-large-scales-in-the-final-integer-ring) in $O_F$, with the original labels and no multiplier. We recall the route. Write $\mu_L$ for the uniform list at scale $L$ in the full ring, and let $\omega$ be the list of $h'g$ with independent $h',g$ of laws $\mu_{L_b},\mu_{L_{\rm sk}}$. For each label and channel, $c_i$ denotes the central matrix with entry equal to the corresponding signed sum of coordinates. Use

$$
  \mu_{L_A}\longrightarrow\mu_{L_b}\longrightarrow\omega
  \longrightarrow c_i\omega\longrightarrow c_i\mu_{L_b}
  \longrightarrow c_i\mu_{L_A}.
$$

In the middle arrow for the target, keep the left factor $h'$ fixed. Expand $g$ from $L_{\rm sk}$ to $L_{\rm end}$, match to the central translate, and reverse the expansion with the labels translated. We call this part the skeleton. At helpers, use the same buffer $h'$ to absorb the changes to the skeleton described below. The matrices outside the middle arrow are common with the central translations suppressed from the output indices. For each geometric chain above $L_A=r_0L_*$ use

$$
          \sigma_L=e^{-c_2 L}+e^{-C_8 B}\sqrt{L/L_{\rm end,path}}+\eta,
$$

where $C_8>\kappa+10$ is sufficiently large, and $\eta=e^{-X}$ on the skeleton only, zero otherwise. The expansion word length is bounded in terms of $s$ alone. For an elementary offset with $b\ll_s e^{2c_2 L}$ nodes the relative displacement at every entry is $\le b\exp(-3L/4+O_s(E))$, using at most $w-1$ parameters of log house $r_0 L+O_s(E)$. For final matching it is $\le C_s e^{-(r_0-1)L}$. The volume estimate just recalled and $L_A\ge C_6 K_1$ make all the strip errors summable. The two aperture terms sum geometrically, and the extra skeleton cost is $O_s(X e^{-X})$, since the ratio of terminal and skeleton scales is at most $e^{500X}$. With the previous constants sufficiently large the leakage for all these paths including the reverse common paths is $\le e^{-(\kappa+3)B}$.

The same first grid points as in [V] above $e^{-388X}H,e^{-300X}H,10H/k$ give $L_{\rm sk},L_b,L_{\rm end}$, respectively. They exceed $L_A$ by (Q4) and $L_{\rm sk}\le L_b/2<L_{\rm end}$. The lower bound prescribed for $T$ can ensure all aperture conditions, including $q\sigma\gg_s1$. The node logarithms are $O_s(B+\log(2+l)+\log(2+H))$ in all chains, by the square-root terms in the apertures, and at most $O_s(1+X)$ in the skeleton and repairs. All node counts are below the simulation primes since $\log\ell\ge e^{-400X}H$ and (Q4) holds. These assertions are uniform even when $T$ is much larger than $H$.

The representative and correction costs are exactly the following. Choose a representative modulo $\ell^s O_F$ of log house $\le s\log\ell+O(E)$ for every replacement start entry and shift. Choose the coefficient of order $a'$ in the Taylor correction as a representative of $(t_0-t)^{a'}$ modulo $\ell^{b_{\rm sim}} O_F$ of log house at most $b_{\rm sim}\log\ell+O(E)$, using coefficient one for order zero. Here $b_{\rm sim}=\lfloor e^{-10X}T\rfloor$. The correction lemma of [V] §4.3 gives an extra leakage $\le C_{\rm dim}b_{\rm sim}/\nu\le e^{-8X}$ and joint height

$$
       O_s(q(\log(2+b)+\max h_\square(t))/\sigma+ E+
                                      b_{\rm sim}\log\ell_{\max}).
$$

The proof there applies entrywise because all denominators at the simulation primes are units, and the final $b_{\rm sim}$ rows per node argument uses only the equality of masks there. A matched permutation edge has displacement in $I+\ell^s\mathrm{Mat}_{s+1}(O_F)$. A step-$w$ entry is the product of $w-1$ copies of $\ell$ with its quotient by $\ell^{w-1}$, all divisible by $\ell$. These give the same bounded number of commutator moves. The log houses of the replaced masks and all repair parameters before buffering are at most $e^{-370X}H$. This follows from the scales, the bound $O_s(1+X)$ on skeleton node logs, the helper size in §4 and $E\ll e^{-500X} H$ from (Q4), with a fixed multiple allowed for products and inverses. The repair offset permutations use exact inverses and have boundary cost $O_s(d\exp(O_s(E)-L_b/2))$ per move by the same volume estimate. They keep the matrix congruence even on the unmatched portion. The central target matching and both buffer matchings have even smaller losses by the sizes in [V] §4.5, with a factor $d\exp(O_s(E))$ absorbed by (Q4).

Summing the large-scale heights against the reciprocal square-root bound gives $O_s(e^{C_8 B} q L_{\rm end,path})$ per path. The corrected helper layers have $\sigma\ge e^{-X}$ and number $O_s(X)$, and $b_{\rm sim}\log\ell_{\max}\le T e^{-409X}H$. In total, using $nq\le T/\gamma_{\rm pkt}$ and (Q8), the channel sums of the target and joint helper heights are bounded respectively by

$$
 \begin{split}
 &T\exp(O_s(B))\big(K_1(1+l)^2+L_b\big)+O_s(T e^{C_8 B}H/k),\\
 &T\exp(O_s(B))\big(K_1(1+l)^2+L_b\big)+O_s(T X e^{-369X}H).
 \end{split}                                                       \tag{Q10}
$$

Here and throughout the constants may depend on the earlier fixed geometric data. In particular the coefficient in the last target term is independent of $u$ and $B$. Choose $C_3>C_8+1$ large enough for that term. Since $X/B=n$ is large and $l\ll_s1+u+R$, (Q4) proves the respective allowances $\zeta TH/4$ and $e^{-200X}TH$. The two discrepancies of IR53 §9 satisfy the bounds there, the common one factoring through the first $P_0$ discrepancy. The logs of the finite list lengths are $O_{F,H,\mathrm{data}}(1+\log(2T))$, because multiplicities are the only interpolation lengths depending on $T$ and we may keep each node count independent of $T$ by using $b=\lceil 3L_0/\sigma^2\rceil$. The choice of $T$ can therefore guarantee

$$
            \log(rD)\le e^{-500X}TH,                                \tag{Q11}
$$

where $r$ is the probe row dimension and $D$ the transport length in one channel. The extra dimensions of every formal law are thus accommodated before passing to certificate primes.

## 4. The uniform geometric side

The exclusion and the order of the certificate-prime limit in IR53 §§4 and 7 work verbatim. Their degrees, chart and witnesses are fixed before $u,d$. In particular the single Galois-stable span of exceptional points is taken before any field-dependent construction. Only the digit and probe estimates need to be made uniform in $k$.

Use IR53 §5 with $H=B_0h$, its fixed constants $B_0,c_Y,c_Z,l_{\rm geom},\rho$, and the digits from §3 there. The digit counts are $l_Y,l_Z\le k+1$, and $f=1+a l_Y+b l_Z\le C_4 k$ for a fixed $C_4$, where $a,b$ here count the coordinates of the two projective blocks. Thus the [sign matrix of [W]](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L1959-L1989) is available with (Q3). At the target each digit has log house $\le h/k+O(E)$, and (Q4) absorbs both this extra term and the $O(\log(2k))$ added on taking a signed sum. Hence every encoded target label has log house $\le3H/k$.

In (4) of IR53, the polynomials $g_\kappa(w)$ have degrees $O(k)$ and coefficient sums $O(k)$. The products $q_\alpha$ have only a fixed number of factors. Their powers and monomials through $L_T\ll kT$ in the probe formula therefore have log coefficient sums $O(T\log(2k))$, and expanding at a point in additional variables costs at most $O(kT)$ from the binomial sums. Dividing by the common factor $q_\alpha(z_*)^{l_{\rm geom}T}$ in the target coefficients uses the binomial expansion in the positive increments of $q_\alpha$, as in IR53 §5. The same coefficient-sum estimate $O(kT)$ holds after this division, since one expands at most $O(T)$ such factors. Thus the error in the archimedean saving per $T$ is bounded by

$$
    (2l_{\rm geom}+2\delta+\rho)h/k+O(k E+k\log(2k)).
$$

This is at most the allotted fraction of $h$ by (Q3)–(Q4) with $C_3$ large enough, and the product formula computation is unchanged. The log ratio of probe dimensions is at most

$$
 \log(r/D_{\rm col})\le O(1)+
 f\log\left(\frac{L_T+f}{\lfloor\rho T/2\rfloor+1}\right)
      \ll k\log(2k)\le n ,
$$

using $T\ge f$ large. The row log is $O_k(1+\log T)$, as required for (Q11).

The parameter chart and scale coordinates in IR53 §6 have total height $O(h+E)$. At most $O(d e^{400X})$ primes in the interval of [V] are discarded by the product formula. The prime number theorem supplies at least $\exp(\tfrac12 e^{-399X}H)$ primes there for large parameters, because the logs of the interval endpoints tend to infinity and the ratio of the endpoints themselves tends to infinity. This leaves $\lceil e^{901X}\rceil$ primes by (Q4), and the alternatives give at most $e^{999X}$ helper tags. Lifts of the parameters by the covering estimate give the exact helper graph points of log house $O_s(\log\ell+E)$. In reconstructing their zero digits, the powers of the base give the explicit bound $O_s(k(\log\ell+E)+\log(2k))$. This and the sign sums are $\le e^{-389X}H$ for the encoded labels by $\log k=O(B)$, $\log\ell\le e^{-399X}H$ and (Q4). For the translated helper probes the log house bound is

$$
 O_s\big(T k^2(\log\ell+E+\log(2k))\big)
       +b_{\rm sim}\log\ell+ O(E)+O_k(1+\log T).
$$

Indeed the row polynomials have degrees $O(kT)$ and log coefficient sums $O(kT)$, and the integral translation matrix is reduced modulo $\ell^{b_{\rm sim}}$ exactly as in IR53. Taking $T$ sufficiently large gives the required $\le e^{-150X} TH$. This also gives the stronger center bound before the signed sums, after reducing $e^{-389X}$ to $e^{-390X}$ there.

The Witt energy reduction of IR53 §7, including $f(P-1)\le TP$ for $T\ge f$, keeps the certificate degree constant $C_*$ and the target and helper jet constants independent of $k$. The equations in IR53 §7 and the sign polarization therefore apply with the same $\beta$ and $C_{\rm dim}$. All acquired dimensions are finite at each arithmetic instance. The prime-field comparison takes the limit separately for that instance and requires no uniform rate in $d,u,k,T$.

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
       \le P_{\rm id}(t)-a_h\beta\lambda X/8+t^2 X+O_s(Vn)+o(1).
$$

The quadratic term follows from $\sqrt{1+4t^2}\le1+2t^2$ and $n\log m_-\le X$. Choose $c_4=a_h\beta c_1/(32 C_1)$ and $0<c_3<c_4/100$. Then choose $D_0$ large enough to absorb the $O_s(Vn)$ into $c_4X/V$, as $X/V=C_1D_0 Vn$. Thus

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


To conclude, take the canonical twists of IR53 §1 and apply the [IR48](50-one-coordinate.md) passage to the logarithmic pair and the [IR49](51-jacobian-minors.md) toroidal transfer, in the order of [IR54 §10](56-polynomial-masks.md#10-passage-to-the-logarithmic-determinant). All auxiliary geometric choices are fixed before $F$. Replacing $s$ by the largest of the finitely many lengths only enlarges the bound. The auxiliary extension in IR48 changes $d$ to $8d$ and increases $\delta_F$ by at most a fixed constant. Thus $R$ increases by $\log 8$, $L_d$ increases, and (Q1) changes by at most a fixed factor. The coefficient of the reduced count remains one, including at a simultaneous contact with several components. This proves Theorem IR77.1 under the stated inputs.

[Checkpoint and exact finite checks](../../checkpoints/CP-IR77-growing-degree.md)
