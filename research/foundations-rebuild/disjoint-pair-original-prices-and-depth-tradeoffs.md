# Two original price flags with incompatible depthwise optima

**AP-007.26o.1b.** On the retained two-balance rare window, two restrictions on **three disjoint physical pairs** give a four-cell price space. Both restrictions use the middle pair. Even with separate bounds on the two price slopes, there need not be a single integral section attaining the best ordinary prime loss at all depths. We compute the exact nondominated gain curves on the stated good masks. Every curve is realized by a section with the same bivariate price monomial in one fixed original metric. The unweighted coefficient of that monomial need not be the same. This is not the different construction in which two equality tests share an individual physical site.

## 1. The four original price cells

Use the [original rare two-balance chamber](rare-class-raw-loss-in-two-score-windows.md), §§1–2, and the [original good-mask lifting construction](exact-index-for-a-two-level-original-price.md), §1. The two rare original arm names coincide. If their common shift is \(a_i\), the \(n\) shared sites must have total shift \(-a_i\), with the original shifts \(a_-=-1,\ a_0=0,\ a_+=1\). Retain the actual four opposed score tests, all their original marks, and their fixed all-high chamber. Work in the original \(d=2\) chart or its documented \(d=14\) companion.

Among the shared sites designate three disjoint physical pairs \(1,2,3\). Flag \(F\) requires equality of literal arm names in each of pairs \(1,2\), and flag \(G\) requires equality in each of pairs \(2,3\). Thus the shared condition is equality in pair \(2\), not equality between letters in different pairs. Keep every admitted original word and price it by its two failure indicators \(e,f\in\{0,1\}\). Let \(E_{ef}\) denote the corresponding direct sum of original word offers. The source of a satisfied flag is
\[
          E_F=E_{00}\oplus E_{01},\qquad
          E_G=E_{00}\oplus E_{10}.
\]
In particular a word in \(E_{10}\) fails \(F\) only. All four cells are actual subsets of the original admitted source.

A good free mask has at least eight genuine \(C\)-positions among the \(n-6\) other shared sites, where \(C\) is the original common two-coordinate lattice. A single such instance already exists with \(n=14\). For any choice of one rare name and the six designated symbols, the required free score lies in \([-7,7]\). As in AP-007.26m.2b, the native unimodular basis at free \(A\)-positions has running score in \([-1,1]\), and padding on eight genuine \(C\)-positions realizes the required free score. This fixes the designated symbols, so every term can be padded without changing its price cell. No product decomposition of the admitted word list is used.

In the notation \(P=V^{\otimes2}\), \(R=\sum_i U_i\otimes U_i\) of the original pair frame, \(R\subset P\) scales just one axis \(f_2=x\otimes y\) by \(d\), leaving \(f_1=x\otimes y+y\otimes x\) and the other \(23\) axes unscaled. For example, with \(z=x+y\),
\[
 d f_2=z\otimes(u+dy)-x\otimes u-y\otimes u-d\,y\otimes y.
\]
Every displayed term uses one original arm at both sites; the unscaled \(f_2\) in an unrestricted pair instead has the literal split names \((-,0)\). The other pair-frame lifts are as in AP-007.26m.2b. Tensor these actual lifts and pad each term separately. Any extra common rank-one lines of the score tests are retained in the actual metric; they are suppressed only in the integral-image notation.

Let \(\Phi:E\to L\) be the actual addition from all offers; put \(J=\Phi(E_{00})\), \(K_F=\Phi(E_F)\), and \(K_G=\Phi(E_G)\). On the four pair factors in order \((\text{rare},1,2,3)\), and the actual free mask lattice \(M_f\), the ground lattices are
\[
 \begin{aligned}
 M&=P\otimes P\otimes P\otimes P\otimes M_f,&
 L&=R\otimes P\otimes P\otimes P\otimes M_f,\\
 K_F&=R\otimes R\otimes R\otimes P\otimes M_f,&
 K_G&=R\otimes P\otimes R\otimes R\otimes M_f,\\
 J&=R\otimes R\otimes R\otimes R\otimes M_f.&&
 \end{aligned}
\]
Containment of the actual images in these tensors follows from the required equalities; the termwise lifts and genuine pads establish the reverse containment. Write \(r,a,b,c\in\{0,1\}\) for the exceptional \(f_2\) indicators in those four pair factors. In the **same ambient frame**, the \(d\)-exponents on one axis for \((J,K_F,K_G,L)\) are
\[
               (r+a+b+c,\ r+a+b,\ r+b+c,\ r).                      \tag{1}
\]
Thus \((K_F+K_G)/J\) has exponent dividing \(d\), and \(L/J\) has exponent dividing \(d^3\). With \(D=\operatorname{rk}M\) one has \([M:L]=d^{D/25}\) and \([M:J]=d^{4D/25}\). These assertions also hold on a sum of such masks. At finite depth \(h\) the ordinary ambient loss of \(J\) is the sum of \(\min\{h,v_p(d)(r+a+b+c)\}\) over its actual axes; the relative loss in \(L\) omits \(r\). Adding the separately capped old loss would not in general give the ambient loss. None of these calculations involves an index of source relations.

