# Fixed group tables have the tree trace exponent

**Result (outstanding, scoped).** The binary multiplication tensor of any fixed finite group has trace exponent exactly \(1/2\) at every fixed precision \(c\ge2\) in the [three-site plane test](a-trilinear-test-for-the-modular-plane.md). All slices of every power are used. The upper bound is exact modulo the standard \(q^3\) and does not use a modular plane. Thus finite-group multiplication tables cannot supply a supercritical witness, even though a general binary tensor remains a candidate.

## A trace sum that represents all slices

Let \(|G|=N\ge2\) and \(T(g,h,k)=\mathbf1_{ghk=1}\). Inversion on the third label converts this to the multiplication table. For \(G^n\) put \(M=N^n\), and take \(q=N^{cn}\). Choose a fixed number field \(L\) splitting \(G\). For each irreducible representation \(\rho\) of dimension \(d_\rho\), a \(G\)-invariant integral lattice is obtained by finitely summing the translates of an \(\mathcal O_L\)-lattice. This projective module is free after localizing at all primes over \(N\): choose residue bases simultaneously by the Chinese remainder theorem and apply Nakayama at each maximal ideal. In these bases the finitely many matrices lie in \(\mathcal O_L[1/u]\) for a fixed integer \(u\) coprime to \(N\). The same statement for \(G^n\) follows by tensor products, with no new denominator primes.

The regular-character identity gives the integral equality in \(L\)
\[
 M(T^n)_{g,h,k}
    =\sum_{\rho\in\operatorname{Irr}(G^n)}
              d_\rho\,\operatorname{tr}(\rho(g)\rho(h)\rho(k)).
\]
Group these irreducibles by the counts of the original irreducibles at the \(n\) positions. Each type has \(m\) representations of a common dimension \(d\), and the number of types is polynomial in \(n\). The sum of \(m d^2\) over the types is \(M\).

## Packing the trace sum without paying linearly for its terms

By [Behrend's progression-free-set theorem](https://doi.org/10.1073/pnas.32.12.331), there is a progression-free set \(B\subset\{1,\ldots,L_0\}\) of size \(L_0\exp(-O(\sqrt{\log L_0}))\); it gives \(L_0|B|\) triples
\[
  (a,a+b,a+2b),\qquad 1\le a\le L_0,\ \ b\in B .
\]
Use the three associated ordered edges as the matrix units of that label in the three trace families. Any nonzero mixed trace forces \(b_1+b_2=2b_3\) by following the three meeting vertices. Hence all \(b\)'s agree; the three \(a\)'s then agree as well. Conversely an equal label has trace one. All vertex labels are at most \(3L_0\); this is an integer construction with no reduction or cancellations. No spectral geometry is used in this step.

Choose enough labels for \(m\) and tensor the labelled matrix units with the corresponding \(d\times d\) representation matrices. Put the coefficient \(d\) at one family. Their sums at a site then give a single trace equal to the sum over that type, in dimension \(d\sqrt m\exp(O(\sqrt{\log(m+1)}))\). Concatenate types by block diagonal sum. Since
\[
   \sum_{\mathrm{types}}d\sqrt m
      \le \sqrt{\#\mathrm{types}}\sqrt{\sum_{\mathrm{types}}md^2}
      =\sqrt{\#\mathrm{types}}\sqrt M ,
\]
the full dimension is at most \(\sqrt M\,e^{O(\sqrt n)}\operatorname{poly}(n)\).

Expand the three entire matrix families in a fixed integral basis of \(\mathcal O_L\); coefficients are in \(\mathbb Z[1/u]\). Use a \(\mathbb Z\)-linear projection \(\pi:\mathcal O_L\to\mathbb Z\) fixing \(1\), extended to \(\mathbb Z[1/u]\)-scalars. Such a projection exists because \(1\) is primitive. Projecting the trace product yields a sum of at most \([L:\mathbb Q]^3\) ordinary rational-coefficient traces, with coefficients \(\pi(\omega_i\omega_j\omega_\ell)\) absorbed at one site. Combine these by block diagonal sum, multiply one family by the integer \(q^2/M\), and reduce modulo \(q^3\), where \(u\) is invertible. This gives exactly \(q^2T^n\). The bound even holds for the exact upper construction at integer \(c\ge1\).

## The matching lower exponent is an exact fixed-precision check

Freeze the middle element at the group identity and index the third leg by the inverse of the first. The resulting target is \(q^2 I_M\). In any dimension-\(D\) witness, lift the integral entries of the matrices from the finite ring and let \(P\) be the matrix of the resulting pair traces. Factoring through the \(D^2\) entries gives \(\operatorname{rank}_{\mathbb Q}P\le D^2\). Thus
\[
 q^2 I_M-E=P+q^3 Z,\qquad |E_{ij}|\le q ,
\]
with integral \(Z\). For \(q\ge M^2\), the left side is invertible, since \(\|E\|_2\le Mq<q^2\), and the absolute determinant is at most
\[
 (q^2+Mq)^M\le e\,q^{2M}.
\]
In the column expansion on the right, terms with more than \(D^2\) columns from \(P\) vanish. The nonzero determinant is thus divisible by \(q^{3(M-D^2)_+}\), giving
\[
 D^2\ge M/3-1/(3\log q).
\]
Together the two bounds give the stated exponent at each fixed \(c\), without passing to a limit of precisions first.

## Scope for other algebra tables

More generally, for a fixed \(N\)-dimensional semisimple rational algebra, split it over a fixed number field into matrix algebras. A coefficient functional on each matrix block is a trace pairing with a fixed matrix, so a multiplication tensor is still a sum of triple traces. Clear the three fixed coordinate families with one common integer \(\delta\), making the denominator in the \(n\)th power divide \(\delta^{3n}\). Choose the allowed moduli \(q_c(n)=(N\delta)^{cn}\) for \(c\ge2\); then \(q^2/\delta^{3n}\) is integral. Use the same type packing and integral-basis projection. This proves an exact allowed-modulus upper bound \(\sqrt M\,e^{O(\sqrt n)}\operatorname{poly}(n)\), \(M=N^n\), including for rational multiplication coefficients after clearing. If the tensor is binary, the per-tensor modulus-family formula of the [three-site test](a-trilinear-test-for-the-modular-plane.md#2-a-formula-for-each-array) transfers the upper exponent to the standard moduli. Nothing here gives a lower exponent for an arbitrary rational tensor or diagonalizes a general nonsemisimple multiplication law.

The [finite checks](group-tables-at-the-tree-trace-exponent.js) verify integer matching and a nonabelian \(S_3\) character test through two powers. They check the constructions, not the asymptotic progression-free-set estimate.
