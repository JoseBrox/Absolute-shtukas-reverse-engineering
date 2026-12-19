# Exact raw and cubic precision for window packet multisets

Use the [actual labelled finite window](window-sensor-chart-assignment.md)
with \(O=\mathbf Z_2[\zeta_3]\) and possible input coefficients
\(0,1,\zeta,\zeta^2\). The receiver aligns a common seed label across
the packet blocks and adds, so that it retains an unordered multiset
rather than the original tagged input tensor. We first give the count
calculation for a declared packet size \(n\), then specify actual
four- and six-packet placements and the finite source powers used.

## Exact precision for the two residues

Write \(S_j=\sum_i a_i^j\) for the packet power sums. Let
\(d_1,d_2,d_3\) be the changes in the three nonzero symbol counts
between two packets. Then
\[
  \Delta S_1=(d_1-d_3)+(d_2-d_3)\zeta,\qquad
  \Delta S_3=d_1+d_2+d_3 .
\]
An integer difference vector is feasible at size \(n\) exactly
when both its positive mass and its negative mass are at most \(n\);
use zeros to pad on both sides. For raw depth \(h\) and cubic depth
\(k\), a nonzero collision exists at minimum packet size
\[
                             \min(2^h,\,3\cdot 2^k).
\]
Here depths are nonnegative integers; depth zero imposes no
congruence. The two upper bounds come from \((2^h,-2^h,0)\)
and \((2^k,2^k,2^k)\).

For the lower bound a collision requires the three \(d_i\) to be
congruent modulo \(2^h\), and their sum divisible by \(2^k\).
If \(h\le k\), each \(d_i\) is therefore divisible by \(2^h\),
since three is odd. If \(h>k\) divide by \(2^k\);
the resulting three values are congruent modulo \(m=2^{h-k}\).
A nonzero triple of this kind has maximum positive/negative mass
at least \(\min(m,3)\). For \(m=2\), a triple of mass at most one
cannot have three odd entries or a nonzero even entry. For \(m=4\),
a nonzero triple of mass at most two cannot lie in the same congruence
class: the only two different possible congruent entries are
\(2,-2\), and the third then makes one side exceed two.
For \(m\ge8\), entries in \([-2,2]\) that agree modulo \(m\) must
be equal, and three equal nonzero entries already have mass at
least three. This proves sharpness for every \(n,h,k\).

With **exact** \(S_1\) instead, each fibre is a chain: reduce the
three nonzero counts by their common minimum and add the removed
triples to the zero count. There is one such reduced representative
per exact raw sum, and the zero fibre has the largest size
\(1+\lfloor n/3\rfloor\). Thus the number of exact raw records is
\(\binom{n+3}{3}-\binom n3=(3n^2+3n+2)/2\); only the remaining
number of triples has to be read from \(S_3\).
Exact raw records give 31 of 35 length-four multisets and 64 of
84 length-six multisets. A finite raw read instead needs \(S_1\)
modulo eight for both lengths, with \(S_3\) modulo two at length
four and modulo four at length six. At the intermediate length-six
read \(S_1\bmod8,S_3\bmod2\), there are exactly four doubletons and
76 singleton fibres. Each pair is six copies of one label versus two
of every other label. Indeed the count differences are even; after
division by two, nonzero triples of positive and negative mass at most
three and common residue modulo four are, up to sign and permutation,
\((1,1,1)\) and \((-3,1,1)\). Restoring the zero count gives exactly
those pairs. The next cubic bit distinguishes them.

## The actual four- and six-packet placements

Fix the old chart \(N=01|23\) and source site 0 of the verified
CP391 packets. The six descriptors have ordered non-source sites
\((1,2,3),(1,3,2),(2,1,3),(2,3,1),(3,1,2),(3,2,1)\).
The last four have respective native movers \(2,2,3,3\) and are
foreign to \(N\); its same old mark \(f_N=\ell_N-x\) gives
\(-a_i\) before and after the literal singleton source projection.
For all six use explicitly the map \(f_N\circ\pi_{\rm source}\):
the two native packets have zero under \(f_N\) alone, but still
give \(-a_i\) after this projection. This is a new post-cut read
for those two, not the fixed unprojected read. It is not strict
support. Retain the six source tags until packet sum; only that
sum forgets them. The algebraic count for larger \(n\) refers to
declared larger packet lists, not extra native descriptors.

