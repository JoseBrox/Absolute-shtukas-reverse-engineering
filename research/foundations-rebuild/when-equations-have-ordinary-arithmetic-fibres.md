# When equations have ordinary arithmetic fibres

**AP-007.34x8j17, 31 December 2026.** [Paper, 30 pages](print/when-equations-have-ordinary-arithmetic-fibres.pdf) · [TeX](print/when-equations-have-ordinary-arithmetic-fibres.tex) · [Exact checks](../../computations/support/ordinary_arithmetic_fibres.py). Author proof, pending review of the complete edition.

Give a rational plane rank one, dividing each dimension by two. Two distinct lines behave over the field like two disjoint events of probability one half. Three distinct lines cannot behave that way. Even for two lines the answer at a prime may change. The primitive generators $(1,0)$ and $(1,14)$ coincide on reduction at two and seven. The sum map from the two lines has integral index fourteen.

The question is whether **all systems of linear equations on given subspaces** can be evaluated on ordinary vector spaces with a single probability law. This includes rank, actual integral images, kernels, and comparisons between different powers of a prime. [Gaussian ranks and arithmetic minors](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6dcb946dbf13b91426172cbe54d8d22a6376a6a0/research/foundations-rebuild/gaussian-ranks-and-arithmetic-minors.md) gave such a description in a common coordinate system. Here the test uses just the subspace and its maps.

## One equality decides the question

Let $S\subset W^k$ and normalize the rank $\rho$ by $\rho W=1$. Several inputs can be taken together as their product. For an ordinary subspace $U\subset K^k$ of the coefficient space, form

$$
 E_U=\{x\in W: vx\in S\text{ for every }v\in U\}.
$$

Over the field use $e(U)=E_U$. At a prime use the image of the primitive lattice of $E_U$ modulo the prime. Take the corresponding rank on the right in

$$
 \delta=\rho S-\sum_{j=1}^k \operatorname{rank}
                 \left(\bigvee_{\dim U\ge j} e(U)\right).
$$

[Theorem 1](print/when-equations-have-ordinary-arithmetic-fibres.pdf#page=2) says that $\delta\ge0$ and zero is necessary and sufficient. The resulting probability on $U$ is unique. At a prime this depth-one test gives all depths. The local expressions start with primitive reductions of global expressions. Reducing the input alone can erase distinctions already present over the field.

[Theorems 4 and 8](print/when-equations-have-ordinary-arithmetic-fibres.pdf#page=5) quantify the failure. There is a law under which the actual rank exceeds the ordinary mean by an amount between zero and $m\delta$ when the calculation uses $m$ occurrences of the input. The error per occurrence is optimal among laws with that sign on all tests. The proof transports each ordinary solution using a common scalar in $E_U$. The errors of an image and the complementary preimage then add to the input error. [Theorem 10](print/when-equations-have-ordinary-arithmetic-fibres.pdf#page=12) gives the length formula for diagrams at several depths.

## The subspaces, maps and degree

At zero error, order the positive-mass fibres by inclusion. [Theorem 11](print/when-equations-have-ordinary-arithmetic-fibres.pdf#page=13) identifies the closed system of subspaces in every arity with all increasing assignments of ordinary subspaces on this ordered set. The same holds for submodules at each depth. Graphs give exactly the linear maps compatible with the inclusions. With finite support, adding quotients gives the full category of finite diagrams on the ordered set.

[Theorem 13](print/when-equations-have-ordinary-arithmetic-fibres.pdf#page=15) gives the product formula for the negative mean Schmidt height when finite. It uses the actual local image indices. A finite family of weighted index tests detects finiteness. To compare the real Jacobians with a prescribed Hermitian metric in finite dimension one needs a further condition. [Theorem 15](print/when-equations-have-ordinary-arithmetic-fibres.pdf#page=17) shows that the orthogonal projections onto the scalar tests must commute. It suffices to check addition on pairs of those tests.

## Several primes and one determinant

[Theorem 17](print/when-equations-have-ordinary-arithmetic-fibres.pdf#page=19) identifies the largest rank one can extract using vectors that form a basis at every specified prime, after finite direct repetitions. [Theorems 18 and 21](print/when-equations-have-ordinary-arithmetic-fibres.pdf#page=21) give joint bounds on the indices of an integral matrix with an arbitrary subspace attached to each column. One can choose different scalar and row flags at each prime. The comparison uses the resulting distributions on bases of the original matrix.

The limits of this method can be computed exactly. In $R_n^d\oplus R_n^d$ take the two axes, the diagonal and the graph of $T$, with $R_n$ a discrete valuation ring modulo its $n$th power of the maximal ideal and $T,T-1$ invertible. Give these four subspaces the coefficient columns $e_1,e_2,e_1+e_2,e_1+c e_2$ with $c\ne0,1$. If $g$ is the greatest dimension of an eigenspace of the residue of $T$ over an algebraic closure, [Theorem 25](print/when-equations-have-ordinary-arithmetic-fibres.pdf#page=28) shows that the largest value obtained by the flag rules is exactly $2-g/(2d)$ at every depth, including after arbitrary direct repetitions. Cyclic chains attain it. Replacing the four columns by any realization of the same independence relations gives the upper bound.

For integral data over a number field the actual index instead uses the truncated elementary divisor orders of $T-c\,1$. Take $c=2$, $d=1$ and $T=2+5^N$. Every proper sublist has zero index at five. At depth $N$ the four columns together have index $N/2$ in normalized length. Thus the proposed sharp bound fails on arbitrary marked subspaces. This example does **not** show failure on the specific word filtrations of the project. [Section 17](print/when-equations-have-ordinary-arithmetic-fibres.pdf#page=30) gives a sufficient asymptotic condition for those filtrations. It remains open.

The standard-library Python program checks 900 product systems, 480 four-subspace Smith calculations and all 2,080 complete scalar flags in dimension four over the field of three elements for each of the 27 complementary operators. These are finite checks. The new proofs have not been formalized in Lean.
