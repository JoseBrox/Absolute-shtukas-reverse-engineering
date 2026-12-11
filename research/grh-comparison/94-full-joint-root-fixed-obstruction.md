# AKS32 — Full original joint coefficient: uniform matching-place bound and sharp root-fixed carrying

F0.7a / F0.5c-D, CP-077. Credit C31/AP155 and E22/RA176 independently for the primitive **full unmodified** joint coefficient and exact local H^1 groups at AT-1. A39/A224 gives a related carried-bottom version; do not identify their lengths. We independently calculate the primitive comparison and, additionally, its root-zero part. The original local Tate phases, root and both unmodified endpoints are retained.

## 1. A uniform matching-prime bound for any weight and number of channels

Let H be the common-bottom pushout of r actual Tate Kummer extensions over Q_p at coefficient p. Use squared periods to kill sign torsion at two. Put J=Sym^k H(1), U equal to the sum of the individual ordinary symmetric powers with common bottom identified, and Q=J/U. The monomial-basis argument of AP155/RA176 proves U->J is primitive for every r,k. Q is free on the mixed monomials with at least two distinct top labels. Its Tate weight filtration has weights between 1 and k-1 (for k>=2). The local dual restriction cokernel is the Pontryagin dual of

$$
(Q\otimes\mathbf Q_p/\mathbf Z_p)^G
 \big/\operatorname{im}\big((J\otimes\mathbf Q_p/\mathbf Z_p)^G\big).
$$

This is the actual local Tate duality formula of AP155/RA176. It applies without requiring the Kummer relation to be saturated or split at that point.

There is a simultaneous cyclotomic diagonal element for the entire joint representation, not only for one channel. For odd p use the two free Kummer basis classes p,1+p. On the cyclotomic kernel their two translations have full image Z_p²: any linear functional mod p^n vanishing on that image inflates from the abelian cyclotomic quotient; a central element whose character minus one is a unit annihilates this inflated H¹, hence the functional is zero by the actual Kummer basis. Finite module duality gives surjectivity mod every p^n and closedness gives the full image. One may therefore lift a cyclotomic value chi with primitive residue and v_p(chi^{p-1}-1)=1 and cancel both translations by a kernel element. At 2 take the free Kummer coordinates of 2,5. As in RA176, the translation image is 2Z_2 × Z_2: the central element -1 kills the inflated first cohomology by 2, so the image contains 2Z_2²; modulo 2 it has exactly the second coordinate since sqrt(2) is cyclotomic and sqrt(5) gives the unramified quadratic extension. The lift with character 5 has odd first translation, so squaring and cancelling both translations gives the pure diagonal element of character 25. Squared periods depend on these two free translations alone. This is a simultaneous statement for all the actual periods.

In an integral monomial basis of Q the chosen element has eigenvalues chi^j, 1<=j<=k-1. Consequently a single power p^{A_{p,k}} kills the entire local H¹ restriction cokernel, with

$$
A_{p,k}=
\begin{cases}
\displaystyle\max_{\substack{1\le j\le k-1\\p-1\mid j}}(1+v_p(j)),
     &p>2,\\
3+\lfloor\log_2(k-1)\rfloor,&p=2 .
\end{cases}
$$

The empty maximum is zero. This uses the valuation formula for the diagonal scalar differences and is independent of every contact depth and of the number of channels. At odd p>k the actual full integral H¹ dual restriction is onto. In particular the sum of the sufficient matching-place positive clearing exponents times log p is O(k), by the elementary Chebyshev bound (only p<=k can occur, each contribution at most log p+log k). This is a comparison of the actual full ordinary Tate coefficients; it does not sum the metric costs of the extra directions, prove a uniformly cheap off-coefficient comparison, or identify the original supported lattice.

At a nonmatching prime the same quotient Q filtration gives the sufficient bound sum_{j=1}^{k-1} v_ell(p^j-1), using the unramified cyclotomic Frobenius scalar on the Tate grades and the finite invariant filtration. This is not a uniform-in-p small bound. The fixed-fiber results below compute the exact groups rather than rely on that sufficient bound.

## 2. Exact root-zero restriction image

Fix coefficient ell=2, weight four and AT-1. Retain the **original unmodified** H and its actual three local period columns as in AP155. Let R=T_* be the original root channel in U and J. Put A=U/R, W=J/R, Q=J/U. The quotient bases are the actual monomial bases with the indicated submodules removed, so all these are free Galois lattices. In the diagram

$$
0\to A\to W\to Q\to0,\qquad
0\to U\to J\to Q\to0
$$

all maps are the actual induced ones. Use Tate dual D. The two exact sequences have connecting maps from H¹(A^D) and H¹(U^D) to H²(Q^D). By local Tate duality their images are the dual annihilators of the images of the divisible-coefficient invariants of W and J in those of Q respectively.

