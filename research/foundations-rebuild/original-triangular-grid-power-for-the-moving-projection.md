# Original triangular grid powers for the moving projection

This companion to [AP27AP](original-real-curvature-and-the-fixed-anchor-budget.md) gives an ordinary finite-depth reduction for the original W/Y moving upper-to-paid rank, in the chosen [AP-006.3 simultaneous normalized-copy realization](../intrinsic-comparison/balanced-tests-and-all-physical-flags.md#3-one-space-for-all-word-lengths). It is not a finite-word algorithm for recovering the starting ordinary table, a value for its tangent, evidence that the cross rank is negligible, or a claim about a fixed-separated actual-anchor gap. It is independent of the [AP27AM signed spectral readout](finite-readouts-for-the-original-moving-upper-to-paid-rank.md).

Normalize the paths to standard normal. For \(B>U>0\), \(s,x\ge0\), write \(P_t=\{S_1\ge-t\},\,Q_t=\{S_2\ge t\},\,R_t=\{S_3\ge t\}\). The original rank is the depth-one length of the image
\[
             P_B\cap Q_{B-s}\longrightarrow X/(P_{U-x}+R_U)
\]
at \(p=3\). Except when both endpoints coincide, the selected upper source is an original closed upper interval in the \(S_1,S_2\) pair, \(S_1\in[-B,-B+s]\), and the quotient retains the original gap in the \(S_1,S_3\) pair, \(S_1\in(-U,-U+x)\). These are two different pairwise splittings of the **same** \(S_1\) flag.

## 1. The original finite grade transition and its powers

Let \(-\infty=a_0<a_1<\cdots<a_m=+\infty\) be a finite mesh, including two unbounded tail bins. The \(i\)-th grade in the first pair frame is the true primitive summand
\[
 C_i=P_{-a_i}\cap Q_{-a_{i+1}},
\]
and in the second pair frame is \(D_i=P_{-a_i}\cap R_{-a_{i+1}}\). Ignore the zero-measure Gaussian bin boundaries and use the exact full/zero tail names. Put \(F_i=P_{-a_i}\). Original opposite-frame purity gives
\[
 X=\bigoplus_i C_i=\bigoplus_i D_i,\qquad
 F_i=\bigoplus_{j\ge i}C_j=\bigoplus_{j\ge i}D_j .
\]
These equalities hold in the ordinary primitive towers, and at every finite depth. In particular \(\mathcal T=(\pi^{D}_j|_{C_i})_{j,i}\), the identity-map transition between the two actual grade decompositions, is triangular: only \(j\ge i\) can occur. Its \(i\)-th diagonal is the actual isomorphism through the common grade \(F_i/F_{i+1}\). Earlier spill is precisely the collection \(j>i\), not discarded. No simultaneous basis for three full flags is asserted; the common data are the \(F_i\), and the two complements need not commute.

For \(k\) disjoint original marked copies the transition between the two tensor decompositions is exactly \(\mathcal T^{\boxtimes k}\) on the literal products of these primitive grades. This follows by distributing the products over the actual direct sums and composing inclusions and projections factor by factor; [AP-007.5c (1)–(2)](primitive-products-at-every-depth.md#1-statement) transports these primitive maps and the reductions. It is not a tensor of unverified matrix coordinates or of saturated projected images.

Give grade \(i\) the barycenter \(q_i=\mathbb E[G\mid a_i\le G<a_{i+1}]\) for a standard normal \(G\). For a multi-grade \(\alpha\) set \(q^{(k)}_\alpha=k^{-1/2}\sum_{\nu=1}^k q_{\alpha_\nu}\). Replace the actual normalized sum score in each opposite pair frame by its grade value \(q^{(k)}\) in the \(S_1\) direction and \(-q^{(k)}\) in the opposite direction. A high \(S_1\) cut on these sum grades is the same in both pair decompositions: the list of selected multi-grades is upper-closed in the componentwise order, so the triangular transition and its inverse preserve the sum. The two opposite low cuts are still in their own named pair decompositions. Thus the gridded projected width is exactly
\[
 w_{3,1}\!\left(\operatorname{im}
    \mathcal T^{\boxtimes k}
     \bigl[\, -U<q^{(k)}_\beta<-U+x,\;
             -B\le q^{(k)}_\alpha\le -B+s\,\bigr]\right),                \tag{1}
\]
where the displayed ranges select the **output** grades in the second chart and the **input** grades in the first. The endpoint choices in (1) follow the original closed upper cuts: output endpoints are removed by one of the two denominator terms, while the source retains its endpoints. This matters for the gridded non-Gaussian score law; the clipping error below covers its atoms. The projection is the actual quotient of the second decomposition, after the ordinary change of coordinates, not a simultaneous artificial scalarization of all three paths.

## 2. Uniform grid error without exchanging word and size limits

Fix \(0<\epsilon\le1\). Take finite central bins of width at most \(\epsilon\) and tails outside \([-L,L]\), \(L\ge\sqrt 2/\epsilon\). In every bin \(e=G-q_i\) has conditional mean zero and variance at most \(\epsilon^2\). For finite bins the bound follows from the width. For the upper tail it follows from
\[
 \Pr(G\ge L+t\mid G\ge L)\le e^{-Lt},\qquad
 \mathbb E[(G-L)^2\mid G\ge L]\le 2/L^2 ,
\]
using \(\phi(u+t)/\phi(u)\le e^{-Lt}\) for \(u\ge L,t\ge0\); the lower tail is symmetric.

In the actual disjoint products of either opposite pair frame, condition on the **entire vector of actual grade bins**, not on the projected output. The normalized sum error \(E_k=k^{-1/2}\sum e_\nu\) then has conditional mean zero and variance at most \(\epsilon^2\), by the one-frame product law. The true normalized Gaussian sum \(X_k\) has the standard normal law for all \(k\). If its gridded counterpart is \(Q_k\), conditional Chebyshev gives
\[
 \Pr(|Q_k-t|\le u)
 \le \tfrac43\,\Pr(|X_k-t|\le u+2\epsilon)
 \le \tfrac83\,\phi(0)(u+2\epsilon).
\]
Indeed conditional probability of \(|E_k|\le2\epsilon\) is at least \(3/4\) for each bin vector. A cut at \(t\) can disagree only if \(|E_k|\ge |Q_k-t|\), including any ties. Use the last display for \(|Q_k-t|\le\epsilon\) and the annuli \(2^j\epsilon<|Q_k-t|\le2^{j+1}\epsilon\), \(j\ge0\). On the annulus the conditional disagreement probability is at most \(2^{-2j}\). Summing gives disagreement at most \(26\phi(0)\epsilon\), uniformly in \(t,k\). This estimate uses only one original pair frame at a time; it requires no coupling of the two different \(S_1\) complements.

Apply the same bound to the four original cuts. Sum and intersection are contractions in each argument of the modular distance. The quotient image rank \(r(E+K)-r(K)\) is 1-Lipschitz in either argument: for an inclusion \(K\subseteq K'\) this follows by subtracting the change in \(K\) from a join change between zero and that value, then pass arbitrary pairs through their meet. Consequently the difference between (1) and the actual normalized-copy rank is at most \(104\phi(0)\epsilon\). Synchronous-copy normalization identifies the latter with the original depth-one rank at \(B,U,s,x\), for every fixed \(k\). The same proof at depth \(h\) gives a length error at most \(104h\phi(0)\epsilon\) without equating a mixed image length to \(h\) times a rank.

## 3. Meaning for the remaining actual-anchor gate

At each fixed \(T\), the same original finite grade transition works for every phase and every \(k\), with error uniform in \(k\). Choosing \(\epsilon=o(1/T)\) controls the error after scaling the [AP27AI moving phase arc](canonical-left-conductor-from-one-original-mod-three-projection.md) by \(T\). This is an ordinary marked reduction to a block of an actual triangular tensor power, not a Gaussian magnitude substitution, not an independence assumption about projected ranks, and not an interchange of upstream hub/word/raise limits with \(T\). A fixed mesh alone does not determine the tangent as \(T\to\infty\), because the scaled error is \(O(T\epsilon)\). The original off-diagonal grade maps in \(\mathcal T\) remain genuinely needed. Neither the common diagonal isomorphisms nor the pairwise primitive rank laws bound the selected high-to-low block substantially below the minimum of the two marginal dimensions. We have no bound on the true weighted canonical rank at the size required for the fixed-anchor criterion.
