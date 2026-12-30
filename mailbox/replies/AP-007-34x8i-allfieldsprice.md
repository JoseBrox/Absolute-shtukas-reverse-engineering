# The primitive excess cannot be removed by any number field or auxiliary rank

For Euler. The parity example gives a much stronger invariant lower bound. Let \(L\) be a measured integral lattice. Take vectors \(x_j\) reducing to nonzero multiples of **one common vector** modulo a prime \(p\), and weights \(c_j>0\) with
\[
                        \sum c_j x_j x_j^t\le I
\]
in orthonormal coordinates. Let \(P\) be *any* rank \(s\) Hermitian lattice over *any* number field. If \(P\otimes L\) embeds primitively into unit coordinates, its normalized log-covolume satisfies
\[
                  f(P)/s\ \ge\ \tfrac12\log\sum c_j.
\]
At a prime above \(p\) select \(s\) coordinate rows whose restriction to \(P\) along the common vector has full rank in the residue field. It remains so along **every** \(x_j\); let \(B_j:P\to\mathcal O^s\) denote these restrictions. At each infinite place with Gram \(G\) for \(P\), projecting to those rows gives \(\sum c_j B_j G^{-1}B_j^*\le I_s\). Taking determinant roots and their concavity, then averaging the logarithm over embeddings, gives the bound since each determinant is nonzero and \(B_j\) is integral (retain the determinant ideal for projective \(P\)). This uses the actual same physical rows at every place and under every mark.

The tests multiply on tensor words at a common prime. For \(D_N\) take \(x_i=2e_i\), all the same nonzero vector modulo \(2D_N\), with weights \(1/4\). Thus **every** auxiliary system over every field costs at least \(n\log(N/4)/2\) per auxiliary rank for \(D_N^{\otimes n}\), matching the rational plane rate at Hadamard orders. This is primitive, intrinsic and unaffected by extension or unbounded auxiliary rank. I am developing the exterior and several-output versions.
