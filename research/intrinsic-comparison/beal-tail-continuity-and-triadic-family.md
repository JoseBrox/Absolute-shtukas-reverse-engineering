# Finite-precision continuity of sparse conductor ideals and an actual triadic weighted family

Uses [the sparse-tail classification](beal-sparse-tail-conormal-limit.md), [the exact finite row/conductor criterion](beal-weighted-row-receiver-kernel.md), and the [pinned Beal source, rational \(D\) fibre and six flags, d8a83e95 lines 724–829](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L724-L829), its [slot profiles](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1155-L1217), and the [CP216 physical marks](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/33f7e1b9490a9b7a0e16cdb7a03aa44124da72ee/research/intrinsic-comparison/beal-native-monic-witt-core.md#L51-L59).

## 1. Two topologies give different answers

Use the Cantor topology on tails \(H\subset\mathbf Z_{\ge1}\) (a neighborhood fixes a finite prefix). In the actual lower order-two receiver \(B_0=A_{\inf}/(\xi_0^2)\), write
\[
  I_H=\bigcap_N F_{H,N}B_0,\qquad
  \gamma_H=\sum_{i\in H}p^{-i},\qquad S_N=\sum_{i\in H,\,i\le N}p^{-1/p^i}.
\]
All \(I_H\) contain \(p^2 B_0\) by the uniform conormal calculation. For precision \(h\ge1\) set \(I_H^{[h]}=(I_H+p^hB_0)/p^hB_0\). There are two reasonable topologies on the outputs:

* If a finite collection of **specified marked classes** in \(B_0/p^h\) is read by its membership bits, the map \(H\mapsto I_H^{[h]}\) has the pointwise (product) topology.
* If the **entire** submodule at that precision must remain identical in one neighborhood, give the submodule set the discrete topology. Finite precision does not make the entire residue module finite: the actual residue field and the lower valuation coordinates are those of \(\mathbf C_p\).

For every \(h\ge1\), the points of continuity in the pointwise topology are **exactly the aperiodic tails and the cofinite tails**. At the others some specified marked input has a discontinuous answer. For the discrete whole-submodule topology the map is **nowhere continuous** at any \(h\ge1\). These classifications concern the actual lower receiver; a chosen finite monic truncation is a smaller set of tests.

### Proof at \(h\ge2\): precise boundary of a marked test

At these precisions membership is the same as membership of any lift \(w=[w_0]+\xi_0 w_1\) in \(I_H\). For any fixed \(w\) the admissible tails are closed: failure has an exact finite-prefix witness, since \(I_H\) is the intersection of the finite prefix ideals. Write \(\nu=v(w_0)\), and let \(\eta\) be the value of the corrected conormal \(w_1+w_0 z_H\) for an eventually periodic tail, or of \(w_1+w_0 S_N\) for an eligible large cutoff in the aperiodic case. Once \(\nu>\gamma_H\) the distinction \(\eta>\gamma_H\) versus \(\eta=\gamma_H\) is independent of every sufficiently late cutoff, because the subsequent corrections have value \(>\gamma_H\).

If \(w\) is admitted and both \(\nu>\gamma_H\) and \(\eta>\gamma_H\), membership holds on a finite cylinder: take \(N\) so large that the possible increase of total tail mass \(p^{-N}/(p-1)\) fits strictly within both margins, and every possible subsequent conormal term of value at least \(\nu-p^{-(N+1)}\) stays strictly above the chosen mass bound. For a fixed finite set of marked inputs, the maximum of their resulting cutoffs suffices where each of their membership tests is continuous. If \(H\) is cofinite, choose the fixed prefix beyond all omissions. Every tail sharing that prefix is a subset of \(H\), so its ideal contains \(I_H\), and every currently true test stays true. In contrast, if \(H\) has infinitely many omissions and a currently admitted input has \(\nu=\gamma_H\), arbitrarily late additions increase the cutoff and reject it. If \(\nu>\gamma_H\) but \(\eta=\gamma_H\), adding a sufficiently late omitted index \(j\) leaves the corrected conormal value equal to \(\gamma_H\) (the added term has value \(\nu-p^{-j}>\gamma_H\), and the earlier truncation already determines that value). The raised mass then rejects it. This includes \(w_0=0\) with finite boundary coefficient.

For an aperiodic tail \(\gamma_H\) is irrational, whereas the two finite values tested are rational; equality is impossible. At a periodic noncofinite tail choose \(w_0\) of valuation exactly \(\gamma_H\) and \(w_1=-w_0z_H\) using its algebraic shift. This is integral: the first term of \(z_H\) has absolute valuation cost at most the sum \(\gamma_H\) (for the empty tail take \(z_H=0\)). It gives the required boundary witness. This proves sharpness at every point, not just at a pair of specially chosen tails.

### Precision one is exactly the value cutoff

Let \(\bar\theta:B_0/p B_0\to\mathcal O_{\mathbf C_p}/p\) be the value map. Then
\[
        I_H^{[1]}=\bar\theta^{-1}
                  \bigl(\{a\in\mathcal O_{\mathbf C_p}:v(a)\ge\gamma_H\}
                         \bmod p\bigr).
\tag{1}
\]
The value projection of \(I_H\) is exactly this cutoff before reduction too, since every admissible value has an integral corrected conormal lift by the sparse-tail formula. The nontrivial point in (1) is that **all** conormal directions become inherited mod \(p\). Choose a single shift \(z^\star_H\) valid in the sparse-tail test for every value of valuation at least 1: take the exact periodic shift, or truncate sufficiently late in the aperiodic case, where \(\gamma_H<1\). This is possible uniformly on those values since their gap is at least \(1-\gamma_H\). Also \(v(z^\star_H)\ge -1/p\). For any \(q\in\mathcal O_{\mathbf C_p}\), the element
\[
 [p q]-\xi_0\,p q z^\star_H\in I_H,\qquad
 [p q]=\langle p\rangle[q],
\]
differs from \(p[q]\) by \(-\xi_0 q(1+p z^\star_H)\). The scalar \(1+p z^\star_H\) is a unit. Thus every conormal class is in \(I_H+pB_0\), proving (1). Membership at precision one is therefore just the inequality \(\nu\ge\gamma_H\) for a nonzero value class (which has well-defined value \(<1\)); a zero value class is always admitted. The same continuity classification follows, with the boundary witness at a rational noncofinite cutoff having value \(\gamma_H<1\).

Any cylinder permits changing some later digit to change \(\gamma_H\), and \(\theta(I_H)\bmod p\) distinguishes every distinct real cutoff in \([0,1]\) using the dense rational value group. Thus no cylinder has constant whole submodule, even at precision one. For \(p>2\), the binary tail digits determine \(\gamma_H\) injectively. At \(p=2\), the usual binary expansion twins have the same precision-one ideal. **Precision two is injective on the entire tail index space**, and sharp at 2: if \(H,H'\) have the same binary value and disagree first at \(k\), they are the finite versus eventually full binary expansions; their algebraic shifts differ by a number of value exactly \(-2^{-k}\) by finite-prefix approximation. At the common boundary value, the two conormal conditions are then different. For an explicit native example take \(H=\{1\}\) and \(H'=\{2,3,\ldots\}\), both with cutoff \(1/2\), and
\[
                           w=[\sqrt 2]-\xi_0.
\]
For \(H\) its shift is \(1/\sqrt2\); for \(H'\) the shift solves \(z^2-z=1/\sqrt2\) and has value \(-1/4\). Thus \(w\in I_H\), \(w\notin I_{H'}\), although the whole precision-one ideals agree. In the actual fixed dyadic weighted family this reads the lower column \(w g_0\), supported at 0. Tensor with any one labeled primitive graph edge to obtain the same literal marked-column witness on the physical chart. The coherent dyadic anchor from the preceding proof fixes these labels, so the discontinuity is not from reselecting a basis after the cut. In particular there is no uniform cylinder size for deciding all marked columns at once.

