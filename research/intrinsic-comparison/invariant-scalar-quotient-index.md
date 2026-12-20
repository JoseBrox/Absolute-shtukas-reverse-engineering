# The arithmetic index on an invariant scalar subquotient

**Scope.** The added operators and ordered price are those of [AP-006.4b](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e952559287c417cce4b08df6d74ba781092ae227/research/intrinsic-comparison/permutation-arrows-and-arithmetic-volume.md#5-the-free-isogeny-formula). This consequence is about actual old invariant subquotients and their arithmetic defects. It is not a determinant degree for arbitrary marked metrics or a generic invariance claim for nonprimitive lattices.

## 1. Sufficient endpoint hypothesis

Fix a finite subgroup \(K\le\Gamma\) and a square \(F\in M_m(\mathbf Z K)\) invertible in \(M_m(\mathbf Q K)\), with \(FD=DF=dI\) for integral group-ring \(D\) and \(d>0\). A square matrix over a finite group algebra that is already known to be rationally invertible is enough here; no claim is needed about other inverse domains. Let \(A\subseteq B\) be old scalar closed subobjects separately invariant as actual integral subobjects under each \(W_k\). To apply the regular-block calculation to an endpoint \(X=A\) or \(B\) not already an elementary primitive mark, assume that for every fixed \(p,n\) the *raw* old reductions of \(k_jX\) converge in distance to those of \(X\) for every \(k\in K\). Actual primitive lifts of invariant elementary cuts satisfy this by the cut estimate; ordinary scalar images such as \(3X\) also do by continuity. Merely having equal generic subobjects does not by itself specify convergence of nonprimitive reductions.

With \(d_\nu\) the nonzero integer Smith entries on the finite regular block, the exact capped endpoint index is
\[
  w_{p,n}(X_n^m)-w_{p,n}(F X_n^m)
    =|K|^{-1}\sum_\nu\bigl[w_{p,n}(X_n)-w_{p,n}(d_\nu X_n)\bigr].
\]
Indeed on the ultrafilter member embedding the finite multiplication table of \(K\), split into the orbits $uK$ for right multiplication. Replace every carried \(ukX_n\) by \(uX_n\); the normalized discrepancy is bounded by the largest of the finitely many raw \(k\)-errors times the fixed occurrence count, and tends to zero. On each constant block integer Smith row and column transformations preserve those repeated subgroups. This formula does not say \(X_n\) is a free \(R_n\)-module. Letting \(n\) tend to infinity gives each local endpoint index exactly:
\[
  \ell_p(X^m:F X^m)=R(X)\,|K|^{-1}\sum_\nu v_p(d_\nu).
\]
Here \(\ell_p(X:d_\nu X)=v_p(d_\nu)R(X)\) follows from central multiplication by \(p\) on the torsion-free endpoint and additivity, using \(R(X)=\ell_p(X:pX)\); prime-to-\(p\) factors are units. In particular summation over \(p\) gives \(R(X)\Delta(F)\), where
\[
   \Delta(F)=|K|^{-1}\log|\det F_{\mathrm{reg}(K)}|
           =\tfrac12\tau_m\log(FF^*).
\]
Restriction of the trace of \(\Gamma\) to \(K\) is exactly this normalized finite regular trace. Fixed denominators give finite support throughout.

## 2. Quotient correction and criterion

Let \(Z=B/A\) carry the descended matrix. In the actual sequence
\[
0\longrightarrow A^m\longrightarrow B^m\longrightarrow Z^m\longrightarrow0
\]
apply \(F\) vertically. It is injective on the two endpoint lattices since \(DF=dI\) and the ambient unit is torsion-free. Snake gives
\[
0\to\ker F_Z\to\operatorname{coker}F_A
 \to\operatorname{coker}F_B\to\operatorname{coker}F_Z\to0.
\]
At each \(p\), all these defects are finite; for instance \(Z[p^e]\) injects into \(A/p^eA\) by sending a representative \(b\) to \(p^eb\bmod p^e A\), since \(B\) is torsion-free, and \(Z/dZ\) is a quotient of \(B/dB\). Both kernel and cokernel are killed by \(d\). Thus
\[
 \sum_p\log p\,[\ell_p(\operatorname{coker}F_Z)-\ell_p(\ker F_Z)]
  =\bigl(R(B)-R(A)\bigr)\Delta(F).
\]
The proof in fact gives the corresponding prime-by-prime equality with the stage Smith valuation sum. Under these endpoint hypotheses, dropping the kernel correction gives the expected free-formula index **if and only if** \(F_Z\) is injective at all places. A sufficient condition is \(A\subseteq B\) pure at every prime, making \(Z\) torsion-free; merely stabilizing the generic quotient is insufficient. This criterion does not require the quotient to have an ordinary basis.

## 3. Two actual controls on the original marked P

Use the nonidentity controlled exchange \(W\) of \(j,k\) on \(i=1\), which fixes \(P=(i,j\text{ if }i=0)\) physically. Set \(F=2-W\), so \(D=2+W,d=3\); \(\Delta(F)=\log3/2\) by its regular Smith \((1,3)\).

1. Take \(B=P_{\ge0}\), \(A=P_{\ge1}\) in the centered scalar score for P. Both are actual invariant elementary primitive cuts and their inclusion is pure. Write \(a=R(B)-R(A)>0\); explicitly \(a=\Phi(1/\sqrt{3h/2})-\tfrac12\) with \(h=\log2\). The honest quotient \(B/A\) has price \(a\log3/2\), from a local index \(a/2\) only at \(p=3\). The cokernel is killed by 3. This is a descended arithmetic formula on a specific old scalar subquotient and does not assign a metric determinant.
2. Keep \(X=P_{\ge0}\), but take \(A=3X\subset B=X\), so \(Z=X/3X\). These old closed subobjects really are invariant, and \(3:X\to3X\) intertwines the maps. Under this endpoint identification the inclusion induces multiplication by 3 on their \(F\)-cokernels, which is zero. The same snake sequence gives both \(\ker F_Z\) and \(\operatorname{coker}F_Z\) of length \(R(X)/2=1/4\) at \(p=3\), zero elsewhere. The generic rank of \(Z\) is zero, but its **plain** cokernel price is \(\log3/4\), not zero. Its Euler-corrected price is zero as required. Thus quotients cannot simply inherit the free formula without the torsion-kernel qualifier, even for this actual order-two carried arrow.

[Exact regular-block replay](../../computations/invariant-scalar-quotient-index.js). The quotient formula is proved by the exact sequence, not by the finite samples.
