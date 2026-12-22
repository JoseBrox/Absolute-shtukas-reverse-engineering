# Nested original prices and depthwise integral optima

**AP-007.26n.2.** On the actual good masks of the two-balance rare window, a fixed list of nested price budgets has an exact assignment formula for the best ordinary prime-depth loss. Relative loss and ambient loss have different formulas. With sufficiently many genuine spectator axes, a single integral section attains every pointwise optimum for both measurements. An explicit three-tier example achieves this on each spectator axis with bounded lift norms in the inherited metric. In contrast, a bound on just the **sum** of the two price slopes can make the depth-one and depth-three optima incompatible. Both statements concern the same original price tiers; the feasible sets differ.

## 1. The original source and its nested images

Use the [rare two-balance chamber](rare-class-raw-loss-in-two-score-windows.md), §§1–2, and the [literal good-mask construction](exact-index-for-a-two-level-original-price.md), §1. The \(1+1+n\) sites have original weights \((1,0),(0,1),(1,1)\) with multiplicities \(1,1,n\). In the retained all-high chamber the two original rare names coincide and the shared names have total shift minus the rare shift. There are three possible original shifts, \(-1,0,1\). On the fixed chart \(d=2\), or on the companion chart \(d=14\), the actual local output lattices in \(V=C\oplus\mathbb Z\langle u,x,y\rangle\) are
\[
 U_-=C\oplus\langle u,x\rangle,
 \qquad U_0=C\oplus\langle u,y\rangle,
 \qquad U_+=C\oplus\langle u+dy,x+y\rangle.
\]
Here \(C\) is the original common two-coordinate summand. In \(V^{\otimes2}\), the image of the freely matched pair is full, while the actual common-name image \(L_\Delta=\sum_i U_i\otimes U_i\) has all axes except one unscaled in a common unimodular frame. Replace the two standard axes \(x\otimes y,y\otimes x\) by \(f_1=x\otimes y+y\otimes x\), \(f_2=x\otimes y\); the common-name image scales \(f_2\) by \(d\). In particular, with \(z=x+y\), its genuine lifts include the sums
\[
 \begin{split}
 f_1&=z\otimes z-x\otimes x-y\otimes y,\\
 d f_2&=z\otimes(u+dy)-x\otimes u-y\otimes u-d\,y\otimes y.
 \end{split}
\]
Each pair term uses one original arm on both sites. On the unrestricted pair \(f_2\) itself is a split-name lift. The other axes and their lifts are those of AP-007.26m.2b, §1.

Designate \(m\) disjoint shared pairs and fix nested sets of pair positions \(P_0\supseteq\cdots\supseteq P_s=\varnothing\). A word is in the source prefix \(E_{\le t}\) when it is an originally admitted word and its two **original** arm names agree on every pair in \(P_t\). A word is assigned to its first prefix's price tier. No original word is removed, and none of the four marks or score thresholds change. A good free \(C/A\) mask is one with at least \(2m+2\) genuine \(C\)-positions among the \(n-2m\) other shared sites.

