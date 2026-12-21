# A single series test determines a graded Hopf marking

The [initial algebra construction](marked-probe-algebra.md) obtains an integral lattice from the forward image of \(H_*(t)=(1-t)^{-1}\). One check can now be removed: **on a graded series Hopf overlap, a marking is determined by this one image**, even over rings with torsion or nilpotents. There is no further comparison on arbitrary test series to perform once the probe image agrees. This does not construct the overlap or obtain the forward marking from an external geometry.

## Integral detection

Let \(S\) be any commutative base ring. Use the series group of formal series \(1+\sum_{d\ge1}h_dt^d\) under multiplication, with weight \(d\) on \(h_d\). Let \(F,G\) be graded group homomorphisms of this functor (equivalently graded homomorphisms on its coordinate Hopf algebra, in the opposite direction). They can also be compared between the same semilinear pullback and target, after viewing the two fiber functors over their common base. If \(F(H_*)=G(H_*)\), the following proves \(F=G\).

1. By grading and base change the maps agree on \((1-xt)^{-1}\) over \(S[x]\): the weight-\(d\) output scales by \(x^d\). By the group law they agree on \(\prod_{i=1}^N(1-x_it)^{-1}\) over \(S[x_1,\ldots,x_N]\).
2. In output weight \(D\), take \(N\ge D\). Under this substitution the elementary coordinates \(e_j\), defined by \(H(-t)^{-1}=1+\sum_{j\ge1}e_jt^j\), become the elementary symmetric polynomials. They are integral polynomial coordinates, because coefficient inversion gives a triangular change with unit diagonal up to sign. In lexicographic order their leading monomials are \(x_1\cdots x_j\), with coefficient \(1\). Distinct monomials \(\prod_j e_j^{a_j}\) of weight \(D\) give distinct leading monomials with exponent vector \((\sum_{j\ge i}a_j)_i\). Thus a nonzero linear combination cannot vanish, even if its coefficients are zero divisors: take the greatest leading monomial with nonzero coefficient. Weight-\(D\) evaluation is injective.

For several labels use disjoint variable sets and one probe tuple per label, placing \(H_*\) in that slot and \(1\) elsewhere. Keep every output slot in these probe comparisons. The same proof imposes no label-preservation hypothesis. On profinite tests, apply the argument to the local coefficient rings and use its compatibility with restriction. This proof uses finite weight only and does not require rational ghosts.

## Consequences for the candidate lattice

Let \(Q=B_n(H_*)^{-1}\) be a polynomial with constant coefficient \(1\) and degree at most the prescribed rank \(n\). For \(C=S[z]/(z^nQ(1/z))\), the independently defined norm marking on the series group sends \(H_*\) to \(Q^{-1}\): multiplication by \(z\) has this characteristic polynomial, so \(\operatorname{Nm}(1-zt)=Q(t)\). Both maps are graded group homomorphisms. The detection theorem proves that the forward marking is the norm marking on all series, with no extra assumption about its values beyond the probe. For dilation it suffices to verify \(D_n(H_*)=(1-\tau t)^{-1}\), where \(\tau\) is the coefficient of \(t\) in \(B_n(H_*)\), equivalently the trace of \(z\). Detection then supplies the full dilation identity as well.

This reduces the conditional overlap test to the graded group structure, its named probes, the forward polynomial condition and the dilation probe. It does not prove that the proposed object supplies those structures independently of the original Witt presentation.

## Why the integral test matters

Over \(\mathbb F_p\), the map \(H\mapsto H^p\) and the constant homomorphism \(H\mapsto1\) induce the same maps on every ghost: the primitive multiplier of the first is \(p=0\). Nevertheless their probe images differ in degree \(p\), where \(H_*^p=(1-t^p)^{-1}\). Thus agreement on ghosts would not prove the recognition statement after arbitrary base change. The integral alphabet argument proves it in exactly those fibers too.

The [exact replay](check-integral-probe-detection.js) checks the leading-monomial certificate on finite polynomial weights over rings with zero divisors, and checks the characteristic-\(p\) examples directly on series.
