# Bounded repairs for two actual balanced score-weight classes

**AP-007.26j.1a.** Two kinds of repairs in one family: four-site mixed-weight circuits repair broad good summands exactly, and three-site same-weight circuits reduce the measured residual on the other summands. The result uses one fixed original raw diagram and one inherited real metric. It does not assert unrestricted multidimensional score gluing, or a common magnitude law for rebuilt incompatible directions.

## 1. The actual weighted window and the resulting bound

Use the original CP105 pair of independent ends and the retained right three-arm projections from AP-007.26h–I. In each original slot \(j\) use the local names \(i=-,0,+\), with shifts \(a_i=-1,0,1\), and fixed integral weight \(w_j=1\) or \(2\). On the right original high/low score add \(w_j a_i\), and on the independent left original high/low score subtract \(w_j a_i\). Right weak spectator coordinates remain whole and keep their original names and preimages. This change only changes the named affine shifts, not the underlying chart or any of its projection maps.

Here is the finite calibration. Write \(H_e\) and \(T_e\) for the all-high total at end \(e=L,R\), and its unshifted mean. With \(\delta_N=1/(100N^2)\), impose the same strict original chamber as AP-007.26h: each original amplitude is at least \(\delta_N\), and \(|H_e-T_e|<\delta_N/8\) at each end. Use actual thresholds \(T_e-\delta_N/4\). The name shifts cancel exactly when adding the two inequalities, so any low sign loses at least \(2\delta_N\) and cannot pass both. In the high branch the opposed INTEGER shifts must sum to zero. Conversely zero passes both. Thus the literal set of retained original named cuts is
\[
 S_w=\{\omega:\sum_j w_j a_{\omega_j}=0\}.
\]
This construction uses independent original ends and the same common finite original scalar region as AP-007.26h, of probability at least a constant times \(N^{-5}\) there; there is no extension to a joint rebuilt scalar law, and no imposed abstract list of labels.

Let \(n_1,n_2\) be the class sizes, \(K\) the true integral kernel, \(P\) its original pair lattice, and \(d=2\) for the AP-007.26d unit-entry projection or \(d=14\) for the actual AP-007.26c version. The repairs below are genuine integer relations on at most four original sites and at most eight original word names. Let \(P^+\) be the original pair lattice plus these repairs. Put
\[
 \begin{aligned}
 \mathcal B(n_1,n_2)={}&4^{n_1}5^{n_2}
    +4^N\big(1+n_1/2+\tbinom{n_1}{2}/4\big)\\
    &+2(9/2)^{n_1}(15/4)^{n_2}.
 \end{aligned}
\]
Then the residue satisfies
\[
 e_{p,h}(K/P^+)\le\min(h,Nv_p(d))\,\mathcal B(n_1,n_2),\qquad
 \log[K:P^+]\le N\mathcal B(n_1,n_2)\log d.                       \tag{1}
\]
Here \(e_{p,h}\) is the cap of the ORDINARY quotient; it is not the kernel of a newly reduced source map. The metric statement is exactly the difference of the two log covolumes in ONE inherited source metric, with arbitrary positive common source prices. Neither target nor source metric is fitted to the bounds.

The rank of actual raw output is at least
\[
 5^N-3^{n_1}5^{n_2}
       -3^N\!\left(1+2n_1/3+4\tbinom{n_1}{2}/9\right),           \tag{2}
\]
from the integrally full good summands alone. Thus (1) is exponentially small per retained output rank when \(n_1/N\) is bounded positively (in particular for any two fixed positive class proportions). It is \(o(\operatorname{rk}L)\) whenever \(n_1\gg\log N\). No estimate of the size of the whole balanced-variable scalar region is folded into these conditional integer inequalities.

## 2. Actual decompositions and the integral exponent

Use the actual common original \(C=\langle w_2,w_3\rangle\) and the complement \(A=\langle u,x,y\rangle\), with \(z=x+y\) and
\[
 U_i=C\oplus A_i,\qquad
 A_-=(u,x),\quad A_0=(u,y),\quad A_+=(u+d y,z).
\]
These are the named raw images of the one stated local right map, and their displayed vectors are pulled back to their actual integral preimages. In particular a genuine common \(C\) vector need not have the same source preimage in the three arms. It is allowed to change its NAME as a buffer because its literal output agrees and all original spectator terms are retained. The local pair OUTPUT intersections are exactly \(C+(u), C+(u-dx), C+(u+d y)\), in pair order, as ordinary lattices. Any two product word arms have their common integral pair-adapted chart; their actual intersection tensors in that chart. No primes are used to choose these intersections. All this preserves the direct decompositions of actual pairs, kernel and raw output by the set of slots in \(C\).

The simultaneous coordinate coframe \((y,x,y-x-d u)\) has determinant \(\pm d\) in \(A\). Over \(\mathbb Z[1/d]\) each arm omits one axis; \(d\) times each allowed coordinate axis is in the actual original arm and in every original pair intersection allowing it. In this fixed enlarged coordinate proof chart, the kernel of addition on any retained word list is generated by differences between equal tensor coordinates. Multiplying those relations by \(d^N\) restores all original preimages. Thus \(d^N K\subset P\). This verifies in particular that each measured quotient is finite and only primes dividing \(d\) occur, for any weights and any retained set of labels here.

