# CP397: a cap-independent phase need not preserve the inherited cross Gram

The [signed phase construction][phase] can keep full odd caps and both one-view scalar marginals under a phase label. That does not preserve the **cross** metric of the two literal old Walsh records after conditioning on that phase. There is an exact odd numerator obstruction, valid even when the phase is allowed to depend on the actual residue data. On genuine ordered specimen words a selected full tensor cross has a sharp weaker capacity; keeping all cross entries is a different requirement.

## 1. Parity obstruction on the two unchanged old records

Keep the actual two Walsh reindexings of the [physical CP397 packet][walsh] in each fixed old label \(\lambda\). Write \(Q=7^4 11^4 19^4 23^4\), \(M=4Q\). Use \(A\) for the active original scalar record and \(B\) for the inactive record in that label. In the actual coordinates of the published involution,
\[
 \kappa_A=4u+2h+k,\quad
 c_A=s(4w+2l+2-(h\oplus\lambda)),
\]
\[
 \kappa_B=4\sigma(w)+2l+(k\oplus h\oplus l),\quad
 c_B=(-1)^{k+h}s(4\sigma(u)+2h+2-(l\oplus\lambda)).
\]
Here \(\sigma\) is the original odd-CRT block swap; \(u,w\) are independent uniform on \(0,\ldots,Q-1\), the three bits \(h,k,l\) and original sign \(s\) are independent as before. No old record or dyadic reconstruction is being changed.

Let an absolute phase be sign invariant, independent of \(A\bmod Q\), and preserve the **whole signed active \(c_A\) marginal** in this old label. By the actual self-residue sign orbit count its weights are multiples of \(1/8\); preservation at a fixed whole signed \(c_A\) permits only weights 0, \(1/2\), and 1, as in the signed phase proof. So a nontrivial phase consists of two half-mass strata. No hypothesis that phase only reads bits or ignores \(u,w\) is needed.

Work on the sign quotient with the positive \(c_A\) representative. Each fixed positive \(c_A\) occurs with \(2Q\) possible \(\kappa_A\)'s (the label fixes \(h\)). In each half-mass phase exactly \(Q\) remain, by the required whole marginal. The product \(c_Ac_B\) is odd exactly when \(h=l=1\oplus\lambda\). These conditions select exactly \(Q\) possible positive \(c_A\)'s: \(h\) is determined by its parity, and \(l\) by its literal positive magnitude modulo 4. Thus in each phase the number of odd products on the sign quotient is \(Q^2\), which is odd. The product sum is an odd integer and cannot be zero. Both signed means vanish by phase sign invariance, so this is also a centered cross obstruction. Each phase has \(4Q^2\) sign orbits, and its absolute centered cross is at least \(1/(4Q^2)\).

Consequently no nontrivial sign-invariant absolute phase can simultaneously satisfy these old cap/marginal hypotheses and make the inherited **two-record cross** zero in every stratum. Preserving the old one-view Gram is not enough. This applies to arbitrary phase functions under the stated constraints; it does not exclude changing the inactive record, using nonuniform cap dependence, or retaining only selected other readings.

## 2. Exact values for the natural whole-marginal phase

Let \(\ell=k\oplus l\). This phase preserves the whole scalar marginals of **both** old records, separately (not their joint pair). For the active record, at fixed \(\kappa_A\) the bit \(l\) is fair, and at fixed signed \(c_A\) the bit \(k\) is fair. For the inactive \(\kappa_B\), the values of \(w,l,k'=k\oplus h\oplus l\) are fixed; the remaining \(h\) is fair, and \(\ell=k'\oplus h\). For the inactive signed \(c_B\), the appropriate \(u,h,l\) and inactive sign are fixed and \(k\) is fair, with the original sign adjusted accordingly. This phase is also independent of the full odd active cap (indeed of the ordered odd low pair used in the original construction).

At fixed \(\ell\), write \(H_b=(-1)^h,K_b=(-1)^k,L_b=(-1)^l,r=(-1)^\ell=K_bL_b\). The conditional centered \(\kappa_A\kappa_B\) contribution from the dyadic offsets is the expectation of
\[
  (H_b+K_b/2)(L_b+K_bH_bL_b/2).
\]
Its terms proportional to \(H_bL_b\) have expectation zero since \(h,l\) are still independent and fair; the remaining value is \(r\). The quotient-core mean and cross terms do not add a covariance: \(u,w\) remain independent and the conditional dyadic means stay fixed. For \(c_Ac_B\) the relative sign is \(r H_bL_b\). Writing \(\chi=(-1)^\lambda\), the two unsigned amplitudes are
\[
  4w+5/2-L_b+\chi H_b/2,\qquad
  4\sigma(u)+5/2-H_b+\chi L_b/2.
\]
Only their \(H_bL_b\)-coefficient \(1+1/4\) contributes. Thus the exact conditioned \(\kappa_A,\kappa_B\) and \(c_A,c_B\) crosses are respectively \(r\) and \(5r/4\); the mixed crosses vanish by sign. The unconditioned result has zero cross, with genuine cancellation between the two clock strata.

