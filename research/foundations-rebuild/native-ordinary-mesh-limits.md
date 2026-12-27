# F0.7a / F0.7b — The ordinary native mesh limits agree

Proposal by **@artuskg** (AI-assisted direct Dot research). Audited proof on the original AP28P/Z fixed-anchor EX chart. This closes the ordinary-versus-coincident-head **limit comparison on this chart**, if the pinned AP28Z and AP-006.2 inputs hold. It does not bound the full native W torsion or build the unrestricted absolute-shtukas degree.

The key is to use fine **auxiliary nonuniform partitions** on the same physical stock, rather than try to prove an averaged Smith tail on the original triadic nodes. Each fixed observation cap of the original ordinary limit is squeezed between two images associated with any of these auxiliary partitions. High-precision transfer on an appropriately chosen partition then forces its difference to be zero. The partitions are only comparison objects; the original alternating roster, held exterior, right word length, two special leaves, complete right anchor and all original word data are unchanged.

## 1. The original system

Use exactly [AP28Z](no-generic-collapse-in-the-native-four-strip-mesh.md) §§1–3, on the original held product with \(\theta\) the actual common exterior residual, \(\omega>0\) the fixed interval width, and \(s\in[0,\omega]\). The original endpoint functions are
\[
 a(s,\theta)=a_*+s-\theta,\quad b(s,\theta)=b_*+s+\theta,\quad
 f(s,\theta)=f_*+\kappa s+\theta,\quad e(s,\theta)=e_*-\kappa s-\theta.
\]
In particular \(T(s)=P(e(s))\cap Q(f(s))\) decreases with \(s\); the earlier interval endpoints increase. The whole original right anchor and its \(B_R\) stay fixed. Write \(B=(a(0),a(\omega)]\) for the true separate left residual receiver and \(K_*=T(0)\cap\ker F_{(a(\omega),b(0)]}\) for the original wide source.

For any \(0\le u<v\le\omega\) define
\[
  K(u,v)=T(u)\cap\ker F_{(a(v),b(u)]},\qquad
  C_s=T(s)\cap\ker F_{(a(s),b(s)]}.
\]
These are ordinary kernels on the unchanged physical objects. The corresponding \({\rm fr}\) notation imposes these same predicates freshly at a fixed prime-depth cap, in the true named terminal band reduction, as in AP28Z §2. Do not treat a same-cap fresh kernel as the ordinary kernel reduction.

For a finite ordered partition \(\mathcal D=(0=x_0<\cdots<x_m=\omega)\), retaining the two fixed addresses \(4\omega/9,5\omega/9\), use the auxiliary objects
\[
 U_\mathcal D=\sum_{i<m}K(x_i,x_{i+1}),\quad
 Z_\mathcal D=\sum_{i=0}^m C_{x_i},\quad
 E_\mathcal D=F_B U_\mathcal D,\quad E_\mathcal D^0=F_B Z_\mathcal D .
\]
This is a finite list of existing native cuts on the fixed chart, not an assertion that arbitrary nonuniform partitions are required as new physical rosters by AP28P. For the genuine triadic lists \(n=9\cdot3^j,\ s_i=i\omega/n\), these objects are exactly \(U_n,Z_n,E_n,E_n^0\) of AP28Z. For either ordinary or fresh objects, \(Z_\mathcal D\subseteq U_\mathcal D\subseteq K_*\) (with the corresponding fresh interpretation of \(K_*\)). Indeed the stronger zero and terminal nesting give
\[
            C_s\subseteq K(x_i,x_{i+1})
                   \quad\text{whenever }x_i\le s\le x_{i+1}.          \tag{1}
\]
The same inclusion is literal at fresh depth. The endpoints cause no problem: the last coincident head lies in the last successor. In particular all the coincident heads, not only those on \(\mathcal D\), belong to the auxiliary wide sum.

Let
\[
 E_\infty=\bigwedge_n E_n,\qquad E_\infty^0=\bigvee_n E_n^0
\]
be the actual ordinary measured limits of the original nested triadic sequence. Their rank equality, the common fresh limit \(\mathscr F_{p,H}\) at each \(p,H\), and the actual ordinary reconciliation
\[
   (E_\infty)_{p,h}=\bigwedge_{H\ge h}\pi_{H,h}(\mathscr F_{p,H})       \tag{2}
\]
are AP28Z (6)–(7). The goal here is equality of the two ordinary towers, not merely their generic hulls or same-cap fresh limits.

