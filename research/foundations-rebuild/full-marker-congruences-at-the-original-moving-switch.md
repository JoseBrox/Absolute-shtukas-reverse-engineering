# Endpoint and common-source congruences for the full original marker

**AP27BX.** On the [original moving window](common-lifts-under-moving-original-spectator-cutoffs.md), retain **all** marker coefficient rows on the [fixed primitive central score carrier](primitive-full-marker-lifts-at-a-moving-switch.md) \(F\), of rank \(r_F>0\). For a fixed integer marker \(w=(w_1,w_2,w_3)\) with a unit coordinate, the ordinary separate endpoint lift tests on the full \(b_1\) target are
\[
    w_3 u\in3F\quad (x=-d),\qquad (w_3-w_2)u\in3F\quad (x=+d).
\]
In particular, if the middle coefficient is prime to 3, at least one endpoint cannot lift the whole primitive ordinary target. The fresh image and the ambient reduction of the ordinary image each satisfy exact endpoint and common-source laws at every prime and depth. The [exact replay](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/main/computations/full-marker-congruences-at-the-moving-switch/README.md) checks the finite coefficient calculations, score margins, and residue laws. The proof does not compute a real lift cost.

## 1. Original window and target

Use the [original moving construction, §§1–3](common-lifts-under-moving-original-spectator-cutoffs.md), with parameters \(a=a_0,\ u_R=u_0+x,\ |t-t_0|<4d\), \(x\in[-d,d]\), \(d=\sigma/48{,}000{,}000\), and its actual right mean equation and [W left companions](ordinary-clocks-on-a-nonfactorized-prime-aperture.md). The notation \(u_R\) is the reading's middle physical mark; reserve \(u\) for an element of the target carrier. Keep the actual active \(1+\) band \(J=\{S_1+a_0\in[10d+d/4,\,10d+5d/16]\}\), the original X band \(J_X\) given by \(|\xi|=|X+u_0|\le d/16\), and the BV \(Y,Z,L\) bands. In particular \(|\Omega|\le d/16\) for the actual outer sum deviation, the \(X,Y\) frames are \(S_1,S_3\) and the \(Z\) frame is \(S_1,S_2\). These are genuine products of primitive intervals on distinct slots. The [primitive full-marker construction, §§1–2](primitive-full-marker-lifts-at-a-moving-switch.md) gives the central \(U\cap V\) check and the original right and left tests. Here and below a unit coordinate over \(\mathbb Z\) is \(1\) or \(-1\).

The full target map on \(F\) inserts \(b_1\) on the active slot, \(w\) on X, literal \(b_2\) on every \(Y\), \(e_3\) on Z, and \(e_1\) on every left slot. Every coefficient factor has a unit coordinate, so this is a primitive injection, including after reduction. We identify all intersections with their physical \(u\)-coordinate on \(F\). All original score restrictions on the external named words remain; in an upper proof we may ignore the left score or use a true coefficient projection as a necessary test, but never declare a new target quotient.

Throughout use \(P(v)=U_1(-v)\), \(R(v)=U_3(v)\), \(Q(v)=U_2(v)\) at each cited physical slot. The two genuine opposite charts are \((P,R)\) and \((P,Q)\); each \(P\) cut is the same named upper when used in either. Let \(\pi_J^R\) be the actual active-band projection in its true \(S_1,S_3\) frame, and \(\rho_{t_0}\) the actual active projection onto \(P(t_0)\) along \(Q(t_0)\). Let \(\pi_X^R\) denote readout of the actual X band \(J_X\) in its true \(S_1,S_3\) frame.

## 2. Actual active-score contraction before applying an X complement

Endpoint necessity is tested at **absolute ordinary depth one at three**. This detects a primitive target residue even when the ordinary full-source readout might have other components. As in BS, first apply \(e_2^*\) on every \(Y\), \(e_3^*\) on Z, and the original left reader \(e_1^*\); retain the active and X coefficient rows. On Y and Z, every possible surviving word uses the actual corresponding physical frame, so the central outer band readouts commute with its own right test. The spectator scores there are bounded by those of literal \(2+\) on Y and \(3-\) on Z; the left test may be dropped for necessity. With this upper comparison the actual threshold for the *sum of the active and X-marker scores* is
\[
                       10d-\Omega+x/2.                              \tag{1}
\]
We have not used a complement in the X frame. The subsequent argument works for arbitrary admitted original source terms, not only terms pre-supported in \(J_X\).

Apply to the active rows the following actual scalar map (it keeps the physical active band):
\[
                   \mathcal A(y)=\pi_J^R(-3y_1+2y_2+\rho_{t_0}y_3).
\]
On \(b_1 z\) with \(z\) in the original active \(J\), it is exactly \(z\). To see how it acts on an arbitrary original active name, work over the actual first 3-depth and split its **input** by an appropriate true score-cut projector in that name's own original frame.

