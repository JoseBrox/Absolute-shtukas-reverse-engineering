# Beyond four slots: exact terminal-fan phases and a genuine pentagon obstruction

**Status.** A finite all-prime/determinantal extension on arbitrary two-terminal fans, including \(K_{2,3}\) on five slots. It gives an exact rank of unresolved phase directions for all marked restrictions and a simultaneous formula on the common coefficient lattice. Even at cycle rank two, a full determinant measurement imposes genuinely **nonaffine** local phase constraints, and four individually realizable prime prescriptions can conflict. A separate fully supported \(K_5\) example proves the need for a pentagon marker despite knowing every proper numerical jet. This is not a universal sharp upper bound for all of \(K_5\), or a claim that the whole native sixteen-letter arrangement is of this support class.

## 1. One integral two-terminal object, all its restrictions

Let \(R\) be the integers in a number field, or a characteristic-zero DVR. Fix coordinate terminals \(u,v\) and leaves \(1,\dots,m\); allow an optional terminal edge \(w\) and the two legs of every leaf, but no leaf-to-leaf edges. Fix actual coefficients \(a,b,d_i\in R\) on the diagonals, nonzero leg magnitudes \(x_i,y_i\in R\) and, when present, nonzero terminal magnitude \(w\in R\). In any completed DVR an edge with the same **exact** square is \(+\) or \(-\) the fixed root, not merely a root of a finite congruence. Vertex sign gauges let us write the two leg entries as \(x_i,\sigma_i y_i\) and fix the sign of \(w\) when present. With no terminal edge the remaining simultaneous flip \(\sigma_i\mapsto-\sigma_i\) is a gauge. Thus the common sign object is one path marker per leaf; it has \(m\) independent bits with the terminal edge and \(m-1\) without it.

The graph of this symmetric map is primitive in the hyperbolic integral presentation. Keeping any actual coordinate subset uses the same coefficient lattice and its real principal restriction \(P^\vee A P\); no separate fitting of leaves or primes is used. On the restriction that keeps both terminals and a set of leaves \(S\), block elimination gives
\[
\begin{aligned}
 \det A_S&=\left(\prod_{i\in S}d_i\right)
          \left(A_S^0 B_S^0-\left(w-\sum_{i\in S}\sigma_i c_i\right)^2\right),\\
 A_S^0&=a-\sum_{i\in S} x_i^2/d_i,\qquad
 B_S^0=b-\sum_{i\in S} y_i^2/d_i,\qquad c_i=x_i y_i/d_i .
\end{aligned}
\tag{1}
\]
For \(d_i\ne0\) this is a symmetric Schur elimination over the fraction field. It is integral if those \(d_i\) are units. More generally the cleared identity is a universal polynomial, even when some \(d_i=0\): its phase terms are
\[
 2w\sum_{i\in S}\sigma_i x_i y_i\!\!\prod_{h\ne i}d_h
 -
 2\sum_{i<j\in S}\sigma_i\sigma_j x_i y_i x_j y_j\!\!\prod_{h\ne i,j}d_h ,
\tag{2}
\]
where all products range over \(S\). There is no unproved division or precision promotion in using (2). A restriction missing a terminal has only a star support and no phase in its determinant. The identities commute with all coefficient-ring base changes, prime reduction, and forgetting any leaves. They are a useful mixed comparison model wherever the actual marked support consists of two common terminal slots and independent leaves; this is not an assertion that other slots in the sixteen-letter comparison arrange themselves in this form.

## 2. Exact number of residual directions for the marked restrictions

At a finite prime let \(e=v_\pi(2)\), and let \(W_i=v(x_i)+v(y_i)\). Suppose the known numerical triangle precision is \(N\), and target determinant precision is \(k\le N\). A triangle \(u,v,i\) gives the path bit \(\sigma_i\) precisely if \(w\ne0\) and \(2e+v(w)+W_i<N\); call these the **anchors** \(T\). Indeed a sign change changes its triangle term by \(4wx_i y_i\). When \(w=0\) take \(T=\varnothing\). The visible square graph on leaf labels connects \(i,j\) exactly when
\[
 W_i+W_j<k-2e.
\tag{3}
\]
After the triangle observations, these are exactly the numerical square signs needed for the full set of marked principal jets at depth \(k\): each visible square's own four-slot restriction reads its sign, since the triangle terms are already known at sufficient precision. Conversely in (2) all invisible phase differences vanish at depth \(k\), and full determinant restrictions introduce no longer cycle or further phase term.

