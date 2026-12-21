# Two mixed probe digits disappear while both marginals stay fixed

**Scope.** This is an exact asymmetric product/projection obstruction on the original 469-row CHAIN45 and CUT46 carrier. It does not use a binary fibre switch. The two tagged inputs keep different literal paid prefixes. We allow all joint arrays satisfying the inherited row and column equations, not just products of individually solved witnesses. A single genuine payment on the E side removes two named mixed dyadic digits even though both individual probe images are unchanged. The same test preserves the full mixed named prime-seven digit matrix. It does not determine the e127 real price or rule out an abstract asymmetric source product which does not preserve this native product/projection operation.

## Input and convention

Use the original [CHAIN45](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1395c588c79ef7a1115ce4bdcda7835f730db615/research/foundations-rebuild/a-native-column-chain-for-the-Alpoge-comparison45.md) and [CUT46](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1395c588c79ef7a1115ce4bdcda7835f730db615/research/foundations-rebuild/first-nonconstant-native-Alpoge-column-cut46.md), blobs c29f65f888896e600d00ce21c681d338cd9f174b and 8a8182cf71f11dbaa78c78e57627ed69fd5ef0e7. This is the relative pole-8 frame, not the separate determinant-one 456 core. Write \(v_i=d_i f_i\) for the original paid covectors in their zero-based order, where the \(f_i\) form the tracked primitive integral frame. Write \(\eta_i\) for the dual vectors. The calculations in these coordinates do not change any original columns, probes, true mate or signed returns.

In the first tag keep the paid prefix \(v_0,\ldots,v_{i-1}\) and the literal active cut \(E=e_{132}\). We compare \(i=372\) and \(i=373\). In the second tag keep \(v_0,\ldots,v_{301}\) and the literal active cut \(H=e_{319}\). The original zero-shift and shifted e127 presentations are not being changed. In particular we retain the same three projected columns \((1,0),(0,1),(1,C)\) of the [e127 comparison](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1395c588c79ef7a1115ce4bdcda7835f730db615/research/foundations-rebuild/one-original-row-detects-the-missing-real-correlation.md), whose proof blob is c5184ebac4d3e9b52b3bf90b3e79868ce2d5c539. The failure below occurs before that downstream comparison.

For \(R=\mathbf Z/p^h\), set \(T_h=p^{h-1}R\). Let \(C_E(i),C_H(302)\) denote the two lists of literal covectors just described. On the two tagged word modules take the full joint predicate
\[
 \mathcal K_{i,h}
 =\{A\in R^{469}\otimes_R R^{469}:
       (c\otimes 1)A=0 \ (c\in C_E(i)),\
       (1\otimes d)A=0 \ (d\in C_H(302))\}.
\]
Thus every physical column satisfies the first input predicate and every physical row the second. Equivalently, contract by every \(c\otimes g\) and \(f\otimes d\), with \(f,g\) arbitrary covectors on the respective other tag. These are simultaneous linear equations on the original tagged tensor coordinates. Admissible arrays may use arbitrary witnesses so long as their visible raw array satisfies these equations. We do not assume they are sums of decomposable legal arrays. For two displayed covectors \(l,m\) the marked mixed reading is the actual contraction \((l\otimes m)A\). When that lies in \(T_h\), normalizing the top digit means using \(T_h\simeq\mathbf F_p\) by division by \(p^{h-1}\); it is not multiplication of two top-digit ideals in \(R\).

## The dyadic obstruction

Put \(x=f_0,\ x'=f_1,\ u=f_{144},\ u'=f_{145},\ s=f_{372},\ t=f_{374}\). The first pairs are the original probe pairs on receiver 0 and receiver 3. The four named probe covectors have paid scale 2, and \(s,t\) have scale 1. Removing only actually paid unit columns from the literal E row gives
\[
             -x+s-2t=0\quad (i=372),\qquad -x-2t=0\quad (i=373).
\]
There are no other constraints on \(x,x',s,t\) in these two restrictions except the paid \(2x,2x'\) and, at \(i=373\), \(s\). The second factor prescribes \(2u=2u'=0\). Its active row H has zero coefficients on \(u,u'\), and all other paid covectors vanish on \(\eta_{144},\eta_{145}\). These statements are on the full frame. Setting the other coordinates to zero gives valid lower-bound witnesses; the upper bounds use the full equations.

At \(p=2\), the individual probe images for each input are exactly \(T_h^2\) for both prefixes when \(h\ge2\). On E, before the payment take \(s=x,t=0\) for arbitrary \(x\in T_h\), and afterwards choose \(t\) with \(-2t=x\); \(x'\in T_h\) is free in either case. On H, \(u,u'\) independently run over \(T_h\).

