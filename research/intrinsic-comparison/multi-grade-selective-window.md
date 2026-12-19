# The first two walls of the common absolute grade

Keep the actual 168-row pinned carrier and all carried marks from
the [common absolute cutoff](tag-mixed-global-grade-record.md).
Write \(b=-2(p+4q)-1,\ D=2p-8q+a\) in the old score parameters.
The previous selective window was
\[
             L=b+f-D<\tau\le U=b+8q-f .
\]
This note tests the actual lower and upper adjacent windows, at
one numerical cutoff shared by every matching, phase and descriptor.
No independent per-descriptor retuning is used.

## The lower window

At or below \(b-f-D\) every stage is full on this placed carrier.
On
\[
             b-f-D<\tau\le b+f-D
\]
only the low-fill crossed stage of the uncarried outside source
can omit its native low axis. If the moving sign is plus, that
axis is the old \(H_i\), and the negative outer phase imposes
\(H_i=0\). If the moving sign is minus, the positive outer phase
imposes \(L_i=x\). The high-fill native low is admitted at the
closed upper endpoint. The carried outside source has a baseline
larger by two; the active sources of an uncrossed matching have
baseline larger by \(2(p+4q)\). Their low coordinates are still
above this window, by the certified score inequalities.
Every subset of these lower constraints is attainable using the
crossed selective marks, on all six descriptor tags of its source.

For the **labelled projection** of a common literal conjunction,
the projection of any mixed intersection now equals the
intersection of the individual projections. If a source is visible,
the same \(x\) is already given to all constraints; assign omitted
coordinates \(H_i=0\) or \(L_i=x\) as required. If a source is
hidden, a literal conjunction sees at most one arm: at most one
visible \(L_i=x\) condition has to be fitted, with every other
constraint either an independent zero or on an omitted target.
Hence a common old lift exists by inspection. There is no
division, and the argument works over every coefficient ring.
The resulting sharp free ranks are just the visible row counts:
78 for a positive bit (42 from its source site and 12 from each
other site), 90 for a negative bit (30 each on three sites),
24 for two positive bits, and six for one singleton source word.
These are minimal by factoring the surjective visible projection.
This does not say a source-deleting **union** of literal words
retains at most one arm. When it sees several arms, the independent
\(L_i=x\) constraints can equate different retained axes, so a
latent-source record may still be necessary.

For **full physical-word sums** the same lower grades have a
different arity threshold. Observe all four singleton sums and
all six pair sums. For at most three individual stages each
physical pair word retains at least one of its four origin/side
axes free, so every pair residual is independent after the singleton
sums are supplied. Therefore the ten physical word sums themselves
are exact for these lists. Four named stages can constrain
all four axes on one word, forcing its pair word to be the sum of
the two incident singleton readings. Let \(\rho\) be an arbitrary
shared linear record factoring those ten sums, and \(k\in\ker\rho\).
The four singleton components of \(\alpha(k)\) vanish, where
\(\alpha\) sums tags separately by source in each of the seven rows.
For any chosen target \(t\), choose a representative satisfying
the other three definite constraints on its word. Change its
\(t\)-coordinate by the corresponding component of \(k\) so
that subtracting \(k\) satisfies the fourth constraint.
Its physical word read differs from the true pinned value by
the aggregate \(k_t\) at that origin; thus exactness forces every
such sum to vanish. Consequently \(\ker\rho\subseteq\ker\alpha\).
The 28-coordinate \(\alpha\)-record suffices by the same-source
stage placement and is minimal. The sharp ranks are ten for
up to three stages, 28 for four or arbitrary lists. This
comparison keeps every singleton sum visible, not a
source-deleting aggregate mask.

More explicitly, on a list of \(q\) lower-window stages the
true full word image is the primitive graph
\(Y_{\{s,i\}}=X_s+X_i\) at each pair word whose four slots
are all pinned; every other pair sum is free. The codimension
is at most \(\min(6,\lfloor q/4\rfloor)\), attained by selecting
four pins per pair on disjoint lists of pair words.

## The upper window