On one such mask the prefix image \(J_t\) of the actual addition \(F\) is the tensor of \(L_\Delta\) at the rare pair and at all pairs of \(P_t\), the unrestricted pair lattice at the remaining designated pairs, and the full free spectator tensor lattice \(M_f\). For the nontrivial containment, choose actual lifts at the rare and designated sites. For each term one prescribes the remaining score in the interval \([-2m-1,2m+1]\). The running-score, unimodular basis at the free \(A\)-positions from AP-007.26m.2b leaves a running total in \([-1,1]\); genuine \(C\)-positions then pad the difference without changing their vector or old maps. The free \(A\)-basis does not depend on the residual. This works independently for all terms of an integral sum; it is not an independence assumption on the admitted word list. Thus the same spectator basis can be used for every prefix, and for each individual allowed tensor axis there is a literal lift. Precisely, with \(D=\operatorname{rk}M\), the ambient target \(M\), full original raw image \(L\), and every \(J_t\) have a common integral frame \(f_j\):
\[
 M=\bigoplus_{j=1}^D\mathbb Z f_j,\qquad
 L=\bigoplus_j d^{b_j}\mathbb Z f_j,\qquad
 J_t=\bigoplus_j d^{b_j+a_{tj}}\mathbb Z f_j .                 \tag{1}
\]
Here \(b_j\) is the rare-pair exceptional-axis indicator, and \(a_{tj}\) counts exceptional axes among \(P_t\). Thus \(a_{0j}\ge\cdots\ge a_{sj}=0\), \(J_s=L\), and \(a_{tj},b_j\) are independent of the spectator axis. The remaining arguments for diagonal lattices of the form (1) hold for any integer \(d\ge2\); the claim of an original realization is restricted to the charts just specified. No orthogonality of the frame in the fixed target metric is required.

## 2. Simultaneous integral ranks and the same source metric

Use the fixed original source direct-sum metric, dividing the squared norm of each original word's summand by its assigned \(z_t>0\), where \(z_0\ge\cdots\ge z_s\). In the target keep one fixed metric, independent of prices, prime, depth, and choice of lifts. An integral section of a full-rank \(H\subset L\) is an integral lift of a basis of \(H\), extended by linearity. Let
\[
 K_t=H\cap J_t,\qquad \mu_t=\text{least number of generators of }H/K_t.
\]
The intersections \(K_t\) need not be primitive. Nevertheless one section of \(H\) has at most \(k_t\) basis lifts outside \(E_{\le t}\), for all \(t\), if and only if \(\mu_t\le k_t\) for all \(t\). Necessity is projection of the spanning list of output generators. For sufficiency, having constructed \(P_{t-1}\subset K_{t-1}\) primitive in \(H\), use Smith on \(K_t/P_{t-1}\subset H/P_{t-1}\). The latter lattice is free and the quotient by the former is \(H/K_t\). Its unit factors give a primitive sublattice of rank \(D-\operatorname{rk}(P_{t-1})-\mu_t\) in \(H/P_{t-1}\) lying inside \(K_t/P_{t-1}\). Lift that sublattice to extend \(P_{t-1}\) to \(P_t\subset K_t\) primitive in \(H\) of rank \(D-\mu_t\). Start with \(P_{-1}=0\). Compatible bases through this flag give one integral basis of \(H\). Lift each new vector through the actual \(F(E_{\le t})=J_t\), without changing the earlier choices.

For the resulting exterior product \(w\) define the normalized log cost
\[
 \Gamma_z(w)=\log\|w\|_z^2+D\log z_0.
\]
By Hadamard, one fixed section satisfies
\[
  \Gamma_z(w)\le \sum_{t=0}^{s-1}\mu_t\log(z_t/z_{t+1})+C
\]
for a finite price-independent \(C\). In fact every integral section of \(H\) has the reverse lower bound with a fixed subtractive constant for this finite unpriced source. To see it, let \(X\) be the lift lattice and take independent original coordinate rows of its lift matrix from the most expensive tiers first, extending the list at each tier. For each \(t\) the number of selected rows outside \(E_{\le t}\) is the rank of the projection of \(X\) to those rows. This count is at least \(\mu_t\): \(X\cap E_{\le t}\) is primitive inside \(X\), so its image is a primitive sublattice of \(H\) contained in \(K_t\) and has rank at most \(D-\mu_t\). The selected integral maximal minor is nonzero. The blockwise unweighted source metrics dominate some positive scalar multiple of the coordinate squared norms. Exterior Cauchy–Binet then bounds \(\|w\|_z^2\) from below by the squared minor times that scalar to power \(D\) and the product of the selected inverse prices. Normalizing gives the claimed lower bound, even if lifts vary with prices. This identifies the leading cost on the ordered price cone. It does not assert an equality with the [real covariance determinant](exact-native-price-and-eigenspace-gluing.md), which is a separate measurement using the same fixed input metric. The target coarea identity \(\log\operatorname{covol}(H)-\log\operatorname{covol}(L)=\log[L:H]\) holds in that one target metric.

