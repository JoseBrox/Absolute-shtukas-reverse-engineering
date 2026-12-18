# A sharper powerful-parts envelope and the missing marked maximum

**Status.** Reusing the pinned external radical lower bound, this sharpens the elementary block multiplier and extracts an explicit exponent tending to 2 from the actual tower constant. Genuine Pell blocks rule out any exponent below 2 for blocks of length at least two. A small omitted invariant recovers the authoritative local powerful-parts reading; to commute with restrictions it must include the location of a unique maximum, not just its value. No global height proof or new Lean replay is claimed.

## 1. What the pinned proof's lower bound buys

Write \(x_i=n+i\), \(P=\prod_{i=1}^k x_i\), \(S(n,k)=\prod_i P_2(x_i)\), with \(P_2(x)=\prod_{v_p(x)\ge2}p^{v_p(x)}\). The source is the `IocCondition` conjunct of [Alpöge's further `ExplicitAbcConsequences`](https://math.mit.edu/~drew/alpoge-anon-claude/further/index.html#explicitabcconsequences), readable verification pin `91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14`. Its [actual inequality proof, lines 25–60](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/05-szpiro-fueter-polya-faltings-cosets/src/P/ExplicitAbcCorollaries/PowerFreeValueCounts/IocNaturalRadical.lean#L25-L60) invokes the **separate** radical lower bound with parameter \(2j+1\) and uses \(P\le((k+1)n)^k\). The [bound definitions, lines 52–60](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/further/statements/ExplicitAbcConsequences.lean#L52-L60), [tower substitution, lines 8–15 and 32–40](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/05-szpiro-fueter-polya-faltings-cosets/src/P/AbcPolynomialMethod/TowerConstants/AbcStatementTower.lean#L8-L40), and [tower convention, lines 8–10](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/05-szpiro-fueter-polya-faltings-cosets/src/P/AbcPolynomialMethod/AbcStatements/Tower.lean#L8-L10) give the constants used below. We are reusing those radical bounds, not deriving them from an atlas.

Let \(C_{k,t}\) be the source constant `factorialInProof_60 abcStatementTower_4 k t`, so its input reads \(n^{k-1-1/(t+1)}\le C_{k,t}\operatorname{rad}P\). The sharp elementary slack factor \(D_k\) from [CP-269](alpoge-consecutive-powerful-parts-packet-grading.md) satisfies
\[
 D_k=\frac{(k!)^2}{\operatorname{rad}(k!)^2\prod_{i=1}^kP_2(i)} .
\]
Indeed its local minimum is exactly the local slack of the reference block \(1,\ldots,k\), and CP-269 realizes those minima at positive starts too. Therefore, writing \(A_k(n)=\prod_{i=1}^k(1+i/n)\), the actual source lower bound immediately gives the **pointwise** improved envelope
\[
 S(n,k)\le \frac{C_{k,2j+1}^2}{D_k}\,A_k(n)^2\,n^{2+1/(j+1)}. \tag{1}
\]
The factor \(A_k(n)\) decreases to one; \(A_k(n)^2\le\exp(k(k+1)/n)\) by \(\log(1+x)\le x\). The uniform elementary prefactor is now exactly bounded by
\[
 \frac{(k+1)!^2}{D_k}=(k+1)^2\operatorname{rad}(k!)^2\prod_{i=1}^kP_2(i), \tag{2}
\]
instead of the source's \((k+1)^{2k}\). Only the **elementary factor** is improved, not the large external constant \(C_{k,2j+1}\). In particular (2) grows at most exponentially in \(k\) up to \((k+1)^2\): a dyadic binomial-coefficient argument gives \(\sum_{p\le k}\log p\le4k\log2\), since the primes between \(m\) and \(2m\) divide \(\binom{2m}{m}\), and the sum up to the next dyadic endpoint telescopes. Also
\[
 \log\prod_{i\le k}P_2(i)
 =\sum_p\log p\left(2\lfloor k/p^2\rfloor+\sum_{a\ge3}\lfloor k/p^a\rfloor\right)
 \le 3k\sum_{m\ge2}\frac{\log m}{m^2}<4k.
\]
The last estimate follows by comparing the decreasing integrand with its integral starting at 2. For \(n\ge N_0\) one can use just \(A_k(N_0)^2\), or \(\exp(k(k+1)/N_0)\), instead of \((k+1)!^2\); finite smaller starts can be checked separately. The \(k,n\) dependence in this decay is explicit, and cannot be treated as uniform if \(k\) grows too fast relative to \(n\).

### An explicit adaptive rate from the pinned tower

Let \(\mathsf T_0(x)=x,\ \mathsf T_{r+1}(x)=2^{\mathsf T_r(x)}\), \(H_k=k(1+(k+1)!)\), and \(a_k=400(k+7)^2\). For \(J=j+1\), the actual constant in (1) is
\[
 C_{k,2j+1}=3^{H_k\mathsf T_3(a_kJ+a_k/2+4)}+1 .
\]
The \(+7\) is from the source's use of \(T(k+1,t)\). For the integer \(L=\lfloor\log_2^{(4)} n\rfloor\) (equivalently four successive integer binary logarithms), assume \(L\ge4a_k\), and choose \(J=\lfloor L/a_k\rfloor-2\). Then \(J\ge2\), \(1/J\le a_k/(L-3a_k)\), and the argument of the tower is at most \(L-1\). Thus
\[
 \frac{\log_2 C_{k,2j+1}^{\,2}}{\log_2 n}
 \le \frac{2}{\mathsf T_3(L)}+4H_k2^{-\mathsf T_2(L)/2}\le\frac1L .
\]
For the first inequality, \(\log_2 n\ge\mathsf T_3(L)\) and \(\mathsf T_2(L-1)=\sqrt{\mathsf T_2(L)}\le\mathsf T_2(L)/2\). For the second, \(H_k\le2^{a_k}\), \(a_k\le L/4\), and both \(\mathsf T_2(L)/2\) and \(\log_2\mathsf T_3(L)\) exceed \(2L\) in this range. The log contribution of \(A_k(n)^2\) divided by \(\log_2 n\) is also at most \(1/L\), by \(2k(k+1)\le n\). Substitution in (1) yields
\[
 S(n,k)\le D_k^{-1} n^{\,2+a_k/(L-3a_k)+2/L}. \tag{3}
\]
This is an explicit, computable varying exponent from the pinned constants; it tends to 2 when \(k\) is fixed, or more generally when \(k^2=o(L)\). The threshold involves four iterated logarithms and is enormous. It offers no fixed power saving below 2.

### The limiting power is a genuine obstruction, not just a coarse proof

For any \(k\ge2\), use positive Pell solutions \(m_t+s_t\sqrt2=(3+2\sqrt2)^t\). Here \(s_t\) is even, so both \(2s_t^2\) and \(m_t^2=2s_t^2+1\) are powerful. On the actual block starting at \(n=2s_t^2-1\), \(S(n,k)\ge(n+1)(n+2)\), with \(n\to\infty\). No uniform exponent smaller than 2 is possible even at fixed \(k\). One can also retain the fixed powerful parts of the offsets \(2,\ldots,k-1\): choose a modulus \(M\) with \(v_p(M)>\max_{i<k}v_p(i)\) at all \(p\le k\) and take a subsequence of powers of \(3+2\sqrt2\) equal to 1 modulo \(M\) in the finite ring. Then \(s_t\equiv0\pmod M\), and the subsequent block entries have the same small-prime orders as their offsets. This gives \(\limsup S(n,k)/n^2\ge\prod_{i=2}^{k-1}P_2(i)\). It does not decide whether a constant times \(n^2\) always suffices. For \(k=1\) the sharp power is trivially 1, since \(P_2(n+1)\le n+1\) and equality holds for squares.

## 2. Exact isolated-power augmentation, with restriction marks

For an actual block at a prime \(p\), put \(m_j=\#\{i:v_p(x_i)\ge j\}\) and \(w_j=(m_j-1)_+\), the already recovered packet correlation grade. Let \(r_p=\max_i v_p(x_i)\) and \(L_*=\operatorname{lcm}(x_1,\ldots,x_k)\). Then \(m_j=w_j+\mathbf1_{j\le r_p}\), so the exact local powerful-part exponent becomes
\[
    v_p(S)=r_p\mathbf1_{r_p\ge2}+2w_2+\sum_{j\ge3}w_j. \tag{4}
\]
The omitted global integer for this one block readout can therefore be taken as \(P_2(L_*)\) (or the whole lcm if its radical is also needed). In fact
\[
  P_2(L_*)\le S(n,k)\le P_2(L_*)\prod_{i=1}^{k-1}P_2(i). \tag{5}
\]
Apply \(w_j\le\lfloor(k-1)/p^j\rfloor\) for all \(p,j\) and use (4). The constant in (5) is exactly attained, for \(k\ge2\), when \(n+1=(k!)^2\): the endpoint bound makes all correlation grades maximum simultaneously as in CP-269. Thus the global height problem can equivalently be stated for this isolated powerful lcm, up to sharp block constants. Equation (4) is an exact readout after supplying the new datum; it cannot estimate that datum from the original packets.

**What has to be marked for restrictions.** At any finite cap replace all valuations by \(a_i=\min(H,v_p(x_i))\). In the labelled quotient
\[
 W=\left(\bigoplus_i\mathbf Z/p^{a_i}\right)/\Delta(\mathbf Z/p^{\max a_i}),\qquad e_i\text{ the marked coordinate generator},
\]
the annihilation order \(o_i\) of the class of \(e_i\) is precisely
\[
                o_i=\min(a_i,\max_{j\ne i}a_j),\qquad \max\varnothing=0. \tag{6}
\]
Indeed \(p^t e_i\) is diagonal exactly when the corresponding scalar is divisible by all the other \(p^{a_j}\) and is \(p^t\) mod \(p^{a_i}\). Thus all exponents are read except possibly the **unique** maximal one. If the newly supplied \(r=\max a_i\) equals \(b=\max o_i\), all exponents are already recovered (a tied maximum). If \(r>b\), one extra marked index \(i_*\) attaining \(r\) is sufficient: set \(a_{i_*}=r\) and \(a_i=o_i\) otherwise. It is also necessary in the precise sense that any label in \(\{i:o_i=b\}\) is indistinguishable from the others on \(W\), even retaining all its generators. Raising that label to \(r\) changes nothing in the labelled quotient presentation \(p^{a_i}e_i=0,\ \sum_i e_i=0\); the other labels already force its clipped relation \(p^b e_i=0\). The fibre of the augmentation by the max **value** has exactly those possible labels, so there are at least that many outcomes to distinguish if all singleton restrictions are to be recoverable. The worst \(k\) choices occur on genuine blocks: for \(p>k\) force any selected \(n+i\) to have valuation \(r>0\) by congruence mod \(p^{r+1}\), and all others remain units.

For example at 7 the actual blocks \((49,50,51)\) and \((48,49,50)\) have the same max value 2 and identical zero marked quotient, but their first-slot contribution to the powerful part is 49 versus 1. Both can be replaced by arbitrarily large blocks that also share any declared background prime record away from 7, by CRT. The *located* maximum and the marked quotient reconstruct the valuation vector, so restriction to a subset, duplication, and coordinate/alphabet permutation are functorial by reindexing and recomputing the new maximum. Ties need no chosen index, and the unique hidden maximum has a canonical label. The quotient maps themselves commute with deleting coordinates because the diagonal relation maps to the new diagonal relation. This is not a claim that unit cancellation is inferred under arbitrary mixing of values: at 5 the genuine blocks \((2,3)\) and \((3,4)\) have the same zero valuation record and augmentation, but the integer basis change \((x,y)\mapsto(x+y,y)\) gives first-slot valuations 1 and 0. Such a change needs unit-residue data, and need not be one of the allowed physical reindexings. Exact all-prime values of positive integers carry other information; the failure here concerns the local packet interface.

**Checks.** The standalone checker computes (2), (4) and (5) on exact blocks and Pell examples, verifies the pinned-constant argument symbolically in its small integer parameters, and enumerates labelled quotient exponent recovery and the hidden-anchor ambiguity. It does not attempt to compute or rerun the enormous external height proof.

[Exact checker](../../computations/check-alpoge-powerful-part-envelope-and-max-anchors.py).
