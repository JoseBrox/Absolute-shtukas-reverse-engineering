# A score Gram obstruction across two original sixteen-letter frames

**Scope.** Original physical bits \(i,j,k,l\), the actual CP121-X positive marks and the frame overlaps in AP006.1 (external d76ef3192c25dd83bd8bad417481da89f4ee51aa, [proved pairing identities and bound](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d76ef3192c25dd83bd8bad417481da89f4ee51aa/research/intrinsic-comparison/information-and-the-quarter-pairing.md)). Hypotheses are the common all-powers physical-recoding law, in particular invariance under the specific displayed recoding and product/dummy invariance, and the AP006 conditional identity. We test retaining an old pair that attains the information bound. Conclusion is a quantitative obstruction to specified flat or sign-product repairs, not a theorem that no rank geometry can retain the untouched entries. No CP409 arithmetic implementation assumed.

## Two actual original matchings; exact readback on the untouched entry

In original frame \(12|34\), use \(S=i\oplus j\) and nonbit \(C\) reporting \(k\) and also \(l\) when \(k=0\). Set \(P'=(S,C)\) (actual frame product). Put \(K=k\oplus l\), a genuine transverse balanced color to C on \(34\). Let \(h=\log2\), \(s=H_{\rm bin}(1/4)\). The old CP121-X value \(c(C,K)=h/2\) equals \(I(C;K)\), and is not one of the AP census's excessive entries. In the actual disjoint-factor frame \(13|24\), take the two genuine third colors
\[
 R=i\oplus k,\qquad T=j\oplus l,\qquad W=(R,T).
\]
Each of R,T is uniform independently of \(P'\), since after fixing \((S,k,l)\) the bit \(i\) is still fair and \(j=i\oplus S\). They are also independent of one another by the actual two disjoint pair supports; W is the product reading of that chart, and its score there is the independent product/convolution sum. Order the \(P'\) rows as \((S=0,C=m,0,1)\) then \((S=1,C=m,0,1)\). On the four literal W columns \(00,01,10,11\) the exact table is
\[
\begin{pmatrix}
1&1&1&1\\1&0&0&1\\0&1&1&0\\1&1&1&1\\0&1&1&0\\1&0&0&1
\end{pmatrix}/16.
\]
Let \(D=R\oplus T=S\oplus K\). The reading \(W\) has exactly the same partition as \((D,R)\). Moreover \(R\) is even independent of all of \((S,k,l)\), so \((P',D,R)\) has a literal dummy factor R. Product invariance gives \(c(P',W)=c(P',D)\). The actual physical involution \(l\mapsto l\oplus S\) (other coordinates unchanged) transforms D into K and preserves \(P'\) up to a literal cell rename: only the two singleton labels are interchanged on \(S=1\). Finally S is an independent dummy factor for \((C,K)\). Thus every such common system must satisfy the literal readback
\[
 c(P',R)=c(P',T)=0,\qquad c(P',W)=c(C,K).
\]
This is a genuine cross-frame nonbit test with both input factors of W on their originally accepted chart, not merely two masks that become independent in a new chart. In fact \(I(P';W)=h/2=I(C;K)\). Retaining all the formerly equal entries forces the mixed covariance to be exactly \(h/2\), while the two individual sides are zero. Even without retaining its old value the AP006 lower bound strengthened by the conditional copy of K yields \(c(C,K)\ge(2h-s)/4>0\): the copy crossover is exactly \(1/4\) because only the half-probability merged class has a fair unresolved bit, so \(I(K;K^*)=h-s\).

It follows that there cannot be one ordinary common splitting of these three flags P',R,T in which the literal W score is ordinary \(R+T\) simultaneously with P': pairings would be linear and the sum zero. This argument does not require the jointly split variables to be Gaussian; it only tests any conclusion of simultaneous splitting with that specified additive score. In a rank geometry, independently known R/T product and convolution may coexist with a strictly positive gap against the external P'; here the gap is forced rather than forbidden.

## Exact zero-cut test against sign-only refill

Assume a proposed construction also has the intended two-flag Gaussian rank laws. At the actual zero cuts the three variances are \(5h/2,h,h\) for P',R,T, while W has variance \(2h\). Write \(X=\{P'>0\}\) and \(Z=\{W>0\}\) for the actual rank cuts. With the old value retained,
\[
 r(X)=1/2,\quad r(X\cap R_+)=r(X\cap T_+)=1/4,\quad
 r(X\cap Z)=1/4+\Delta,\qquad
 \Delta=\frac{\arcsin(1/(2\sqrt5))}{2\pi}>\frac7{198}.
\]
The lower follows from \(\arcsin z>z\), \(\sqrt5<9/4\), \(\pi<22/7\). If the old value is not retained but the lower above applies, the same statement with \(\Delta\ge \arcsin((2-s/h)/(4\sqrt5))/(2\pi)>0\) holds. This is a Gaussian *pair* calculation, not a simultaneous Gaussian assumption.

Let \(E_{ab}\) be the actual four sign atoms of the original R,T product in frame \(13|24\); \(r(E_{ab})=1/4\) under the two-factor law. The W-cut Z is split along this grid, full/empty on the equal positive/negative atoms, and has rank \(1/8\) on each mixed atom by the symmetry of the two independent half-normal magnitudes. Define \(X_0=\bigoplus_{a,b}(X\cap E_{ab})\), \(\eta=r(X)-r(X_0)\), and for \(F=R_+,T_+,Z\) put \(\delta_F=r(X\cap F)-r(X_0\cap F)\in[0,\eta]\). For each mixed atom define the actual mixed covariance in ambient rank units by
\[
 m_{ab}=r(X\cap Z\cap E_{ab})-\tfrac12 r(X\cap E_{ab}).
\]
These definitions use only rational rank intersections on the one diagram and do not assume a joint probability law across all the original flags. Since Z and the sign cut projectors split on their actual product grid, the rank of their intersections with \(X_0\) is the corresponding sum. The exact bookkeeping identity is
\[
 \Delta=m_{+-}+m_{-+}+\delta_Z-\tfrac12(\delta_{R_+}+\delta_{T_+}),
 \qquad |\Delta-m_{+-}-m_{-+}|\le\eta .
\]
Indeed the ++ contribution plus half of both mixed X atom ranks is half the sum of the two \(X_0\) positive-side ranks. Thus if a proposed repair declares conditional product of X and W's fine positive cut on the two mixed sign atoms (sets both \(m\)'s to zero), its failure of X to split along the literal sign grid is at least \(\Delta\). If X really splits there, at least one mixed conditional covariance is at least \(2\Delta\), since each atom has normalized rank \(1/4\). For general \(\eta<\Delta\) the lower becomes \(2(\Delta-\eta)\). This is an exact gate for proposed sign-only or conditionally independent fine refills on the crossed physical matchings. A rank construction can instead supply this fine dependence or the actual nonsplitting. Exact lifted integral versions would still need compatibility of intersections with reduction, not merely primitive individual sublattices.

## Why this should not be reported as disproving the old equality entries

The AP006 metric hypotheses alone are consistent with retaining equality wherever the old table equals mutual information. The formal pair metric \(d^2(A,B)=H(A|B)+H(B|A)\) gives \(c=I\) on all finite readings, satisfies the conditional identities, norm/nesting and independent-product rules, and the stated four-point inequality. For the last, \(I(A;Z)-I(B;Z)=I(A;Z|B)-I(B;Z|A)\) lies in \([-H(B|A),H(A|B)]\). Thus the absolute cross difference between \(Z=U,V\) is bounded by \(d(A,B)^2\); the symmetric argument bounds it by \(d(U,V)^2\), hence by their product in the pairing version of the inequality. The metric triangle follows from conditional entropy triangle and subadditivity of the square root. This is not a construction of the rank lattice or an assertion that the released balanced flags have this full pair law. It sets an honest limit on arguments using just those inequalities. The original chart census shows that the only nonnested, nonindependent local equalities called “unaffected” are the transverse \(C,L\) entries; all other equalities follow from nesting, independence or triviality. The exact P'/W fixture isolates such a transverse entry and converts it to a required original mixed test rather than assuming it follows from the count.

[Exact sixteen-word replay](../../computations/sixteen-letter-two-frame-score-obstruction.js). It recomputes the original label table, individual independence, exact logical carry and parity/XOR descriptions; no sampling.


## Non-Hilbert score Gram even without stipulating \(W=R+T\)

In addition to the earlier additive-splitting formulation, the four named scores \(R,T,W,P'\) have no representation by a positive-semidefinite Hilbert **score pairing** even if one does not explicitly require addition. Both \(R,T\) are refined by W, so \(c(W,R)=c(W,T)=h\), \(H(W)=2h\), \(c(R,T)=0\), \(H(R)=H(T)=h\). They force the putative residual \(W-R-T\) to have squared norm zero in any such Gram. Its pairing with \(P'\), however, is \(m=c(C,K)>0\). Explicitly the congruent Gram in order \(R,T,W-R-T,P'\) is \(\operatorname{diag}(h,h)\oplus\begin{pmatrix}0&m\\m&5h/2\end{pmatrix}\), of determinant \(-h^2m^2\). This is not a negative result about a positive form on the underlying coefficient lattice, whose Gram is not the two-flag score pairing.

A simple quantitative version: if each entry of the four-score Gram is within absolute error \(\varepsilon\) of this prescribed matrix in the original order, then \(\|W-R-T\|^2\le9\varepsilon\), its pairing with \(P'\) has magnitude at least \(m-3\varepsilon\), and \(\|P'\|^2\le 5h/2+\varepsilon\). Cauchy–Schwarz gives \(\varepsilon\ge m^2/(6m+45h/2)\) (if \(\varepsilon\ge m/3\) this already holds, otherwise square and cancel \(9\varepsilon^2\)). At the retained old transverse value \(m=h/2\), the common Hilbert score fit needs error at least \(h/102\). No optimality of this tolerance is asserted.


The numerical Gaussian ranks above are claims about the Gaussian rank comparison (or its limiting normalized stages), not exact prescribed fractions for every raw finite discretization. The sign-atom rank identity itself is exact whenever the actual sign-product pieces and W cut are formed in a common stage: use that stage's real atomwise W fractions and rank marginals, and pass to the displayed formula if/when their Gaussian limits have been proved. Under primitive lifting of exactly these intersections the normalized depth statement then passes separately; no inference from primitive individual input cuts alone.

## A check involving only balanced marks

Even leaving out the three-class marks, the four literal bits and their six pairwise XORs give ten distinct balanced readings of the [original marks](sixteen-letter-balanced-product.md). On the uniform four-bit space, any two distinct nonzero linear forms are independent. If $D$ is the full four-bit reading, it refines each of the ten. The forced score norms squared are thus $h$ for each linear reading, with pairwise covariance zero, and $4h$ for $D$, with covariance $h$ with each of the ten. If these were realized by vectors, the sum of the ten would have squared norm $10h$ and covariance $10h$ with $D$, contrary to Cauchy–Schwarz. This does not assume that $D$ is itself a sum, or rule out a common integral carrier of rank flags.

With these variances held fixed, suppose every off-diagonal covariance is altered by at most $\varepsilon<h$. Cauchy–Schwarz applied to the same sum implies $100(h-\varepsilon)^2\le4h(10h+90\varepsilon)$, hence $\varepsilon\ge h(14-\sqrt{181})/5$. This is sharp for the matrix approximation problem: set every mutual covariance of the ten linear readings to $\varepsilon$, and every covariance with $D$ to $h-\varepsilon$. At the lower endpoint the two-dimensional block on the sum and $D$ is positive semidefinite with determinant zero; the orthogonal nine-dimensional block is positive with eigenvalue $h-\varepsilon$. No realization by the original flags is claimed for this perturbed matrix.