## From residues to a formal weighted cutoff

The [pinned source](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L7741-L7794)
allows each integer \(b>0\), \(b^2\le m_q\le qb^2\) a power of
\(q\), and all positive weights \(a=A/b,d=B/b\), with powers
\(0\le i<b^2\). We use \(b\ge2\). After removing each zero-input
baseline, the traced coefficient of \(U^iD^j\) for \(r=i-j>0\)
is \((-1)^r\binom{i}{j}W_j S_r\), where \(W_j\) is the numerical
seed moment. Every \(S_r\) is \(S_1,\overline{S_1}\) or \(S_3\)
according to \(r\bmod3\). Distinct formal monomials remain
separate. If the first coefficients with those two types have
weights \(\mu,\nu\), the strict cutoff for uniform recovery is
\[
         N>\max\{\mu+\lfloor\log_2 n\rfloor,\
                    \nu+\lfloor\log_2(n/3)\rfloor\},
\]
omitting the second term for \(n<3\). This follows by requiring
\(2^h>n\) and \(3\cdot2^k>n\) at the effective residue depths
read at cutoff \(N\); equality of a coefficient weight with the
cutoff does not yet retain it.

For a separate aligned seed label \((\mu,\nu)=(a,3a)\).
For a trace after numerical deduplication these become
\((a+v_2(\ell),3a+v_2(\ell))\), since the group of distinct
seed values has order \(\ell=\operatorname{lcm}_q(m_q-1)\)
and its positive moments below \(\ell\) vanish. Later allowed
powers cannot improve either pair. For the genuine trace retaining
each seed label's multiplicity, \(W_0=M=\prod_qm_q\) and
\(W_j=1\) for \(1\le j\le b^2-2\). Thus for every \(b\ge2\)
\[
 \mu=\min(a+v_2(M),\,2a+d+1,\,3a+d).
\]
The three weights are attained at \((i,r)=(1,1),(2,1),(3,2)\).
Any later pure coefficient costs at least the first, and
any other mixed coefficient with \(i\ge3\) costs at least \(3a+d\).
For \(b=2\), \(\nu=3a+v_2(M)\), as the source only allows
powers through three. When \(b\ge3\), the exact trace clock is
\[
 \nu=\min(3a+v_2(M),\,4a+d+2,\,5a+2d+1,\,7a+d).
\]
The terms come from \((i,r)=(3,3),(4,3),(5,3),(7,6)\).
The \(i=6,r=3\) term is later than the \(i=4\) term;
all other mixed terms with \(i\ge7\) weigh at least \(7a+d\).
The \(i=7\) term is available at \(b=3\), whose highest power is eight.

Take the admissible actual slot \(b=3,\ m_2=16\).
All four branches are strict minima, respectively, at
\((a,d)=(1,4),(1,1/4),(3/4,1/10),(1/4,1/2)\).
In the last case, the same \(b=3\) sensor truncated after power
three has \(\nu=19/4\); the full finite sensor gives \(\nu=9/4\)
and \(\mu=5/4\). The uniform length-four trace threshold drops
from \(19/4\) to \(13/4\), and the length-six post-cut threshold
from \(23/4\) to \(13/4\). At the same fixed weights the length-six
thresholds through powers 3, 4, 5 or 6, and 7 or 8 are respectively
\(23/4,9/2,17/4,13/4\); at length four they are
\(19/4,7/2,13/4,13/4\). This improvement uses higher **coefficients**
of the actual sensor, not numerical evaluation of \(U,D\), and
not a statement about its rescaled analytic limit.

[Exact controls](../../computations/check_window_packet_multiset_cutoff.py)
check the native placements, residue collision law and trace clocks.