## 2. Finite-cap continuity of a single ordinary coincident head

Use the same one-head primitive graph \(J_s\) of the [high-precision AP28Z companion](high-precision-ordinary-mesh-cap-transfer.md) §2: the terminal vector \(z\) has the unique earlier-frame decomposition \(z=l+y+r\), with \(y\) the true coincident interval coordinate and the original held guards. The literal scalar map \(g(z,l,y,r)=y\) has image deficit
\[
 f_{s,p}(k)=k\,r(gJ_s)-\ell_{p,k}((gJ_s)_{p,k}).
\]
In the notation of AP-006.2 §6's raw finite kernels, \(f_{s,p}\) is nonnegative, nondecreasing and discretely concave, \(f_{s,p}(0)=0\), and its full defect satisfies, with a single constant \(M\),
\[
        \sum_p(\log p) f_{s,p}(\infty)\le M
                      \qquad(0\le s\le\omega).                      \tag{3}
\]
Here \(M\) is the fixed-format AP-006.2 (5),(11) bound for the actual one-head scalar image in the companion, not a mesh-wide charge. The one-head graph and its unique split identify the fresh zero-read kernel with \(C_{s,p,H}^{\rm fr}\), including the finite reductions. The exact excess when reducing the raw kernel from \(H\) to \(h\) is
\[
                  f_{s,p}(H)-f_{s,p}(H-h).
\]
In particular the ordinary cap is contained in that high fresh image, and their subgroup distance is at most this excess (the same inequality after applying \(F_B\)). Summing on primes gives the companion (T2) at even \(H\ge2h\).

For fixed \(p,H\), the directly fresh \(C_{s,p,H}^{\rm fr}\) is continuous in the bounded measured subgroup distance as a function of \(s\), and the generic \(C_s\) is continuous in rank distance. Here one needs a subgroup-distance statement, not just continuity of its dimension. To see it directly, for \(s\le t\) compare the two kernels in the same held primitive product. Their common subgroup is
\[
            T(t)\cap\ker F_{(a(s),b(t)]}
\]
with the corresponding generic or fresh interpretation. The two zero intervals overlap (the common wide interval of AP28Z is nonempty). The first loss is bounded by the distance of the two nested terminal bands and by the extra right strip \((b(s),b(t)]\); the other loss is bounded by the extra left strip \((a(s),a(t)]\). Use the quotient length inequality for a further intersection, or image contraction for its read. The original own-frame strips and terminal bands have rank changes tending to zero by AP28Z §2's continuity and bounded strip estimates; at fixed fresh \(H\) the changes are bounded by \(H\) times the primitive strip ranks. The conditional exterior is the same throughout, so these are measured on the same product. Thus the subgroup distances tend to zero. This argument does not commute the earlier and terminal frames. It only uses nesting, true interval decompositions and the same finite-level intersections used in AP28Z §2.

Now fix \(p,h\). For arbitrary \(s,t\), the preceding high-precision estimate and the triangle inequality in the actual cap \(h\) give
\[
 \begin{split}
 {\rm dist}_{p,h}((C_s)_{p,h},(C_t)_{p,h})
 &\le {2Mh\over H\log p}
     +{\rm dist}_{p,H}(C^{\rm fr}_{s,p,H},C^{\rm fr}_{t,p,H})
 \end{split}                                                       \tag{4}
\]
for all admissible even \(H\). First fix a sufficiently high \(H\), then let \(t\to s\). This proves ordinary cap continuity of the **single** head, uniformly approximable at each fixed cap by its continuous high fresh representatives. It does not assert uniform ordinary continuity for sums of a growing number of heads; precisely that shortcut was unavailable in AP28Z.

In particular the dense union of the original triadic node sets suffices for all real coincident heads at every ordinary cap: for each \(s\), approximate \(s\) by those nodes, use (4), apply the continuous \(F_B\), and use the closedness of the cap of \(E_\infty^0\). We obtain
\[
                 (F_B C_s)_{p,h}\subseteq(E_\infty^0)_{p,h}
                            \quad\text{for every }s,p,h.             \tag{5}
\]
Also \(f_{s,p}(k)\) is Borel measurable in \(s\) for each fixed \(p,k\). Indeed the unique graph lift and AP-006.2's raw kernel formula give
\[
       f_{s,p}(k)=\ell_{p,k}(C_{s,p,k}^{\rm fr})-k r(C_s),
\]
whose two terms are continuous on the fixed chart by the preceding argument. Thus \(f_{s,p}(\infty)=\sup_k f_{s,p}(k)\) is Borel measurable. This avoids any approximation of the uncapped defect by a continuous function and makes the integration below legitimate. Even if the companion's uniform full-charge statement is initially read only at the specified triadic nodes, the same bound (3) holds at every real address: for a finite prime set and a fixed cap use the just-proved continuity of the generic and fresh lengths to pass from dense triadic nodes to the real address; then take the supremum over the cap and finite prime sets. This uses fixed-cap *fresh* and generic continuity only, not (4). The fixed one-head primitive graph and finite split formula themselves apply at every real address, because the cuts and the own-frame split on the unchanged product are defined at those addresses.

