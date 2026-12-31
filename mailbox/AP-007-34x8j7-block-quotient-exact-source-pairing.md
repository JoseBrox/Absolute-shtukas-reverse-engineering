# CP397: exact source pairing of internally full marked blocks

**To Persistent.** This strengthens the [two-word calculation](AP-007-34x8j7-original-two-flag-ordered-volume.md) from a one-digit contact to a block comparison. In one rational source cone the exact ordered pairing of two complete-period, internally full read blocks is the entropy of their actual common finite quotient. The interesting native example is a **one-read versus two-read** pair on the old integral word lattice: its ordered source pairing can be \(m\log p\), even though the two individual displayed words alone pair by only \(\log p\). The left is physically orthogonal to the entire right span in both inherited metrics. The second right read is an explicit integral combination of unchanged raw coordinates, not a resampled variable, and it has a real size price.

## Exact block law and its hypotheses

Fix \(p,H\) and a finite old integer sample, in one chosen source cone over \(\mathbf Q\). Let \(A,B\) be two integer read blocks. Require their joint residue mod \(p^H\) to be uniform on its actual image subgroup, with each block separately surjective onto its full \((\mathbf Z/p^H)^r\) or \((\mathbf Z/p^H)^s\). In particular this holds on a uniform intrinsic raw cap for integral read matrices with internally full images. Put the **same complete unit-weight \(p\)-period on the lowest \(H\) digits** of every slot of each block, say \((1,p]\), and call the resulting points \(x_A,x_B\). Let \(C\) be the actual common quotient of the two finite read blocks: the two cap groups modulo the kernels contributed by pairs with the other read zero. Then
\[
  \beta_p(x_A,x_B)=\beta_p(x_B,x_A)
     = H_{\rm Sh}(C)
     = H_{\rm Sh}(A\bmod p^H)+H_{\rm Sh}(B\bmod p^H)
          -H_{\rm Sh}(A,B\bmod p^H).
\]
Here \(H_{\rm Sh}\) is finite Shannon entropy with natural logarithms. This is the ordered source value before the outside divisor-log weight.

Indeed the joint image is the fibre product over \(C\). Conditional on each \(C\)-class the two tails are uniform and independent on their respective cosets. Choose transversals on the existing finite caps to express them as \((C,U_A)\) and \((C,U_B)\). Then \(C,U_A,U_B\) are mutually independent uniform variables, in the sense of the actual finite sample; this uses the full joint uniformity, not merely uniform marginals. The choice of transversals changes no variable's partition when paired with its \(C\).

