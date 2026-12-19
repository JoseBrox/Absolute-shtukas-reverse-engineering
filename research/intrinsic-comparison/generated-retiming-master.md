# The generated retiming master keeps two short tags

Use the literal union of the positive masks **def** and **abd**. This time
work in the [generated nonunital algebra](slot-product-and-marked-pasting.md)
\(F\), not the old equalizer \(E\) or the stationary graph of its metric.
The retained full pairs \(af,be\) have totals
\[
  \text{long: } L,L+j,\qquad
  \text{short: } L+\Delta_1,L+\Delta_2 ,
  \qquad L\in I_7,\ j\in J_5,\ \Delta_i\in J_4 .
\]
The three first entries \(a,b,d\) at each weight are independent in their
physical ideals \(I_4,I_5\). These six entries and the four displayed total
parameters are the exact projection of \(F\), not a larger formal module:
fill the two missing \(c\)'s with the stipulated total, taking their hidden
totals to be \(L\). The global \(F\) test is precisely equality of the
long absolute residues, with their common coarse short residue.

Use \(C=I_7/J_5,\ D=I_7/J_4,\ K=J_4/J_5\), with physical reductions
\(C_n,D_n,K_n\) at cutoff \(F_n\). The
[CP374](unsplit-long-residue-repair.md) relative tag of short pair \(i\) is
\(-[\Delta_i]_{J_5}\); a full short pair supplies the origin for this
relative coordinate. The absolute tag is \([L]_{J_5}\) for all long pairs,
including the hidden pair. The two relative tags are independent even
though the long absolute tag is common.

## Two carried tags, one actual master

As in the [old coherent retiming](coherent-weight-retiming-receiver.md), take
\(w=U\) in the old order and \(w=V\mapsto U^p\) in the
[changed order](relative-twisted-monic-order.md), with physical tick size
\(s=1\) or \(s=p\). Let \(\sigma=w^a,\lambda=w^b\) for distinct nonnegative
\(a,b\), \(L_s=N+sa,\ L_l=N+sb,\ n=\min(L_s,L_l)\).
Each layer is retimed into its actual multiplied ideal, with its own
translated cutoff. All occurrences of \(F_n\) for an embedded/native
comparison use the inherited physical cutoff; this is not native
modulo-\(p^h\) reduction at the same numerical depth.

There are two distinct tag policies.

* **Carry the named short receiver.** Transport its short pair and its
  original absolute tag by \(\sigma\), so the latter is \([\sigma L]\) at
  \(L_s\); carry the relative tag \(-\gamma_i\), where
  \(\gamma_i=[\sigma\Delta_i]\) at \(L_s\). Independently the long receiver
  has the absolute tag \([\lambda L]\) at \(L_l\).
* **Re-anchor to the long tag.** If the retimed data have a common coarse
  class at overlap, recompute the short relative tag against \([\lambda L]\)
  there. It becomes \(-\bar\gamma_i-c\), where
  \(c=[(\sigma-\lambda)L]_{C_n}\) and the bar is restriction to \(n\).
  This is a common change of reference by \(-c\in K_n\), not transport of
  the two old relative labels. In particular it need not give zero.

Here a high master means one actual generated \(F\) section at
\(\max(L_s,L_l)\), realizing the two physical reads in their typed
multiplied rails. A tagged master must also reproduce the carried tags at
their stipulated cutoffs. The exact obstructions are
\[
  \text{raw master: }\pi(c)\in D_n,\qquad
  \text{tagged master: }c\in C_n .
\]
There is no directional extra equation here like the \(w^2\) equation in
the \(E\) master. Indeed each physical coefficient ideal is monic: in
each monic lane its coefficients form a power of \(p\) times \(O_p\).
For these ideals \(A,B\), reduction to a physical cutoff satisfies
\[
  (A+F_n)\cap(B+F_n)=(A\cap B)+F_n .
\]
Both sides have the same maximum of the two clipped thresholds.

If short is higher, start with the higher short reference \(\sigma L\)
in the long total rail \(\lambda I_7\). The lower prescribed
\(\lambda L-\sigma L\) is in that rail. Lift its coarse discrepancy in
\(J_4\cap\lambda I_7\) (raw), or its absolute discrepancy in
\(J_5\cap\lambda I_7\) (tagged), using the identity above. Add the genuine
\(\lambda j\) for the other long total. If long is higher, it prescribes
\(\lambda L\); lift the first short discrepancy in \(J_4\cap\sigma I_7\)
and add it to \(\lambda L\). Add the actual short difference
\(\sigma(\Delta_2-\Delta_1)\) for the other short total, so its independent
generated correction rail is preserved as well.
The resulting relative short tags restrict to the prescribed carried tags
exactly when \(c=0\). Free retained word values lift independently, and
hidden partners are obtained by subtraction. This proves sufficiency as
well as necessity. Neither procedure invents a higher tag for the side
that was observed only lower.

