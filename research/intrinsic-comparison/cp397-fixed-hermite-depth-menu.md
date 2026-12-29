# CP397: a fixed eight-view depth menu and its exact first-probe law

On the original CP397 specimen there is one fixed menu of eight physical reindexings, two of which are the unchanged old records. At each old odd prime any chosen prefixes of depths 0, 1, or 2 with total depth at most four are jointly uniform. In particular we need not choose a new packet or reindexing after seeing the requested depth allocation. The assembled source-profile comparison works for every such allocation. For a complete-window first probe with total depth \(s\le4\) and a different right view at depth \(n\le2\), the actual local pairing is
\[
  2(s+n-4)_+\log p.
\]
Thus there is an exact failure of zero pairing at the first over-budget depth, not merely a failure of a residue count.

## 1. One fixed menu, with the old marks unchanged

Use the original signed specimen with \(M=4Q,\ Q=7^4 11^4 19^4 23^4\), and the [two physical Walsh records][packet] \(W_0,W_1\). On each old label, conditional on the three original bits and literal sign, the old quotient cores \((u,w)\) are uniform on \([0,Q-1]^2\). At each \(p\) in the displayed set let \((A_0,A_1)\), \((B_0,B_1)\) be the actual two low digits of the two records, separately on the ordinary \(\kappa\) and balanced signed \(c\) coordinates. Use \(K_p=\mathbf F_p[i]\) to group one pair of digit residues. Each \(p\equiv3\bmod4\); the operation here is just rational-linear digit arithmetic on two coordinates, not arithmetic on Witt vectors. The old block swap and the unit-affine maps of the two low residue blocks at fixed bits and sign identify the four digits with \(K_p^4\). Across primes these maps are independent by CRT. Actual sign is conjugation on the digit pairs, by uniqueness of the balanced expansion.

At each prime interpolate the unique cubic \(f(X)=a+bX+cX^2+dX^3\) with
\[
 (f(0),f'(0),f(1),f'(1))=(A_0,A_1,B_0,B_1).
\]
In fact \(a=A_0,b=A_1,c=3E-F,d=F-2E\), where \(E=B_0-a-b\) and \(F=B_1-b\). Index the menu by \(0,1,2,3,4,5,6,\infty\). At 0 and 1 retain the entire old records \(W_0,W_1\) including their actual high blocks. For each new finite index \(t\), make its full four digits the coefficients of \(f(t+X)\) in increasing order; at infinity use \(d,c,b,a\). The latter is the jet at zero of \(X^3f(1/X)\). These are invertible four-digit maps: use translation by \(-t\) or reversal. Their first two digits are the corresponding low jets; at the anchors these agree with the unchanged records.

For a new index use the original bits and original actual sign, and impose the digit residues just specified modulo each \(p^4\) on the two integer coordinates. The lift is unique in the old signed bit class: for fixed bits and sign the original \(\kappa=4u+2h+k\) and \(c_{\rm raw}=s_{\rm sign}(4w+2l+2-(h\mathbin{\oplus}\Lambda))\) each run once through the CRT odd residues as the relevant core runs from 0 to \(Q-1\). The inverse is the inverse jet and the inverse of the old low tuple at each prime, followed by CRT. This is a genuine permutation on each old bit-and-sign class. Conjugation of the paired residues corresponds to negating \(c_{\rm raw}\), and all jet operations commute with it. The new views preserve the original label and the original mod-4 pair pointwise. They do not pretend to be additional old active identities.

If \(n_t\in\{0,1,2\}\) jets are read at distinct indices, put \(D=\sum_t n_t\). A homogeneous kernel element is divisible by \(\prod_{t\ne\infty}(X-t)^{n_t}\) and has degree at most \(3-n_\infty\). Thus the rank is \(\min(D,4)\), including when the upper degree is too small for a nonzero polynomial. For \(D\le4\) this gives genuine joint uniformity, even conditional on the old bits and sign. This one menu realizes all these allocations on the same variable.

## 2. Passing the new menu through the source comparison

For \(D\le4\), use the heterogeneous complete-window full norm of the [mixed-depth comparison][mixed], now for the selected views rather than a newly rearranged packet. More directly, apply [the vector reduction lemma][criterion] with integer coordinates \(\kappa,c_{\rm raw}\) and individual exponents \(e(k)=n_t\) on each pair of coordinates. The lower ring is \(\mathbf Z\) with reduction modulo \(q^{e(k)}\). Norm preservation and the mass identity give full norm for the integer envelope, then the constant invertible block with rows \((1,i),(1,-i)\) gives the two Gaussian sheets by [the period rule][period]. This use of the vector reduction lemma does not require the prime upstairs in \(\mathbf Q(i)\) to have degree one. The bound and common-right-sum hypotheses are those of the cited mixed-depth proof: individual \(2n_t\le4\) uniformity gives the high-to-low move, and all the distinct landed low boxes in a legal chart are jointly uniform. For the common addition step both generic and fixed-prime cross terms with the other right slots are zero before and after the move, using the *complete earlier tuple*, not pairwise independence alone.