## 3. Exact assignment formula for separate prefix budgets

Fix integers \(D\ge k_0\ge\cdots\ge k_s=0\). Give \(k_{t-1}-k_t\) optional slots to tier \(t\) for \(1\le t\le s\). For \(G=M\) (ambient) put \(B_j=b_j\), and for \(G=L\) (relative) put \(B_j=0\). For any prime \(p\) and integer depth \(h\ge1\) set
\[
 \begin{aligned}
 v&=v_p(d),\qquad c_j=\min\{h,v(B_j+a_{0j})\},\\
 w_{ij}&=\max\{0,c_j-v(B_j+a_{tj})\},
 \end{aligned}
\]
when \(i\) is a tier-\(t\) slot. A partial matching uses each slot and axis at most once. The least possible **ordinary** loss at \(p,h\), over all integral sections satisfying the separate prefix budgets, is
\[
 \min_H\,\log_p\bigl|G/(H+p^hG)\bigr|
 =\sum_j c_j-\max_{\mathcal M}\sum_{(i,j)\in\mathcal M}w_{ij}.          \tag{2}
\]
At an exceptional prime the two instances of (2) are different; the ambient loss is not obtained by adding the capped old index to the relative loss. The formula concerns reductions of actual integral images, not freshly solved congruences.

For the lower bound on loss, adjoin \(J_0\) to \(H\); this cannot increase loss and preserves the prefix budgets, since mod \(J_t\) the same later lifts generate. Use a basis adapted as in §2, assigning \(D-k_0\) lifts to the initial prefix, then the prescribed optional broad slots (a lift in an earlier tier can occupy a later slot). With \(J_0\) adjoined the initial lifts may be dropped. In \(G\otimes\mathbb Z_p\) the augmented generator matrix for the reduced quotient has diagonal columns \(p^{c_j}e_j\) and slot columns divisible in row \(j\) by \(p^{v(B_j+a_{tj})}\). Expand any full minor, assigning the distinct axes touched by the later slot columns: each term saves relative to the diagonal at most the weight of the matching of those rows and slots. Thus every full minor is divisible by the power given by (2). The index of the generated full lattice is the gcd of these minors, locally at \(p\). Conversely, adjoin to \(J_0\) a genuine \(J_t\)-axis generator for every positive edge of a maximizing matching. Distinct axes make the loss exactly the stated expression, and the resulting image mod \(J_t\) is generated by at most \(k_t\) later-tier vectors. The flag in §2 gives an actual integral section with those budgets.

## 4. One simultaneous optimizer on repeated original spectator axes

Suppose \(r\) actual spectator axes carry the same lattice ladder (1) with identical score eligibility. The preceding construction of \(M_f\) supplies precisely these copies on a good mask. Take the display (1) for one copy, and scale every budget by \(r\). For \(p\mid d\) set
\[
 h_p^{\mathrm{amb}}=v_p(d)\max_j(b_j+a_{0j}),\qquad
 h_p^{\mathrm{rel}}=v_p(d)\max_j a_{0j}.
\]
If
\[
       p^r>h_p^{\mathrm{amb}}+h_p^{\mathrm{rel}}\qquad(p\mid d),       \tag{3}
\]
a single integral section attains every pointwise optimum (2) for both measurements. Condition (3) is sufficient, not necessary. It is not a request to add axes to a given target: apply it only on actually available repeated axes. The conclusion gives a finite price intercept by §2; no uniform bound on that intercept is asserted for this construction.