For the joint predicate, read the \(2\) by \(2\) matrix with row covectors \(x,x'\) and column covectors \(u,u'\). Before the payment its image is the full \(T_h^{2\times2}\). The possible columns on the E side are witnessed by \(\eta_0+\eta_{372}\) and \(\eta_1\) multiplied by a top digit, paired with either \(\eta_{144}\) or \(\eta_{145}\). Conversely the paid equations force every entry into \(T_h\). After the payment the first mixed row on **every** admissible array is
\[
       (x\otimes(u,u'))A=-2(t\otimes(u,u'))A=(0,0).
\]
The first equality uses the E row on its entire tensor leg; the second uses the two H rows on the other leg. The second mixed row is still exactly \(T_h^2\), as witnessed by the top digit times \(\eta_1\otimes\eta_j\) for \(j=144,145\). Moreover the hidden tail read \((t\otimes(u,u'))A\) still has image \(T_h^2\), using top digits times \(\eta_{374}\otimes\eta_j\); it is the doubling in the named E output, not failure to obtain an array, that kills the first observed row. For \(h\ge2\) exactly two normalized mixed digits disappear and neither marginal changes. At \(h=1\) the late individual \(x\) already vanishes, so this is not a hidden loss relative to equal marginals.

There is a sharp changed-clock control. In the late predicate soften just the H row \(2u\) to clock \(k\), for \(1\le k\le h\); every other row, including \(2u'\), keeps full clock \(h\). For \(h\ge2\), the mixed value \(b=(t\otimes u)A\) is killed by 4 and lies in \(2^{k-1}R\). Its exact image is therefore
\[
     2^{\max(h-2,k-1)}R;
\]
the lower inclusion uses \(b(-2\eta_0+\eta_{374})\otimes\eta_{144}\) for each such \(b\). Consequently \((x\otimes u)A=-2b\) has exact image \(T_h\) if \(k\le h-1\), and zero if \(k=h\). This weakens a literal named H clock and enlarges its marginal. Even then multiplying the relaxed output by \(2^{h-k}\) to put its marginal back in \(T_h\) restores zero in the named mixed entry. This is a hostile control, not a repair of the unchanged comparison.

## Prime-seven control

Take the actual named stable reads \(y=f_{302},z=f_{303}\) on both tags. Both E prefixes include \(7y\) and \(7z\); E itself ignores these two reads. In the H factor the only surviving H tail after its paid unit columns is
\[
                   7W,\qquad W=\alpha y+\beta z,
          \qquad \gcd(\alpha,\beta)=1,\quad \beta\equiv145\pmod{343}.
\]
The proof uses the actual signed directions of the old return in CHAIN45, not a new return or the separately repaired integral unit. The joint named \(y,z\) mixed image at either E prefix is all \(T_h^{2\times2}\), witnessed by arbitrary top digits on the four arrays \(\eta_j\otimes\eta_l\) for \(j,l\in\{302,303\}\); the E paid rows give the upper inclusion. For \(h\ge2\) the image spanned by individually solved elementary witnesses is only the matrices whose divided top-digit rows annihilate \((\bar\alpha,\bar\beta)\) in \(\mathbf F_7\): the H marginal satisfies \(W\in T_h\) and hence \(W\equiv0\bmod7\), while the E readings lie in \(T_h^2\). Conversely the H vectors in the true primitive line of coordinates \((\beta,-\alpha)\) produce every such row. At \(h=1\) the elementary image is already the whole matrix space. This control distinguishes full row/column solving from elementary product generation even at 7. It does not restore the lost early named mixed dyadic readings. At other primes the relevant paid 2 and 7 scales are units.

## Consequence and replay

Any asymmetric recognizer demanding that these exact native product equations commute with taking the two *named normalized probe images* would have to reproduce all four mixed digits at either E prefix. It cannot: the literal full product predicate itself allows only two after the payment. The obstruction is invariant under any transported coordinates preserving the given ordered covectors and named read maps, and survives adding hidden witnesses that project to this same predicate. No such restriction is asserted for a different product on the source score objects. In particular Alpöge's product of disjoint score supports does not by itself promise this native finite projection compatibility. The e127 rational quotient can forget the dyadic directions, so the scalar comparison alone does not distinguish these proposals. We choose neither e127 source price and establish no global determinant degree.

Run [the replay](check-asymmetric-native-input-product.js) with the original CUT46, CHAIN45, ROBUST42 and routing41 checkers, followed by the pinned native intrinsic-comparison directory. Their blob IDs in that order are 31c58488d74c56b5d96fe96aceccf2cdf3877757, 79fe6dd44bd95446fdd2ab689bd83a3f70f4c369, 0dd8ba279b30ea019bf526e14f6d821315482851 and 4005dc3175af88dd566d20477c1164f832d1f42c. The native stock is from c0f393b98f966e9a48aa042d21852684ad008264, as checked by the original scripts. The extraction hook verifies the two actual literal paid remainders, all six named detector duals and the immutable e127 digest. Independent exact modular elimination then checks 762 finite assertions, including every changed H clock through depth 12 and the 7-adic images through depth 12. The all-depth assertions follow from the contractions and explicit witnesses above, not from extrapolation of finite tests.
