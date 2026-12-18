# Stationary signed observers: exact hull, distinct ternary spectra, and forced marked charges

This independently audits the actual [gauged-overlap triangular detector](gauged-overlap-triangular-detector.md) on the literal signed folds of [CP-290](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/5b9ae09) and the true middle-section detector of [CP-292](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/1a52f10). It also checks the actual four-orbit plus-graph read of [CP-291](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/5c24bd7). “Stationary” will be specified as commuting phase, fixed character read, or fixed earlier graph condition; these are genuinely different restrictions. No new covariance or source theorem is asserted.

## 1. Full stationary commutant: the old obstruction at 3 is real, but not universal

On the repaired double-middle support the actual gauged CP-290 signed fold equals the disclosed signed matrix
\[
  T_0=\begin{pmatrix}-1&1\\0&1\end{pmatrix},\qquad
  F=1+T_0=\begin{pmatrix}0&1\\0&2\end{pmatrix}.
\]
The gauge's actual source and target slots are outside double-middle. Solve the commutation equations for any \(2\times2\) matrix with entries in \(\operatorname{End}(L_{\rm priv})\), where \(L_{\rm priv}\) is the private finite-free register. Its lower-left entry must vanish and the lower-right entry is the upper-left plus twice the upper-right, by the literal off-diagonal 1. Hence the **entire** commutant is \(1\otimes P+F\otimes Q\); no division by 2, field semisimplicity, or diagonality assumption is used. It holds over nonnormal coefficient orders and even in characteristic two.

Consequently any fixed receiver-coordinate read after any stationary phase on the repeated module \(J\otimes L_{\rm priv}\) lands in
\[
                            J+FJ.
\tag{1}
\]
With the exhibited two private copies, the actual unimodular phase \(1+F\otimes E\), where \(E(w_0)=w_1,\ E(w_1)=0\), attains (1) at receiver \(w_1\). This is an exact image bound; it continues to hold if a split compatible external read is appended. It assumes the same marked input \(J\) and actual typed stationary receiver, not an unspecified larger source having extra earlier graph coordinates. For the two disjoint signed folds jointly, applying the same block equation twice gives commutant basis \(1,F_A,F_B,F_AF_B\), with arbitrary private-register coefficients. Four private input copies attain the corresponding four-generator hull by a single nilpotent row shear into the receiver. Two copies cannot always do so: the original true top line \(g_A\otimes g_B\), \(g=(1,1)\), has a four-dimensional hull because \(g,Fg=(1,2)\) is a primitive basis, while two rank-one copies can image to at most rank two.

Suppose on one actual folded spectator sheet that \(J=U^aTv+U^bT^2\), \(a\le b\), and \(v=(r,s)\) is a primitive vector, in a selected root order \(T\). Choose any actual unit minor complement of \(v\). In this basis the second coordinate of \(Fv\) is, up to a unit, \(\det(v,Fv)=s(2r-s)\). The exact extra ideal in (1), after removing the baseline \(U^a\), is therefore
\[
             (U^{\,b-a},\ s(2r-s))T .
\tag{2}
\]
No normality is needed; if the two entries are not comparable root powers this is the actual two-generator ideal, not an abstract valuation minimum. For the CP-292 checked spectrum \(v=(1,-1)\), (2) is \((U^{b-a},3)\). Thus \(a=5,b=7,\ U^7=3\) (up to a unit) gives **no** stationary gain on this marked middle section at 3, exactly as reported. Away from 3 the same phase gives \((5,5)\) instead of \((5,7)\). Transporting the actual detector and its source/read/receiver with the chart is a different diagram; the observed profile stays the original in every chart. The positivity at 3 of the transported read does not contradict (1). On the top line, \(g,Fg\) is a unit pair so even the stationary phase has its original extra rank at 3.

The hypotheses change if **both actual anchors of the same pair** are simultaneously imposed as stationary, rather than only the one signed fold on each relevant pair. The other anchor involution is \(T_1=\left(\begin{smallmatrix}1&0\\1&-1\end{smallmatrix}\right)\). Its commutation equations put \(Q=0\) in the preceding block form over any ring. Also \(\operatorname{Hom}(W,\mathbf 1)=0\) for the two-anchor actions (solve both fixed-row equations), while \(\operatorname{Hom}(\mathbf1,W)=\{(x,2x):3x=0\}\). Thus the genuine double-middle block has no outgoing stationary transfer to a missing-middle block even modulo 3, though incoming torsion may exist. The changed spectrum below concerns the one specified signed fold on the tested pair, exactly the convention in the preceding measured section; the alternative does not defeat both-anchor stationarity.

