# The exact bounded-lattice splitting test for a primitive chain

This is an ordinary finite-free DVR criterion for the [bounded intermediate lattice question](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a0cdd64143e67518d16b73dc4170e435407cb495/mailbox/replies/AP-007-34x8e-rees.md). It tests the actual primitive chain and actual modified lattice, not just their ranks or independent Smith factors.

Let \(\Lambda\) be finite free over a DVR \(R\) with uniformizer \(\pi\), let \(0=S_0\subseteq\cdots\subseteq S_\ell=\Lambda\) be a chain of primitive sublattices, and let \(\pi^h\Lambda\subseteq L\subseteq\Lambda\). Set \(F_k=\pi^{-k}L\cap\Lambda\), \(0\le k\le h\), and write a bar for the image in \(\Lambda/\pi\Lambda\). Then the following are equivalent:

1. One \(R\)-basis of the **original** \(\Lambda\) is adapted to every \(S_i\) and makes \(L\) diagonal with its actual Smith exponents.
2. At every \(i,k\), \(\overline{S_i\cap F_k}=\overline{S_i}\cap\overline{F_k}\).
3. At every \(i\) and \(1\le d\le h\), \(S_i\cap(L+\pi^d\Lambda)=(S_i\cap L)+\pi^dS_i\). Equivalently, the image of the true intersection at depth \(d\) agrees with the intersection of the actual cap images at that depth.
4. For every \(i\), the elementary-exponent multiset of \(\Lambda/L\) is the union of those of \(S_i/(S_i\cap L)\) and \((\Lambda/S_i)/q_i(L)\), where \(q_i\) is projection, with zero exponents supplied up to the correct ranks.

A common diagonal basis implies both finite identities. For the converse from (2), a basis of the residue space splits the two increasing residue flags \(\bar S_i,\bar F_k\). Construct it from complements of immediate predecessor sums in their intersections. Lift each vector at its first pair \((i,k)\) into \(S_i\cap F_k\) using (2). The lifts form an \(R\)-basis. At each \(i\), the indicated lifts generate \(S_i\) by Nakayama because \(S_i\) is primitive. Their weighted lattice \(\bigoplus_j\pi^{k_j}Rv_j\) is contained in \(L\). The dimensions of \(\bar F_k\), computed by an ordinary Smith form of \(L\) alone, show that these first \(k_j\)'s are precisely the elementary exponents of \(L\). Equal colength upgrades the containment to equality.

To deduce (2) from (3), take \(s\in S_i,\ x\in F_k\) with the same residue. Then \(\pi^k s\in S_i\cap(L+\pi^{k+1}\Lambda)\). Write it as \(l+\pi^{k+1}u\), \(l\in S_i\cap L,\ u\in S_i\), and obtain \(s-\pi u\in S_i\cap F_k\) with the required residue. At \(k=h\) the condition is automatic. Finally take the exact torsion sequence \(A\to B\to C\) of the three quotient modules in (4), with \(A\) injected into \(B\). For each \(d\) the defect of cap lengths is
\[
 \ell(A/\pi^d A)+\ell(C/\pi^d C)-\ell(B/\pi^d B)
                   =\ell((A\cap\pi^d B)/\pi^d A).
\]
Its vanishing is exactly (3) and determines the exponent multiset through the usual truncated Smith lengths. Thus individually adapted pairs \((S_i,L)\) combine into one adapted basis for the whole chain. This is not a criterion for several unrelated bounded intermediate lattices at once.

## Smallest failure, on actual old columns

At \(h=1\) every relevant \(F_k\) is a full inverse image of a residue subspace or all of \(\Lambda\), so the condition is automatic. The [original CP397 adapted-lattice fixture](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f486ade0c8b8cd2d0c106593236768f6392cc5c2/research/intrinsic-comparison/cp397-factorial-adapted-lattice-defect.md) has old named columns \(U,V\), an actual integral left inverse on this small plane, and the lattice
\[
 L=R(U+\pi^m V)+\pi^h RV,\qquad S=RU,\quad 0<m<h .
\]
Here \(L\cap S=\pi^{h-m}S\) and \(q_S(L)=\pi^m(\Lambda/S)\), whereas \(\Lambda/L\) has exponents \(0,h\). Thus the cap defect is exactly
\[
          \min(d,h-m)+\min(d,m)-\min(d,h).
\]
Already at \(h=2,m=1,d=1\), the cap intersection has a line that the true intersection loses entirely on reduction, despite the separate Smith list and residue of \(L\) agreeing with the diagonal positive control \(RU+\pi^h RV\).

This small coefficient-module obstruction survives on a literal proper/proper product in the existing Gaussian source: take genuinely disjoint half-cuts \(X,Y\), source factors \(X^{\oplus2}\) and \(Y\), and apply the same fixed coefficient matrices on the two-coordinate product. The [coefficient-cell length identity](print/one-arithmetic-determinant-over-all-number-fields.tex) computes each of these actual cap lengths as the ordinary coefficient length times \(r_Xr_Y=1/4\). Intersections here are checked by actual inclusion, sum and length, not by freely commuting reduction. The false depth-one line consequently has length \(1/4\), not zero. This uses the named coefficient plane on a literal proper cell, not a simultaneous basis of an arbitrary continuous-rank Gaussian object.

## Proper-factor restriction and convolution are different assertions

When both ordinary factors have common adapted bases, restriction to two selected proper chain steps selects the actual rectangle of basis coordinates. Then it commutes with the sums made from that same diagonal list and with its capped reductions. For the tensor **image** the integer exponents add; a literal cylinder intersection instead takes their maximum. For extra real birth weights \(a,b\), convolution over all splits \(s+s'=t\) gives the exponent \(\lceil t-a-b\rceil\): the sum of two ceilings is at least this, and equality is obtained for that word by taking \(s=a\). The elementary period identity \(\int_0^1(\lceil t\rceil-\lceil t-c\rceil)\,dt=c\) is therefore valid on this actual diagonal rectangle with the stated relative baselines.

The [product of arbitrary integral modifications](the-product-of-arbitrary-integral-modifications.md) already transports separate *tower* restrictions on its stated disjoint-support geometry: restrict first using one primitive cylinder, then using the other, taking tower meets before reduction. That fact alone does not move an outside meet across a sum of incomparable shifted product terms. The [actual Rees map and degree change](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Foundations/Place/Pairing.lean#L213-L249) also retain the actual image separately from its primitive saturation. The finite common-basis criterion should be applied only to actual finite-free DVR charts or finite approximants shown to have those hypotheses. It is not a proof of the continuous period pairing, the claimed ramification limit, or the absence of rounding losses on the general source.

Two independent proof checks. No Lean compilation.