## 2. Arbitrary integral sections in the same real metric

Let \(H\subset L\) be full rank and \(X\) a lattice of lifts of an integral basis of \(H\), so \(\Phi:X\to H\) is an isomorphism. Let \(W=X\otimes\mathbb Q\). Use one original source direct-sum metric whose squared norm on cell \((e,f)\) is multiplied by \(T^e S^f\). Equivalently, prices \(T,S\) reward satisfying the two flags, and the squared exterior norm is normalized by \((TS)^D\). The unpriced form is fixed; its cell summands are orthogonal. No choice of a prime, depth, or lift changes the inherited target metric.

Let \(t\) be the rank of the projection of \(W\) outside \(E_{00}\), and \(u\) that onto \(E_{11}\). Let \(k'\) and \(l'\) be the projection ranks outside \(E_F\) and \(E_G\), respectively. All these ranks are rational. Projection gives \(u\le \min\{k',l'\}\); moreover
\[
                  t+u\le k'+l'.                                    \tag{2}
\]
Indeed the intersections with \(E_F,E_G\) meet in \(W\cap E_{00}\). Their sum has dimension \(D-k'-l'+t\) and lies in \(W\cap(E_F+E_G)\), of dimension \(D-u\). The difference \(k'+l'-t-u\) is the dimension of
\[
 \frac{W\cap(E_F+E_G)}{(W\cap E_F)+(W\cap E_G)}.
\]
This is a dimension statement; the sum of the two intersections of **integral** lift sublattices need not be saturated.

The exact growth exponent of the squared exterior norm along \(T=\exp(\alpha s),\ S=\exp(\beta s)\), for \(\alpha,\beta\ge0\), is
\[
 \begin{cases}
  \alpha k'+\beta(t+u-k'),&\alpha\ge\beta,\\
  \beta l'+\alpha(t+u-l'),&\beta\ge\alpha .
 \end{cases}                                                       \tag{3}
\]
For \(\alpha\ge\beta\), the weight of an exterior coordinate is \(\beta\) times the sum of the number of non-\(00\) rows and the number of \(11\) rows, plus \(\alpha-\beta\) times the number of rows failing \(F\). A nonzero minor has these counts bounded by \(t,u,k'\), respectively. Take \(u\) independent restrictions of the \(E_{11}\) coordinate rows to \(W\), extend using \(E_{10}\) to reach \(k'\), then \(E_{01}\) to reach \(t\), and finally \(E_{00}\) to reach \(D\). The resulting nonzero minor attains all three maxima at once. Swap \(E_{10},E_{01}\) in the other case. Distinct cell multidegrees are orthogonal in the weighted original form, so they cannot cancel. In fixed integral coordinates every nonzero minor has absolute value at least one, and comparison of the fixed unweighted form with the coordinate squared norm gives a uniform positive lower coefficient at this finite chart and rank. In particular allowing a sequence of integral lifts depending on \(T,S\) does not evade a slope ceiling tested on either separate price axis.

## 3. Exact gain curves with independent price ceilings

Fix integers \(0\le k,l\le24D/25^4\), and require \(k'\le k,\ l'\le l\) of the **same** section. For \(Q=L\) or \(Q=M\) define the ordinary loss of output \(A\) and the gain of \(H\) over \(J\) by
\[
  \begin{aligned}
  C_{p,h}(Q,A)&=\log_p|Q/(A+p^hQ)|,\\
  g_{p,h}&=C_{p,h}(Q,J)-C_{p,h}(Q,H).
  \end{aligned}
\]
Here \(p\) is a prime and \(h\ge1\) is the ordinary integer depth. Put \(v=v_p(d)\). Enlarging \(H\) by \(J\) can only increase the gain. This **enlarged** gain \(g^+_{p,h}\) is the log-order of the image of \(H\) in \(Q/(J+p^hQ)\). It equals the actual gain if the image of \(J\) modulo \(p^hQ\) is contained in the image of \(H\); we make no such assumption in upper-bounding the gain.

Use the original nested direct summands \(E_{00}\subset E_F+E_G\subset E\). Their intersections with \(X\) form a primitive flag in \(X\): each is a kernel of projection into a free quotient of the original coordinate lattice. They have ranks \(D-t,D-u,D\), so an adapted basis has at most \(t-u\) surviving middle generators whose images lie in \(K_F+K_G\), and \(u\) more from \(L\); the initial \(D-t\) lifts vanish modulo \(J\). By (1), the middle generators have order dividing \(d\) modulo \(J\), the broad generators order dividing \(d^3\). After passage to the finite \(p\)-depth quotient their orders are at most \(p^{\min(h,v)}\) and \(p^{\min(h,3v)}\), respectively. The size of an abelian group generated by given elements is at most the product of their orders. For either substrate this proves
\[
 \begin{aligned}
 g_{p,h}&\le g^+_{p,h}
       \le (t-u)\min\{h,v\}+u\min\{h,3v\}\\
       &\le(k+l-2u)\min\{h,v\}+u\min\{h,3v\}.
 \end{aligned}                                                       \tag{4}
\]
Here \(0\le u\le\min\{k,l\}\). The bound does not need a simultaneous integral splitting of the two incomparable cheap flags, and applies to arbitrary sums of original lifts. All quotients are reductions of actual integral images, not freshly solved congruences.

