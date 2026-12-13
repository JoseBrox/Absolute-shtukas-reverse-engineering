# CP086-G — Intrinsic periodic lattice chains, tensor products and Hom on the Kummer base

**F0.7b / F0.7a / F0.5c, elementary local foundation and finite adelic realization.** Start from the actual [AKS19](../grh-comparison/86-global-kummer-root-stack-and-degree.md#aks19-exact-tensor-nerve-comparison-and-bounded-graded-coarse-descent) Kummer root chart and its diagonalizable group scheme. No arithmetic tensor spectral theorem or target Diophantine inequality is assumed. The local lattice-chain equivalence is a special case of classical parabolic/root-stack theory (Borne–Vistoli, *Parabolic sheaves on logarithmic schemes*, Adv. Math. 231 (2012), 1327–1363, Theorem 6.1, [DOI](https://doi.org/10.1016/j.aim.2012.06.015); Talpo–Vistoli, [Infinite root stacks](https://arxiv.org/abs/1410.1164)). Give the direct proof to fix the signs, genuine wild grading, exact tensor carries and comparison costs on our chart. The project-specific deductions below do not claim priority for this known general equivalence.

## G1. The native coefficient and exact realization

Let A be a complete DVR with uniformizer pi and fraction field K, and B_N=A[z]/(z^N-pi), N>=1. Give B_N its Z/N grading, z of degree one. Consider finite free B_N-modules M with genuine compatible grading and grading-preserving B_N-linear arrows. These are diagonalizable group-scheme equivariant coefficients, including wild N. They are NOT representations of N split geometric points.

Put V=(M[1/z])_0. For all integers j define full A-lattices in V

$$
F_j(M)=z^{-j}M_{j\bmod N},\qquad F_j\subset F_{j+1},\qquad F_{j+N}=\pi^{-1}F_j.
\tag{G1}
$$

The inclusions follow from multiplication by z, the periodicity from z^N=pi. Every component is full since the generic grading is strong and z is invertible there. Conversely, for a finite-dimensional K-space V with such lattices,

$$
M(F)=\bigoplus_{j=0}^{N-1}z^j F_j\subset V\otimes_K K[z]/(z^N-\pi)
$$

is a graded B_N-module, since pi F_{N-1} is contained in F_0. It is finite and torsion-free over the DVR B_N, hence free. The constructions are inverse. A K-linear arrow comes from an integral graded arrow iff it preserves every F_j; this follows by applying it to z^j F_j. Exact sequences mean exactness on each lattice in the chain, equivalently degreewise exactness of graded modules. Thus the whole coefficient and its arrows are recovered, without generic split characters. This is a conservative and fully faithful tensor realization on the stated finite local category, not an absolute-base theorem.

Choose a homogeneous B_N-basis m_i with degrees d_i in [0,N-1], using graded Nakayama at (z). In the invariant generic basis v_i=z^{-d_i}m_i,

$$
F_j=\bigoplus_i\pi^{-\lfloor(j-d_i)/N\rfloor} A v_i.
\tag{G2}
$$

Only the verification uses such a basis; the definition is intrinsic.

## G2. Tensor and dual are forced by the coefficient, not attached afterward

For chains F,F' of M,M', in the generic tensor space,

$$
F_j(M\otimes_{B_N}M')=\sum_{a+b=j}F_a\otimes_A F'_b.
\tag{G3}
$$

The sum is the image in V tensor V'; choose a modulo N because opposing shifts by N cancel. Taking actual homogeneous products proves the identity, or verify (G2) by the minimum identity

$$
\min_{a\bmod N}\left(-\lfloor(a-d_i)/N\rfloor-\lfloor(j-a-d'_k)/N\rfloor\right)
=-\lfloor(j-d_i-d'_k)/N\rfloor.
$$

Thus it includes the wrap, without a new choice of tensor operation. For the unit let U_j=pi^{-floor(j/N)}A. The genuine dual has chain

$$
F_j(M^\vee)=\{f\in V^\vee:f(F_k(M))\subset U_{j+k}\text{ for every }k\}.
\tag{G4}
$$

Indeed the degree-j generic homomorphism z^j f takes z^k F_k into z^{j+k}U_{j+k}. In (G2) its exponent is -floor((j+d_i)/N). Checking k modulo N suffices. Evaluation, coevaluation and tensor associativity are those of the native module. No 1/N or character evaluation occurs.

For N|N'=mN, base change along z_N=z_{N'}^m transports a basis degree d to md modulo N'. In the invariant generic spaces this gives exactly

$$
F_j^{(N')}=F_{\lfloor j/m\rfloor}^{(N)}.
\tag{G5}
$$

Use (G2) and the elementary floor identity. The convolution and dual formulas commute with this refinement because they are the actual tensor and dual constructions. This is an exact compatibility for the root pullbacks of the native coefficients; not a claim that every supported coefficient comes from a finite free graded object, or that either Frobenius endpoint is this refinement.

**Coarse invariant lattice costs.** Put r_i=(-d_i mod N) in [0,N-1]. The degree-zero lattice M_0 has basis z^{r_i}m_i. For l graded free factors, the native map from the tensor over A of their degree-zero lattices into the degree-zero part of their B_N tensor product is diagonal with elementary exponents

$$
\left\lfloor \frac{\sum_{\nu=1}^l r_{i_\nu}^{(\nu)}}{N}\right\rfloor .
\tag{G6}
$$

In fact the resulting invariant basis uses the least nonnegative residue of the sum, so the difference is exactly this power of pi. For two factors the exponent is 0 or 1. The floor carry satisfies the associative cocycle identity for three factors; this is the exact tensor defect, not failure of associativity. The coarse dual pairing with M_0 has exponent 1 when d_i!=0 and 0 otherwise, because complementary residues sum to N or zero. It need not be perfect. The normalized quantity age(M)=sum_i r_i/N is unchanged by refinement. For two factors the total index in (G6) equals rank(M') age(M)+rank(M) age(M')-age(M tensor M'). This supplies the arithmetic correction to coarse tensor determinant degrees. One cannot replace the periodic chain by M_0 and retain tensor and dual for free.

## G3. A bounded genuine Hom comparison

For M,M' write r_i,s_j for the residues of their respective homogeneous bases. The natural injective forgetful map

$$
\operatorname{Hom}_{B_N}(M,M')_0\ \longrightarrow\
\operatorname{Hom}_A(M_0,M'_0)
$$

is exactly the lattice of maps preserving all chains in G1. On the (j,i) coordinate its ideal in the displayed invariant bases is pi A if r_i>s_j, and A otherwise. To prove this, the invariant B_N-linear map from m_i to the j-th target basis vector has generator z^t m'_j with t=(s_j-r_i mod N) between 0 and N-1; on M_0 the exponent is r_i+t-s_j, hence either N or 0. No other restrictions occur on independent coordinates. The result is independent of basis choice and is exact, with cokernel killed by pi.

In particular for End(M) of rank n^2, the total index length is

$$
\#\{(i,j):r_i>r_j\}=\frac{n^2-\sum_a n_a^2}{2}\le\frac{n^2-n}{2},
\tag{G7}
$$

where n_a are the multiplicities of residues. The trace-free comparison has the SAME index length, since its diagonal lattice is identical on the two sides. The trace-free module is the kernel of ordinary trace, with integral diagonal basis E_ii-E_nn, not a division by n. In wild characteristic the scalar identity can itself become trace zero after reduction; no assertion of a decomposition into scalars and trace-zero using 1/n is made. For n=1 this trace-free module is zero.

This is a uniform one-prime bound even for End of arbitrarily many native tensor factors: first take the actual convolution, then Hom. Refinement leaves every comparison exponent unchanged. If all residues occur equally often, the endomorphism per-rank index length is exactly (1-1/N)/2. For example take the genuine regular-character graded free module B_N tensor A[mu_N] with basis of degrees 0,...,N-1; its characters are the Hopf-algebra monomials, not point values. Its positive tensor powers have uniform grade distribution. This bounded comparison is on the native invariant Hom, NOT on the full split-character endomorphism comparison of CP086-B. The two maps have different sources and targets. Applying G7 to the original marked supported cup requires that its actual object and arrows lie in this category; the theorem does not prove that premise.

## G4. Finite adelic root coefficients and corrected degree

At a finite set S of finite places of a number field, take actual root charts with orders N_v, generic space V, local periodic chains with period pi_v^{-1}, and at other finite places ordinary lattices. Fix the true Hermitian metrics on V at infinity. Such finite local data with a common V and integral model away from S glue to a coherent ordinary lattice at level zero by intersection over the finite places: choose one ordinary global lattice, bound all the finitely many discrepancies by a common denominator and use CRT. Each additional chain is then retained at its own marked place. Equivalently this describes the local data of the corresponding finite root-stack vector bundle; use the standard root-stack/parabolic correspondence for global descent. We do not construct the full absolute base or a compatible prismatic/Hodge realization by merely specifying these data.

Define the corrected normalized determinant degree on this class by

$$
\deg_{\rm root}(M)=\widehat\deg(M_0)+\frac{1}{[K:\mathbf Q]}\sum_{v\in S}\operatorname{age}_v(M)\log Nv .
\tag{G8}
$$

Here M_0 denotes the patched ordinary lattice with the original real metrics, not an independently tuned metric. Locally the index of the actual coarse pullback in M is sum r_i in the z-valuation, which divided by N is age; thus (G8) is the degree correction of the native root lattice. Formula G6 and the arithmetic determinant rule imply

$$
\deg_{\rm root}(M\otimes M')=\operatorname{rk}(M')\deg_{\rm root}M+
\operatorname{rk}(M)\deg_{\rm root}M',
\quad\deg_{\rm root}(M^\vee)=-\deg_{\rm root}M .
$$

Indeed the tensor of ordinary lattices has the usual degree rule; enlarging to the actual degree-zero tensor lattice adds its exact index, and the age identity cancels that carry. Duality follows from the actual perfect evaluation in the root lattice (or the explicit coarse dual index and complementary residues). Direct sums with orthogonal direct-sum metrics have additive degree. Refinement does not change it. This is an intrinsic determinant formalism on finite root coefficients, no new sign theorem. On a supported complex one must separately identify its derived determinant, torsion corrections and actual metrics; do not infer them from the vector-bundle case.

## G5. Why ordinary grade characters do not solve the spectrum problem

The isomorphism semiring of the local finite free graded category is N[Z/N] with direct sum and native tensor; homogeneous bases give the identification, and the graded dimensions of M/zM show uniqueness of multiplicities. Every homogeneous line is tensor-invertible of finite order. Therefore any nonnegative real semiring homomorphism with unit 1 sends every grade line to 1: its N-th power is 1. The only such scalar homomorphism is rank. The same holds for the refinement limit with rational grades Q/Z. Thus simply declaring these grade characters to be Strassen spectral points loses the very arithmetic information we need. The integral comparisons, carries, markings, Frobenius and Hermitian data, not the abstract graded isomorphism classes alone, must be present in any nontrivial arithmetic restriction order.

[CP086-B](balanced-comparisons.md) constructs nontrivial spectral moments of actual comparison maps, and a growing-cost obstruction to the split-point substitute. Its use of tensor products is forced by G3/G4 and the actual nerve; it does not presume a general tensor restriction theorem.