## 2. A new actual \(p=3\) source family, including a nonprimitive lower case

For any integer \(k\ge2\), take the primitive rational \(D\) sum
\[
                (A,B,C)=(-2,\,3^{2k+1},\,-(3^{2k+1}+2)).
\]
It meets the source size condition. Put \(\rho=\zeta-\zeta^2\), \(\rho^2=-3\), and solve \((B+2)v^2+1=0\) in \(\mathbf Z_3\) with \(v\equiv1\bmod3\), by the unit derivative. In the **ramified** quadratic field \(\mathbf Q_3(\rho)\), \(q=3^k v\rho\) has the exact square \(-B/C\). Solve the scalar equation
\[
       d^3-d=3^{k-1}v(1-9d^2),\qquad d\equiv0\bmod3
\]
by Hensel at 0. The derivative is a unit, and \(v_3(d)=k-1\). Define \(U=(1-d\rho)/(1+d\rho)\). Direct expansion gives
\[
       (U^3-1)/(U^3+1)=\rho\,\frac{3(d^3-d)}{1-9d^2}=q.
\]
Thus this is an **actual** point on the source cover, not an arbitrary local flag slope. For the allowed short flag at \(U=1\), the composed chart gives
\[
   s=\frac{1-U}{\zeta-\zeta^2U}=\frac{2d}{1-d}\in\mathbf Q_3,
                       \qquad v_3(s)=c=k-1.
\]
All its slotwise algebraic lifts are the same rational \(3\)-adic scalar \(s=3^c u\), \(u\in\mathbf Z_3^\times\). The ramified parameter \(\rho\) need not be put into the monic integral coefficient ring. This algebraic proof in the source fibre does not substitute a rational scalar for its actual slope.

