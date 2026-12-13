# AHE46 — Output-specific divided comparison of actual Hodge rows, with all weight costs

CP-H10 / H-008. On AHE41–44 and AHE45, CP086-G/B and Main's CP-087 weight clarification. This is an actual operation of the pure native Hodge coefficient, avoiding the costly inverse of a map to two independent copies by factoring through its actual output image. New proof, independent review pending. It is not a new independent lower bound for the full Hodge size.

## 1. Integral comparison without dividing by the section difference

Keep the semistable Hodge data L,U,W,B,I and actual normalized Hermitian metrics of AHE41. At each bad prime choose any 0<theta_v=j_v/m_v<1 realizing U,L; at good primes there is no root modification. Let M be the native rank-two coefficient of those jumps, M_k its degree-zero symmetric-power lattice, and c_{i,v}=ceil(i theta_v), zero at good primes. Put I_i=product over bad primes of p_v^(c_{i,v}), as an ideal of O_K. The native Hodge line W_M has coarse lattice IW and local basis z^j w. Denote the two actual output lines
\[
 T_k=I_k W^k,\qquad Q_{k-1}=I_{k-1}W^{k-1}B
\]
with product metrics. They are the degree-zero parts of W_M^k and W_M^(k-1)B, respectively, not new optimizable line metrics.

As in AHE43 choose an actual minimizing integral section s_0:B→U and a nonzero integral a:B→IW. The two sections s_0±a give actual native retractions ell_± onto W_M. Denote their k-th symmetric powers by A_±. The following actual map is more useful than first prescribing two independent W^k outputs:
\[
 \Psi=(E,O):M_k\longrightarrow T_k\oplus Q_{k-1},
 \qquad
 (A_+,A_-)=C\Psi,\quad C(E,O)=(E-aO,E+aO).
 \tag{46.1}
\]
Here E is the even part of the evaluation at the difference a, and O the odd part with one a removed. To define it integrally, use the actual native splitting s_0 of M, so the i-th term is W_M^i B^(k-i). For k-i even map it to T_k by multiplying its B factors by a; for k-i odd map it to Q_(k-1) by multiplying all but one B factor by a. All omitted components map to zero. These are actual tensor operations, using that a is a native integral arrow; no division by 2, by a, or by k is performed. They agree generically with the half-sum and divided half-difference of the two evaluations, but the definition above is valid also at residue 2. The construction is natural in the indicated splitting and map a. It is not natural in an unspecified choice of s_0; both are actual selected inputs.

The map is split surjective on the native coefficient itself: insert the first component in the W_M^k monomial and the second via the actual multiplication W_M^(k-1) s_0(B). Denote this section by iota. In particular Psi iota=1 before taking invariants and after taking degree zero. All tensor/convolution, dual and refinement laws used here are those of CP086-G; no split geometric characters are introduced. Locally with f=s_0(b), a(b)=t_v w, t_v integral and v(t_v)≥1 at a bad place, the source basis is e_i=pi^(c_i)w^i f^(k-i). The ordinary matrix entries are
\[
 E_i={\boldsymbol 1}_{k-i\ {\rm even}}\pi^{c_i-c_k}t_v^{k-i},
 \qquad
 O_i={\boldsymbol 1}_{k-i\ {\rm odd}}\pi^{c_i-c_{k-1}}t_v^{k-i-1}.
 \tag{46.2}
\]
They are integral since successive ceiling increments are 0 or 1. The last two columns, i=k-1,k, are the two unit columns, which also proves split surjectivity directly. The corresponding native maps are integral using the original homogeneous basis and convolution, rather than only testing the coarse exponents.

At infinity use unit Hodge vectors W_0,V_0 and a unit quotient vector. Write s_0=V_0+y W_0, a=x W_0. If |x|,|y|≤C_0 at every embedding, for fixed k both Psi and iota have bounded real operator norms depending only on k,C_0. Indeed the binomial shear from V_0 to f and its inverse are bounded linear transformations in the actual symmetric quotient metric; the entries of (46.1) in that frame are monomials in x of degree at most k, and insertion is symmetric multiplication, with true metric. The finite cost of iota is zero (integral, no clearing), as is the cost of Psi. Thus this is a genuinely affordable **output-specific** right inverse, for the two differently typed outputs, even when x tends to zero. The bounded-metric hypotheses are automatic on the rational semistable and the ten fixed-field low-dyadic deficit families with the neighbors selected in AHE43; the constants retain the previous degree, discriminant and dyadic costs.

## 2. Exact cost of changing to the independent product outputs

Set delta_v=c_{k,v}-c_{k-1,v} at a bad prime (0 or 1), and 0 at a good prime. Put
\[
 \bar\delta=[K:\mathbf Q]^{-1}\sum_{v\ {\rm bad}}\delta_v\log Nv,\qquad
 \bar\theta=[K:\mathbf Q]^{-1}\sum_{v\ {\rm bad}}\theta_v\log Nv.
\]
Both are between zero and nbar=log Norm(I)/[K:Q]. The coarse matrix of C in its actual integral frames is
\[
 \begin{pmatrix}1&-t_v\pi^{-\delta_v}\\1&t_v\pi^{-\delta_v}\end{pmatrix}.
\]
It has Smith exponents (0,v(2t_v)-delta_v). Since Psi is integral split surjective, this is exactly the joint image index profile of A=(A_+,A_-), and its second exponent is the least clearing power of any right inverse into the actual coarse source.