In more detail, put C_p = coker[H¹(J^D)->H¹(U^D)], the full local carrying obstruction; let C_p^0 be the image in it of ker[H¹(U^D)->H¹(R^D)]. Exactness shows this kernel is the image of H¹(A^D), so the exact formulas are

$$
\begin{aligned}
C_p^\vee &= \operatorname{inv}(Q_{\rm div})/
                \operatorname{im}(\operatorname{inv}(J_{\rm div})),\\
(C_p^0)^\vee &= \operatorname{inv}(Q_{\rm div})/
                \operatorname{im}(\operatorname{inv}(W_{\rm div})),\\
(C_p/C_p^0)^\vee &=
  \operatorname{im}(\operatorname{inv}(W_{\rm div}))/
  \operatorname{im}(\operatorname{inv}(J_{\rm div})).
\end{aligned}
$$

Here inv denotes local invariants and M_div=M tensor Q_2/Z_2. The rational positive Tate filtration gives zero rational primal invariants. The groups are finite, and the image of J is contained in the image of W by the actual quotient map. No splitting of the Galois representations is assumed.

Use AP155's actual local actions. At p=2 the half-nome depth/exponent columns are (1,6,2), (6741,5706,11489) modulo the indicated powers; the four A146 generators act as described there. At odd p use the actual two-generator action with inertia shears (2,2p,4) and Frobenius shears (0,0,(p-1)(m-1)/m), m=2 at 5,17, otherwise 1, bottom character p; the final Tate twist is included. The exact computations are on these actual Kummer action inputs, not an independent field construction.

Our independent checker constructs monomial action matrices on R,U,J,A,W,Q and computes the joint modular invariant kernels with column transformations, then their two images in Q. Every kernel generator is substituted in the original matrix equations; all nonzero pivots are below precision 2^24, so all rational modulo integral invariant groups have been captured. The following are the exact local groups (C_n denotes the cyclic group of order n):

| p | Full C_p | Root-zero C_p^0 | Remaining C_p/C_p^0 |
|---|---|---|---|
| 2 | C4 + C2^3 | C4 + C2² | C2 |
| 3 | C2 | C2 | 0 |
| 5 | C4 + C2^3 | C4 + C2² | C2 |
| 7 | C2 | C2 | 0 |
| 17 | C8 + C4 + C2^3 | C8 + C4 + C2^3 | 0 |
| 43 | C2 | C2 | 0 |

For reproducibility the respective invariant lengths of (J,U,Q,W,A,R) are (42,17,30,41,15,5), (51,20,32,46,15,5), (63,27,41,56,19,8), (57,22,36,52,17,5), (96,38,66,85,27,11), (51,20,32,46,15,5). In each case the two image lengths equal length J-length U and length W-length A by the exact invariant sequences. This agrees with C31/E22's independently reported full groups; the root-zero calculation is new. It is not A39's carried-bottom calculation at 5,17.

## 3. Sharp global relative clearing

Let C_U and C_J be FL19's original and enlarged global relative homotopy pullbacks, with unchanged global root complex and actual local root arrows. The comparison cokernel on H¹ embeds in the direct sum of the six C_p, by the exact cofiber triangle as in AP155. It contains the direct sum of the six C_p^0: choose representatives from H¹(A^D) at each place, so their images in the common root H¹ are zero, and lift the tuple with zero global component via the exact homotopy pullback sequence. The projection of the resulting H¹ class to the local cokernel is the prescribed tuple. This uses the actual local nullhomotopy and does not assume that arbitrary nonzero root tuples occur globally.

In particular the global H¹ comparison cokernel has order between 2^19 and 2^21 and **exact exponent eight**. Indeed C_17^0 already contains an order-eight element, and the direct sum of all C_p has exponent eight. Moreover the two nontrivial root-zero inclusions at p=2,5 are split as inclusions of abstract finite abelian groups: an index-two subgroup of C4 + C2³ of type C4 + C2² has nonzero quotient functional on a C2 direct factor, for otherwise it would be elementary abelian. Choosing such a factor gives an abstract splitting, not a canonical arithmetic splitting. Thus the global obstruction is of the form

$$
C_8\oplus C_4^3\oplus C_2^{10+s},\qquad 0\le s\le2 .
$$

The remaining parameter s is the dimension of the image in the two binary quotients at 2 and 5 of the actual admissible global root localization. No arbitrary global root realization is assumed. The precise next finite problem is to compute that image through the original rank-two global dual and its local integral boundary constraints; it is not needed to establish sharpness of the clearing factor.

The extra quotient on the coefficient level still has rank 22 at every place. Its cochain determinant, not just the finite H¹ cokernel, belongs in the comparison. AKS30's finite saturation term now vanishes at every place for this primitive full inclusion; the actual free quotient grades are retained. This is a stronger exact arithmetic lifting result on the fixed fiber, not an independent all-place norm or a raw supported realization. The local pure root map has not been changed to force surjectivity.