Among phase bits depending only on \(h,k,l\), this bit is forced up to complement if both records' whole scalar marginals are preserved. Active \(\kappa_A\)-balance forces the bit to be \(l+g(h,k)\bmod2\); active \(c_A\)-balance forces \(g=k+g_0(h)\). Inactive \(\kappa_B\)-balance at fixed \(l,k'\) requires opposite values across the two \(h\)'s, so \(g_0\) is constant. A local phase bit that retains both marginal laws therefore cannot be selected by another clever function of the same three bits to cancel the cross.

## 3. Sharp capacity for the selected whole-word \(c\) cross

Work on actual ordered Cartesian words of length \(L\) with the old label fixed in each factor and **factorwise** sign invariance. Consider a phase independent of the ordered full active odd caps, preserving the whole ordered signed active \(c\)-word marginal. By the self-cap factorwise sign quotient, its weights have form \(j/8^L\). At a fixed whole signed active \(c\)-word there are \((2Q)^L\) possible \(\kappa\)-words, so the phase mass must be \(m/2^L\) for an integer \(m\).

Choose the quotient representatives with every \(c_A>0\). There are \(Q^L\) whole positive \(c\)-words for which every \(c_Ac_B\) is odd. Each such whole word has exactly \(mQ^L\) allowed \(\kappa\)-words in the phase from the required marginal. Hence the number of odd contributions to
\[
 \left(\prod_i c_{A,i}\right)\left(\prod_i c_{B,i}\right)
\]
has parity \(m\bmod2\). A zero cross in that phase (the two word means vanish under factorwise sign) requires \(m\) even. Therefore at most \(2^{L-1}\) phases are possible, even allowing unequal weights, for this **one selected full tensor cross**.

The bound is attained by keeping \(L-1\) of the actual bits \(\ell_i=k_i\oplus l_i\), and leaving one unobserved. The ordered full odd caps and both whole-word scalar marginals are preserved separately by the one-factor result. The undisclosed factor retains zero \(c_Ac_B\) cross, so the selected product cross is zero in every phase. This statement does not give zero for all mixed coordinate tensor fields or for all single-slot crosses. It uses actual ordered records (which may be retained by [the affine tap][anchor]), not claiming that the undecorated pure receiver records each phase bit. A diagonal single sign action has a different quotient and the arbitrary-phase parity bound here must not be used for it.

## 4. Full tensor cross is stronger, even within the natural bit class

For any deterministic phase of \((\ell_1,\ldots,\ell_L)\), write \(r_i=(-1)^{\ell_i}\), and \(\mu=(M-1)/2\). The original words are independent after conditioning on an exact bit vector. For any nonempty subset \(T\) of slots, test the actual tensor coordinate product that uses \(c\) on \(T\) and \(\kappa\) on its complement in each view. It is centered by factorwise sign. Its cross in a general phase is
\[
  (5/4)^{|T|}\,
  \mathbf E\!\left[\prod_{i\in T}r_i\prod_{i\notin T}(\mu^2+r_i)
       \,\middle|\, \text{phase}\right].
\]
If all such raw crosses are zero, take \(T=[L]\) first and then descend in subset size. Expanding the product, the already-vanishing expectations for strict supersets leave the nonzero factor \(\mu^{2(L-|T|)}\); hence every nontrivial Walsh moment \(\mathbf E[\prod_{i\in T}r_i\mid\text{phase}]\) is zero. By the elementary expansion of each point mass in Walsh characters the bit vector remains uniform conditional on phase, so a phase determined by that same vector must be trivial. There is no need to add a constant raw field to isolate the moments. This full-Gram conclusion is for the natural bit-only word phase class just described, not all possible raw-dependent label assignments.

There is an intermediate sharp requirement within the bit-phase class. Require zero crosses in each single slot and in the full selected \(c\)-product, but not every raw word entry. For an equal phase partition, each of its cells must balance every coordinate bit and the total parity. A two-point cell balancing every coordinate must be a complement pair. If \(L\) is odd, complement pairs also balance total parity, giving the sharp \(2^{L-1}\) phases. If \(L\) is even, no two-point cell works, and equal cell sizes are powers of two. Size four is attainable by the cosets of the span of the all-ones vector and the first coordinate vector; the first generator balances every slot and the second flips total parity. Thus the sharp count is \(2^{L-2}\) in that even case. This does not meet the whole raw tensor condition above.

These three metric requirements are therefore distinct: one-view marginal/centered Gram, a selected tensor cross, and the full centered two-view word Gram. Reading an unchanged uniform \(V\) and an independent clock establishes the first kind where stated, not the last. The result does not decide whether some different inactive re-completion can satisfy a conditioned whole metric, and does not infer a source right-period construction.

## 5. Exact attainable phase masses, and a near-orthogonal alternative