* \(1+\) and \(2-\) have no active row-3 coefficient; \(\pi_J^R\) is in their own frame. For their retained active pieces the literal scores are at most \(165d/16\), respectively strictly negative: for \(2-\), \(S_3-u_R=a_0-s-u_R<0\) on \(s=S_1+a_0\in J\), using \(u_0-a_0\ge5\sigma/24\).
* \(1-\) and \(3+\) are killed as active coefficient contributions modulo 3: their expressions are respectively \(-3\) and \(3(\rho_{t_0}-1)\) before \(\pi_J^R\).
* For active \(2+\), the expression is \(2+\rho_{t_0}=\rho_{t_0}-1\) modulo 3. Split its actual source by \(P(t_0)\) and its **\(R\)-frame lower complement**, commuting with its own \(S_1\) score. The high \(P(t_0)\) piece is fixed by \(\rho_{t_0}\) and is killed. The remaining piece has true \(S_1\le-t_0\) in the source frame, hence \(S_1+u_R\le-t_0+u_0+d<0\). No identity between the \(R\)-lower input piece and a \(Q\)-lower output is used.
* For active \(3-\), split in its genuine \(S_1,S_2\) frame. Its \(Q(t_0)\) piece is killed by \(\rho_{t_0}\); the retained piece has true \(S_2\le t_0\), so literal score \(S_2-t<4d\).