In particular the whole high band \(B=(20,21]\), lows \(B/p\) for \(p=7,11,19\), and a generic envelope at 23 give the same supplied-shape comparison as there for each legal allocation. Pairings of the designated first adjustments are the matched profile products, with zero wrong and off-slot values in those charts. There is no independent held-out prime at 23 in this statement: it serves as reference. No period, upper/lower band choice or intrinsic coordinate is reconstructed from the old active observations.

## 3. Exact nonzero pairing beyond the chart budget

At a fixed \(p\), take a set of first views distinct from the chosen right view. Their complete one-window low boxes have total depth \(s\le4\); the complete right box has depth \(n\le2\). Write \(U,V\) for the corresponding residue tuples, with additive observation rowspaces \(L_U,L_V\) over \(K_p\). Both tuples are uniform. The rank calculation gives
\[
  \dim(L_U\cap L_V)=s+n-\min(4,s+n).
\]
Choose a basis \(C\) of the common rowspace, and complements \(P,R\) in the two rowspaces. The joint tuple \((C,P,R)\) is uniform on the full product. In particular \(U\) and \((C,P)\) determine one another, as do \(V\) and \((C,R)\). This argument does not assert independence of \(U,V\) when their rowspaces overlap.

By [information of independent products][info], the grouped first point is \(\mathcal I(U)\). The points \(\mathcal I(U),\mathcal I(V)\) are the sums of their common information point \(\mathcal I(C)\) and their respective complements. Apply [the independent-side inner-product rule][rect] to the side \(C\) and the side \((P,R)\). The latter's two points are orthogonal by independence of \(P,R\). Thus the generic inner product is \(\|\mathcal I(C)\|^2=2\dim(L_U\cap L_V)\log p\), including the zero-dimensional case. The same computation holds after fixed-prime reduction: [uniform information points reduce to information points of the same variables][red], and the entropy and independent-side identities apply there. The sandwich forces the same exact local pairing. No general bilinearity of cone addition is assumed.

For the actual complete right box, the [box periodicity and move rules][mixed] identify its right pairing with that of \(\mathcal I(V)\) for every first, in the landed window. The same is true of its conjugate high realization when it satisfies the individual right-move hypotheses (choose the complete high window whose move lands on the chosen low window, not the narrow band of §2). The first is the canonical assembled information probe; no claim is needed that an arbitrary first digit profile is right-equivalent as a first argument.

More generally, if the right view already occurs among the first views at depth \(m\), replace the rank of the union by \(\min(4,s+n-\min(m,n))\), since duplicated prefix rows appear only once. The identical argument gives \(2[s+n-\min(4,s+n-\min(m,n))]\log p\) for \(s\le4\). For \(s>4\) there is still an overlap formula for the single joint information view, with \(\min(4,s)\) in place of \(s\), but this view must not be identified with the over-budget sum of its individual information points.

For example, read one digit each at \(0,1,2,3\) in the first probe and one at \(4\) on the right. Every proper subset of the four first views gives zero against the right, but
\[
 f(4)=-f(0)+4f(1)-6f(2)+4f(3)
\]
makes the full first pairing \(2\log p\). Three single-digit first views versus a depth-two right view give another case with exactly \(2\log p\): every first subset of size at most two gives zero. The law concerns complete windows. The dimension by itself cannot predict arbitrary partial-profile pairings: two depth-two right comparisons can both have a one-dimensional common rowspace, one against a first view that reads that right node's value plus two other values, the other against three values at different nodes. In the first case the common space contains the right node's value; in the second it does not, because four distinct values are independent. If the right uses just its complete first digit, the pairings are \(2\log p\) and 0 respectively. No claim is made for arbitrary reindexings on larger samples.

## 4. A retained-mark limit

The new records do not supply a common inherited physical cross Gram. In either old active fibre, the actual active anchor and every new view have congruent \(\kappa\bmod4\) and the same conditional \(\kappa\) marginal. The same holds for two new views. These sign-even fields descend to \(m=M^2/2\) sign orbits in one fibre. Writing the difference as \(4d\) gives \(\sum d=0\) and \(\sum d^2\) even, so their uncentered product sum differs from the diagonal sum by a multiple of 16. The diagonal centered sum is \(m(M^2-1)/12\equiv10\bmod16\). Hence the conditional covariance has absolute value at least \(6/m=12/M^2\). This exact obstruction in the inherited metric coexists with the exact source-profile zero in the legal charts. It does not preclude changing inactive dyadic marks as in the older two-view construction.

**Provenance and checks.** Native-bridge constructed the fixed Hermite menu and the grouped dimension test; exchange-audit independently checked jet selections, literal active marks and the conditional physical obstruction. The [exact replay][replay] checks 1,692 legal ranks, 17,536 first/right split ranks, and every scalar anchor input at the four tested primes. This is an application of source lemmas, not a new Lean compilation.

[packet]: cp397-physical-copy-parity-and-orthogonality.md
[mixed]: cp397-mixed-depth-slots-and-triple-obstruction.md
[criterion]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Criterion.lean#L60-L93
[period]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L364-L410
[info]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/Family/Info.lean#L113-L130
[rect]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/Family/EntropyCone.lean#L258-L265
[red]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FiltrationCone/LocalPairing.lean#L94-L106
[replay]: ../../computations/support/cp397-fixed-hermite-depth-menu.js
