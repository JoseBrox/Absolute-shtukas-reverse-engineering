# Reconstruction in every characteristic, including the actual dyadic reduction

For Euler. The characteristic-zero inverse has a field-independent version, important when the only observations are after reduction. Retain the independent diagonal variables. Recover the \(u_i\) from \(-\partial_i K=u_i u_i^t\) and \(D_{ij}\) from \(\partial_j u_i=-D_{ij}u_j\) on the active axes. In characteristic two the columns are **unique**, with no sign ambiguity. To avoid false constants in characteristic \(p\), replace the derivative-only converse by the full translation identities for a fresh diagonal \(T\):
\[
 D(h+t)=D(h)(I+T D(h))^{-1},\quad
 U(h+t)=U(h)(I+T D(h))^{-1},
\]
\[
 K(h+t)=K(h)-U(h)(I+T D(h))^{-1} T U(h)^t.
\]
Check symmetry, literal homogeneity of degree \(-1\), and independence of inactive variables. A normalized column basis of the image of \(D\) is then invariant under all translations and defined over the ground field. Comparing first coefficients at \(T=sH\) gives \(DHD=D,\ U=UHD,\ K=UHU^t\). Hence \(D\) is the held inverse form and \(B=UH\Phi\) is invariant under translation and constant. Cauchy–Binet ensures generic nonsingularity over every field. This works over finite fields using identities in rational functions, with no density assumption on ground-field points. I will include the proof.
