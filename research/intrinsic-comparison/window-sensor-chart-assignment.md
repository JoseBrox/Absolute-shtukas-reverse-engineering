# The same projected source can first differ in a cubic window observation

Use the [finite window presentation](window-sensor-joint-mark-fixture.md)
and the actual [labelled seed alphabet and polynomial](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L7741-L7794).
The additional observations below align the same seed label across
separate actual packet blocks and then sum; they do not assert
that the full tensor with independent labels forgets the packets.

## A fixed physical reader on three actual packets

Fix reader matching \(N=01|23\) and source site 0. Take the distinct
ordered descriptors \((0,2;1,3),(0,2;3,1),(0,3;1,2)\) of the
[actual shared-source chart](common-active-filtered-comparison.md).
Use their native rays in \(02|13,02|13,03|12\), respectively.
The fixed chart \(N\) regards all three as foreign. On its
corresponding descriptor coordinate its old functional
\(f_N=\ell_N-x\) gives \(-a_i\) on each native ray of coefficient
\(a_i\), both before and after coordinate projection to the literal
singleton source word. That projection keeps the three descriptor
labels, but deletes their native target; it is not strict support.
Only an extra physical-word sum forgets the three labels and reads
\(\sum_i a_i\). If instead one uses a single descriptor and a
fixed unprojected \(f_N\) on all three matching rays, one ray is
its own and has value zero. With at most two nonzero inputs,
\(2S_3=3S_1S_2-S_1^3\) for the power sums \(S_j\). Hence that version
cannot give an exact cubic-only separation.

Use \(a_i\in\{0,1,\zeta,\zeta^2\}\) in
\(O=\mathbf Z_2[\zeta_3]\). In the source-defined finite polynomial
take the same \(U,D\), normalize \(c=1\), and align the same labelled
numerical seed \(w\) on all three blocks. For each packet the
baseline-corrected row \(j\) is
\[
             U^j\left[(-a_i+Dw)^j-(Dw)^j\right].
\]
Forget the packet label by addition after this diagonal seed
alignment. If we instead sum the physical source **before**
applying one sensor (with its own zero-input baseline removed),
the difference at degrees one, two and three is, respectively,
\[
  0,\qquad U^2(S_2-S_1^2),\qquad
  U^3[-(S_3-S_1^3)+3Dw(S_2-S_1^2)],
 \qquad S_j=\sum_i a_i^j .
\]
Thus \((1,\zeta,\zeta^2)\) and \((0,0,0)\) give exactly the same
raw physical sum and all these coefficient observations through
power two. At power three the difference is the pure term
\(-3U^3\) for each seed label, a dyadic unit after removing the
formal \(U^3\). This is a true change of what is observed, not
a change of variables or a claim that the labelled input arrays agree.
In fact the exact raw sum alone distinguishes 19 of the 20 unordered
length-three records, with just this two-way collision. A single bit,
\(S_3\bmod2\), suffices when that exact raw sum is also known.
With independent seed tuples the collision need not persist through
power two: seeds \((1,1,\zeta)\) give a unit coefficient
\(\sum_i w_i a_i=(\zeta-1)\zeta^2\) in the mixed quadratic term.

## Sharp weighted coefficient cutoffs

Use weighted coefficients of formal \(U,D\), not their numerical
evaluation. Write \(a=v(U)>0,\ d=v(D)>0,\ v(2)=1\) and retain
coefficients of valuation strictly below the cutoff, including the
monomial weight \(ia+jd\) on \(U^iD^j\).
Among packet assignments of a fixed length \(n\le3\), the receiver
recovers the unordered packet multiset, not the source labels.
For differences \(\delta_j\) in \(S_j\), conjugation gives
\(\delta_2=\overline{\delta_1}\) and equal valuation. The earliest
difference over coefficient rows through power three has valuation
\[
     \min(\mu+v(\delta_1),\ \nu+v(\delta_3)),
\]
with missing differences of valuation infinity. The three
observation types give the following constants.

