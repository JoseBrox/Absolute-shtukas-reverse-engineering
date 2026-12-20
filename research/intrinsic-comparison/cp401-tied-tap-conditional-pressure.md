# Literal ties change conditional pressure on six CP401 stages

**Result (finite marked comparison).** On the actual [six upper-window stages of CP401](upper-two-word-joint-record.md), independent caps on the tied tap labels do not behave like independent source coordinates. The exact conditional pressure combines caps by a maximum within each literal tag and a minimum across independent origin tags. On one fixed integral graph, two tap profiles have identical cap marginals, identical exact tap entropy, identical conditional output marginals and the same unmarked Smith profiles, but different joint conditional lengths. This is a finite correction, not an identification of OpenAI's source sectors.

The six original flags (matching, quarter, signs, carry) are
\[
 (01|23,01,-+,2),\ (01|23,02,-+,3),\ (01|23,03,+-,1),\
 (01|23,13,++,2),\ (02|13,02,+-,1),\ (02|13,23,-+,1).
\]
On each of the six live origin-0 ordered tags, the high and low ports toward site 2 are the same source, while the two ports toward site 1 have entries \((x,0)\). On each origin-1 tag, both ports toward site 0 equal the same source. The origin-2 ports toward site 0 are zero. Thus with \(X_0,X_1\) the physical sums of the six respective live source tags, the outputs are \(Y_{01}=X_0+2X_1\) and \(Y_{02}=2X_0\). There is no independent read variable for the second member of a literal tie.

## Conditional length

Work over a DVR \(O\) with finite residue size \(q\) and take all independent live source digits uniform to a depth covering the requests. At a single tag with two tap caps, inconsistent residues modulo the smaller cap are impossible. A consistent pair is one residue at their maximum \(m\) and has entropy length \(m\) in base-\(q\) digits. For fixed consistent tap records the two aggregate origins each range uniformly over an affine coset. Their effective depths \(a,c\) are the minima of the six corresponding \(m\)'s, because the sum of residual ideals is the ideal of smallest depth. The origins remain independent. Subtract the inherited affine centers when computing sizes.

Let \(b,d\) be the caps of \(Y_{01},Y_{02}\), and \(\delta=v_\pi(2)\). Observing \(Y_{02}\) first changes the conditional depth of \(X_0\) from \(a\) to \(u=\max(a,d-\delta)\). Its own length increment is \(u-a\). The remaining \(Y_{01}\) variation is an affine coset of the sum of ideals at depths \(u\) and \(c+\delta\). The exact joint conditional length is therefore
\[
 u-a+\bigl(b-\min(u,c+\delta)\bigr)_+.
\]
Adding the two marginal lengths instead overcounts by \((\min(b,d-\delta,c+\delta)-a)_+\). At \(2=0\), use infinite valuation and treat \(Y_{02}\) as constant. The same formula works, with \(u=a\) and \(\min(u,c+\delta)=a\).

With the normalization of the [shared-clock pressure comparison](cp410-shared-clock-determinant-pressure.md), one uniform rounding clock commutes with minima and maxima and with translation by the integer \(\pm\delta\). Write each positive-part contribution as a difference using a maximum. Averaging the rounded differences gives the same formula on real profiles after changing the valuation offset to \(\gamma\delta/r\) and applying the common height normalization. This does not identify a real offset with an integer modulus.

## Matched-marginal witness at 2

Use zero caps at origin 0 and origin-1 high caps \((0,1,2,1,1,1)\), in lexicographic physical tag order. Compare low caps \((0,2,1,1,1,1)\) and \((1,0,2,1,1,1)\). The high and low cap multisets match and the exact joint tap entropy length is 7 in both cases. Yet \(c=0\) in the first case and \(c=1\) in the second. With \(b=2,d=3\), both pairs of conditional marginals at the zero tap records are the full residues modulo 4 for \(Y_{01}\) and the even residues modulo 8 for \(Y_{02}\). The joint image sizes are 8 and 4, respectively. The same actual matrix and all its ordinary Smith data were fixed.

The [exact replay](../../computations/check_cp401_tied_tap_pressure.py) checks all 144 physical stage/tag evaluations at both upper endpoints, then enumerates the matched-marginal witness. Run it from the repository root with Python and SymPy.