There is a separate **native root-lattice** profile. At a bad prime use z^j w for the native Hodge basis: the coefficient of a in that basis is t_v z^(-j). The actual root matrix C has exponents (0,m_v v(2t_v)-j_v) in z-units. This gives normalized full-root finite inverse operator cost v(2t_v)-theta_v. If one insists on clearing the entire native chain by a scalar from the original DVR A, the least integral scalar exponent is v(2t_v), because 0<theta_v<1. The same profile/clearing bound holds for A by the integral split section iota. The three costs (coarse, fractional root, original-base scalar) need not agree. At good primes all equal v(2t_v). At theta=1/2,k=4 the coarse formula agrees exactly with AHE44; for other weights coarse integrality of a cleared map is not in general integrality on the whole native chain.

At infinity the product-line metrics give C singular values sqrt(2), sqrt(2)|x|, since its columns are orthogonal. For every generic right inverse J of A, Psi J=C^(-1); consequently the real norm of J is bounded below by the norm of C^(-1) divided by the bounded norm of Psi. The actual rational right inverse iota C^(-1) attains that order. It also attains all the local finite clearing bounds just described. Therefore, for bounded x,y, the positive-log real cost is -log|x|+O_(k,C0)(1), in the sense of upper and lower bounds on the optimal order. This remains true when x is bounded away from zero or larger than one, because it is bounded above. There is no lower bound on |x| assumed.

Write d_a=[K:Q]^(-1) sum_v v(t_v)log Nv. As in AHE44 the actual Hom(B,W) degree is 2h+log pi_real, so the average of log|x| is d_a-2h-log pi_real. Combining with the exact finite profiles proves the following three global comparisons (positive-log operator costs, normalized at all places):
\[
 \begin{array}{ll}
 \inf_{AJ=1}{\rm cost}_{\rm coarse}(J)&=2h-\bar\delta+O_{k,C_0}(1),\\
 \inf_{AJ=1}{\rm cost}_{\rm root}(J)&=2h-\bar\theta+O_{k,C_0}(1),\\
 \inf_{AJ=1}{\rm cost}_{\rm base\ clearing}(J)&=2h+O_{k,C_0}(1).
 \end{array}
 \tag{46.3}
\]
Here cost_root uses the full root-module operator exponents divided by m_v; cost_base clearing uses integer original-base scalar exponents for the native graded inverse. At infinity all three use the same true norms. The comparison of orders in (46.3) is for the global rational right inverse; the proof exhibits a single such inverse giving the upper bounds, not a free independent choice at every place. In particular on the whole critical deficit domain **all jumps** retain the lower bound 2h-nbar-O(1) even in the less expensive coarse or fractional-root conventions. The fixed original-base clearing cost is height-sized independently of weight. Optimizing theta or a coarse exponent without specifying the comparison convention is not legitimate.

The exact line-degree identity explains this lower bound:
\[
 \widehat{\deg}T_k-\widehat{\deg}Q_{k-1}
      =2h+\log\pi_{\mathbf R}-\bar\delta
\]
(and the native corrected difference is 2h+log pi_real-bar theta). C inserts the actual a and factor 2, with their full divisor and archimedean cost. The inexpensive target of Psi is not two copies of T_k. Treating Q_(k-1) as another copy of T_k without the actual map a would suppress precisely this line-degree difference. The actual output image C(T_k⊕Q_(k-1)) can be used, with its precise metric and index; this is a genuine output-specific reduction, not a free inverse on the independent product. We do not obtain a new positive-degree theorem from the determinant of the cheap split map. The original size and its low-dyadic radical-growth barrier are unaffected.

## 3. Actual deficit control

Retain CP-H09's independently certified rational curve, gaps (121,48234375,48234496), conductor 53130, primitive minimizing lift 766084, e^(2h) in [244975.801309,244975.801310]. The exact minimal equation and node congruences are independently checked in CP-H10. The real rows and metric do not change with the finite jump choice, so use CP-H09's certified inverse norm [5.121236941446,5.121236941447] as pinned input (not a new AGM calculation here). For k=4 and a=N in the minimal frame, the three uniform jump choices theta=1/5,1/2,4/5 give:
- coarse exponents (0,1,1,1,1), (0,1,1,2,2), (0,1,2,3,4), respectively;
- total conductor-pair torsion lengths 4,6,10 per bad place in AHE45;
- coarse joint image index 2N,2N,2, respectively;
- normalized root finite multiplicative inverse costs 2N^(4/5),2N^(1/2),2N^(1/5);
- original-base clearing factor 2N in all three cases.

Thus the product of optimal local coarse and real costs drops from the earlier ~544183 to ~10.24247 at the last chosen weight. This is a change of actual tensor lattice and target index, **not** an improvement of the original arithmetic height or a canonical choice. The full specialization determinant in AHE45 retains the compensating torsion. In the native grading the root cost and the integral base clearing cost are different, as the displayed exact formulas show. The finite example is not an asymptotic counterexample to any height inequality.

No full supported coefficient or simultaneous Frobenius/marked-cup map is constructed by these two selected retractions. The output-specific factorization is a possible model for a genuine smaller comparison, but AP200–202/RA208–210 and CP087-P/O's actual higher maps, source ideals, both homotopies, derived phase and Ext class are not identified with it. No arbitrary weight separation, discarded finite image, or external comparison axiom used. See AHE47 for an independent single-degree arithmetic restriction.