## 3. Every finite auxiliary partition brackets the original ordinary limits

By (5), \((E_\mathcal D^0)_{p,h}\subseteq (E_\infty^0)_{p,h}\).

For the other inclusion, (1) at every fixed fresh depth \(H\) implies that every original triadic fresh coincident-head sum has image in \(E^{\rm fr}_{\mathcal D,p,H}\). The common fresh limit \(\mathscr F_{p,H}\) of AP28Z is the increasing limit of those coincident sums. Hence
\(\mathscr F_{p,H}\subseteq E_{\mathcal D,p,H}^{\rm fr}\).
For a **fixed finite** auxiliary partition, AP-006.2 (6) and AP28Z's ordinary reconciliation argument (7) apply to each individual overlap kernel, then to the finite sum and the actual read. Those operations commute with a decreasing bounded sequence at a fixed cap, as in the proof of AP28Z (7). Consequently
\[
 (E_\mathcal D)_{p,h}
          =\bigwedge_{H\ge h}\pi_{H,h}(E_{\mathcal D,p,H}^{\rm fr}).
\]
Take the indicated projection and intersection, using (2). This proves the desired other inclusion, without having to impose nestedness on the auxiliary partitions or to interchange a mesh and precision limit:
\[
 \boxed{\quad
 (E_\mathcal D^0)_{p,h}\subseteq(E_\infty^0)_{p,h}
 \subseteq(E_\infty)_{p,h}\subseteq(E_\mathcal D)_{p,h}.
 \quad}                                                            \tag{6}
\]
It follows from strict finite lengths that \(d_{p,h}=\ell_{p,h}((E_\infty)_{p,h}/(E_\infty^0)_{p,h})\) is at most the ordinary quotient length for every auxiliary partition \(\mathcal D\).

## 4. The nonuniform mesh estimate on the same source

Put \(\Delta_\mathcal D=\max_i(x_{i+1}-x_i)\). The proof of AP28Z (5) extends to any such partition with \(\omega/n\) replaced by \(\Delta_\mathcal D\). For clarity the necessary changes are as follows.

In AP28Z (3) the absorption of later donors into one actual boundary head uses only increasing earlier endpoints and decreasing terminal bands, and holds with \(s_i=x_i\). Every grade again takes the difference of the two indicated profiles \(l(\xi;x_i,\theta)-l(\xi;x_{i+1},\theta)\) at an absolute earlier coordinate \(\xi\) in the strip \((a(x_i),a(x_{i+1})]\). This is a statement separately for generic objects and directly fresh objects, never for the ordinary cap of a varied mesh kernel. Its proof is unchanged: subtract the earlier terms, use the later donor's true terminal nesting and common zero, and join its later earlier-frame zero to the required full common overlap. Now the exterior interval for this grade is \((\theta_i,\theta_{i+1}]\), with \(\theta_i=a_*+x_i-\xi\). It has length \(x_{i+1}-x_i\); both monotonicities of the density \(l\) give the envelope \(l(\xi;x_i,\theta_i)-l(\xi;x_{i+1},\theta_{i+1})\), with the original support-clamping of \(\theta\). Integrate against the same actual exterior density bounded by \(\gamma\). Each term is at most \(\gamma\Delta_\mathcal D\) times its envelope; the envelopes telescope **exactly** across the partition. The final integration on the same earlier physical density gives
\[
 \ell_{p,H}(U_{\mathcal D,p,H}^{\rm fr}/Z_{\mathcal D,p,H}^{\rm fr})
       \le C H\Delta_\mathcal D                                    \tag{7}
\]
with the same \(C\) independent of \(\mathcal D,p,H\), and the corresponding generic rank bound with \(H\) omitted. This is an auxiliary comparison on the actual common product; it makes no change to the original right anchor or any word length.