Thus every piece that can contribute after \(\mathcal A\) has bounded active score \(B=165d/16\) **before** its final active coordinate map. Splitting the original input this way commutes with each right score test on the genuine disjoint product frame; it is not an assertion that the output \(\mathcal A\) preserves the active score. In finite spectator/active grids these are literal inclusions in product cells. They pass at fixed depth by the same [primitive-product](primitive-products-at-every-depth.md#1-statement) and zero-boundary arguments as in the original moving construction. Consequently (1) forces on every remaining X term the actual marker score lower bound \(-7d/8\), since \(10d-\Omega+x/2-B\ge-7d/8\).

Set \(v=(u_0+t_0)/2\) and let \(\rho_v^X\) be projection onto the **actual** \(P(v)\) along **actual** \(Q(v)\) on X. The bound just proved implies:

* Marker \(2+\) lies in \(P(v)\) on every relevant source piece, because \(S_1\ge-u_R-7d/8\ge-u_0-15d/8>-v\). Thus \(\rho_v^X\) fixes it before the later \(R\)-band readout.
* Marker \(3-\) lies in \(Q(v)\) on every relevant source piece, because its true \(S_2\ge t-7d/8>t_0-39d/8>v\). Thus \(\rho_v^X\) kills it **before** \(\pi_X^R\). No identification of its negative-score coordinate with the \(R\)-frame coordinate is made.

The middle-to-terminal mass gap gives \(t_0-u_0\ge5\sigma/24\), far exceeding the displayed multiples of \(d\). These assertions apply after the active map by product and because the X constraint is untouched by a linear map on the disjoint active factor. The specified X target band is in the common upper \(P(v)\), so applying \(\pi_X^R\rho_v^X\) to its physical target is the identity.

## 3. Endpoint necessity on the full original marker

At \(x=-d\), take full marker row 3, then apply \(\rho_v^X\) followed by the actual \(\pi_X^R\), together with \(\mathcal A\) on the active rows. The only possible marker contributions modulo 3 are \(2+\) and \(3-\); the \(b_3\) coefficient is 3 and vanishes. The genuine \(Q\) term \(3-\) is killed by \(\rho_v^X\) as shown. The \(2+\) term is fixed by \(\rho_v^X\) and then read in its **own original \(R\) frame** on \(J_X\). There its score \(\xi-d\le-15d/16\) makes the combined active + marker score at most \(150d/16\), while (1) is at least \(151d/16\). Hence this full target test is zero on every original admitted source at the minus endpoint. On the full specified target it equals \(w_3\bar u\).

At \(x=+d\), apply actual \(\pi_X^R\) to the combination **marker row 2 minus \(\rho_v^X\) applied to marker row 3**, together again with \(\mathcal A\). Marker \(2+\) cancels since it is fixed by \(\rho_v^X\); marker \(3-\) is killed in row 3; \(3+\) has coefficient 3 there and zero in row 2; \(1-\) has neither row. The only possible terms are marker \(2-\) and \(1+\), read by \(\pi_X^R\) in their own \(R\) frame without invoking \(\rho_v^X\) on them. On the true X band their scores satisfy
\[
  2-:\ -\xi-d\le-15d/16,\qquad
  1+:\ X+a_0\le-5\sigma/24+d/16\le-15d/16.
\]
Thus combined score is again at most \(150d/16\), while (1) is at least \(167d/16\). The test vanishes on all admitted sources and reads \((w_2-w_3)\bar u\) on the full target, as claimed. This is a joint test **necessary on full original output equality**. It is not a chosen scalar surrogate for the full-target image: sufficiency below constructs the complete original coefficient tensor.

For an ordinary output equality use the [ordinary fixed-depth reduction](../intrinsic-comparison/ordinary-reductions-from-positive-volumes.md#3-reading-a-window) at actual depth one at three; the primitive injection gives \(w_3u\in3F\), respectively \((w_2-w_3)u\in3F\). For any fresh solution at higher \(3\)-depth, reduce that actual admitted source to depth one; apply the same analysis. Separately, an ambient reduction of an ordinary admitted image has a genuine ordinary representative and its reduction gives the same necessary test. All kernel/divisibility statements are on the fixed primitive carrier, not a generic kernel reinterpreted modulo 3.

## 4. Exact endpoint, family and common-source tests

For the minus endpoint, whenever \(w_3u=3z\) with \(z\in F\), use literal \(2-\) with coefficient \(w_2u\), \(3+\) with coefficient \(z\), and \(1-\) with coefficient \(w_1u-z\). For the plus endpoint, whenever \((w_3-w_2)u=3z\), use literal \(2+\) with coefficient \(w_2u\), \(3+\) with coefficient \(z\), and \(1-\) with coefficient \((w_1-w_2)u-z\). These are coefficient equalities in **all three X rows**, with every other actual tag unchanged. The [primitive full-marker construction](primitive-full-marker-lifts-at-a-moving-switch.md) proves the two permanent nuisance scores, the correct endpoint sign scores, and the left supports; these chosen terms pass both true tests on the same physical carrier. Thus the two ordinary conditions are sufficient. At an intermediate true reading choose the actual sign by \(\xi+x=0\); each sign branch is primitive in the same actual \(R\) frame. If both endpoint congruences hold, the needed divisions by 3 preserve each primitive piece, so these lower formulas give an individual full ordinary lift at every reading.

At prime 3 and depth \(h\) the endpoint tests for a target residue \(\bar u\) are exactly \(w_3\bar u\in3F_h\), respectively \((w_3-w_2)\bar u\in3F_h\). If the corresponding integer is prime to 3, such a residue has an ordinary primitive-carrier lift in \(3F\); if it is divisible by 3 use any ordinary lift. These explicit ordinary lifts prove both ambient-reduced and direct fresh sufficiency. At a different prime any residue can be lifted by an ordinary \(u\) in \(3F\) since 3 is a unit modulo \(p^h\); hence both individual images contain the full target at those primes. No ordinary target-intersection equality has been replaced by a residue intersection.

For the whole family containing both endpoints, a *common* original named source for the full target must have \(w_2 u=0\) ordinarily, or \(w_2\bar u=0\) in the tested residue: apply the [original fixed marker row-2 reader](common-lifts-under-moving-original-spectator-cutoffs.md), whose actual signed-extrema obstruction on \(b_1 J\) is valid in either common-source version. In addition the minus endpoint yields the already proved \(w_3u\in3F\), or \(w_3\bar u\in3F_h\) at 3. Conversely if these conditions hold, use only always-admitted original \(1-\) and \(3+\) as marker, with full marker coefficient \(e_1\beta+b_3 z\), selecting \(3z=w_3u\), \(\beta=w_1u-z\) ordinarily. In the residue case likewise choose \(\bar z\) with \(3\bar z=w_3\bar u\) (possible away from 3 as well), then take arbitrary **ordinary** lifts of \(\bar z,\bar\beta\) in the same true band. These terms form one true ordinary common source prior to reduction. Their full residue is exactly the target. An ordinary exact lower obeys both conditions; for the residue lower the ordinary output is not required to equal an ordinary target representative.

In particular, writing \(e_- =1_{3\nmid w_3}\), \(e_+=1_{3\nmid(w_3-w_2)}\), the individual 3-depth target lengths are \((h-e_-)r_F,(h-e_+)r_F\). The ordinary separately-admitted target meet has carrier \(3^{\max(e_-,e_+)}F\). The common fresh and ambient-reduced target carrier is
\[
 \{\bar u:w_2\bar u=0,\ w_3\bar u\in3F_h\},
\]
with \(3F_h=F_h\) away from 3; its length is \(\min(h,v_3(w_2),h-e_-)r_F\) at 3, and \(\min(h,v_p(w_2))r_F\) away from 3. Put \(v_p(0)=+\infty\). The ordinary common carrier is \(\{u:w_2u=0,\ w_3u\in3F\}\), not generally the earlier residue intersection. This includes BV's primitive \((1,c,c)\), \(3\mid c\), and gives the sought obstruction off multiples of 3: if \(3\nmid w_2\), at least one actual endpoint excludes **every nonzero first-3-depth residue** of the primitive target. It is not possible to retain all full ordinary endpoint lifts in that case, although the generic rational lifts exist on both endpoints by the displayed \(1/3\) formulas.

For example \(w=(1,1,1)\) lifts the full ordinary target at the plus endpoint, but only \(3F\) at the minus endpoint; its common target residue is zero at **every** prime and depth, since \(w_2=1\). In contrast \(w=(1,2,0)\) also has a unit middle coefficient at three, but its nonzero common residues at prime \(2\) are the last \(2\)-digit, of length \(r_F\) at every \(h\ge1\). At \(2\) each individual endpoint image contains the whole target residue. The ordinary common intersection is zero for both markers. Thus “prime to 3” is not substituted for “equal to \(1\)” in any all-prime conclusion.