For each \(p\mid d\), and each \(h\) up to the indicated cutoff for each measurement, choose a maximizing matching with only strictly positive edges. Write the generic tier-\(t\) slot \(i\) in \(G\)-coordinates as \(d^{B_j+a_{tj}}X_{ji}\) in row \(j\), with independent entries \(X_{ji}\) shared across the two measurements. Form the square minor consisting of the matched broad columns and the diagonal columns \(p^{c_j}e_j\) on unmatched axes. The chosen matching contributes a monomial of precisely the optimal valuation. Every other permutation term has no smaller valuation by (2). Permutations assigning different rows to broad slots have different monomials. Divide the entire minor by its lowest power of \(p\) and reduce modulo \(p\); the result is a nonzero multilinear polynomial in the \(X_{ji}\) (a unit constant for an empty matching). The product of these witness polynomials is nonzero and has degree in each individual variable at most \(h_p^{\mathrm{amb}}+h_p^{\mathrm{rel}}\). Under (3) it is nonzero somewhere on the grid over \(\mathbb F_{p^r}\), by the iterated univariate root bound.

Choose a monic polynomial \(f\in\mathbb Z[X]\) of degree \(r\) with irreducible reduction at each \(p\mid d\), using coefficientwise Chinese remaindering of monic irreducibles over the respective prime fields. In \(R=\mathbb Z[X]/(f)\) choose one common assignment of the entries by Chinese remaindering the coefficients of the residue-field choices in the power basis. Expand each entry to its multiplication matrix on the \(r\) repeated actual axes. These are ordinary integral combinations of available original tier-axis lifts, not newly admitted words or coefficients in the original problem. Adjoin all expanded slot columns to the actual \(J_0\). At each test \(p,h\), the normalized witness is a unit modulo \(p\) in \(R/pR\); multiplication by it has ordinary determinant prime to \(p\). The determinant of the restricted-scalar minor is the norm of the \(R\)-determinant, so its valuation is exactly \(r\) times the one-copy optimum. For example, the norm identity follows by extending to a splitting field of \(f\), where the \(r\) conjugate matrices form a direct sum. The irreducibility of a reduction of the monic \(f\) implies rational irreducibility and separability in characteristic zero. The augmented diagonal columns at a test are local replacements for the actual \(J_0+p^hG\); the only globally constructed integral lattice is \(J_0\) plus the CRT lifts.

The optimum in (2) scales by \(r\) even against arbitrary cross-copy sections: aggregate any competing assignment of copied slots and axes to a bipartite flow and divide by \(r\). This is a feasible fractional matching on the original slots and axes, whose weight cannot exceed the integral matching optimum by integrality of bipartite matching. Repeating an optimal original matching \(r\) times proves the other inequality. All later depths beyond the indicated cutoffs are stable because \(J_0\) is included, and \(G/J_0\) is trivial at \(p\nmid d\). Finally, at any prefix only the later-tier column blocks are needed to generate the image modulo \(J_t\); at most \(r k_t\) generators suffice. The simultaneous primitive flag from §2 supplies the single integral section for all these caps and all prices in the given order.

## 5. An explicit three-tier optimizer with short lifts

On a good mask take three designated pairs \(A,B,C\), with equality of the two literal arm names required on \(A,B,C\) in the cheapest tier, on \(B,C\) in the middle prefix, and on none in the full source. Keep every admitted original word and price it by its first qualifying tier. The notation \(C\) for the third pair in this list is separate from the local common summand. Write \(x\in\{0,1,2\}\) for the number of exceptional \(f_2\) coordinates in \(B,C\), \(y\in\{0,1\}\) for the indicator at \(A\), and \(b\in\{0,1\}\) for that at the rare pair. Relative exponents of \(J_0,J_1,L\) are \(x+y,x,0\); ambient exponents add \(b\). Per spectator axis there are \(25^4\) target axes, with multiplicity \(\binom{2}{x}24^{4-b-x-y}\) for each type. Choose separate budgets \(k_0=26,\ k_1=25\).

