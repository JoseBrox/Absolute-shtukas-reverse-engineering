# AP28AB. An all-prime moment bound for the actual shrinking exterior

On the original AP28Z refining EX mesh the entire prime set satisfies a square-moment bound on one adjacent **moving** primitive-hull exterior. More importantly the **true limit-hull exterior** satisfies a uniform weak square-moment bound and strong moments of every order strictly larger than two. The latter are summable across triadic refinement scales at each fixed cap. The argument uses the genuine old ordinary sums, one fixed signed format repeated linearly, and a quantitative comparison through an actual intervening primitive shell. It neither assumes that the limit has finite weighted full deficit nor bounds the \(\ell^1\) weighted sum of the true exterior, its confined part, or the whole reverse excess.

## 1. Actual objects and one common normalization

Use the original AP28Z mesh of AP28P on the unchanged completed held EX stock, \(n=9\cdot3^j,\ t=4\cdot3^j\), with original fixed right word length \(N\) and fixed positive \(\omega\). Its special endpoints, rightmost regular anchor, whole \(B_R\), all old total/exterior factors and original score shifts remain exactly as there. \(B=(a(0),a(\omega)]\) is the true residual **left** of the whole \(A_n\) anchor; \(B_R\) is not cut off from the actual full output. In AP28P the exterior read is retained before the exact ordinary left-residual comparison \(Q_{\rm det}=F_H T(\omega)+E_n\). We keep that comparison, not a new receiver that forgets the entire right read.

Let \(U_n\) be the actual sum of genuine old successor sources \(K_i^{(n)}=T(s_i)\cap\ker F_{(a(s_{i+1}),b(s_i)]}\). Let \(Z_n=\sum_{i=0}^n C_{s_i}\) be the actual sum of coincident-head zero sources \(C_s=T(s)\cap\ker F_{(a(s),b(s)]}\). Write \(E_n=F_B U_n,\ E_n^0=F_B Z_n\). All modules and their inclusion statements below are **ordinary**, with exact kernels before reduction. In particular no newly fresh tested pair is used to compute a capped deficit. The genuine orders and limits of AP28Z give
\[
  E_n\ \downarrow\ E_\infty,\qquad
  E_n^0\ \uparrow\ E_\infty^0,\qquad
  E_\infty^0\subseteq E_\infty,\qquad
  0\le r(E_n)-r(E_n^0)\le D/n,                                   \tag{1}
\]
where \(D=C\omega>0\) can be taken from its bounded-density estimate. Here increasing \(D\) to any positive larger constant is harmless if the profile is zero. In particular \(E_\infty^0,E_\infty\) have exactly the same generic rank and hull. Because the meshes are cofinal nested, \(E_m^0\subseteq E_n\) for **every** pair of mesh sizes \(m,n\): if \(m\ge n\), use \(E_m^0\subseteq E_m\subseteq E_n\); if \(m<n\), use \(E_m^0\subseteq E_n^0\subseteq E_n\). The same inclusion holds for the increasing measured join \(E_\infty^0\).

In the original primitive \(B\) put \(P_m=\widehat{E_m^0}\) and \(P_\infty=\widehat{E_\infty^0}=\widehat{E_\infty}\), the actual least pure lifts, at the same local prime when a prime is implicit. These are contained in the **generic hull** of \(E_n\); it is not asserted that \(P_m\) or \(P_\infty\) is contained in the actual ordinary \(E_n\). The prime-local pure representatives have the common completed generic rank from (1), and their shells are primitive in the indicated primitive quotients. In particular
\[
 \operatorname{rk}(P_\infty/P_m)\le D/m .
\]
Use the actual ordinary projected images
\[
 V_{n,m}=\pi_m E_n\subset B/P_m,\qquad
 V_n^*=\pi_\infty E_n\subset B/P_\infty .
\]
They are not saturated images. For any actual \(A\subset L\) in a primitive ambient use \(\delta_{A\subset L;p,h}=\ell_p((L/A)[p^h])=h r(A)-\ell_{p,h}(A_{p,h})\), the actual cap of the ambient ordinary defect, as in AP28P/Z. All these normalized lengths use the same held original physical normalization, with its primitive exterior counted only once. Projecting through a primitive quotient does not renormalize lengths by its rank.

