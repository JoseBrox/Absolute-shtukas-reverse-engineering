# An exact native crossover between price and integral index

**AP-007.26h.2b.** This is the native arithmetic tradeoff in the controlled-price comparison. It uses the original marks and the fixed full supporting profile of [the AP-007.26g sharp tensor index example](original-price-gates-and-tensor-index.md), not a newly selected price profile. The [companion log-spread comparison](sharp-arbitrary-word-price-spread.md) treats the larger family of arbitrary original word prices. The exact all-lattice optimum below is for one rank-three chart. In the tensor chart we prove all-lattice lower **slopes** and construct actual exact lift witnesses; the exact determinant on the stated block witnesses is not asserted to be the global finite-price tensor optimum.

## 1. Original native maps and homogeneous price normalization

Use the primitive rank-three coefficient chart, with axes \(e_1,e_2,e_3\) and \(d=e_1+e_2\), in the native AP-007.20d graph coordinates as in AP-007.26g §§5–6. On the two actual sign-selector windows \(+,-\), the two physical offers of each original name are declared once:
\[
\begin{array}{c|cc}
     &+&-\\\hline
   a&(e_1,q e_3)&(e_2,q e_3)\\
   b&(d,e_3)&(d,e_3),
\end{array}
\qquad q\ge2.
\]
Use the same original full supporting profiles and the fixed thin actual affine selector cuts of that construction. In particular every physical pattern is selected by a true summed right mark and a true left mark at the same original centered pair \((0,0)\), and a unit basis in the favored full pattern gives the declared full profile. These tests are not determined from the prices, and a different score window is not used to obtain a better arithmetic lattice. The single two-window image and its literal meet are exactly \(M_0=\mathbb Z^3\); on \(N\) disjoint copies every actual pattern window and their literal meet are exactly \(M=M_0^{\otimes N}\). All comparisons in these finite charts are per unit same primitive scalar rank. No near-full rank for the thin ambient scalar patch is claimed.