Work in the \(L\)-axis frame \(e_j=d^{b_j}f_j\). Adjoin to \(J_0\):
1. The \(24\) broad axes of type \(b=0,\ x=2,\ y=1\).
2. One broad sum \(e_H+e_C\), where \(e_H\) is the sole axis of type \(b=1,\ x=2,\ y=1\), and \(e_C\) is an axis of type \(b=0,\ x=2,\ y=0\).
3. One middle axis of type \(b=0,\ x=0,\ y=1\).

The supports of these selected generators are disjoint. In the mixed pair of axes a basis of the post-adjunction lattice is \(e_H+e_C,d^2e_C\), with the latter lifting through the cheapest prefix; the old cheap generator \(d^3e_H\) is in their span. Everywhere else keep the remaining cheap axes. These are true original lifts by the tensor expansions and pads in §1. In a cyclic subgroup generated by a sum on disjoint axes, the \(p\)-part order is the larger of the two \(p\)-part orders. Thus the savings from the full-cheap baseline \(\sum_jc_j\) in (2) are
\[
 \begin{split}
 \text{relative:}\quad &25\min\{h,3v\}+\min\{h,v\},\\
 \text{ambient:}\quad &24\min\{h,3v\}+\min\{h,v\}\\
 &+\max\left\{\min\{h,2v\},\ (\min\{h,4v\}-v)_+\right\}.
 \end{split}                                                        \tag{4}
\]
Here \(v=v_p(d)\) and \(a_+=\max\{a,0\}\). These savings are optimal. Any middle slot has gain at most \(\min\{h,v\}\); any broad slot at most \(\min\{h,3v\}\). Relatively \(25\) axes can furnish the latter bound. Ambiently the \(24\) unscaled triple axes are pointwise as good as any alternative. The remaining exceptional triple has gain \((\min\{h,4v\}-v)_+\); every other remaining axis has \(x+y\le2\), so its gain is at most \(\min\{h,2v\}\), attained on an unscaled double. The specified middle axis is distinct, and the sum realizes the remaining maximum without a depth-dependent choice.

At deep depth the gain is \(76v\); it rises to \(77v\) if the middle is relaxed to a \(26\)th broad, and drops to \(75v\) if only \(25\) noncheap lifts are allowed. A single pure-axis matching is not a simultaneous optimizer: full-depth relative optimality requires all \(25\) triple axes in broad slots, including the sole scaled one; at ambient depth one with \(p\mid d\) the scaled one gives zero, although the optimum requires \(26\) positive digits. Repeating the construction on all available spectator axes multiplies ranks, budgets, and both gains exactly, with optimality still following from assignment integrality. No finite-field extension is needed in this example.

Let \(N=n+2\) be the total number of physical sites, and \(D\) the actual output rank of the block. Each selected basis vector has an original lift of unweighted norm at most \(\exp(O_d(N))\), since the local expansions have bounded coefficients, bounded norms, and at most exponentially many terms over the physical sites. The mixed slot adds just two such lifts, and its cheap companion has the same bound. The fixed local metrics' least eigenvalues give \(\exp(-O_d(N))\) as a lower bound for the unweighted source metric in integral product coordinates. The two actual quotients \(H/(H\cap J_0)\), \(H/(H\cap J_1)\) have generator counts \(26,25\) per spectator axis: all the stated slot images have disjoint support; mod \(J_0\) the broad and middle slots all have order divisible by \(d\), while mod \(J_1\) exactly the broad slots do. Hence for this same lattice and these original prices, one fixed integral lift attains
\[
     \Gamma_z(w)=k_0\log(z_0/z_1)+k_1\log(z_1/z_2)+O_d(ND)
\]
with budgets scaled on repeated axes. The upper bound follows from the actual bounded lifts and Hadamard, the lower one from §2 and the fixed local eigenvalue bound. This estimate compares source prices and integral lifts, not a purported equality with a covariance determinant. On the target, at full depth \([M:L]=d^{D/25}\) remains part of the actual index; formula (4) retains its finite-depth effect separately.