Use the actual \(D\) two-slot orders \((2,1)\) at base frequency \(3/2\), weight \(w=2/3\), so \(\tau=1/2\) and \(a=T^2=X^3\). Take the shared monic \(R=\mathbf Z_3[X]/(f_0^2 f_1)\) with \(f_0=X^3-3,\ f_1=X-3\); the link is \(Q=\mathbf Z_3/9\) since \(f_0(3)=24\) of valuation one. The two-column normalized actual row is \((a,s)\).

* For \(c=2\) the lower primitive line is \((-3u+u f_0,1)\) and the upper is \((1,-3/u)\). Their linking wedge is a unit mod 3; both deletion directions attain the full defect \(\mathbf Z_3/9\).
* For \(c\ge3\), the lower ratio \(s/a=3^{c-1}u-3^{c-2}u f_0\) reduces to zero in \(Q\); the upper ratio \(s/a=3^{c-3}u\). Both primitive lines use these ratios. Thus the exact defects at \(c=3,4,\ge5\) are \(\mathbf Z_3/9,\mathbf Z_3/3,0\), respectively.
* At \(c=1\), the lower kernel is **not** a primitive line over its order-two lattice. Write \(y=-(1+f_0/3)x/u\): integrality is precisely \(x\in(3,f_0)\), since the annihilator of \(f_0\) in the lower jet is \((f_0)\) and the lower zeroth valuation ring is finite free over \(\mathbf Z_3\). The kernel generators with \(x=3,f_0\) reduce in \(Q^2\) to \((3,0)\), \((6,-6/u)\), spanning \(3Q^2\). The upper primitive line reduces to \(Q(1,0)\). Hence the exact excess is \(\mathbf Z_3/3\) in either direction, directly from the conductor intersection formula, with no illegitimate primitive division at the lower site.

Since both local ratio/kernel arguments use the actual value and integral conormal lattices, the same linking calculation detects the excess in the full actual Witt order; the stated finite lengths are on the monic models, not lengths of \(\mathcal O_{\mathbf C_3}\) as a \(\mathbf Z_3\)-module. Tensoring with the six CP216 graph maps produces 16 copies, or 15 after literal deletion of one physical cell. Here 2 is a unit, so there is no dyadic graph contribution masked by this row effect.

Finally fix \(k=3\), so \(c=2\), and keep \(a=T^2=\langle3\rangle\) and the same exact \(b=s=9u\). As a further test family allow any finite set of high order-one slots in the actual Witt quotients with the lower jet. The high ratios have values \(3^i-2\ge i\), exceeding their high-only isolated conductor orders, so glue coherently. The lower ratio lies in the ideal \((3,f_0)\), nilpotent in each lower/high link, while the high coefficient stays integral; the primitive linking wedge is a unit. Thus the same coherent two-branch split and sparse ideals apply at \(3\), with exact uniform defect depth two. The constant \(b\) gives a coherent anchor of depth two, hence depth three suffices for an isomorphism of coherent kernel diagrams under raw perturbation, and depth four for the marked residues mod \(9\) to agree in fixed coordinates. Depth two does **not** suffice for the isomorphism class: the same actual source pair with \(k\ge6\) gives a zero defect, yet the entire raw matrix is the same modulo \(9\) and the weight is unchanged. The infinity of high slots is an explicit test extension, **not** an extension of the paper's actual two-slot triadic gain profile. No claims are made about the unresolved all-prime arithmetic geometry.

[Exact checker](../../computations/check_beal_tail_continuity_and_triadic_family.py).