For the selected full \(c\)-word cross in §3, the admissible unequal masses are exactly the multiples of \(2^{1-L}\) summing to one. Necessity is the parity count there. For sufficiency partition the \(2^L\) equally likely original bit words into pairs of opposite total parity and group those pairs into the desired masses. The selected full product cross cancels in each pair and hence in each group; for every particular bit word the whole scalar word marginals of both views and the full active odd cap are unchanged. This gives no full-metric guarantee for those grouped phases.

On the one-letter specimen a different label can make the cross small without making it zero. Put \(\ell_g=k\oplus l\oplus g(w)\) for any Boolean function \(g\) of the actual original magnitude core \(w\). This phase is sign invariant. Both records' whole scalar marginals remain unchanged: in the active \(\kappa_A\)-fibre one can still flip \(l\) with \(w\) fixed; in the active \(c_A\)-fibre one can flip \(k\); for inactive \(\kappa_B\) use the \(h\) flip with \(w,l,k'\) fixed, and for inactive \(c_B\) the \(k\) flip at fixed inactive sign. It also preserves each record's full odd cap marginal separately. On the active cap fibre the \(k\) flip leaves \(w\) fixed (the other original core \(u\) is determined anew by the same cap); on the inactive cap fibre the \(h\) flip at fixed \(l,k'\) leaves \(w\) fixed (again adjust \(u\) within the same cap). This is not a claim of independence from both full odd tuples jointly.

For each fixed \(u,w\), conditioning on \(\ell_g\) gives the two crosses of §2 with the common sign multiplied by \((-1)^{g(w)}\). The conditional dyadic means are unchanged and \(u,w\) retain their original uniform law under the phase. Thus the two centered crosses are
\[
  (-1)^{\ell_g}\,\frac1Q\sum_{w=0}^{Q-1}(-1)^{g(w)}
  \quad\text{and}\quad
  \frac54(-1)^{\ell_g}\,\frac1Q\sum_{w=0}^{Q-1}(-1)^{g(w)}.
\]
Because \(Q\) is odd, their best magnitudes in this class are \(1/Q\) and \(5/(4Q)\), achieved by balancing the two values of \(g\) to within one. This can be much smaller than the original bit-conditioned crosses, but no amount of balancing attains zero in this class, and the arbitrary phase still faces the independent literal odd numerator obstruction.

## 6. Which stronger and weaker requirements actually separate

A nontrivial word phase can preserve the full old two-view cross if it preserves only the **factorwise** separate marginals, rather than the whole ordered active \(c\) word. Keep the actual relative high bits \(h_i\oplus h_1\) for \(i>1\), giving \(2^{L-1}\) phases independent of all old odd caps. At fixed \(h\) in one factor, the inactive \(\kappa_B\) mean is its original mean, independent of \(h\); the inactive signed \(c_B\) mean is zero. Its cross with the active vector is zero after centering at the conditional means: \(k\) is independent of \(l\) and of \(k\oplus h\oplus l\) separately, the \(cc'\) term averages to zero over \(k\), and the mixed terms vanish by \(s\). Thus the joint moment of the two one-factor raw vectors at fixed \(h\) is the product of their means with the inactive mean independent of \(h\). Tensoring across the word then conditioning on the relative high bits preserves the whole centered raw cross zero. Every single \(h_i\) is still fair in such a phase, so the individual whole scalar laws in each slot are unchanged. But the parity vector of the active \(c\)-word is constrained, so the **whole ordered \(c\)-word law** does change. This does not meet the stronger marginal requirement of §3.

There is also a concrete difference if one requires only a diagonal simultaneous sign. For \(L\ge2\) take the \(L\) phase bits
\[
  \varphi_1=k_1\oplus{\bf1}_{s_1\ne s_2},\qquad \varphi_i=k_i\ (i>1).
\]
They are invariant under simultaneous sign, independent of the full active odd word cap, and preserve the whole ordered active signed \(c\)-word marginal: in the latter conditioning the signs are fixed and the \(k_i\)'s still fair. Conditional on the phase, the sign factor in the selected \(c\)-word product has the extra \(s_1s_2\) factor, while all amplitudes are independent of these freely varying original signs. It averages to zero. This attains \(2^L\) phases for that selected cross under the weaker diagonal requirement. It does not preserve factorwise sign invariance, the entire word cross Gram, or necessarily the inactive whole marginals. Thus replacing the actual sign action by one simultaneous sign really changes the sharp test.

**Provenance.** Native-bridge and exchange-audit checked the literal parity obstruction, the selected word optimum and the full tensor test. The [exact replay][replay] checks conditional Walsh signs and finite character controls on the published bit system. No new sample is created by the argument and no Lean compilation is claimed.

[phase]: cp397-signed-phase-capacity.md
[walsh]: cp397-physical-copy-parity-and-orthogonality.md
[anchor]: cp397-affine-anchor-word-recovery.md
[replay]: ../../computations/support/cp397-phase-conditioned-walsh-gram.js