If both **anchor choices in the same pair** are simultaneously imposed as stationary, the scope is stricter. The second anchor involution is \(T_1=\left(\begin{smallmatrix}1&0\\1&-1\end{smallmatrix}\right)\), and its commutation equation on \(1\otimes P+F\otimes Q\) forces \(Q=0\) by a literal unit coefficient. Likewise the common fixed covectors of the two anchor involutions on the middle are all zero over every coefficient ring, whereas common fixed vectors are \((x,2x)\) with \(3x=0\). Thus the genuine double-middle block has no outgoing stationary transfer to a missing-middle block under all anchors, even modulo 3. The next example is stationary for the **one** indicated signed fold on the tested pair, exactly the convention of the preceding weighted section, and does not claim otherwise.

**A genuinely different spectrum on the same supported CP-276 product.** Take \(d=11,\ (a_i)=(1,0,4,0)\), selected branch \(X=Y=U=w^{ML}\), and even the nonnormal choice \((M,L)=(2,3)\), \(N=1\). Both physical pair shifts are nonzero and the word assignment is no-carry. In the actual four middle ports \(00,01,10,11\) the phases are \(0,4,1,5\). Sorted circularly their shortest path after omitting the largest gap has edges \(00\!-\!10\) of weight 1, \(10\!-\!01\) of weight 3, and \(01\!-\!11\) of weight 1. The actual old hyperplane is the signed difference lattice on that path (wrapped-sector computation). On the actual \(B\)-parity-high folded section the coordinates are \((x,x,y,y)\); with sign row \((1,-1,-1,1)\), its exact conditions are \(x,y\in UT\) and \(x-y\in U^3T\). Thus the section is \(U T(1,1)+U^3T^2\), not the preceding \((1,-1)\) direction. The common minimal uniform repair has weight \(K=5\) (subset sums \(0,1,4,5\), largest interior gap 3). The actual section is therefore weights \((6,8)\) off and \((6,6)\) on with the same stationary phase. Here \(s(2r-s)=1\), so this is a genuine positive stationary **middle** gain also at3, and both primitive reads still have rank two. The retained carry with its two true outside-selector copies gives normalized depth gap \(1/44\) at every base-prime depth \(h\ge1\): the weight loss is \(2ML\) on the switching half, calculated on the same ambient two physical ports times two private coordinates. Thus the Price obstruction is correct for its actual source, not a prime-3 prohibition on all CP-276 folded marked spectra.

Preserving both literal port projectors is strictly stronger than (1): in old diagonal private form \(1+F\otimes Q\) is diagonal only when \(Q=0\). Then any stationary phase acts identically on the two ports and cannot reveal the spectrum. This is different from transporting the two port registers with their chart labels.

## 2. Stationary graph conditions versus the transported Beal orbit: a separate exact audit

Use the actual CP-291 four columns
\[
 B_t=e_t-e_{t\oplus12}-e_{t\oplus10}+e_{t\oplus6},\qquad 0\le t\le3,
\]
with earlier external colors \(12,10\), final color \(6\), and plus-edge observation \(R_f\). Let \(S_A\) be the original CP-283 involution fixing the first middle row \(b\) and sending \(a\mapsto-a-b\); let \(T_A\) be the actual new signed lift, fixing both extremes, \(b\mapsto-b, a\mapsto a+b\). The bare matrices have these exact Smith lists:
\[
\begin{array}{c|c|c|c}
\text{read/source convention}
 &\text{earlier stacked conditions on four parameters}
 &\text{final read matrix}
 &\text{true earlier kernel}\\\hline
\text{old } B,\ \text{all old reads} &0& 2^4&\mathbf Z^4\\
\text{old } B,\ \text{only final read }R_6S_A &0&3^4&\mathbf Z^4\\
\text{old } B,\ \text{only final read }R_6T_A &0&1^4&\mathbf Z^4\\
\text{moved }T_AB,\ \text{all reads stationary} &3^4&1^4&0\\
\text{moved }T_AB,\ \text{all reads transported by }T_A^{-1}
 &0&2^4&\mathbf Z^4.
\end{array}
\]
Here the final matrix in row four is a map on the **parameters before imposing** the true earlier kernel. Each earlier stationary block already has Smith \(3^4\) on those parameters. Thus recomputing its kernel modulo \(3^h\) gives a four-dimensional *last layer* \(3^{h-1}(\mathbf Z/3^h)^4\), which the final stationary read sees with unit entries. None of those nonzero classes is inherited from the true exact zero kernel. The discrepancy is a real finite-kernel base-change effect, not a valid new strict earlier-flat Beal witness at 3. In the final-read-only change the named earlier zero constraints were never moved, so the \(3^4\) calculation is legitimate but is still a changed final label. The completely transported read and constraints recover exactly the old values, not the changed label. The first prime-3 obstruction of §1 is a different retained triangular source and should not be inferred from this graph orbit alone.