## 2. Linear cost for the actual moving exterior, before taking the limit

For any list of \(\ell\) actual constrained terminal sources of either of these two types, the same FY §2 signed presentation compiles their ordinary \(B\)-image. For each summand take four columns
\[
 z_i\in P(e_i),\quad z'_i\in Q(f_i),\quad
 l_i\in P(a_i^{\rm cut}),\quad r_i\in R(b_i),\qquad
 z_i=z_i',\quad z_i=l_i+r_i .
\]
The lower symbol \(a_i^{\rm cut}\) is \(a(s_{i+1})\) for successors and \(a(s_i)\) for coincident-head sources. The other endpoints remain exactly their own actual \(s_i,\theta\)-conditional bounds. Thus the summand has the true **entire** older or coincident zero. Impose only one common observer \(y=F_B(\sum z_i)\): use \(y\in P(a(\omega)),\ y'\in R(a(0)),\ y=y'\), and the genuine earlier split \(\sum z_i=y+l+r\) with \(l\in P(a(0)),r\in R(a(\omega))\). Impose the \(g\) fixed elementary held guard equalities on \(y\) only. Backward equivalence applies the same actual \(\Pi_{\rm hold}\) to **every** witness: all true own-frame cuts are preserved by the shared total and the unchanged disjoint exterior guard projection, and this fixes \(y\). Thus the signed format neither imposes an artificial off-grade witness restriction nor uses a new common scalar chart. It is the FY shared observer transport on the same conditional score endpoints. There is no separate duplicate of the right anchor, of right observer read, or of any exterior factor at a summand.

The stacked equation-and-read format has \(2\ell+3+g\) rows and \(4\ell+4+g\) columns. Writing \(M\) for that stacked scalar matrix, the exact **regularized** Gram determinant \(\det(I+MM^{\mathsf T})\) from the FY Schur calculation is
\[
    2^g\,11^{\ell-1}\bigl[11(3g+17)+6\ell(g+5)\bigr].
\]
The per-head \(2\times2\) Gram pivot is \(\left(\begin{smallmatrix}3&1\\1&4\end{smallmatrix}\right)\), coupled only to the one sum row, so no dense per-summand read multiplication is hidden. Applying AP-006.2 (5),(11) to this signed stacked image followed by the true kernel/last-output cut bounds its weighted ordinary deficit at every finite cap by
\[
 J_g(\ell)=\tfrac12\log\!\bigl(2^g\,11^{\ell-1}
                  [11(3g+17)+6\ell(g+5)]\bigr)
                  +\tfrac{6\ell+7+2g}{2}\log2.
\]
The same bound works at full depth by taking increasing caps and finite prime subsets. To see it is linear, put \(K_g=11(3g+17)+6(g+5)\) and use \(\log[11(3g+17)+6\ell(g+5)]\le\log K_g+\ell-1\). For all \(\ell\ge1\) one may take
\[
           J_g(\ell)\le C_g\ell,\qquad
 C_g=\tfrac12\bigl(\log11+1+(3g+13)\log2+\log K_g\bigr).
\]
Thus the full weighted ordinary deficits of \(E_n\) and \(E_m^0\) are bounded by \(J_g(n)\) and \(J_g(m+1)\), respectively. The original signed matrix has bounded-sized repeat blocks plus one read; no \(O(\ell\log\ell)\) Hadamard loss appears. The bounds depend on this fixed stock and guard convention, not on mesh size or cap.