The next exact window is
\[
                    b+8q-f<\tau\le b+2a-f .
\]
For a crossed matching \(sn|jk\), quarter \(\{n,j\}\),
carrier \(k\), the uncarried outside source \(s\) is the
only affected sector. The actual equations by moving and outer signs are:

| Moving / outer signs | Equations in sector \(s\) |
| --- | --- |
| \(+,+\) | \(H_n=x\) |
| \(+,-\) | \(H_n=0\) |
| \(-,+\) | \(L_n=x,\ H_j=L_j=0\) |
| \(-,-\) | \(L_n=0\) |

Thus the new absence in the \((-,+)\) row is both coordinates
on the foreign quarter arm \(j\), not another copy of the
native low. Either foreign arm other than \(s,n\) can be chosen
by changing the spectator. For an uncrossed matching,
high-fill signs give the full carrier. With low-fill mixed phases,
the uncarried outside source is zero and both targets at its
positive quarter endpoint are zero; the carried source is full.
Each quarter-site source has its native low omitted: moving
plus gives \(L_n=0\), moving minus gives \(H_n=x\).
These are actual simultaneous changes at one cutoff, not
stages compared at different grades.

For completeness there are two inner walls of the old interval
for the **uncrossed** low-fill marks:
\(c_1=b+16q-a-f\) and \(c_2=b-f\), with
\(L<c_1<c_2<U\). The quarter-source native low is admitted
at \(c_1\) and omitted just above it. At \(c_2\) the uncarried
outside source is still admitted, and it is omitted just above.
Crossed selective probes do not change throughout this interval.
The inner walls do not change the stated pair rank.

Throughout the old interval \((L,U]\), for any actual mark
each descriptor stage is full or imposes at most one of
\(t=x,\ t=0,\ x=0\). Above \(\tau_*=b-f\) a previously full
uncarried inactive sector can impose the last equation, but
all its targets remain available there. The uncrossed stage content thus need not stay fixed throughout
that whole interval; the uniform CP396 **selectivity** statement is
for the specified crossed probes. This does not change
CP396's pair-record bound: if such a zero-source stage is
one of two stages, its whole effect is already seen in the
retained source value. For two target constraints on the same
hidden axis, resetting an unobserved source is still legitimate
when both constraints on that plane are spent on that axis.

Above \(U\), by contrast, **pairs already force the full
seven directions** on each observed descriptor, permitting
arbitrary tag mixing in the receiver. For a visible source,
compare a tied stage with the corresponding zero stage on a
hidden target. The test vector with source and target both
\(k_t\) is zero on the additional foreign arm if that stage
has one. For a hidden source and a visible arm \(m\), compare
the \(L_m=x\) stage with a foreign zero arm and the pure
\(H_m=x\) stage; their visible pair must be diagonal, so the
same-record displacement forces \(k_x=0\) in this descriptor.
For a hidden target \(t\) on arm \(j\), choose as first stage
\(L_m=x\) with both \(j\)-axes zero. As second stage take
\(t=x\) on \(j\): the \(H_j\) case is pure, and the \(L_j\)
case can use the third arm as its extra zero. In each
source-\(s\) descriptor choose \(x=L_m=k_x-k_t\) and
both \(j\)-axes zero in the first representative. If needed,
put the kernel's third-arm entries on that arm, which is
free in the first stage. Subtracting the kernel vector
gives a representative in the second stage. The true pair
instead forces \(x=L_m=0\), exposing \(-k_t\) in the
observed tag. This proves sharpness over any coefficient
ring, not just for coordinate records. The other source
sites of these test stages are full. For sufficiency keep
the full observed descriptor planes, and zero-fill the others;
every stage is a direct sum over descriptor planes.

For example, the positive bit cut has sharp required ranks
78 in the lower window (all lists), 96 for pairs and 168
for triples in the middle window, and 168 already for pairs
in the upper window. A retained pair word gives
24, then 36 for pairs or 84 for triples, then 84 for pairs.
The upper endpoint is included: the low-fill source itself
is at its grade there. The drop of that source just above it
is a different comparison.

[Exact controls](../../computations/check_multi_grade_selective_window.py)
replay the old pinned rows at both absolute grade walls.