## 3. When stationary character observers really force a native Tor charge

Take the actual middle pair axes in the two-root Cartesian order
\(S=B[x,y]/(x^{dM}-z,y^{dL}-z)\) with \(X=x^M,Y=y^L\), \(X^d=Y^d=z,\ z^N=\ell\). Put \(q=Y^a/X^a\), \(0<a<d\), and select \(X=Y=U=w^{ML}\). Write \(\delta=\min(a,d-a)\), \(I=U^\delta T\). Old primitive cross-color reads on the supported double-middle block are the actual coordinate covectors (the paired double-extreme inputs are zero). Hence the following integral row submodules are actual intrinsic character modifications of genuine cross rows, not unnamed synthetic real moments.

The actual generic old signed chart operator in its native slot coordinates is \(T_q(a)=-a,\ T_q(b)=q a+b\). On the old source, the negative eigenline \(S a\) is already primitive. Its positive eigenvector is \((u,2q^{-1}u)\) with the true integrality condition. On the true native dual, a **stationary character observer** here means retaining an integral row that transforms by its specified sign under the generic signed fold (not an arbitrary mixed output transforming by an observable matrix). The positive stationary rows are \(S b^\vee\). A negative stationary row \((u,v)\) satisfies \(q u+2v=0\).

* At **odd** primes the negative stationary source coefficient \(u\) belongs exactly to
  \((S:q)=(X^a,Y^{d-a})S\); its selected image is \(I\) by the actual wrapped-root calculation. Therefore *every* integral negative stationary observer reads the otherwise primitive old negative line through \(I\), and their full family attains \(I\). This cost is forced entirely on the observer side. A positive row is already native, but the old positive eigenline has source coefficient in \((S:q^{-1})\) and image \(I\), thus forces the same cost on the source side. The two examples distinguish observer loss and source Tor rather than count either twice.
* At **2**, \(2q\) and \(2q^{-1}\) are already integral (each residue denominator requires at most \(d-1\) powers of \(X\) or \(Y\)). The two old true eigenline projections are primitive, but their inherited stationary character evaluations are each exactly \(2T\). This is the chosen stationary read cost, not intrinsic old eigenline Tor. A moving cross read on the same supported source is not required to be a character row and can recover a primitive coordinate.

There is also a genuine two-sided charge using the actual CP-283 parity-ray stabilizer rather than the signed chart lift. In native coordinates that transposition of the two axes has ratios \(q,q^{-1}\). At odd primes its opposite-character choices have true source and true dual coefficient ideals with selected image \(I\) on both sides. On the actual double-middle joint eigengraphs the same phase denominator computation applies separately to the old source and the actual dual. Denote the common selected ideal \(U^{\delta_{AB}}T\); the paired value ideal of an invariant character and its matching eigengraph is exactly
\[
                             4 U^{2\delta_{AB}}T .
\]
Indeed the paired ordinary character vector and its matching eigengraph each have four unit coordinates with matching signs, giving pairing 4, and both reached ideals multiply. This does **not** assert the old dual is the dual of the projected source lattice: they were saturated in their own actual old lattices before branch selection. At 3 and \(d=7,b_A=b_B=3\), the actual normal branch has \(\delta_{AB}=4\); the stationary paired value ideal \(U^8T\) has a base depth-two slot, whereas each one-sided true selected ideal \(U^4T\) is elementary. Moving full-coordinate observers remove the *observer-side* factor, but do not erase the old inherited-source factor.

These are forced charges precisely when stationary native character rows and old marks are both required. Ordinary output equivariance is weaker. Before branch selection, if an old observer \(A\) is split injective on the native middle with an integral left inverse, an integral relation \(DA=A T_q\) would make \(T_q\) itself native, impossible for \(0<a<d\) with the unchanged scalar order. One can repair the scalar ring or the lattice and explicitly saturate as before. If one allows a nonprojective ambient repair, the smallest stable lattice containing the old plane for this *one* signed operator is \((S+Sq)a\oplus Sb\): the extra generator is forced by \(T_qb\), and its twice-iterate imposes nothing else. In the cyclic basis \(X^j\eta^j\) its first-axis exponents decrease from \(j\) to \(\min(j,[j-a]_d)\). Thus it has elementary full-Cartesian colength \(ML\,a(d-a)\), yet its selected ambient image is just \(T^2\), unchanged. It is not a common free/projective word factor (1 and \(q\) have distinct necessary homogeneous generators modulo the native maximal ideal). This explicit repair shows why mere stable observation need not force a selected **ambient** cost. It does not repair the old inherited marks for free or supply a simultaneous perfect dual.