Now use
\[
 0\longrightarrow P_m/(E_n\cap P_m)\longrightarrow B/E_n
               \longrightarrow (B/P_m)/V_{n,m}\longrightarrow0.
\]
The left module is rank zero because its denominator contains \(E_m^0\), which has full rank in \(P_m\). In the actual closed ordinary measured category its \(p^h\)-torsion and its quotient by \(p^h\) have equal lengths, both at most \(\delta_{E_m^0\subset B;p,h}\). Indeed for \(K=E_n\cap P_m\), multiplication by \(p^h\) identifies the first with \((K\cap p^hP_m)/p^hK\); the exact own-layer comparison \(K/p^hK\to P_m/p^hP_m\) gives equal kernel and cokernel lengths since their own lengths are both \(hr(P_m)\). The cutoff in the numerator has \(E_m^0\) as a same-rank subgroup, so monotonicity of actual ambient reduction bounds it by the stated deficit. Apply the multiplication exact sequence to obtain
\[
 \sum_p(\log p)\delta_{V_{n,m};p,h}\le J_g(n)+J_g(m+1)
                                   \le C_g(n+m+1) .                \tag{2}
\]
Here and below the sum over all primes means supremum over finite subsets for nonnegative terms; the fixed-format estimate truly justifies that supremum in (2). This is a linear all-prime estimate on the **moving** exterior, not a statement that all caps of the true limit exterior obey the same cost as \(m\to\infty\).

## 3. Native weak square bound for the true limit exterior

For fixed \(n\), (1) gives \(r(V_n^*)\le D/n\). Let \(t_p=\delta_{V_n^*;p,h}\), so \(0\le t_p\le hD/n\). Compare to an actual cofinal \(m\) which may be **larger** than \(n\), using the primitive shell \(H_m=P_\infty/P_m\) and the genuine exact sequence
\[
 0\longrightarrow H_m/(V_{n,m}\cap H_m)\longrightarrow
     (B/P_m)/V_{n,m}\longrightarrow (B/P_\infty)/V_n^*
          \longrightarrow0 .                                   \tag{3}
\]
Its first term has rank zero since \(E_\infty^0\subset E_n\) and spans \(P_\infty\) generically. Exactly as for (2), its capped torsion and quotient-by-\(p^h\) lengths agree and are each at most \(h r(H_m)\le hD/m\). The multiplication sequence gives the primewise genuinely capped estimate
\[
              |t_p-\delta_{V_{n,m};p,h}|\le hD/m.                  \tag{4}
\]
This projection could create new torsion. We have not treated saturation as commuting with it; the actual small-shell allowance is precisely what replaces that invalid move.

Fix a threshold \(0<x\le hD/n\). Choose the least cofinal triadic mesh size \(m\ge 2hD/x\). Then \(m\ge 2n,\ m<6hD/x,\ n+m+1\le 2m\). If \(t_p>x\), (4) gives \(\delta_{V_{n,m};p,h}>x/2\). The entire prime set therefore satisfies
\[
 \boxed{\quad
     \sum_{p:\, t_p>x}\log p
                  \le \frac{24 C_g hD}{x^2}.
 \quad}                                                         \tag{5}
\]
For \(x>hD/n\) the left side is zero. The separating detector and exterior subtraction remain the same for every prime; the proof uses the **comparison** with auxiliary actual cofinal roofs, not an altered output or truncation formula for the original mesh. In particular no summability assumption on \(\delta_{E_\infty}\) is used. Nor is the estimate an all-depth uniform assertion: \(h\) is the true measured cap and appears on the right.

For every moment order \(\beta>2\), use the exact layer-cake identity and (5) to obtain the true all-prime summability estimate
\[
       \sum_p(\log p)\,t_p^\beta
        \le \frac{24\beta C_g}{\beta-2}\,
                  hD (hD/n)^{\beta-2}.                          \tag{6}
\]
For fixed \(h\) this goes to zero and is summable over the genuine triadic mesh sizes. More generally the cross-scale series is finite for \(h=O(n^\gamma)\) with \(\gamma<(\beta-2)/(\beta-1)\). These are moments of the **normalized measured deficit of a whole prime** at the actual cap; they are not moments of individual elementary-divisor valuations or a statement that only finitely many primes can contribute. A rank-smaller gauge covers all primes in (6) even if prime support increases. Neither (5) nor (6) grants an \(\ell^1\) bound: the weight of all primes is infinite, and arbitrarily small deficits can contribute infinitely to first moment while higher moments are finite.

