# The three-output all-port partner also has a rank obstruction

This completes the independent-partner test from the
[binary catalogue](conditional-binary-port-catalogue.md) for a candidate
marked \(K\) itself stable under all genuine tagged ray ports of the two
matched blocks. It is a finite equal-table/calibration statement on the
240-mark chart, not an assertion that a factor of a stable convolution is
stable, or that marks independent only of a single bit are impossible.

An observation independent of the full literal \(A\)-word has the same
output profile in each four-point \(B\)-row. Three outputs necessarily have
profile \((2,1,1)\), hence entropy \(h=3/2\). Four outputs have profile
\((1,1,1,1)\) and entropy \(h=2\).

## 1. Three-output table certificate

For \((2,1,1)\), choose its two labeled singleton locations in each
\(B\)-row and quotient by simultaneous interchange of those names. This
enumerates \(12^4/2=10{,}368\) physical rules. The 24 signed residual
covariances \(d_{ij}^{\sigma}=\langle K,\sigma D_{ij}\rangle\) are separate
unknowns; no sign antisymmetry is imposed. Four old own-\(B\) splits are
physical aliases. The exact pure/split constraints leave 128 novel rules.

The old bare quarter covariances are additional separate unknowns.
An old quarter \(U\) and its allowed literal or complementary parity carry
are split in actual spectator slots; an all-port \(K\) also reduces those
same slots (on a matched middle, it reduces *every* tagged basis). Thus,
using the exact CP-276 carry operation,
\[
 \langle K,U*\mathrm{carry}\rangle
   =\langle K,U\rangle+\langle K,\mathrm{carry}\rangle
\]
in these particular simultaneous spectator pair grids. This is not
general additivity against convolution, and no extra additivity for the
disjoint-quarter products is imposed. The carry equal-table constraints
leave only 48 physical rules.

For all 48 the [exact checker](../../computations/check_conditional_three_output_port_catalogue.py)
certifies this affine consequence. Write \(B=\{2,3\}\) and let \(i'\)
denote the other \(B\) site. For each \(i\in B\) there is a sign
\(\sigma_i\), independent of \(j\), such that for both \(j\in A=\{0,1\}\)
\[
 d_{ij}^{\sigma_i}=d_{ii'}^{\sigma_i}-\tfrac38,\qquad
 d_{ij}^{-\sigma_i}=d_{ii'}^{-\sigma_i}+\tfrac38 . \tag{1}
\]
The elimination tests first use exact rational coefficients and certified
intervals for whole entropy expressions. They then verify (1) as a
symbolic affine identity in every remaining free parameter, not at a
sampled solution.

## 2. Actual rank obstruction, even with two independent signed reads

Use the fixed literal \(J_B\) sectors to form the rank filtration
\(R=K-\tfrac34J_B\) by subtracting that constant grade sectorwise.
This is valid since each \(K\) cut reduces those actual sectors. Its
squared norm is \(3/8\): the entropy is \(3/2\),
\(\langle K,J_B\rangle=3/2\), and \(\|J_B\|^2=2\).
The twelve diagonal register grades \(D_{ij}\) are independent orthogonal
axes in the **old actual diagonal apartment**, each with squared norm
\(1/4\). They reduce the literal \(J_B\) sectors and are orthogonal to
\(J_B\), so \(f(\sigma D_{ij})=\langle R,\sigma D_{ij}\rangle=d_{ij}^{\sigma}\).
No simultaneous basis of \(K\) and all these \(D\)'s is used. Rank
Cauchy gives \(|d_{ij}^{\sigma}|\le\sqrt{3/32}<5/16\).

We use the following elementary one-negative inequality for orthogonal old
axes \(X,Z_1,\ldots,Z_m\) of squared norm \(1/4\). If \(f(X)<0\) and every
\(f(Z_k)>0\), then
\[
  4\Bigl(f(X)^2+\sum_k f(Z_k)^2\Bigr)\le \|R\|^2. \tag{2}
\]
Indeed for nonnegative \(\lambda_k\) use \(P=\sum_k\lambda_kZ_k\) in
the common actual diagonal apartment. The addition \(X=(X-P)*P\) is
actual rank convolution there. Rank superadditivity gives
\[
 -f(X)+\sum_k\lambda_k f(Z_k)
 \le -f(X-P)\le \tfrac{\|R\|}{2}\sqrt{1+\sum_k\lambda_k^2}.
\]
Set \(\lambda_k=f(Z_k)/[-f(X)]\) to obtain (2). This argument allows
\(f(-V)\ne-f(V)\); it does not apply Hilbert geometry to an arbitrary
unsplit family of flags.

Put \(d_i=d_{ii'}^{\sigma_i}\). From (1) and the signed bounds,
\(d_i>1/16\), \(d_i-3/8<0\), and \(d_{ij}^{-\sigma_i}>1/16\).
For either \(i=2,3\) apply (2) to \(X=\sigma_i D_{i0}\), with three
positive axes \(\sigma_2D_{23},\sigma_3D_{32},-\sigma_iD_{i1}\).
Their pairwise orthogonality follows from the four distinct incidence
indices. Therefore
\[
 4(d_i-3/8)^2+4(d_2^2+d_3^2)+1/64<3/8.
\]
Averaging these two inequalities gives
\[
 3/8+6(d_2-1/8)^2+6(d_3-1/8)^2+1/64<3/8,
\]
impossible. Thus the remaining 48 physical candidates have no rank
realization. The four old split aliases do not add a distinct actual
flag, by the diagonal equal-table test.

## 3. Four outputs and boundary of the conclusion

For four outputs, independence of \(J_A\) and all-port reduction give
\(\langle K,J_B\rangle=2\). Both squared norms are 2, so the actual
rank metric forces \(K=J_B\). Even if its output names are permuted
depending on \(A\), it cannot add a distinct actual flag. A one-output
candidate is trivial. Together with the binary proof, this excludes any
distinct new **all-port-stable marked partner independent of a full
literal block** in this marked diagram. It does not exclude marks in a
nontrivial transported orbit that fail some tagged ports, or factors
whose product but not the factors themselves preserves those ports.