## 6. A single scalar budget has incompatible optima

Keep exactly the same three tiers, but set their prices to \(T^2,T,1\) for \(T\ge1\), and bound only the exponent of \(T\) in \(T^{2D}\|w\|_T^2\). For any section let \(q\) be the increment in the rank of the intersection of its lift lattice with the middle prefix, relative to the cheapest prefix; let \(u\) be the rank outside the middle prefix. The integral lift lattice has a primitive flag from these actual coordinate-source intersections. The most-expensive-first independent rows used in §2 realize both projection ranks in a single nonzero maximal minor, and no other minor exceeds either rank. Hence the exact exponent of the lift is \(q+2u\), using the one original metric. Fix just the bound \(q+2u\le 2s_0\); this allows different choices of the two separate prefix budgets \(q+u,u\).

Consider a prime \(p\) with \(v_p(d)=1\) in the stated charts, and let \(g_h\) be the gain relative to \(J_0\) at depth \(h\) in \(G=L\) or \(G=M\). For the upper bound we may adjoin \(J_0\) without supposing it preserves the scalar budget. The lift flag shows that the added subgroup modulo \(J_0\) has at most \(q\) generators in \(J_1/J_0\) of exponent dividing \(d\), and \(u\) further generators in \(L/J_0\) of exponent dividing \(d^3\). Projection to \(G/(J_0+p^hG)\) cannot increase these orders. Thus
\[
          g_1\le q+u,\qquad g_3\le q+3u,\qquad g_1+g_3\le4s_0 .
                                                                    \tag{5}
\]
On a good mask, or on a sum of good masks of total rank \(D\), take \(1\le s_0\le 24D/25^4\). For either substrate the exact nondominated pairs of gains are
\[
              (g_1,g_3)=(2s_0-u,\,2s_0+u),\qquad 0\le u\le s_0.       \tag{6}
\]
To achieve a pair in (6), make \(u\) broad replacements of the cheap axes of type \(b=0,\ x=2,\ y=1\), and \(2s_0-2u\) middle replacements on \(b=0,\ x=0,\ y=1\), leaving all others cheap. The first type is available on \(24D/25^4\) axes and the second on \(24^3D/25^4\) axes. The replacements are actual primitive \(L\)-axes, and those of the second type are already \(J_1\)-axis generators. Because all replacements have \(b=0\), the gains are the same in both measurements. The flag cost is at most \(2s_0\). Conversely, with the given \(u\), the budget forces \(q\le2s_0-2u\), so (5) bounds both coordinates by the corresponding pair in (6). The listed pairs have equal sum and neither dominates another.

The separate optima are \(g_1=2s_0\) and \(g_3=3s_0\), incompatible for every \(s_0>0\). At \(s_0=1\) the choices are exactly \((2,2)\) and \((1,3)\): the scalar budget can buy two middle gains of order \(p\), or one broad gain of order \(p^3\). At \(s_0=24D/25^4\) the aggregate deficit from the two separate depthwise optima is at least \(s_0\), a positive fraction of the actual rank. On the \(d=14\) chart one may also compare depth one at \(2\) with depth three at \(7\), since the very same capacity argument and constructions work at the two primes. This is not a failure of (2)–(4): those claims fix each prefix budget, so neither slot type may be traded for the other. Nor does it contradict the two-level simultaneous optimizer in AP-007.26m.2b, where there is only one nontrivial prefix budget.