At an adjacent earlier moving gauge \(m=n/3\), \(n\ge27\), there is also a strong square-moment bound, by (1),(2):
\[
 \sum_p(\log p)\,\delta_{V_{n,n/3};p,h}^{\,2}
    \le (3hD/n)\,C_g(n+n/3+1)\le 6 C_g hD.                       \tag{7}
\]
This last is on a **different**, actual moving primitive exterior. It is not a strong square-moment assertion for \(V_n^*\); changing to the full limit gauge uses (3) and incurs the small but nonzero shell allowance. We keep the original normalized source and full right marks in both cases.

## 4. What is not paid

The native confined part at the actual limit gauge is measured by \(P_\infty/(E_n\cap P_\infty)\), not by (6). The exact ordinary extension for \(E_n\subset B\) controls the difference of the two capped deficits by the actual confined cap; no bound on that cap or on its all-depth weighted sum is proved here. Nor does an all-prime high moment on \(V_n^*\) prove that its **weighted first moment** is bounded, nonzero, or has bounded prime support. AP28P's signed generic correction and fixed anchor terms may be used separately as there, but do not change this distinction. Thus this result is a native high-moment restriction on the tail mechanism in the chosen mesh, not a solution of its weighted reverse signed comparison, and no positive native torsion sign follows.

**Provenance.** AP28Z final \(198b64f04b3c827951be3e8cca3c31dda7420492e7ae670d0c889505224b4166\) §§1,3–4 (literal original mesh, no collapse, actual rank rate, multiplication sequence and primitive hull completion); AP28P final \(c47fc3ff797b9c46f76ab48b0ff1cc814bc93bcb978d2e32dc7baeaef2e6100d\) §§1–3 (original full paid detector and whole rightmost anchor); FY common signed-observer compiler \(d4a2e9e5ebc0336efca90b9a3dd9d34bc9f41b4c7cb14ebcbeb3698bda087337\) §§1–3; EX \(8ef07545265e7de7c00a9a4247fdb729e59cffb6d40d4522f90ae785b4f1ceeb\) §4 (original signed guards and transport); the fixed stacked arithmetic inequality is AP-006.2 (5),(11) and its measured closed exact category §§3–4, immutable stock \(d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e\), blob \(e866031754f1ee54a05b34506185534e38e58f00\). The replay independently computes the exact signed Gram determinants and checks cofinal threshold arithmetic. It does not evaluate native local deficits, prime support, or their weighted first moment.


## Publication navigation

The exact regularized signed Gram belongs to the actual primitive-hull exterior. Its strong square moment concerns an adjacent moving hull. The actual limit-hull exterior has a weak square bound and strong moments above order two at each fixed cap; these do not give a weighted first moment or an escaping example.

- [The actual AP28Z mesh](no-generic-collapse-in-the-native-four-strip-mesh.md), [the original AP28P fixed-anchor reverse comparison](reverse-signed-passage-on-the-original-zigzag-and-four-strip-deficit.md), and [the EX zigzag](one-crossed-pair-compresses-the-actual-moving-terminal-family.md) fix the same native ordinary product and whole right anchor.
- [The FY shared signed-observer compiler](one-shared-output-complement-for-the-moving-carried-roof.md) supplies the fixed signed format; [the relative retained-node companion](native-diagonal-join-primes-and-disappearing-retained-node.md) concerns a different localization.
- Exact standalone replay: `computations/original-w-native-exterior-moments-and-retained-joins/README.md`.