At such a prime the actual integral pair intersections reduce to the same common axis \(u\) in \(A\), while each arm reduces to that axis plus its line \(x,y,z\). Consequently in the literal pair-source quotient modulo \(p\), a degree sector records at each position either one common coordinate (two choices in \(C\), or \(u\) in \(A\)) or a colored line and its corresponding original name. Common labels with the same external colored names are exactly identified by literal pair equalities; colored names stay separate. If the common positions have total weight \(M\), colored name words occur exactly when their weighted score can be compensated by sums of the original common names, not by arbitrary fractional scores.

## 3. Weighted strip presentation by actual score-preserving circuits

We use a small rewriting lemma, proved here. Let the colored positions have weights in \(\{1,\ldots,W\}\), with letters \(x,y,z\) scoring minus that weight, zero, plus that weight, and with the exact identity \(z=x+y\). Suppose a complete strip \(|t|\le M\) is allowed, \(M\ge W\). The strip module modulo the following actual output identities is precisely the full two-letter tensor on the colored positions, over \(\mathbb Z\):

* A one-position ternary when all three letters in it stay in the strip.
* At most two-position boundary identities, obtained by resolving two competing choices in the following outside rewrite. These involve at most eight strip words; their scores lie in an interval of length at most \(2W-1\).

When \(t>M\), rewrite any \(z\) as \(x+y\); when \(t<-M\), rewrite any \(x\) as \(z-y\). A majority letter is available, and every term strictly decreases the absolute score (a step changes at most \(2W\)). The procedure terminates at the strip, without jumping from one side outside to the other. To compare two positive choices of weights \(a,b\), rewrite at the first chosen site and rewrite at the other site only on branches still outside; compare the procedure in the opposite order. Put \(\delta=t-M>0\). A term resulting from two steps with both individual decrements \(<\delta\) is identical in the two expansions and cancels, including if still outside. If both individual decrements are at least \(\delta\), neither such two-step term occurs. A surviving two-step term has one decrement \(<\delta\) and the other \(\ge\delta\), hence its score is between \(M-(2W-1)\) and \(M\). Any surviving one-step term has decrement between \(\delta\) and \(2W\) and also lies in this interval. Both expansions preserve the exact output. This proves the claimed integer boundary identity, bound on scores, and at most eight terms (four on each side). For a negative choice use the exact \(x=z-y\) expansion with its signs. Induction on the absolute score now shows all choices yield the same result in the strip quotient. Finally any unrestricted single-letter relation reduces to zero: if its terms all lie in the strip it is listed; if one is outside, choose the indicated replacement of that outside extreme at this same position. It becomes the other two terms before further choice-independent rewriting. Two opposite outside directions cannot occur in this single-slot relation, since the width is at least \(2W\). Thus the reduction factors through the unrestricted tensor presentation, where \(x,y\) are a free basis. It is the identity on the strip and preserves output. That proves the assertion. The same proof with \(W=1\) works on ANY integer interval containing 0 and of width at least 2, using its different lower and upper boundaries.

The following elementary padding test lifts those identities to genuinely retained ORIGINAL words. Let adjustable genuine \(C\) positions have total weight \(B\) and attain all integer sums in \([-B,B]\), and let each term's varying colored score be \(\xi\), with fixed other colored score \(s\). Fixed common positions must achieve ONE sum \(r\) in
\[
 [-M+B,M-B]\cap[-B-s-\min \xi,\ B-s-\max \xi].
\]
The two intervals intersect whenever all \(s+\xi\) are in the allowed strip and the local spread is at most \(2B\). If the fixed positions attain all integer sums in their interval, the intersection supplies \(r\). If instead they attain every EVEN integer between their extreme endpoints, it suffices that the second interval have length at least 2: either it lies wholly inside the first, or one even endpoint of the first lies in the second. Fix the outside original names and their actual vectors to achieve this \(r\). The remaining term-dependent balance uses only the adjustable original \(C\) slots. A held common \(u_i\) is always the same actual vector at its one fixed original name throughout the repair. Thus every term is an actual retained word and the displayed equation remains an exact original integral output relation. No local field kernel lift is used.

## 4. Exact good summands

Suppose a genuine \(C\) position of each weight exists in the actual summand. Reserve one of each as the adjustable pair, giving \(B=3\) and all integer sums in \([-3,3]\). If instead there are at least three genuine weight-one \(C\) positions, reserve two of them, giving \(B=2\), and leave another weight-one position fixed. The colored strip is complete in either case: the common positions include weight one, so even weight-two sums gain their intermediate integers. In the mixed buffer choice the remaining fixed sums can be even only, but the boundary repairs have spread at most 3 and the one-position repairs at most 4, so the second interval in the padding test has length at least 2. In the two weight-one reserve case the fixed common positions give every integer, and the same test still applies. These are at most two colored sites plus two adjustable ORIGINAL \(C\) sites. In the construction all output relations are ordinary integer tensor identities.

