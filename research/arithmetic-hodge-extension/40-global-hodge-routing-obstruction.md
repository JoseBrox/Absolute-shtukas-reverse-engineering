# AHE57 — A three-site Hodge obstruction to gluing local optimal returns

CP-H13 / H-011 / T-003 interface. Inputs AHE36's actual rational high-dyadic strict-deficit family, AHE41/45/54 actual Hodge tensor lattices and quotient metrics. CP-091 and CP090-N/T02 have distinct point-metric scope. This is a genuine global comparison obstruction on the original pure Hodge metric, with no replacement by point metrics. No target height inequality.

## 1. A fixed three-factor calculation with all local clearing minima zero

Take the actual coarse Hodge multiplication
\[
 \mu:M_1\otimes M_4\otimes M_6\longrightarrow M_{11}
\]
from AHE54, where each M_i is the degree-zero evaluated symmetric lattice (not the full native tensor product before evaluation). At bad primes allow the two actual root jumps 2/3 and 3/4. Let c_i(theta)=ceil(i theta). For a route (a,b,c) in the ranges 0<=a<=1, 0<=b<=4, 0<=c<=6 with total i=a+b+c, its coarse carry is
\[
 d_\theta(a,b,c)=c_a(\theta)+c_b(\theta)+c_c(\theta)-c_i(\theta).
\]
Direct finite calculation of these integer exponents shows that at both jumps the minimum is zero for every i. For i≠9 there is even a common zero route. For i=9 the routes with zero carry are **disjoint**:
\[
 \theta=2/3:\ (0,3,6);\qquad
 \theta=3/4:\ (0,4,5),(1,4,4).
\]
The first has pair of carries (0,1), and each of the latter pair has (1,0). For completeness the counts of common zero routes for i=0,...,11 are
\[
 (1,3,5,2,2,5,1,4,1,0,1,1).
\]
The exact checker enumerates all the displayed routes. This is a finite combinatorial proof of the required profiles, not an extrapolation. In particular the local clearing exponent D_v in (54.1) is zero at every place, even if the two choices are made independently at different bad places. Multiplication is locally integrally surjective. No common monomial route is available at degree nine.

## 2. Exact order of the global finite-real cost on a rational curve

Let E/Q be a rational semistable curve in the actual Hodge setup, with actual minimizing primitive section s_0 and signed physical error y. Partition all conductor primes into two nonempty groups of products P,Q, so PQ=N, and choose jump 2/3 on the first, 3/4 on the second. At good primes use the actual unmodified lattice. Both local maps are native operations with their actual coarse evaluation; we are not asserting the two jumps are canonically forced. Fix |y| bounded, as on the rational deficit family.

For any global rational right inverse J of the actual multiplication, expand the image of the degree-nine target monomial in the actual algebraic s_0 frame. The coefficients on the five routes of total degree nine must sum to one, since multiplication preserves total Hodge degree in this frame. Choose a nonzero such coefficient r. Each route is forbidden at one entire group or the other. If d'_p is the actual least nonnegative integer scalar clearing exponent of J at p on the coarse lattices, the local integrality condition forces \(v_p(r)\ge1-d'_p\) at every prime in that forbidden group; at all other primes \(v_p(r)\ge-d'_p\), since all carries are nonnegative. By the product formula
\[
 |r|\ge\min(P,Q)\prod_p p^{-d'_p}.
\]
This includes arbitrary rational inverses, not only monomial routing. Other total-degree components cannot change the necessary coefficient sum.

In the actual orthogonal Hodge units the coefficient of this route after the fixed binomial shear has operator-norm contribution \(|r|\sqrt{\binom{11}{9}/(\binom1a\binom4b\binom6c)}\ge|r|\), by Vandermonde's identity and the true quotient monomial norm. The shear and its inverse each have norm at most (1+|y|)^11 on the relevant tensor spaces, as in AHE54. Thus the actual real operator norm of J is at least \(|r|(1+|y|)^{-22}\). The global positive-log cost is at least
\[
 \log\min(P,Q)-22\log(1+|y|).
 \tag{57.1}
\]
In particular a globally integral inverse (which exists over Z since multiplication is locally surjective everywhere) has that real lower bound without any finite charge. Conversely choose a common zero route for every total degree except nine, and at degree nine choose the zero route on the group with larger prime product. This is a single rational monomial section, with finite clearing factor exactly min(P,Q) and real norm at most \(2^{11/2}(1+|y|)^{22}\). It follows that
\[
 \boxed{\inf_{\mu J=1}{\rm cost}_{\rm coarse}(J)
       =\log\min(P,Q)+O(1)}
 \tag{57.2}
\]
on the bounded-metric family, while every local minimal finite exponent is zero. This demonstrates that separately optimal local routes need not admit a global optimum with bounded real overhead. Allowing denominators trades the real cost for the finite cost; it does not evade (57.1). This is an actual finite-real obstruction, not just incompatible choices of combinatorial witnesses.

At CP-H09's actual deficient rational curve N=53130, take P=210,Q=253. The H09/H12 certified |y|<0.005 gives \(\min(P,Q)(1+|y|)^{-22}>187\). Thus the multiplicative finite-real cost is >187 although all local optimal finite factors are one. This uses the pinned certified real defect, not a new AGM run. At i=9 an integral section can be realized by ordinary Bezout coefficients on the two routes of types (0,1) and (1,0); the checker gives one such pair, not a minimal real inverse.

## 3. Actual infinite deficient arithmetic controls

The strict-deficit rational Pell family of AHE36 has n_j=105*2^j, X_n+Y_n sqrt(2)=(3+2 sqrt(2))^n, H=X_n^2, R_gap=2Y_n^2, L=1 and actual conductor N=rad(X_nY_n). It is high-dyadic semistable over Q. Its actual S is bounded (strict deficit gives the upper size inequality of AHE2); h tends to infinity. The doubling identity \(Y_{2n}=2X_nY_n\) and coprimality gcd(X_n,Y_n)=1 show that the prime supports of the successive odd X_(n_j)>1 are disjoint, and the earlier ones persist in Y_(n_j). Choose an odd prime of each successive X term. Allocate these selected primes alternately to the two groups, completing the partition arbitrarily at each stage. Along the actual sequence both P,Q then grow unboundedly. Therefore (57.2) yields genuinely unbounded extra finite-real cost even though the local finite optima are identically zero. No polynomial growth in height of the smaller group product is proved. We do not assert this for a common fixed jump, which had the global routing upper construction of AHE54.

This is an obstruction on evaluated coarse tensor products with specified varying jumps. Full native symmetric multiplication before taking degree zero has its own integral monomial routing, and the two operations must not be conflated. The coherent torsion of AHE45 is retained, not used to erase the free-lattice carries. There is no claim of an arithmetic lower-size theorem from this comparison, nor identification with the original higher supported maps, marks, phase or transgression. The actual finite-real proof is a useful calibration for T/D's genuine adelic comparison beyond independent-place pressure.