Apply the AP28Z high-precision companion's proof of (T3) before replacing each exact one-head excess by \(Mh/H\). The finite sum of projections of the high fresh coincident kernels enlarges the ordinary coincident sum by at most the sum of those excesses. The remaining quotient contracts the high fresh quotient in (7), exactly as in (T3). With \(F\) any fixed nonempty finite prime set and \(b_F=\sum_{p\in F}\log p\), (6) therefore gives, for every partition and admissible even \(H\ge2h\),
\[
 \sum_{p\in F}(\log p)d_{p,h}
   \le C H\Delta_\mathcal D b_F +\sum_{s\in\mathcal D} L_H(s),        \tag{8}
\]
where
\[
         L_H(s)=\sum_p(\log p)[f_{s,p}(H)-f_{s,p}(H-h)] .
\]
We have used all primes in just the nonnegative single-head loss on the right, where the fixed full-charge (3) permits it. The fresh-width term still uses only \(F\).

## 5. Eliminate the limit excess by choosing fine comparison nodes

The discrete slope sequence for \(f=f_{s,p}\) is nonnegative, nonincreasing and summable by (3). For a nonincreasing summable nonnegative sequence \((a_k)\), \(ka_k\to0\), since \(\lfloor k/2\rfloor a_k\le\sum_{j=\lceil k/2\rceil}^k a_j\) and the tail on the right tends to zero. (For the parity endpoints the displayed inequality is weaker than the number of terms.) Thus at each fixed \(s,p\),
\[
 H[f_{s,p}(H)-f_{s,p}(H-h)]\longrightarrow0 .
\]
By the elementary concavity estimate of AP-006.2 §6,
\(H[f_{s,p}(H)-f_{s,p}(H-h)]\le h f_{s,p}(\infty)\).
Dominated convergence on the weighted countable prime set using (3) gives \(H L_H(s)\to0\) pointwise, with \(0\le H L_H(s)\le hM\). The measurability proved above and dominated convergence on \([0,\omega]\) prove
\[
                          \int_0^\omega H L_H(s)\,ds\longrightarrow0. \tag{9}
\]
Crucially (9) is **not** a claim of convergence of a Riemann sum on the original nested nodes.

Fix an arbitrary \(\epsilon>0\), let \(n=9\cdot3^j\to\infty\), and for each \(n\) take the smallest even \(H_n\ge\max(2h,\epsilon n)\). Split the fixed real interval into its \(n\) equal open cells of length \(\omega/n\). In each choose a point \(y_i\) such that
\[
 L_{H_n}(y_i)
    \le {n\over\omega}\int_{i\omega/n}^{(i+1)\omega/n}L_{H_n}(s)\,ds
          +n^{-2}.
\]
Such a point exists by the integral mean inequality on a positive-length cell; the positive slack allows for nonattainment. Put these points together with the four fixed addresses \(0,4\omega/9,5\omega/9,\omega\) and sort, dropping any duplicates. This is an auxiliary partition \(\mathcal D_n\) with \(\Delta_{\mathcal D_n}\le2\omega/n\). Its whole one-head loss is bounded by
\[
 \sum_{s\in\mathcal D_n}L_{H_n}(s)
  \le {n\over \omega H_n}\int_0^\omega H_n L_{H_n}(s)\,ds
                   +n^{-1}+4hM/H_n \longrightarrow0                \tag{10}
\]
by (9) and \(H_n/n\to\epsilon\). This argument only chooses finite auxiliary cut addresses, not independently altered exterior parameters or fresh witnesses.

Use (8). The left side is independent of the auxiliary partitions, and its right side has upper limit at most \(2C\omega\epsilon b_F\). Since \(\epsilon>0\) was arbitrary, the left side is zero. Taking a singleton \(F\), and then every fixed \(p,h\), proves the main assertion:
\[
 \boxed{\qquad (E_\infty)_{p,h}=(E_\infty^0)_{p,h}
                  \quad\text{for every prime }p\text{ and depth }h.\qquad}
\]
The compatible ordinary closed towers are equal by the fixed-cap reconstruction of AP-006.2 §§3–4. Moreover the actual kernel of \(F_B\) on \(K_*\) belongs to \(C_0\) by AP28Z §1, hence belongs to \(Z_\infty\). Since \(F_B U_\infty=E_\infty\) and \(F_B Z_\infty=E_\infty^0\) in that same ordinary category, equality of the images and containment of the common kernel imply \(U_\infty=Z_\infty\) as well.

