# CP397: ordered local degree on nested marked graph quotients

The [pointwise marked coarea][coarea] gives an ordered finite loss on literal right caps. A single native graph gain does not carry that order: its length \(\min(h,m)\) is concave in the cut depth \(h\). We realize the **ordered loss** as a genuine relative quotient of nested parameter lattices of the [actual zero-hold CP397 pencil][pencil]. This is a local arity-two construction from the degree ideals, with an explicit real price. It is not a centered source digit realization or an intrinsic choice of the source period parameter.

## 1. The input is two nested trace degrees, not a prescribed slope

For either depth-two control in the pointwise coarea, the full two-scalar ambient degree of each right layer is \(p^2\). The actual conditional lift degree at a layer is either \(p^2\) or \(1\), in the order decided by the actual pointwise pullback. Mark the beginning of each layer by the logarithmic valuation of its preceding **ambient** degree. In one copy this yields one of the pairs
\[
  (a,d)=(0,2)\quad\text{or}\quad (2,2);
\]
here \(a\) is the valuation of the preceding full degree and \(d\) is the positive valuation of the full to actual degree ratio at the charged layer. The first example charges only the first layer; the second charges only the second. Forgetting the ordered diagram and retaining just the total degree would not distinguish these pairs.

On \(L\) actual ordered cap records with the product trace of [the affine marked-word realization][anchor], both degrees multiply; the corresponding exponents are \(a_L=La,d_L=Ld\). This is a statement on that decorated cap map with the actual factor decoder. It is **not** a propagation claim for the undecorated pure receiver. We will use the integer ideals \(p^{a_L}R\) and \(p^{a_L+d_L}R\) given by this marked diagram (\(R=\mathbf Z_{(p)}\)), not choose a graph exponent to fit a source comparison after the fact. The recurrence of the finite charge in the words supplies the \(L\)-scale. In particular we are not claiming this word scale is automatically the source factorial scale with its source profile normalization.

## 2. One pair of nested parameter lattices in the original held chart

Write \((U,V)\) for the actual zero-hold raw columns of the original pencil. Thus \(U+tV\) has \(\kappa=1,\rho=7,c=t,d_{\rm row}=-7+4t\), and the other original short/hold conditions are unchanged. Fix the base graph and shear by its literal value \(-7\); a moved graph has slope \(4t\). At each odd \(p\) the factor 4 is a unit. Compare the two real integer parameters with \(v_p(t_-)=a_L\), \(v_p(t_+)=a_L+d_L\), for the same horizontal input coordinate.
For a raw cutoff \(h\) and exponent \(m\), impose the **relative** original held row \(d_{\rm row}+7\kappa=4c\), which is equivalent to using the literal \(c\) row at an odd prime. The actual horizontal coincidence parameter is
\[
  K_m(h)=\{x\bmod p^h:\ p^m x=0\bmod p^h\}
        =p^{(h-m)_+}R/p^h R .
\]
This is a kernel of the actual marked row, not a block of formal Smith exponents. More strongly, every admitted raw vector \(x(U+tV)\bmod p^h\) equals \(xU\bmod p^h\), since \(xt\) vanishes there. Thus both truncated raw images (not the two uncapped lines) literally nest in the same original raw \(U\)-line, preserving the actual old rows. The relative choice is essential: at 7 the **absolute** named row \(d_{\rm row}=-7+4t\) has the same order 1 for both guarded endpoints with \(v_7(t)\ge2\), giving no such quotient; at other guarded odd primes the absolute row is a unit. At each depth \(K_{a_L}(h)\subseteq K_{a_L+d_L}(h)\); therefore the gained relative parameter lattice \emph{at that cut} is the actual quotient of two nested subgroups:
\[
  \ell_R\bigl(K_{a_L+d_L}(h)/K_{a_L}(h)\bigr)
   =\min(h,a_L+d_L)-\min(h,a_L).                       \tag{1}
\]
No abstract depth-independence or unrestricted quotient/horizontal commutation is needed for this identity. In particular the two groups do not have to be identified with unrelated whole cap images, and the length is nonnegative pointwise.