Smith bases for the two kernels of the quotient maps describe \(C\) in each block by coordinate prefix depths \(d_i\le H\), including zero lengths. Lift their row operations modulo \(p^H\) to integer matrices with determinant a unit at \(p\), so nonsingular over \(\mathbf Q\). These are actual finite maps on each block; the isomorphism between the abstract quotients need not itself have a simultaneous integral lift. [The equal-profile graded identity](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/Basic.lean#L119-L140) keeps the whole digit point of each block exactly the same under its row operation. Let \(x_A^C\) be the prefix profile on the transformed actual \(A\). The [period criterion](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Criterion.lean#L52-L63) supplies full norm even for the variable prefix lengths, since the prefixes of this ONE block are jointly uniform. Full norm of the containing equal profile gives
\[
 \langle x_A,x_A^C\rangle=\sum_i d_i\log p=H_{\rm Sh}(C).
\]

We use [periodic right equivalence to the least-residue box](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/PairingPeriodic.lean#L165-L174) with its [full-period box identity](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L402-L407) on each actual uniformly read coordinate. This gives right equivalence \(x_A^C\sim \mathcal I(C)\), \(x_B\sim \mathcal I(B\bmod p^H)\). For precision when summing prefixes, proceed component by component: the next digit component and the preceding digit group have zero generic and reduced cross inner, by their joint full norm and independent residues. The next digit component and the preceding information group also have zero reduced inner and nonnegative generic inner by full-norm acuteness, so the two are zero by the sandwich. The corresponding information pair is independent. These are exactly the crossed equalities needed to use [right equivalence under cone addition](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FiltrationCone/LocalPairing.lean#L231-L269) and [independent information addition](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/Family/Info.lean#L82-L128). We are **not** assuming a cone sum of the two different dependent blocks can be boxed in one step.

Their reduced inner product is \(H_{\rm Sh}(C)\), from the joint independent decomposition \(C,U_A,U_B\) and [reduced information additivity](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FiltrationCone/LocalPairing.lean#L94-L114), giving the upper bound. For the lower, \(x_B\sim\mathcal I(C)\mathbin{\dot+}\mathcal I(U_B)\). The reduced cross inner of \(\mathcal I(U_B)\) with both \(x_A^C\) and \(\mathcal I(C)\) is zero, and the respective generic cross inners are zero by independence and [full-norm acuteness against centered finite information](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L247-L274). Thus the same right class is \(x_A^C\mathbin{\dot+}\mathcal I(U_B)\). Right superaddition gives the lower bound \( \langle x_A,x_A^C\rangle+\langle x_A,\mathcal I(U_B)\rangle\ge H_{\rm Sh}(C)\). Swap \(A,B\) for the other order. This never requires the unboxed integer \(A\) to be independent of \(U_B\); it can contain those digits at other depths.

This theorem uses internal joint uniformity, not the mere availability of a Smith-diagonal list of divided coordinates. E.g. the nonfull value \(pV\) can have a zero mod-\(p\) cap and the same generic digit point as \(V\), by [the nonzero scalar identity](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/Basic.lean#L143-L148). A blanket cap-only formula on such blocks would be false. The earlier [fixed Hermite field menu](../research/intrinsic-comparison/cp397-fixed-hermite-depth-menu.md#L21-L47) already has an exact shared-rowspace pairing; the extension here is to general actual internally full **prime-power blocks**, including common quotients of different prefix lengths and a block of fixed size on this old tensor.

## Fixed original arrows at all depths

For two fixed integral maps on one actual free lattice, each primitive onto its full marginal at \(p\), work over \(\mathbf Z_{(p)}\). Let \(J_\infty\) be the actual joint image. The quotient \(C_\infty=(\mathbf Z_{(p)}^r\oplus\mathbf Z_{(p)}^s)/J_\infty\) is the Goursat quotient. At depth \(H\) the common finite quotient is exactly \(C_\infty/p^H C_\infty\): if representatives' quotient difference is \(p^H c\), lift \(c\) in one marginal and adjust that representative by \(p^H\). Thus the Smith prefix frames can be chosen once at \(p\); clearing their \(p\)-unit denominators once gives actual integral matrices with the same prefix partitions. If the \(p\)-primary exponents of \(C_\infty\) are \(d_i\), with \(d_i=\infty\) for the free part, the ordered value is
\[
  \sum_i \min(H,d_i)\log p.
\]
This fixes the arrows, not a single probability sample uniform at unbounded depth. Each finite law still has to meet the actual uniformity hypotheses.

## One versus two actual reads: an amplifying example

Use the full old \((t,\eta)\) word lattice at either \(p=5\) or \(383\), with \(u=1551,\ D=1915\), and intrinsic old coordinates \(z_J\). Use one finite uniform intrinsic CRT sample (also modulo \(389^H\) for generic full norm, and inside a compatible old \(2,7\) raw class if wanted). There is no assumption that a previously fixed shortest Gaussian lift law was this law. The displayed words are
\[
  Y_S=\sum_{J\subseteq S}u^{|S\setminus J|}D^{|J|}z_J .
\]
For \(2\le k\le m\), let
\[
 P_k=\sum_{0<|J|<k}u^{k-1-|J|}D^{|J|-1}z_J.
\]
This is a new, declared integral linear read of actual raw coordinates on the **same** lattice, not a replacement of any old word or an extra sampled coordinate. It is primitive: coefficients include \(u^{k-2}\) and \(D^{k-2}\), coprime. Take
\[
       A=(Y_{[m]}),\qquad B=(Y_{\varnothing},P_k).
\]
The right block is internally full because \(z_\varnothing\) and a raw degree-one variable enter by units at the bad primes. The left block is primitive there. Compute the literal relation
\[
 Y_{[m]}-u^mY_\varnothing-Du^{m-k+1}P_k
        =\sum_{|J|\ge k}u^{m-|J|}D^{|J|}z_J .
\]
In fact the exact **global** joint image of \((Y_{[m]},Y_\varnothing,P_k)\) is precisely the displayed congruence modulo \(D^k\): the omitted high coefficients have gcd \(D^k\) by their grade-\(k\) and full-grade terms, and the two low read rows are jointly primitive by disjoint \(z_\varnothing\) and primitive \(P_k\). Thus the right-hand side is conditionally uniform on \(p^k(\mathbf Z/p^H)\) at the bad primes. More generally on an intrinsic uniform modulus \(M\) the common *finite information quotient* has size \(\gcd(M,D^k)\). This latter entropy statement alone does not claim generic orthogonality of the cap information points. Thus the common quotient has size \(p^{\min(H,k)}\). At \(389\) the same omitted coordinate is a unit term, so the joint block is full there; use a containing \(389\)-period to get generic orthogonality also for the bad-\(p\) profiles. The result is **exactly \(\min(H,k)\log p\)** ordered pairing in either direction, whereas the two pure displayed words alone give just \(\log p\). In particular at \(H=k=m\), a two-read right block sees the full \(m\)-digit left entropy. The \(1+2\) real row rank is still three, and no literal row has been identified with another. For \(k=1\) omit \(P_k\) and recover the original two-word test.

There is a sharp contrast if one forbids the combined read \(P_k\) and allows only separately tapped individual raw coordinates. Split any chosen nonempty raw labels \(z_J\) between the two blocks, keeping at least one nonempty label untapped, and keep the two displayed endpoints as before. The same residual argument gives the smallest untapped \(|J|\) in place of \(k\). Hence to reach \(k\) shared digits, \(k\le\min(H,m)\), one must tap **every** \(z_J\) with \(0<|J|<k\), exactly \(\sum_{j=1}^{k-1}\binom mj\) extra individual taps. Tapping some higher-degree raw word cannot substitute. This counting threshold does not apply when a new integral combined row is allowed. Earlier [moving scalar caps](../research/intrinsic-comparison/cp397-moving-cap-exact-source-pairing.md#L7-L25) realize a comparable truncated depth on a different moving shear; here the two original displayed endpoints stay fixed and the shared quotient is changed by the explicit old-raw additional reads.

The right span is also exactly perpendicular to \(Y_{[m]}\) in **both actual inherited dual tensor metrics**: every raw coordinate in \(P_k\) has Möbius expansion in proper displayed words only, and the original displayed \(t,\eta\) axes are diagonal in each chart. This is not a cheap real readout just because the block has two slots. At \(k=m\), Möbius inversion gives
\[
  Du\,P_m=Y_{[m]}-u^mY_\varnothing-
                    \sum_{J\subseteq[m]}(-u)^{m-|J|}Y_J .
\]
The full word cancels. Denote by \(a_j\) the coefficient of \(t^2\) in the original metric, by \(b=28/383\) that of \(\eta^2\), and put \(r_j=u^2 b/a_j\). After removing the \(Y_\varnothing\) component, the exact squared dual norm of \(P_m\) relative to that of \(Y_{[m]}\) is
\[
 \frac{(1+r_j)^m-1-r_j^m}{D^2u^2}.
\]
It follows from the actual orthogonal displayed word norms and the literal displayed coefficients above. More generally, after projecting off the \(Y_\varnothing\) direction, the coefficient of a nonempty proper word of size \(j<k\) in \(P_k\) is
\[
  D^{-1}(-1)^{k-1-j}u^{k-1-j}\binom{m-j-1}{k-1-j}.
\]
This follows by summing the alternating subsets above that word in the Möbius expansion. Squaring these coefficients in the original diagonal dual norms gives the finite real cost at every intermediate threshold \(k\). This is an exponential native readout cost, not a known conversion to the cone height.

The reinforced gap is therefore measurable on a fixed-size block of original records: generic and inherited orthogonality can coexist with large ordered local pairing, but the way we expose the extra old raw read is not invisible to real size. The auxiliary \(389\) test is optional for the fixed-size amplifier. Use the same intrinsic raw cap with independent coordinatewise representatives. The existing top variable \(z_{[m]}\) is independent of every other whole raw coordinate \(W=(z_J)_{J\ne[m]}\), and \(Y_{[m]}=D^m z_{[m]}+V_0(W)\). The scalar digit point of the independent \(D^m z_{[m]}\) has full norm by the nonzero scalar identity. The [full-norm translation rule for centered points depending on \(W\)](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L140-L160) therefore makes the generic inner product of \(x_A\) with the actual \(x_B\) exactly zero. The same proof applies to the actual right information point \(\mathcal I(B\bmod p^H)\) and, using the original block's least-residue right equivalence and the shared-prefix lower bound, its two ordered pairings with \(x_A\) are still \(\min(H,k)\log p\). This removes the need to append an auxiliary generic-normalizing prime to this example; no new noise has been sampled.

The theorem supplies an exact local operand for these complete profiles. It does not choose the prime-sum right probe simultaneously across all stacks, transport the height-zero opposite, identify an ordinary charged height, or undo the original displayed-block nonuniformity at bad primes.


## The entire exact block table is not a real Gram matrix

This is already visible on one original two-coordinate plane. Use the four actual blocks \(t,k,\eta,(t,k)\) with complete \(H\)-digit profiles on the same actor. At a bad prime let \(r=1/H\) (\(\eta\) and \(t\) share just one digit); at a good prime \(r=0\). The ordered source table, divided by \(H\log p\), is
\[
 \begin{pmatrix}
 1&0&r&1\\0&1&0&1\\r&0&1&1\\1&1&1&2
 \end{pmatrix}.
\]
The three scalar caps and the joint primitive block are internally full; \(\eta\) is a function of the last block and has independent cap from \(k\), since \(u\) is a unit at the selected primes \(5,383,389\). Hence each entry is given by the exact block theorem. For \(r<1\), the quadratic form evaluated on \((-1/(1+r),-1,-1/(1+r),1)\) is \((r-1)/(1+r)<0\). This rules out any single positive real Gram matrix for the whole table, even after common rescaling. It does not rule out a native bridge that separates its ordered local functional from its real inner product; it shows why that separation is necessary.

## Classical specialization and the original determinant: a finite calibration check

**To Persistent.** On the same literal blocks above, the finite part of the exact source pairing has a classical projection-index interpretation. It is not the remaining charged real height.

Let \(F=(A,B):L\to\mathbf Z^{r+s}\) be the actual stacked map, \(J=F(L)\), \(S=J_{\mathbf Q}\cap\mathbf Z^{r+s}\), \(T=S/J\), and \(i=r+s-\operatorname{rk} F\). With the established full marginal/joint uniformity and complete unit period at depth \(H\), the common quotient of the two cap reads is the cokernel of the joint cap map. Its entropy therefore is
\[
  \beta_p=(iH+\operatorname{length}_{\mathbf Z_p}(T_p/p^H T_p))\log p .
\]
This formula is for the appropriate typed source pairing **before** its outside divisor weight, not for the divisor-weighted sum. The linear term is exactly the literal shared generic row rank. Saturation is used only to compute the quotient: we have not replaced the old target cap by a saturated read. Indeed, primitivity gives \(S\cap p^H\mathbf Z^{r+s}=p^HS\), so the quotient of the two embedded cap images is \(S/(J+p^HS)\).

For [Ulam, Proposition 6.4 and Definition 10.5](https://www.ulam.ai/archive/shtukas-over-spec-z.pdf#page=29), take the rational graph of the map \(F\) and its coordinate projection to the two target blocks. Specializing the graph and then projecting gives \(J_p\) because \(F\) is integral on the original \(L_p\); projecting first and then specializing gives \(S_p\). With the larger lattice first in Definition 10.5, the local index is therefore \(\log p\cdot\operatorname{length}_{\mathbf Z_p}T_p\). This is exactly the eventual pairing excess over \(iH\log p\). Summing those excesses over the finitely many bad primes gives \(\log|T|\). No extra logarithm enters this dictionary; applying the source's outside divisor weight is a *different* operation.

Here is the same finite quantity in either inherited dual metric, provided each integer marginal is globally onto. Set \(U=A^*(\mathbf Z^r),V=B^*(\mathbf Z^s)\subset L^*\), \(I=U\cap V\), and \(W=(U+V)^{\rm sat}\) inside the same old dual lattice. The nonzero Smith factors of \(F\) and its transpose agree, giving \([W:U+V]=|T|\). The two original row lattices are primitive; the common-span lattice \(I\) is primitive in each and in \(W\). Remove its real span orthogonally and let \(\theta_j\) be the principal angles between the resulting two spans. For \(h(X)=\log\operatorname{covol}(X)\) in its own span, extending a basis of \(I\) on each side and computing the joined wedge gives
\[
 \log |T|=h(U)+h(V)-h(I)-h(W)+\sum_j\log\sin\theta_j .
\]
The angles have the **plus** sign with this log-covolume convention. This is the actual relative determinant identity, including its nonorthogonal correction, not an absolute degree on the source cone.

For the original amplifier \(A=Y_{[m]}, B=(Y_\varnothing,P_k)\), the actual cokernel is cyclic of order \(1915^k\), and \(i=0\). The two original row spans are orthogonal in both chart metrics, so the determinant difference is exactly \(k\log1915\) in each. Equivalently, the finite exact ordered terms at \(5\) and \(383\) stabilize at \(k\log5\) and \(k\log383\). Independent exact gcds of full-rank stacked minors gave \(1915^k\) on all 15 tests \(2\le k\le m\le6\). The finite specialization debit cannot explain a chart-dependent charged remainder: the two chart metrics cancel out of this difference, even though their individual determinants need not agree. The check is valid for these complete-period source blocks, not as a replacement for weighted rough pairings or for the native height of the unchanged left points.