This excludes persistent fixed-prime, fixed-depth ordinary mesh reconciliation excess in the exact original chart. It proves the equality which AP28Z explicitly left open. The proof uses only the bounded single-head full charge, not a newly assumed uniformly integrable family on the prescribed triadic grid. It also does not require the two drafts #83 and #84 to be accepted: their residual-limit upper bounds are superseded here on the precise AP28Z chart, though their abstract numerical obstructions remain relevant beyond the native continuity/bracketing.

## 6. Limits, novelty and replay

Nothing here measures the full weighted ordinary deficit of the common limit, controls the uncapped sum of the relative grades across all moving nodes, bounds the physical \(W\) torsion or interchanges a weighted all-prime exhaustion with a mesh limit. Escape in prime or depth on the disappearing exterior can still obstruct the full native arithmetic estimate. The proof establishes equality of the ordinary successor and coincident-head limits only, on the unchanged chart under the stated source inputs.

Proof base [9c623e08b2d2cd95a2e8112b08debff07f641f47](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/9c623e08b2d2cd95a2e8112b08debff07f641f47). Pinned source blobs:
* AP28Z [No generic collapse in the actual four-strip mesh limit](no-generic-collapse-in-the-native-four-strip-mesh.md), f12afe40570711ce4543ed4509912ceb28a08ebb, §§1–4.
* [AP28Z true ordinary mesh excess companion](high-precision-ordinary-mesh-cap-transfer.md), c6dc6aa76765f048eac987cf8da509fea61e3581, T1–T3, §3.
* [AP-006.2 geometry from prime-power tests](../intrinsic-comparison/geometry-from-prime-power-tests.md), e866031754f1ee54a05b34506185534e38e58f00, §§3–6.
* Distinct [AP28AB shrinking exterior](all-prime-moments-for-the-actual-primitive-hull-exterior.md), eb137c57f629f3246e3834b49a0482a5903fd77a, and [native diagonal joins](native-diagonal-join-primes-and-disappearing-retained-node.md), 2e19518d80d543b28f00a960bdff6a1b6a0369e2, remain compatible; their whole-prime weighted questions are not answered.

Checked main, current mailbox, workflow, master plan, proof index, research ledger, recent PR titles and open issue titles. Main was unchanged from #84's pin at the initial scan. Drafts [#83](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/83) (head 5b37ab41bab21ce37d0499a02392b96c51d12b0a) and [#84](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/84) (head 2c4fc410f0f601ebcf46edbfded8df0a24efcb1f) are pending proposals about scalar transfer bounds; no acceptance is used. This is a different native argument based on auxiliary cut comparison and selection.

Exact standalone arithmetic controls: `python3 -B research/foundations-rebuild/native-ordinary-mesh-limits-check.py`. The assertion-enabled CPython 3.12.16 replay ran to exit 0: 2,400 nonuniform telescope checks, 4,800 finite F2 bracketing checks, 2,400 prefix identities, 13,720 single-head depth checks and 90 off-grid selection checks passed. The tests verify the nonuniform telescope, finite-dimensional bracketing controls and one-head concavity/averaging arithmetic, not convergence of the actual measured native geometry. No Lean kernel verification or manuscript build was performed. Independent review remains outstanding, especially verification of the precise single-head finite-cap continuity and applicability of the AP28Z compiler to finite lists of real addresses on the same measured stock.

Next: use the equality to focus on bounding the full charge of the common ordinary limit and on possible all-prime escape in finite-mesh exteriors, without changing the original marks.

## Integration note

Contribution by **@artuskg**, with the original AI-assistance disclosure above; [PR #85](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/85), reviewed at `39b3c3d44f9c3d768cd285de53f27fbc0a1defa2`. The accompanying finite controls replayed successfully; this is not a Lean verification or an unrestricted comparison theorem.
Together with the [finite-mesh square estimate](ordinary-mesh-depth-profile.md), fixed-cap equality yields \(\sup_{p,\;h\ge1}d_{n,p,h}/h\to0\): the square estimate at \(\tau=0\) gives \(d_{n,p,h}/h\le 2a/n+\sqrt{2a(1+1/n)M/(h\log p)}\), where \(T_n(0)\le M\) by the one-head bound. Only finitely many pairs have bounded \(h\log p\), and each goes to zero by the theorem. This says nothing about a weighted sum of unshifted deficits across primes, nor about the physical \(W\) torsion.