For multiple odd primes the same raw pair of graphs works: take
\[
 t_-=2^{q_L}\prod_p p^{a_{p,L}},\qquad
 t_+=2^{q_L}\prod_p p^{a_{p,L}+d_{p,L}}
\]
with \(q_L\to\infty\) and \(q_L=o(L)\). The exponent is evaluated on the *actual* integer slope at each prime, so there is no separate per-prime fitted object. The factor \(2^{q_L}\) keeps all original fixed dyadic caps eventually unchanged. If both raw graphs also need eventual equality with the old base at every fixed selected odd depth, add a common \(r_L=\lfloor\sqrt L\rfloor\) to both exponents at each selected odd prime. Equation (1) translates both cut positions equally by \(r_L\). At the literal guarded cutoff \(H=h+r_L\) it gives exactly the same lengths as at \(h\) without padding; at the same unshifted cutoff its normalized error is at most \(2r_L/L\); no slot-dependent order is fitted with this common regularization. Without such padding an exponent-zero lower graph is honestly transverse at that prime rather than declared to coalesce.

Set \(h=\lfloor Ls\rfloor\) and divide the length by the actual word length \(L\). The ordered relative length converges to
\[
  \min(s,a+d)-\min(s,a).
\]
Multiplication by the usual local length unit \(\log p\) gives the ordered logarithmic result. In the first-layer example this is \(\min(s,2)\log p\); in the delayed example it is \((\min(s,4)-\min(s,2))\log p\). They agree at the final cut but one grows on \([0,2]\) and the other on \([2,4]\). In particular no positive sum of passive fixed-exponent graphs can realize the latter cut curve: every such sum of \(\min(s,m)\) is concave, and a nonnegative concave function vanishing at 0 and 2 cannot then be positive at 4. The relative subgroup is essential in this class.

## 3. Finite Rees integration and a cofinal transition obstruction

For completeness the relative length also has an exact finite clamped-cut formula on the original pencil. Hold the measured base graph fixed. At each integer cut \(c\) of an inner tower of depth \(n\), write \([c]=\min(n,\max(0,c))\), and move by \(h\) along the compared graph. The retained horizontal parameter has exponent
\[
  \max([c-h],[c]-m,0)
\]
for the graph separation of order \(m\): the first term is the moving horizontal box condition, the second is its literal slope condition. As the two orders increase these actual retained ideals again nest. The relative length at each cut is the difference of the two clipped functions at \(d(c)=[c]-[c-h]\). For \(1\le j\le\min(n,h)\), the number of cuts with \(d(c)\ge j\) is \(n+h-2j+1\). Hence if \(b_i=\min(n,h,m_i)\) for the two endpoints, the exact inner normalized sum of relative lengths is
\[
   \frac{(b_+-b_-)(n+h-b_+-b_-)}{n}.
\]
Taking \(n\to\infty\) at fixed \(h,m_\pm\) gives (1). When \(n\ge h\), the absolute error relative to the unaveraged quotient length is at most \(\lfloor h^2/4\rfloor/n\), since each \(b_i(h-b_i)\) lies between 0 and \(\lfloor h^2/4\rfloor\). A diagonal choice therefore needs its own control (for example \(n/h\to\infty\) at the normalized scale). This is arithmetic of a genuine relative quotient with a common marked parameter, not free subtraction of two points in the source cone. The paper's raw length is a single rational rank-one length. Each two-scalar coarea layer contributes two to the *degree exponent* in §1; this is not two source sheets realized in that rank-one graph nor an identification of its \(\kappa\)-parameter with the Gaussian digit as a module. In particular with one unit jump and normalization by its own \(h\), a single graph length still saturates at one.

