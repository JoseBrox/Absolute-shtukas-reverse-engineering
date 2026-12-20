# Both released cubic comparisons on the same marked witness at arbitrary short widths

**Result (scoped native source comparison).** Extend the [CP409 marked cubic selector](marked-cubic-selected-255.md) on the same positive cyclic cubic fibre. Select a first split prime above the two actual source cutoffs. The two prescribed rational open intervals at the short embeddings may then be *arbitrarily narrow*. Choosing a second split prime after the widths are supplied gives a single marked parameter that clears both thresholds and independently satisfies both comparisons, including every condition-260 finite set and frame. The auxiliary prime and height may grow with the reciprocal widths. There is no upper height bound in the first prime alone and no transfer to arbitrary source inputs.

## Field, cutoffs, and compatible marks

Use \(K=\mathbf Q(\theta)\), \(f(\theta)=\theta^3+\theta^2-2\theta-1=0\), with integral discriminant 49 as in the [original cubic comparison](real-cubic-two-deletion-places.md). Fix \(t\ge1\), put \(\delta=1/(t+1)\), and start with any compatible nonempty integral ideal coset \(u_*+J_0\) of norm \(D=NJ_0\). This may include the dyadic mark and other finite marks; the new primes avoid \(D\). The two short embeddings are named and the long one remains positive and large.

Let \(A_{255}\) and \(A_{260}\) be the actual independently chosen constants in the released [computable statements 120 and 127](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/11-abc-roth-subspace-class-groups/src/P/AbcPolynomialMethod/SubspaceTheoremEstimates/CCComputable.lean#L150-L171), using \((n,q,d,t)=(3,4,3,t)\) and \((n,d,t)=(3,3,t)\). In the source the respective functions are `maxInProof_32 (maxInProof_89) factorialInProof_108` and `kappa39 explicitBounds_103 kappa34 (kappa33 kappa32) (kappa35 kappa34) kappa36`. Write \(A=\max(A_{255},A_{260})\).

Use \(C_*=7\cdot454\). Choose split \(p>\max(D,C_*,2^{24A})\) and select one degree-one place above it. For the now supplied intervals in \((1/4,2/3)\), let \(W\) be their exact width product. Define
\[
 \Gamma_1=8/3,\qquad \Gamma_t=(9/20)(7/3)^{t+1}\quad(t\ge2).
\]
Choose a new split prime \(q>\max(p,C_*,D,\Gamma_t(4C_*D/W)^t/p)\), with one selected place. The split-prime choices have an elementary finite specification: for an integer bound \(M\ge7\), every prime dividing \(f(M!)\) is greater than \(M\), since the residues at primes up to \(M\) are \(-1\). Such a prime has an unramified degree-one place given by the root \(M!\); it splits completely in this cyclic cubic field. Take the least prime divisor if a deterministic choice is wanted.

Impose divisibility once at the two selected ideals \(\lambda_p,\lambda_q\), using CRT with the prescribed old coset. The combined ideal \(J=J_0\lambda_p\lambda_q\) has norm \(Q_J=Dpq\). In the long embedding use \((L,2L)\) with \(L=C_*Q_J/W\). The seven disjoint open subboxes of equal long width have volume \(454Q_J>(999/130)^3Q_J\); the [exact covering theorem](cp409-open-box-covering.md) supplies a point of the coset in each. The six unwanted congruences are the squares of the selected ideals or the two siblings at each rational prime. Each is one subcoset of norm \(p Q_J\) or \(q Q_J\), and meets the whole box in at most one point. Otherwise a nonzero difference would have absolute norm less than the full box volume \(C_*Q_J\), contrary to ideal divisibility. One point therefore retains all prescribed marks, with order exactly one at both new selected places and no sibling dividing \(u\). This is a finite selector by bounded enumeration in the integral basis, as in CP409. It has no claimed height control independent of \(q,W\).

## Same-point gate and all-frame comparison

Put \(b=u+1\), \(c=2u+1\), and choose
\[
 x=(c,-2ub,uc,-b),\qquad y=(-2ub,uc,-b).
\]
The factors \(u,b,c\) are pairwise coprime and both lists are primitive at every finite place since \(uc\equiv1\pmod b\). The sums of two of the entries are, up to sign, \(1-2u^2,bc,u\); none vanishes here, and all other proper subsums are covered by complements. The four simplex forms on \(y\), up to signs, are the three coordinate forms and their sum; every retained triple has determinant a unit, and the form list has height zero before the source's field-discriminant term.

For the long embedding \(v\) and short positive values \(s_1,s_2\), set
\[
 H(v)=2v(v+1),\qquad C(s)=1+2s,\qquad B(s)=(1+s)\max(1,2s).
\]
The tail maximum switches at \(s=1/2\), and the deleted coordinate is the full maximum at both short places. Hence \(e^{3h}=H(v)\prod_i C(s_i)\) and \(e^{3h_y}=H(v)\prod_i B(s_i)\), with no finite height term. The [same-fibre annihilator formula](same-fibre-255-260-gates.md) gives
\[
 \rho_K(y)=\min\!\left(\tfrac13\sum_\sigma\log(1+\sigma u),
                      \tfrac13\sum_\sigma\log\max(1,2\sigma u)\right),
\]
and their sum is \(h_y\). Each is greater than \((\log v)/3\). Since \(v>p\) and \(49e<256\), they each exceed \(A(1+\log49)\). The same point thus passes the strict height and annihilator gates of [255](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/11-abc-roth-subspace-class-groups/src/P/EffectiveHeightBounds/FormHeights/ComputableComputableCondition.lean#L73-L84) and the separate strict height gate of [260](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/11-abc-roth-subspace-class-groups/src/P/EffectiveHeightBounds/FormHeights/ComputableComputableCondition.lean#L55-L66). Condition 260 has no annihilator assumption.

By the [exact cubic frame optimization](real-cubic-two-deletion-places.md#the-exact-optimized-source-test), the maximum normalized condition-260 expression after subtracting its finite-set term is \(3h_y+h-R_{\rm clip}\). At finite places the maximizing set includes exactly positive excesses \(\max(k_{\mathfrak p}-3,0)\) and may include ties; the local maximizing frames omit a unit. At infinity they omit the largest absolute coordinate. Thus \(R_{\rm clip}\ge h-\delta h_y\) suffices for **every** frame and finite subset. It implies the weaker 255 inequality \(R_{\rm clip}\ge(1-\delta)h_y\).

Indeed the sharp supremum of \(C(s)^{t+1}/B(s)\) on the designated short band is \(\Gamma_t\): it increases below \(1/2\); above that threshold the sign of its derivative is that of \(2(t-1)s(1+s)-1\). Hence, using \(v<2C_*Dpq/W\),
\[
 e^{3(t+1)(h-\delta h_y)}
   = H(v)^t\prod_i C(s_i)^{t+1}/B(s_i)
   < \Gamma_t^2(4C_*D/W)^{2t}(pq)^{2t}
   < (pq)^{2t+2}.
\]
Each chosen place supplies exactly two units before clipping, since \(u\) has order one and \(b,c,2\) are units there. Thus \(R_{\rm clip}\ge(2/3)\log(pq)>h-\delta h_y\). This verifies both conclusions **without invoking** either source theorem on this witness.

The [exact hostile replay](../../computations/check_marked_cubic_all_frame_selector.py) checks the finite/all-frame optimization on the old small cubic fixture, and is not an evaluation of either released cutoff. The existence argument, not the toy arithmetic input, gives the proof-selected witness above.

[Quantitative refinement: three split places of one auxiliary prime](marked-cubic-three-sibling-auxiliary-prime.md).