These passing profiles are reductions of passing profiles in the integral order localized at the marked prime.
For example \(c=0\) says \(w^{\min(a,b)}uL\in J_5+F_n\), with \(u\) a
unit; monic intersection lifting adjusts the preimage without changing
its source read. The raw argument uses \(J_4\) instead. This uses actual
coefficient-ideal reduction, not flat base change or the CP385 dyadic
optimizer equalizer.

## Exact tag and collapsed receivers

Put
\[
 A_m(n)=\operatorname{im}(w^m I_7\to C_n),\quad m=\min(a,b),\qquad
 L_a(t)=\operatorname{im}(w^aJ_4\to C_t).
\]
Since \((\sigma-\lambda)/w^m\) is a unit at 2 or 3, the independent
record \((c,\gamma_1,\gamma_2)\) has exact image
\[
             A_m(n)\oplus L_a(L_s)^2 .
\]
The three generators \(L,\Delta_1,\Delta_2\) realize it independently.
This is the additive image of these tests, not extra information claimed
necessary to store when all typed physical values are already given.

If instead one **collapses** each short total onto the old long absolute
mark at overlap, the two residuals are
\((c+\bar\gamma_1,c+\bar\gamma_2)\). Their exact image is
\(A_m(n)\oplus L_a(n)\), in first-and-difference coordinates.
With \(T_a=\ker(L_a(L_s)\to L_a(n))\), the map from the retained tag
record to the collapsed record has kernel
\(L_a(L_s)\oplus T_a\): choose \(\gamma_1\) and
\(\gamma_2-\gamma_1\in T_a\), and set \(c=-\bar\gamma_1\).
Thus collapse forgets a common reference adjustment and the two
unmatched higher relative reads. It neither implies nor is implied by
the tagged master test. The test images are universal additive obstruction quotients, not cardinality lower bounds
for a binary decision.

In particular multiplying an unrefined short coarse class by \(w^a\)
defines a long absolute mark only if \(L_a(L_s)=0\).
The minimal coarse refinement instead quotients \(I_7(N)\) by the
intersection of its \(J_4\)-image with the kernel of multiplication to
\(C_{L_s}\). The extra image is exactly \(L_a(L_s)\); nothing here
identifies two independently carried relative tags.
If the two shifts are equal, the master is the common scaled \(F\)
section and \(c=0\) identically; collapsing can still lose the relative
tags.

## Actual one-tick clocks and witnesses

For short multiplied by \(w\) and long unchanged, the stable
physical exponents of \(L_1\), clipped at the stated cutoff, are:

| Order | Prime | Exponents |
| --- | --- | --- |
| Old | 2 | none |
| Old | 3 | 9 |
| Shifted embedded | 2 | 25 |
| Shifted saturated | 2 | none |
| Shifted embedded | 3 | 27, 34, 41 |
| Shifted saturated | 3 | 27, 28, 29 |

These follow from the physical sum ideals \(J_4=2I_8+I_{11}\),
\(J_5=2I_{10}+I_{12}\). They are actual monic masks, not assumed
saturated masks on the embedded order. For example in the triadic
shifted comparison only 27 maps from the embedded list to the saturated
list. At physical \(N=28\), the saturated short cap is 31 and
\(T_1\) remembers 28 and 29; neither of these is in the actual shifted
embedded image.

At old \(p=3\), put \(L=j=0\), \(\Delta_1=0\), \(\Delta_2=2U^8\) on
the actual short \(be\) pair, for instance on \(e\) in chart 0312, slot 10.
Short retiming reads \(2U^9\) with the
[CP379](two-views-on-the-marked-return.md) reciprocal value \(2U^4\).
The pair still admits a tagged master. Collapse sees a nonzero long
class first at common \(N=10\), whereas at \(N=9\) the translated short
cap 10 already sees this independent tag and the overlap does not.
For a reversed implication set \(L=2U^9,\ j=0\), both
\(\Delta_i=2U^8\), at common \(N\ge10\). The collapsed residuals vanish
because \(c=-2U^9\), but the tagged master fails. Taking just
\(L=2U^8\), zero corrections, gives a raw master and no tagged master
already at \(N=9\).

In the shifted dyadic order the same short correction \(2V^8\) is sent
to \(2V^9\), in the physical layer \(U^{25}\) (up to a local unit);
it first survives at common cutoff 26. The tagged and raw masters
exist with zero reference. Collapse detects the discrepancy in the
embedded long mark but misses it in saturation. Already at common
\(N=24\) the overlap cannot see this layer, while the translated short
cap 26 keeps it. In this example even a short-tag comparison made
only at overlap misses the higher collapsed discrepancy.
These are prescribed
physical retimings, not the genuine weight-preserving site return.

[Exact controls](../../computations/check_generated_retiming_master.py)
check the named masks, the coefficient ideals and all three tag images,
and the physical asymmetric witnesses. No metric, full \(E\) equalizer,
or same-ring Frobenius assertion is implied.