A length profile alone also misses **literal transitions**. For fixed finite endpoints \(a<b\) and \(h\ge b\), the cap quotient is
\[
  p^{h-b}R/p^{h-a}R .
\]
Under its normalized basis the reduction from the next actual raw cutoff acts by multiplication by \(p\) on \(R/p^{b-a}R\). Thus every sufficiently long transition is zero and the inverse limit is zero, although the lengths are constant and positive. Rescaling the parameter at each cutoff is not literal reduction of \(\kappa\). One can realize inclusions of fractional parameter ideals instead, but on the capped raw graphs these correspond to multiplying the old parameter by \(p\) on the way **up** a level. They are a different marked tower.

The problem persists with factorial growth. At \(h_k=k!\) take \(a_k=k\) and compare upper endpoints \(b_k=h_k\) and \(b'_k=h_k-k\), for large \(k\). Give both pencils the same sublinear dyadic guard. Both have normalized relative length tending to 1, all fixed old designated caps eventually unchanged, and the same leading raw logarithmic height \(\log p\). Their literal quotient towers have the same denominator \(p^{h_k-k}R\) but numerators \(R\) and \(p^kR\), respectively. The former has inverse limit \(\widehat R\); the latter is pro-zero, because projection of all sufficiently deep numerators vanishes at each earlier cutoff. Thus even a limit of the graph gain, historical cap agreement, and leading raw height together do not determine the compatible relative degree object. This distinction is separate from knowing its finite ordered grades.

## 4. Real price and retained scope

A nonzero integer graph displacement with \(v_p(t)=b_p\) at all selected primes has \(|t|\ge\prod p^{b_p}\). In this original pencil \(\|U+tV\|_{\rm F}/|t|\to\|V\|_{\rm F}\) along unbounded choices, so the upper graph has raw real logarithmic rate
\[
 \lim_{L\to\infty}\frac1L\log\|U+t_+V\|_{\rm F}
    =\sum_p(a_p+d_p)\log p .
\]
The lower rate is \(\sum_p a_p\log p\) when the lower endpoint grows; a sublinear dyadic/protected padding does not change either rate. For these economical integer generators the difference of rates is the total coarea, but the **upper raw height** pays the offset as well. There is no universal lower bound on the difference of logarithmic heights of arbitrary generators: a large unit multiplier on the lower leg can hide it. Adding the same large orthogonal squared mass to two raw norms is also different from a common multiplicative normalization and can hide a relative logarithmic increment. At one prime the early and delayed charges each have relative full size \(2\log p\); the minimal integer displacement rates for the corresponding upper endpoint in this ansatz are \(2\log p\) and \(4\log p\). This uses fixed original raw columns and nonzero integer displacement, not a lower bound for arbitrary semilocal rational placements or paid real Gaussian functional values.

The actual degree ideals label the pulse in this construction. They do not identify the complete conditional graphs with one another: the [same-count different-slope test][coarea] has the same pair of degree ideals but still a different right mark. Nor does this construction produce an intrinsic absolute period, one centered digit point depending on the original uniform variable, or a right transport rule for supplied partial bands. Those would require the original marked observation data and additional hypotheses beyond this arity-two arithmetic length computation.

**Provenance.** Native-bridge constructed the degree-ideal endpoints and the actual nested marked graph parameter. Exchange-audit independently checked relative cap lengths, scaling/multiplicity and the critical inverse-limit obstruction; Callens-audit independently checked the finite clamped boundary; native-audit verified the original holds, rows and real-height scope. The [exact replay][replay] checks ordered cuts and the finite Rees and transition formulas, not a source Lean or metric identification.

[pencil]: cp397-growing-graph-pairing.md
[coarea]: cp397-pointwise-cap-coarea.md
[anchor]: cp397-affine-anchor-word-recovery.md
[replay]: ../../computations/support/cp397-marked-relative-graph-degree.js