Let \(C\) be the nonisolated vertices of the graph (3). If nonempty, they form **one connected component**, and a least-weight vertex in \(C\) is adjacent to every other vertex of \(C\). If \(i\) has a neighbor \(j\), replacing \(j\) by a minimum-weight leaf other than \(i\) preserves (3), which proves the claim. This metric argument is valid prime by prime, including residue characteristic 2. Square phase functionals have vectors \(e_i+e_j\) over \(\mathbf F_2\); their span is the even-sum subspace on \(C\). Modulo the readable triangle functionals \(e_i,\ i\in T\), the exact number of additional independent directions is
\[
 \begin{cases}
 0,&C=\varnothing,\\
 |C|-1,&C\ne\varnothing,\ C\cap T=\varnothing,\\
 |C\setminus T|,&C\cap T\ne\varnothing .
 \end{cases}
\tag{4}
\]
Without a terminal edge, parity functionals are well-defined on path signs modulo the common flip. With a terminal edge, (4) follows because the even-sum space on \(C\) intersects the anchor span in dimension \(\max(0,|C\cap T|-1)\). The affine unknown space has exactly \(2^{(4)}\) distinct possible collections of visible square residues, since each individual visible four-slot square reads its sign independently of the other squares. A spanning star supplies this many independent bits, and fewer binary data cannot distinguish all collections. In particular \(m-1\) extra directions are possible with no terminal edge and unit legs at \(k>2e\), already two on the genuine five-slot \(K_{2,3}\).

If a terminal edge is present and \(C\ne\varnothing\), enough extra **numerical** triangle depth is
\[
 \Delta=(v(w)-\min_iW_i)_+,\qquad N=k+\Delta.
\]
For every \(i\in C\), \(W_i+\min_j W_j<k-2e\), so the extra depth makes its triangle readable. Thus if the terminal edge has weight at most the lightest path, no extra depth or phase is necessary at that prime. For a single common number-ring coefficient lattice the normalized sum of these extra depths weighted by \(\log N\mathfrak p\) is at most \(h(w)\), since \(\Delta_\mathfrak p\le v_\mathfrak p(w)\). For inherited coefficient extensions weights and \(e\) scale by relative ramification, signs do not; a native test at depth \(k'\) reads the inherited matrix at depth \(\lceil k'/r\rceil\). This does not apply to independently changed native magnitudes.

The positive all-prime gluing statement for numerical triangle/square jets is therefore a single affine sign-consistency test on the common path lattice. Each readable triangle supplies a fixed \(\sigma_i\); each measured visible square supplies a fixed product \(\sigma_i\sigma_j\). Such readings can be imposed at arbitrarily many primes on one genuine common set of coefficients exactly when the sign equations are consistent globally. One may not, however, replace a full determinant congruence by a linear path equation: the next section gives a sharp obstruction precisely to that generalization.

## 3. A nonlinear full-determinant constraint, with a true four-prime conflict

Take \(K_{2,3}\) with \(w=0\), \(d_i=x_i=1\), and \(a=4\). Normalize \(\sigma_1=1\) using common flip. There are four phase classes \(\sigma=(1,s_2,s_3)\). If locally the reference \(c_i=y_i\) are congruent to a vector \(\epsilon_i=\pm1\), and \(B_S^0\) is congruent to 1, the parenthesis in (1) on the full five slots is
\[
 1-\left(\sum_{i=1}^3 \sigma_i\epsilon_i\right)^2 .
\]
For the class \(\sigma=\epsilon\) (take \(\epsilon_1=1\)), it is \(-8\); for the three other classes it is 0. Hence the full measurement “divisible at the target” is a **three-of-four** subset, not affine over \(\mathbf F_2\). All exact pair and triangle determinants are phase-independent in this support. This obstruction persists for truncated determinant **valuation**, not just for a numerical residue.

For a single common lattice over \(\mathbf Z[i]\), assign the four classes in order \((1,1,1),(1,1,-1),(1,-1,1),(1,-1,-1)\) to the primes \((1+i),(3),(2+i),(7)\). Choose by rational CRT \(c_i\equiv\epsilon_i\) modulo \(16,3,5,7\) respectively. Actual representative magnitudes are \((1,769,881)\). Take \(b=\sum c_i^2+3361\), so \(B_S^0=3361=1+2(16\cdot3\cdot5\cdot7)\) for the full leaf set. Use depth 7 at \(1+i\) and depth 1 at the three odd primes. At the wild prime \(v_{1+i}(8)=6\) and a rational multiple of 16 has depth at least 8. Each prime thus excludes exactly its assigned class when requesting a determinant length at least the target. Every three prime requirements glue on the actual same integer coefficients, and all four do not. The four exact determinants in order are
\[
 -2722440,\quad -8960,\quad -9408,\quad -2715840.
\]
This is an actual common-coefficient obstruction, not four independently fitted numeric rows. In cycle rank two the four-prime minimal witness is sharp by cardinality of the phase torsor, and exceeds the affine rank-plus-one bound valid for four-slot numeric proper jets. With full determinant constraints alone the correct general gluing is intersection of local subsets of the **same** finite phase torsor, not a single system of affine sign equations. If a common phase space has \(2^r\) classes after the supplied global linear anchors, any failure among arbitrarily many nonlinear prime tests has a witness of at most \(2^r\) such tests: select one prime rejecting each possible class. This is a finite common-coefficient decision procedure even for nonaffine local constraints; the four-prime example attains it at \(r=2\).