For every integer \(u\) in (4), the last expression is attained **simultaneously** at all primes and depths for both substrates by one actual lift. Use only axes with \(r=0\) for the following replacements of the \(J\)-basis:

- On \(u\) axes of type \((a,b,c)=(1,1,1)\), use primitive \(f_2\) on all designated pairs. Use the split names \((-,0)\) on each, so all terms lie in \(E_{11}\).
- On \(k-u\) axes of type \((1,0,0)\), use primitive \(f_2\) on pair \(1\), keeping the same-arm lifts on \(2,3\). The terms lie in \(E_{10}\).
- On \(l-u\) axes of type \((0,0,1)\), use the reciprocal construction, with terms in \(E_{01}\).

The unchanged axes keep their lifts in \(E_{00}\). The three types have multiplicities \(24D/25^4\), \(24^3D/25^4\), \(24^3D/25^4\), so the destinations exist and have disjoint supports. They give a subgroup containing \(J\), with exact gains (4) because each replacement can be read in its original integral axis and is unscaled in \(L\) at \(r=0\). The relative and ambient gains coincide at the chosen axes, while the reference lattice is unchanged elsewhere. The resulting ambient full-depth index is \(d^{4D/25-(k+l+u)}\); the corresponding real log covolume difference uses exactly that index in the fixed target metric.

The lift wedge is homogeneous in the four cells, with counts
\[
             (D-k-l+u,\ k-u,\ l-u,\ u).
\]
Since it is nonzero, its weighted squared norm is **exactly** \(T^k S^l\) times its own positive unweighted squared norm. This holds for all positive \(T,S\), even though (3) for general lifts was stated in the positive quadrant of logarithmic prices. The chosen sections attain both individual slopes exactly. The coefficient of the monomial can vary with \(u\); no equality or optimality of the unweighted coefficients is asserted.

## 4. Incompatibility and its scope

For a fixed \(p\mid d\) the nondominated gain curves are precisely the functions in (4) indexed by \(0\le u\le \min\{k,l\}\). In fact every admissible section is dominated by the construction with its value of \(u\), and distinct \(u\) are ordered oppositely at depths \(h=v\) and \(h=3v\). In units of \(v\), the two extrema are \(k+l\) at the first depth (choose \(u=0\)) and \(k+l+\min\{k,l\}\) at the second (choose \(u=\min\{k,l\}\)); at \(h=2v\) all the constructed sections gain \(k+l\) units. Thus when \(k,l>0\) no single section at the stated independent ceilings attains both maxima. On the \(d=14\) chart one may compare shallow depth at \(2\) to deep depth at \(7\), since the very same \(u\) bounds both. At \(p\nmid d\), \(J\) has zero reference loss and the attaining fixtures have zero loss. Other sections not containing \(J\) could introduce unrelated prime loss.

For \(k=l=1\) the exact nondominated triples at depths \(v,2v,3v\) are \((2v,2v,2v)\) and \((v,2v,3v)\). For \(k=l=24D/25^4\), the sum of the two shortfalls from the separate shallow and deep optima is at least \(24vD/25^4\). The conflict thus persists at positive scale per output rank on these actual good-mask sums.

The conclusion uses the specific four price cells and the stated bounded-budget range on masks with the genuine pads. It does not carry the exact gain curves to masks lacking the pads, or identify arbitrary whole-word prices, a new common degree, or the unrestricted mixed determinant. The [nested-prefix comparison](nested-original-prices-and-depthwise-optima.md) concerns a different price filtration; its positive simultaneous optimization uses separately bounded **nested** prefix ranks, while its negative result trades those ranks against one scalar total budget. Neither statement treats the present two incomparable price ceilings.

## 5. Exact controls

Run the standard-library Python replay from the repository root:

~~~sh
python3 computations/overlapping-price-flags/overlapping-price-flags-replay.py
~~~

Its archived output is in the same directory. The script checks \(2{,}187\) literal padding assignments, whose four cell counts are \(81,162,162,1782\) in order \(00,10,01,11\), and checks the axis multiplicities in §3. Independently, it enumerates \(4{,}224\) finite-field subspaces, checking \(29{,}568\) exact ray slopes; \(1{,}166\) subspaces have strict inequality in (2). The compressed dyadic control enumerates \(23\) subgroups in an upper class and finds frontier triples \((1,2,3)\) and \((2,2,2)\). These finite checks calibrate the formulas; the primitive integral flag argument and literal lifts establish the arbitrary-section bound and native sharpness.

**References.** AP-007.26l.1b, [Rare classes and raw loss in two score windows](rare-class-raw-loss-in-two-score-windows.md), §§1–2; AP-007.26m.2b, [Exact index costs for a two-level original price](exact-index-for-a-two-level-original-price.md), §§1–3; AP-007.26n.2, [Nested original prices and depthwise integral optima](nested-original-prices-and-depthwise-optima.md), §§2–6.