| Observation | \(\mu\) | \(\nu\) |
| --- | --- | --- |
| Keep each separate aligned seed label after summing packets | \(a\) | \(3a\) |
| Trace over the full labelled seed leg | \(\min(a+v(M),\,2a+d+1,\,3a+d)\) | \(3a+v(M)\) |
| Deduplicate numerical seed values, then trace | \(a+v(\ell)\) | \(3a+v(\ell)\) |

Here the actual full seed multiplicity is \(M=\prod_q m_q\)
with first and second seed moments 1, and the deduplicated
alphabet is the full group of order \(\ell=\operatorname{lcm}_q(m_q-1)\)
with both moments zero. The first trace term in \(D\) at power
two weighs \(2a+d+1\); the coefficient at power three in \(D^2\)
weighs \(3a+2d\) times \(\delta_1\) and is strictly later than
the \(D\) term of weight \(3a+d\) times \(\delta_2\).
Pure quadratic coefficients are also later than the corresponding
pure linear coefficient. This proves the earliest-difference formula
without comparing evaluated terms of equal weight.

The least **strict threshold** needed uniformly is \(\mu\) for
\(n=1\), \(\mu+1\) for \(n=2\), and
\(\max(\mu+1,\nu)\) for \(n=3\). Indeed \(S_1\bmod2\)
suffices at length one. At length two \(S_1\bmod4\) determines the
nonzero counts: a collision forces the differences of the three
nonzero counts congruent modulo four, which is impossible for a
nonzero difference with at most two positive entries counted with
multiplicity and at most two negative. At length three also use
\(S_3\bmod2\); the common residue of the count differences must
then be even. A nonzero common even residue requires total positive
or total negative count difference at least four, again impossible.
The threshold for the first term is sharp by taking two copies
of 1 versus two copies of \(\zeta\) (and padding by zero as needed);
the difference of the cubic sums is zero. At length one use
the two distinct units directly. The root triple versus all-zero
exhibits sharpness of the cubic threshold at length three.

For example, the actual \(b=2,\ q=2,3,\ (m_2,m_3)=(4,9)\)
with \(a=1/4,d=1/2\) gives length-three thresholds
\(5/4,11/4,17/4\) respectively. With only the actual \(m_2=4\)
slot, the deduplicated multiplicity three is a unit. Thus
deduplication loses the mixed coefficient channels, not necessarily
every early observation. None of these sharp finite coefficient
thresholds identifies the source's limiting window price.

## One fixed coordinate on two different literal cuts

For a single descriptor at source 0, write \(v_i=x+L_i\).
The low differences \(2(v_1-v_2)\) and \(2(v_3-v_1)\) occur
after summing their two true chart spaces and keeping the literal union
of the positive outside bits \(\{1,2\}\) or \(\{1,3\}\), respectively.
Both unions delete the source and keep the same \(L_1\) row,
without transporting that row to another name. These two source
projections are zero, and the common literal \(L_1\) reads 2 modulo
four in both cases. The actual old \(f_1=\ell_1-x\) gives \(+2\)
and \(-2\). Their pure squares agree and the normalized labelled
quadratic rows agree modulo eight, although a strong labelled
linear read distinguishes them.

For the \(m_2=4,\ a=1/4,\ d=1/2\) trace, their earliest
coefficients that differ through powers one, two, three have
weights \(17/4,4,15/4\) respectively (the \(D^2\) coefficient
of the cubic is first). Thus for \(15/4<N\le4\) this single
old coordinate has the cubic-first trace distinction without
aligning three packet blocks. This is a different observation:
it is not exact coincidence of all labelled raw reads.

[Exact controls](../../computations/check_window_sensor_chart_assignment.py)
check the placement, signed polynomial identities and finite
thresholds over the integral Eisenstein coefficient basis.