The obstruction can have full \(K_5\) support: fill the terminal edge and the three leaf-to-leaf edges by common magnitude \(16\cdot3\cdot5\cdot7\) with arbitrary signs, keeping the same other coefficients. They vanish at every prescribed target, so the numerical and truncated valuation tests just constructed still see the fan restriction. All four lower signs on those new edges are allowed; extra global phases cannot repair the empty intersection on the fan subspace.

**Dyadic native test.** Over \(W(\mathbf F_4)[i]\) use \(\pi=1+i,\ \omega^2+\omega+1=0\). Keep \(A^0=1,B^0=17\) by adjusting the phase-free terminal diagonal, keep \(c_2=c_3=1\), and perturb \(c_1=1+\eta\). At target depth 7 the full determinants are \(17-(s+\eta)^2\), \(s=3,1,1,-1\). With \(\eta=0\) the three non-consensus classes pass; with \(\eta=\pi^4\) the consensus class alone passes; with \(\eta=\pi^4\omega\) none passes; and with \(\eta=\pi^5\omega\) the original three classes pass. Indeed the leading change at depth 4 is \(-2s\eta\) of depth 6. Its residue coefficient relative to 8 is the chosen unit digit, which for \(\omega\) and \(1+\omega\) is nonzero. At depth 5 the change has valuation at least 7 and cannot affect the target. These are genuine mixed-characteristic tests with residue characteristic 2, not a quadratic-form reduction that forgot the bilinear signs. In **equal** characteristic 2 exact sign choices collapse in the domain, which is a different hypothesis; a finite square-jet alone still does not supply a chosen actual root.

## 4. Fully supported \(K_5\): proper numerical restrictions can miss a pentagon

This separate counterexample concerns all proper-vertex numerical jets, not merely triangles. Over \(\mathbf Z[i]\) put \(\pi=1+i\) and take reference magnitudes \(b_{ij}=\pi^{w_{ij}}\) with lexicographic weights
\[
 (w_{12},w_{13},w_{14},w_{15},w_{23},w_{24},w_{25},w_{34},w_{35},w_{45})
 =(3,0,5,9,7,8,6,0,14,1).
\]
Use diagonals \((1,1,102+202i,1,1)\) and target \(k=16\), so active phase weights are \(<12\). The active triangles are \(123,134\); the active squares are \(12431,13451\) in cyclic notation with the endpoint repeated; and the only active pentagon is \(125431\). Their spans through each length have dimensions \(2,4,5\): the two squares have new edges, and the pentagon adds edge 25, absent in all shorter active cycles. Thus in this actual complete graph at least **three** independent directions remain beyond triangle data if one wants all marked restrictions. The independent square directions are visible in their own marked four-slot restrictions.

Flip **only** edge 25. Every proper principal determinant is unchanged mod \(\pi^{16}\), by expansion into square terms or shorter cycles. The pentagon term in the full determinant changes by a signed \(4P_C\) of valuation \(4+10=14\); all other changed terms vanish at depth 16. Direct expansion gives the two determinants
\[
 -23432448+26142976i,\qquad -30946048+11310208i,
\]
with respective \(v_\pi=17,14\), so even the truncated full lengths differ. For a construction of the displayed common third diagonal, the complementary four-minor at vertex 3 is the unit \(35409+131302i\); solve the affine determinant equation mod \(\pi^{16}=256\) for that diagonal on the all-positive assignment, obtaining \(102+202i\). Thus this is a numerical-jet pentagon obstruction over an actual common integral lattice, not a phase assignment glued only pairwise. It does not assert a sharp universal direction bound for arbitrary weighted \(K_5\).

The checker performs 95,200 support/precision rank tests, 56 exact Schur families with every leaf restriction, the genuine full \(K_5\) pentagon and nonlinear four-prime conflicts, and the four actual Witt precision scenarios. The Witt check reuses the earlier triangle checker's exact coefficient arithmetic. This is an integral, coordinate-restriction result, not a claim that all native mixed charts admit the two-terminal support or that Frobenius imposes no additional comparison data.

[Exact checker](../../computations/check-five-slot-terminal-phase.py).