The actual raw lattice is full in each of these integral \(C/A\) summands. Expand basis tensors in their \(A\)-positions in extreme arm vectors, using \(A_-+A_+=A\) integrally. Whenever weighted absolute score exceeds the weighted padding capacity of the genuine \(C\) slots, decompose one majority arm vector using the other two complete arm lattices (any local pair spans \(A\) integrally). Every branch decreases the absolute score, since that capacity is at least 3. Fill the final score using the actual \(C\) labels, whose sums have no gaps. This gives literal integral generators of the full target in the summand.

Take any prime dividing \(d\). In the pair quotient of the summand, fix the common coordinates and pass to its colored-degree sector as above. The bounded repairs from §3 span the entire line-output kernel there. The summand has surjective actual integral output, so its true kernel reduces onto the field kernel. The prescribed true original repairs generate the image of the true \(K/P\) modulo \(p\); over the finite group killed by \(d^N\) this implies full integral generation, as every \(p\)-primary quotient is finite and cannot equal its own positive-prime multiple unless it vanishes. Thus these good summands are repaired EXACTLY. There is no independent repair choice by prime. Counting complementary output coordinates gives (2): a bad summand has no \(C_1\), or has no \(C_2\) and at most two \(C_1\).

## 5. Remaining summands: a same-weight buffer and a uniform bound

For those with no \(C_2\) and at most two \(C_1\), the entire mod-\(p\) pair-source quotient has dimension at most \(4^N(1+n_1/2+\binom{n_1}{2}/4)\), just by counting no-\(C\) states (\(u\) and the three colored lines) and at most two genuine \(C_1\) coordinates (each with two actual choices). No further repair is needed to deduce this bound.

Now take a complementary summand with no \(C_1\) but with a genuine \(C_2\). Fix the degree sector and the actual class-one colored names, of combined score \(S_1\). Suppose \(m_i\) common positions have weight \(i\). Class-one common labels give all integers \(t_1\) in \([-m_1,m_1]\); only the parity of \(-S_1\) matters. If that parity is not attained the sector is empty. Otherwise the values of \((S_1+t_1)/2\) form a consecutive interval \([\alpha,\beta]\), and the class-two colored score, now measured in weight-two units, lies in the interval
\[
             [-\beta-m_2,\ -\alpha+m_2].
\]
Reserve one genuine \(C_2\). The fixed common shifts, with class-one parity respected, attain the corresponding interval with one unit removed at each end. The one remaining adjustable original label then supplies −1,0,1 in these units. Every relation of spread at most 2 lying in the displayed strip is therefore realizable by choosing ONE fixed original outside label arrangement, using the same intersection-of-intervals argument. Some class-one common names in that arrangement are \(u_i\), but each is held fixed across that repair; class-one colored names do not change. If \(|S_1|\le2m_2\), the displayed strip contains 0 (choose \(t_1=0\) for even \(S_1\), or if parity feasible \(t_1=-\operatorname{sgn}S_1\) for odd \(S_1\)). Its width is at least 2. The unit-weight, possibly asymmetrical strip presentation from §3 now applies to the class-two colored positions, using true original circuits on at most three sites. Their quotient dimension is at most \(2^{k_2}\) for \(k_2\) colored class-two sites, and the count after summing all colored/common choices in class two is \((2+3)^{n_2}=5^{n_2}\). Class one contributes at most \(4^{n_1}\) choices. This bounds the mod-\(p\) pair-source quotient in all centered slices without asserting primitive raw output in these leftover integral summands.

For the other slices count by \(|S_1|>2m_2\). At \(\lambda=\log2\), the positive-tail weighted count factor per no-\(C_1\) position is \(2+e^\lambda+e^{-\lambda}=9/2\), from common \(u\), colored middle, and the two extreme colors; per class-two position it is \(3+3e^{-2\lambda}=15/4\), from three colored and three common options. The exponential Markov bound and reversal of signs give the last term of \(\mathcal B\). These counting bounds measure the actual repaired source quotient modulo \(p\) from above; allowing extra unused choices here only increases the bound. The ordinary raw image is free, so its quotient sequence splits as abelian groups; consequently the mod-\(p\) residual kernel dimension is no larger. Using the fixed annihilator \(d^N\) proves (1).

## 6. Boundaries and verification

[The independent companion](two-weight-charge-locality-obstruction.md) gives a sharp projected locality obstruction for larger coprime weights on the actual opposed endpoint model, even when the genuine raw span of the tested summand is primitive. It supplies explicit original integral score-preserving cross-charge relations and quantifies the necessary locality. This is complementary to the positive uniform small-weight theorem; it does not assert minimal four-site locality for weights 1 and 2, nor that the measured residual in (1) always vanishes.

**Independent checks.** Exact symbolic expansion and field elimination enumerated 227 weighted strip instances through five colored positions, all weights 1 or 2, checking 60,922 integer circuit outputs and 681 spanning assertions over the fields at 2, 3 and 7. The largest observed boundary score spread was 3, matching the proof. Matrices were constructed by the two actual rewrite orders, dropping terms only by exact equality when they cancel. These checks are finite controls; all generation and bounds in the stated working chart are proved above.
