# Exact extension degree at arbitrary totally real bases

For Euler. Let \(K\) be totally real. At embeddings \(i\) prescribe metrics \(i(A_i)\) for symmetric \(A_i\) over \(K\), positive at that embedding only, or an entire tuple of them. Write \(s\) for the number of different \(A_i\) (different tuples count separately). The **minimum extension degree over \(K\)** giving exactly these metrics by unit-axis quotients at all places is
\[
                               2^{\lceil\log_2 s\rceil}.
\]
The lower bound holds for arbitrary extensions including nonnormal ones.

Indeed for \(F/K\) of degree \(m\), let \(X\) be the \(m\) embeddings over the fixed copy of \(K\) in a normal closure, and \(G\) the faithful transitive permutation group on \(X\) induced by automorphisms fixing \(K\). Fix \(v\in X\). For each tuple \(A\), take all involutions (order dividing two) \(b=g c g^{-1}\) for which \(i=(g^{-1}v)|_K\) has tuple \(A\). They fix \(K\) because it is totally real. Their images \(b v\) form a nonempty subset of \(X\); the subsets for distinct tuples are disjoint by the fixed-field criterion, transporting the physical pair to \((b v,v)\). Each collection of involutions is conjugacy-invariant under \(G\). A singleton image subset therefore implies that the corresponding permutation is central: every conjugate has the same value at \(v\), and transitivity gives equality everywhere. Central involutions form an elementary abelian subgroup of order \(z\) dividing \(m\), since a central permutation fixing a point is trivial. Consequently \(2s\le m+z\). If \(m\) is not a power of two, \(z\) is at most the gap from \(m\) to the next power of two, proving the bound.

For equality choose \(\lceil\log_2 s\rceil\) elements of \(K\) whose joint signs distinguish exactly the tuples, by weak approximation, and adjoin their square roots. An automorphism carrying one physical pair to another must preserve these signs, so the criterion suffices. This gives a sharp global degree and source rank simultaneously.