**Persistence without discarding the bad masks.** Keep the same all-high chamber with all free masks. Each named local arm is a direct sum of the common \(C\)-summand and its \(A\)-part. The three price predicates depend only on original names, so all three images split integrally into mask images. The real source need not make masks orthogonal; price blocks, not masks, are orthogonal. Let \(D_{\mathrm{all}}=5^{n+2}\), \(D_G,D_B\) the ambient dimensions of the good and bad masks, and \(r_B=\operatorname{rk}L_B\le D_B\) the bad raw rank. The exact bad fraction is
\[
 \frac{D_B}{D_{\mathrm{all}}}
 =5^{-(n-6)}\sum_{j=0}^7\binom{n-6}{j}\,2^j3^{n-6-j},
\]
with \(j>n-6\) contributing zero. It tends to zero exponentially. Set \(s_0=24D_G/25^4\) and use the same full scalar budget \(P=2s_0+2r_B\) at both depths. Normalize by the actual full raw rank. A basis of \(L_B\) has genuine integral lifts and costs at most \(2r_B\). Appending it to a good-mask depthwise optimizer therefore gives lower bounds \(2s_0,3s_0\) for the respective full-window optimal gains.

For an arbitrary full section project its gain subgroup modulo \(J_0+p^hG\) onto the good factors. There the \(q\) middle and \(u\) broad generators still have order bounds \(d,d^3\), so the sum of the good depth-one and depth-three log-orders is at most \(2q+4u\le2P\). The kernel at depth \(h\) adds at most \(hD_B\), for the relative as well as ambient quotient. Therefore for any admissible full section,
\[
 g_1+g_3\le 2P+4D_B=4s_0+4r_B+4D_B .
\]
The aggregate deficit from the two full depthwise optima is at least \(s_0-8D_B\), positive for sufficiently large \(n\), with lower bound per ambient rank tending to \(24/25^4\). At \(n=100\) the exact bad fraction is below \(10^{-12}\), and the deficit lower bound exceeds \(6/10^5\) of the ambient rank. This transfers incompatibility, not the exact frontier, to the full retained chamber at those fixed depths. It does not assert an exact bad-mask bound for (2)–(4), or a result uniform in arbitrarily growing depths or over other scalar chambers.

## 7. Exact checks and scope

The assignment replay independently enumerates \(1{,}787\) tuples of integral generators over \(41\) small lattice, embedding, and depth cases, computing capped losses from exact determinants. An integral min-cost-flow check of the \(390{,}625\) axes per spectator tests (4) at \(100\) valuation and depth cases, including zero valuation and clipped intermediate depths. At \(v_p(d)=1\) the exact losses for \(h=1,2,3,4\) are
\[
 \begin{array}{c|rrrr}
    & 1 & 2 & 3 & 4\\\hline
 \text{relative} &44999&46799&46799&46799\\
 \text{ambient} &58823&62351&62424&62424
 \end{array}
\]
The repeated-axis CRT check uses a nine-dimensional integral chart with \(d=14\), three original copies of the diagonal ladder, and polynomial \(X^3+7X+9\) irreducible at both \(2\) and \(7\). It expands actual multiplication matrices and verifies both losses at every depth from one through four at both primes. This is a finite lattice control for §4, not a new native realization. The independent scalar-budget replay verifies the common \(25\)-axis integral pair frame and the required congruence at \(d=2,14\), all \(2{,}187\) literal finite padding assignments, the \(23\) admitted compressed subgroup images on moduli \(2,2,8\), and the exact bad-fraction inequality at \(n=100\). The general conclusions use the proofs, not extrapolation from these checks.

The statements apply to one original coupled chamber with the specified source-prefix eligibility and the ordinary reductions of actual integral images. They do not give arbitrary independently assigned whole-word prices, a section uniform over price orders, a normalized uniform intercept for the general repeated-axis optimizer, or the unrestricted mixed determinant.

**References.** AP-007.26l.1b, [Rare classes and raw loss in two score windows](rare-class-raw-loss-in-two-score-windows.md), §§1–2; AP-007.26m.2a, [Exact original price constants and eigenspace gluing](exact-native-price-and-eigenspace-gluing.md), §§1–4; AP-007.26m.2b, [Exact index costs for a two-level original price](exact-index-for-a-two-level-original-price.md), §§1–4. The integral matching step uses the classical bipartite flow integrality theorem, equivalently total unimodularity of the vertex-edge incidence matrix of a directed graph.