Use squared lift lengths in the original direct sum of physical sources with each original offer of label \(\ell\) weighted by \(z_\ell^{-1}\). The same label has the same price in every window. The norm on a tuple of simultaneous lifts is the **sum**, not the mean, of the original source energies. Denote by \(\operatorname{covol}_z(\sigma L')\) the real volume of the image of an exact integral section \(\sigma\) of \(L'\subseteq M\) in these same weighted source coordinates. Each row in this section comes from actual simultaneous witnesses for a basis of \(L'\), not from rational least-norm lifts. The output keeps its one fixed transported metric \(H\) (and \(H_N\) under tensor products). In this proof the source volume is measured relative to the **fixed full output reference**; dividing by its fixed squared volume has no effect on a price comparison. We keep the raw index \([M:L']\) separately, with actual output covolume equal to \([M:L']\operatorname{covol}_{H_N}(M)\). Dividing instead by the covolume of the *varying* \(L'\) would subtract twice its log index, and is not the scalarization below.

For the base original profile \((1,2)\) the homogeneous corrected **squared** source volume is \(z_a z_b^2\operatorname{covol}_z^2\). Put \(z_a/z_b=t>0\). Common rescaling multiplies \(\operatorname{covol}_z^2\) by \(z_b^{-3}\), so we can take \(z_b=1,z_a=t\); the corrected factor becomes \(t\,\operatorname{covol}_t^2\). For any explicit choice \(\alpha\ge0\), the tradeoff objective below is
\[
             [M_0:L']^\alpha\,t\,\operatorname{covol}_t(\sigma L')^2.
\]
This choice of scalarization is stated, not intrinsic. In particular \(\alpha=2\) counts twice the raw log index alongside the log squared lift volume.

## 2. Exact rank-three optimum over all full-rank lattices

In the two horizontal target coordinates \(x=(x_1,x_2)\), both original windows have unique horizontal lifts:
\[
  +(a_{\mathrm h},b_{\mathrm h})=(x_1-x_2,x_2),\qquad
  -(a_{\mathrm h},b_{\mathrm h})=(x_2-x_1,x_1).
\]
Here \(a_{\mathrm h},b_{\mathrm h}\) are the true coordinates on the original horizontal \(a,b\) offers. Their joint squared source form is
\[
 H_{\mathrm h}(t)[x]=x_1^2+x_2^2+2(x_1-x_2)^2/t,\qquad
 \det H_{\mathrm h}(t)=1+4/t.                                      \tag{1}
\]
It is orthogonal in the original source to the vertical offer coordinates, even though the same two prices are used in both groups. A vertical output \(k e_3\) has, in each window, literal integral lifts \((n,k-qn)\) on its vertical \(a,b\) slots. The two windows are independent choices of such lifts of the same output. The smallest joint vertical squared length is
\[
                       2\min_{n\in\mathbb Z}
                                  \bigl(n^2/t+(k-qn)^2\bigr).       \tag{2}
\]

Now let \(L'\subset M_0\) be any full-rank sublattice, not necessarily a product lattice: write \(j=[\mathbb Z^2:\pi_{\mathrm h}L']\), where \(\pi_{\mathrm h}\) is the horizontal coordinate projection, and \(L'\cap\mathbb Ze_3=k\mathbb Ze_3\), \(k>0\). Then \([M_0:L']=jk\), by the exact projection sequence. Choose a basis lifting a basis of its horizontal projection, with \(k e_3\) as third vector. In the original lift exterior wedge, the component of horizontal degree \(2\) and vertical degree \(1\) is exactly the wedge of its two forced horizontal projections and the actual vertical lift of \(k e_3\). Other components are orthogonal to this component and cannot cancel it. Hence every exact simultaneous lift section satisfies
\[
 \operatorname{covol}_t(\sigma L')^2
       \ge 2j^2(1+4/t)\min_{n\in\mathbb Z}
                                  \bigl(n^2/t+(k-qn)^2\bigr).        \tag{3}
\]
Equality for the specified horizontal and vertical indices is attained by a product lattice with independently chosen horizontal and vertical lifts. Thus tilting \(L'\) cannot improve this bound.

Multiplying (3) by \((jk)^\alpha t\) gives the exact optimization
\[
    \boxed{\quad
     \min_{L',\,\sigma}
       [M_0:L']^\alpha t\,\operatorname{covol}_t(\sigma L')^2
          =2(1+4/t)\min\{t,q^\alpha\}.
           \quad}                                                  \tag{4}
\]
Indeed for a term with \(k-qn\ne0\) its squared residual is at least one, whereas if \(k-qn=0\) then \(k\ge q\), \(n^2\ge1\). Together with \(j\ge1\) this gives the respective lower costs \(2(1+4/t)t\) and \(2(1+4/t)q^\alpha\), including for all positive \(t<1\). The first is attained with \(L'=M_0\), \(e_3\) lifted through its actual \(b\)-offers; the second is attained with \(L'=\langle e_1,e_2,q e_3\rangle\), \(q e_3\) lifted through its actual \(a\)-offers. No different matrix or supporting mean is used across the crossover. At the equality of costs both are exact optimal witnesses.

For \(\alpha=2\) the threshold is \(t=q^2\). One fixed full primitive lattice and one fixed exact original lift section are optimal throughout \(0<t\le q^\alpha\), and the fixed \(q\)-scaled lattice and its original lifts are optimal throughout \(t\ge q^\alpha\). For the bounded cone \(1\le t\le T\), after removing the known horizontal-volumetric factor \(2(1+4/t)\), the exact minimized worst-case value is \(\min(T,q^\alpha)\); taking \(t=T\) gives the lower bound for any fixed lattice, and one of the two indicated fixed lattices attains it throughout the cone. The raw indices and all caps of these witnesses in the original full lattice are exact: zero for \(M_0\), and \(\min(h,v_p(q))\) for the scaled vertical lattice at every prime and depth, with the same literal coordinates.

## 3. Exact price slopes under an index budget for actual tensor windows

Use the *same* original coefficient array at \(N\) disjoint sites and all the actual affine-selector pattern windows of AP-007.26g. Write \(D=3^N\), and \(m=N3^{N-1}\). The old full supporting profile of the original names is
\(\rho_w=2^{\# b(w)}\) for an original word \(w\in\{a,b\}^N\), so \(\sum_w\rho_w=D\). Let \(S_j\) be the original label set with at least \(j\) letters \(a\). Write \(W_{\ge j}\) for the coordinate span of output words with at least \(j\) letters \(e_3\), and
\[
        r_j=\operatorname{rk}W_{\ge j}=\rho(S_j),
                      \qquad  \sum_{j=1}^N r_j=m .
\]
In this original window system, with its named raw maps, the exact literal subgroup for lifts using only \(S_j\) is \(q^j W_{\ge j}\) (AP-007.26g §6). This is an ordinary diagonal ideal computation across the original windows, not a prime-dependent choice. In particular all their individual unrestricted raw images are full \(M\), while these restricted original-name images need not be primitive.

Consider structured original word prices with
\[
       \log z_w=\sum_{j\le\#a(w)}\eta_j,\qquad \eta_j\ge0,
\]
up to a common rescaling. No price factor is assigned to an \(e_3\) output coordinate: the displayed price is on the original word. For an exact raw lift section \(\sigma L'\) of any full-rank lattice, let \(k_j\) be the rank of the intersection of its rational section space with the original \(S_j\) coordinate subspace. The corresponding integral subgroup is primitive **in \(L'\)**: on transporting through the section it is the kernel of projection to the complementary original source coordinates. Its actual output lies in \(q^jW_{\ge j}\). Hence
\[
     k_1\ge\cdots\ge k_N\ge0,\quad k_j\le r_j,\qquad
                         q^{\sum_j k_j}\ \mid [M:L'].              \tag{5}
\]
For the last assertion, at a prime \(p\mid q\) complete the indicated primitive subgroup to a basis of \(L'\). Since its output is in \(p^{jv_p(q)}M\), the inclusion \(L'\subseteq M\) has at least \(k_j\) exponents of valuation at least \(jv_p(q)\). Equivalently, reduce the preimage of this output floor modulo \(pL'\) in an actual integral Smith basis. Summing over the disjoint bands of \(v_p(q)\) levels proves (5) for every \(p\mid q\). This only concerns the actual integral section, even if it is not primitive in the total original source.

Choose a nonzero maximal row minor of its lift matrix by greedily extending independent actual original coordinate rows in increasing order of \(\#a\). At each prefix of the low degrees the chosen count is exactly the rank of the projections to those coordinates. Consequently exactly \(k_j\) chosen rows lie in \(S_j\), and the exponent of this minor on the price ray is \(-\sum_j\eta_j k_j\). It is a nonzero integral minor, with absolute value at least one. Its nonnegative contribution to the squared wedge gives the lower bound
\[
 \log\bigl(z^\rho\operatorname{covol}_z(\sigma L')^2\bigr)
                               \ge\sum_j\eta_j(r_j-k_j).            \tag{6}
\]
It holds also for price-dependent choices of the raw section or lattice, because both the primitive dimension and the integral minor statements are pointwise.

Conversely, every nonincreasing integer list \(k_j\le r_j\) is achieved with a single actual diagonal raw output lattice and a fixed lift. For an output tensor \(u\) let \(h(u)\) be its number of letters \(e_3\). Assign integers \(s(u)\) with \(0\le s(u)\le h(u)\) and \(\#\{u:s(u)\ge j\}=k_j\). This is possible by ordering both the required levels and the available \(h(u)\) in nonincreasing order; their respective counts above every threshold give exactly the needed domination. Use the fixed true raw lattice
\[
                  L'=\bigoplus_u q^{s(u)}\mathbb Zu,\qquad
                  [M:L']=q^{\sum_u s(u)}=q^{\sum_j k_j}.            \tag{7}
\]
For each tensor \(u\) choose once \(s(u)\) of its \(e_3\) positions to use the original \(a\)-offer \(q e_3\); use the original \(b\)-offer \(e_3\) at the remaining such positions. In every actual window use the literal offered \(e_\gamma\) if its horizontal target is \(e_\gamma\); for the other horizontal target use \(d-e_\gamma\), the indicated combination of its actual \(b\) and \(a\) offers. This fixes one actual simultaneous section for the basis (7) within the original coefficient maps. In every window all source terms for that vector use at least \(s(u)\) copies of the original \(a\)-label; there are at most \(2^N\) expanded terms per physical window with unit-magnitude coefficients. There are \(2^N\) windows in the prescribed sum of source energies. Hadamard gives
\[
 \log\bigl(z^\rho\operatorname{covol}_z(\sigma L')^2\bigr)
                    \le \sum_j\eta_j(r_j-k_j)+ND\log4.             \tag{8}
\]
Neither estimate depends on enlarging \(q\), and the same column lifts work throughout the stated monotone level-price region. For (7) the ordinary and fresh observations are literal diagonal inclusions in the one native chart, with exact prime loss \(\sum_u\min(h,s(u)v_p(q))\) at each depth. The actual omitted raw index is *not* waived in (8).

Consequently with an integer index budget \(K\) (for instance \([M:L']\le q^K\)), the exact attainable price **slopes** are the finite optimization problem
\[
        \min\left\{ \sum_j\eta_j(r_j-k_j):
                    k_1\ge\cdots\ge k_N\ge0,\ k_j\le r_j,\
                    \sum_j k_j\le K,\
                    k_j\in\mathbb Z\right\}.                       \tag{9}
\]
The optimum bounds the actual profile-corrected log squared volume below and is attained up to the fixed additive allowance in (8). This does not claim that fractional profiles \(k_j\) are attained by a single discrete chart, or that the allowance is the exact finite-price tensor minimum. It is also not based on choosing one least-norm real section and rounding all its rows independently.

On the structured cone \(\eta_1\ge\cdots\ge\eta_N\ge0\) one **fixed** lattice and exact simultaneous section from (7) work for every price direction at the budget \(K\): fill \(r_j\) from the lowest levels first, stopping with at most one partially filled level and zero after it. This choice maximizes every prefix of the paid levels subject to that budget. Multiplying the prefix inequalities by the nonnegative differences of the \(\eta_j\) proves optimality of the slopes across the whole cone. In particular on the factored ray \(\eta_j=\log t\) every additional log-\(q\) unit of allowed index buys exactly one \(\log t\) of slope until all \(m\) are bought. This gives continuously many finite-threshold comparisons, not only the two unrestricted endpoints of the AP-007.26g index obstruction.

## 4. Exact real volume on the original tensor block witnesses

A natural subclass of (7) has a particularly simple **exact determinant**, even at finite prices. For each fixed subset \(K\subseteq[N]\) of \(e_3\)-positions, choose once a paid subset \(B_K\subseteq K\), the same for every horizontal output word in that block. Use the actual \(a\)-offer \(q e_3\) at those sites and the actual \(b\)-offer \(e_3\) at its other \(e_3\) sites. The other coordinates use the actual horizontal lifts from (1). Permit **independent site prices** \(t_j>0\):
\[
           z_w^{(0)}=\prod_{j:w_j=a}t_j ,
           \qquad
           \Delta_j=\sum_{K:j\in B_K}2^{N-|K|}.
\]
The lattice index is exactly \(q^{\sum_j\Delta_j}\). Each output block \(K\) uses only original sources whose vertical positions are exactly \(K\), and these source coordinate blocks are orthogonal, in the same original source metric. Summing all actual window pattern copies and factoring the exact tensor lifts gives its Gram form in the chosen scaled output basis:
\[
       \left(2^{|K|}\prod_{j\in B_K} t_j^{-1}\right)
                      \bigotimes_{j\notin K} H_{\mathrm h}(t_j).     \tag{10}
\]
Indeed in an \(e_3\) slot the chosen coefficient is one in either physical window and its squared energy is \(2/t_j\) for a paid slot and \(2\) otherwise. At each horizontal slot the sum over its two actual window lifts is exactly (1). This proves (10) directly from a true original section, rather than a Schur estimate with separately priced dual rows.

The block rank is \(2^{N-|K|}\). Taking its determinant, multiplying over blocks, and adding the exact homogeneous original profile factor gives
\[
 (z^{(0)})^\rho \operatorname{covol}_{z^{(0)}}(\sigma L')^2
    = \prod_{j=1}^N \bigl[\,2(1+4/t_j)\,\bigr]^{3^{N-1}}
                                     t_j^{\,3^{N-1}-\Delta_j}.      \tag{11}
\]
For example, the exponent of \(2\) from the blocks containing a fixed site is
\(\sum_{K:j\in K}2^{N-|K|}=3^{N-1}\). The exponent of \(\det H_{\mathrm h}(t_j)\) from blocks not containing it is
\(\sum_{K:j\notin K}2^{N-|K|-1}=3^{N-1}\), by the tensor determinant rule. The same number is the nominal price incidence \(\sum_{w:w_j=a}\rho_w\). This also verifies exact homogeneous normalization for nonidentical site prices.

Within this explicit block witness family an index penalty \([M:L']^\alpha\) switches at \(t_j=q^\alpha\) independently at each site: paying a site in any compatible block changes the exact scalarized cost by \(q^\alpha/t_j\) raised to that block's rank. One fixed choice of all \(B_K\) therefore works on the whole region with the same profitable site set. With a single \(t_j=t\), (11) reduces to \([2(1+4/t)]^m t^{m-\sum\Delta_j}\). This is the exact original weighted volume of those witnesses. We do **not** assert that arbitrary sheared tensor lattices and mixed-price lifts cannot improve the finite-price constant of (11); the fully global optimum (4) is proved at rank three.

There is also a fixed-metric real lower control on the last comparison. The actual best real joint energy on the base chart is \(H_{\mathrm h}(t)\oplus[2/(1+q^2t)]\), since a real lift of \(e_3\) minimizes \(n^2/t+(1-qn)^2\) over real \(n\). On the true tensor pattern windows and factored equal \(t\), summing the window inverse covariances factors, so the real precision determinant in the standard output coordinate basis is \([2(1+4/t)/(1+q^2t)]^m\). Consequently any exact raw lift of \(L'\), with \(t^m\) as its homogeneous price factor, has volume at least
\[
      [M:L']^2\,[2(1+4/t)t/(1+q^2t)]^m .
\]
For the fully paid lattice of index \(q^m\), the exact witness (11) differs in squared logarithmic volume from this real lower bound by at most \(m\log(1+1/(q^2t))\). This certifies the high-price branch relative to an actual same-output real metric; it does not identify a primitive-lift volume with the real least-square value.

## 5. A genuinely nonfactored neighbourhood with no new witnesses

Keep any one exact raw section from the preceding comparisons and allow arbitrary positive original word prices near the structured reference \(z^{(0)}\):
\[
                         \log z_w=\log z_w^{(0)}+\varepsilon_w .
\]
The squared volume is a positive sum of original squared Plücker coefficients, with each inverse-price monomial of total degree \(D\). The nominal original profile also has total degree \(D\). Thus the change in its profile-corrected log squared volume is at most
\[
                         D\bigl(\max_w\varepsilon_w
                                      -\min_w\varepsilon_w\bigr)    \tag{12}
\]
in absolute value. Indeed each monomial's correction is a difference of two nonnegative weighted sums of the \(\varepsilon_w\), with the same total weight \(D\); hence it lies in that interval around zero, and so does the log change of their positive sum. A common shift of all prices has no effect. This applies to every exact section, not just to the one used for the upper estimate. In particular independent nonfactored prices in such a tube change neither the original maps nor their actual index and all-depth cap charts. The unbounded arbitrary-price obstruction is not contradicted by this bounded-spread estimate.

## 6. Finite independent checks and scope

Exact finite replay checked the rank-three objective for 245 parameter tuples (\(2\le q\le8,\ 0\le\alpha\le4\), seven positive rational price ratios), comparing 86,240 bounded candidate \(k,j,n\) energies. The proof of (4) is global and does not rely on truncating that test. There were 15 independent exact full Gram determinant checks for the original slot lifts with \(N=1,2,3\) and different support-block choices; they agree with (11) on the single-site-ratio specialization. The structured slope result (9) is independent of these numerical checks and of an unproved global integral tensor determinant inequality.

All these comparisons use the existing native coefficient array, one predetermined family of actual thin summed-score selector charts, the same fixed old supporting profile, one fixed transported target metric, and literal original integral lifts. They do not prove an unconditioned large-rank theorem in arbitrary mixed original windows. In particular the external inputs “fixed-price word profile” and “chosen raw index penalty” are explicit; the real source-volume factor is never erased to make the price comparison look arithmetic.
