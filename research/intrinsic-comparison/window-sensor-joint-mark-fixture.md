# A finite labelled window sensor reads the native joint carry

Use the OpenAI [presentation tap](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L1726-L1759)
and the actual [sensor polynomial and labelled seed alphabet](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L7741-L7794).
The operation observes coefficients of a specified finite presentation;
the source's rescaled window limit and determinant bound are not being
identified with a finite coefficient test.

Take a single [CP391 descriptor plane](common-active-filtered-comparison.md).
Use its three actual primitive source coordinates \(x_j\) with
coefficients chosen in the four Teichmüller representatives
\(\{0,1,\zeta,\zeta^2\}\) in \(O=\mathbf Z_2[\zeta_3]\).
The signed low marks are
\(y_i=x_i-\sum_j x_j\).
These are *dependent* algebraic-integer functions on the assignments,
not independent fresh source seeds. The sensor definition permits
such functions; the fresh seeds are separate from the \(x_j\).

For each of the three arms choose the actual \(b=2,m_2=4\)
seed alphabet \(1,\zeta,\zeta^2,1'\), with \(1'\) numerically one
but a distinct tap. Write \(w_i\) for the numerical value at
the chosen labelled seed, and take \(c=1\) and formal \(u_i,d_i\).
Align the original and zero-input arrays at the same old assignment
and seed labels and keep output indices \(i\le2\) (not total monomial degree in \(u,d\)).
Other output power coordinates can be fixed at zero. This uses
the old labels to align blocks, not as decoder side information
revealing all the \(x_j\). Our receiver consists of the stated
coefficient reads in a block, not the entire input-labelled tensor.
It makes no claim that the full labelled source presentation hides
its input.

## What the actual quadratic coefficient recovers

After subtracting the zero-input baseline, the two rows at each
arm are
\[
 u_i y_i,\qquad u_i^2(y_i^2+2d_iw_i y_i).
\]
Reduce the normalized linear row modulo two and the full normalized
quadratic row modulo four. They both depend only on \(y_i\bmod2\):
if \(y_i'\equiv y_i\pmod2\), their square difference and the
mixed term difference are divisible by four. Thus exactly the
16 even-total residue triples are read, each with four possible
Teichmüller input triples. An exact hostile pair is
\[
 x=(1,\zeta,\zeta^2),\quad x'=(0,\zeta^2,\zeta),\qquad
 y=(1,\zeta,\zeta^2),\quad y'=(1,-\zeta,-\zeta^2).
\]
Even the pure squares agree integrally. The unit seed-bearing
mixed term differs by \(4\) times a unit in the last two arms.

With the quadratic coefficients modulo eight, divide the
formal mixed coefficient by the labelled seed unit (prior to
summing seed values), to obtain \(g_i=2y_i\).
This is a read in the actual image \(2O/8O\), which is
isomorphic to \(O/4O\) by multiplication by two.
The three coefficients also give the single assembled tag
\[
 C=\Big[\tfrac14\sum_i g_i\Big]_{2}
     =[-\textstyle\sum_i x_i]_{2},\qquad
 \bar x_i=\bar y_i+C.
\]
Here \(\sum g_i\in4O\) on the actual source image; the tag is
the inverse of \(O/2O\to4O/8O\), not division by a
nonunit in the ambient finite ring. It recovers exactly the missing
one \(\mathbf F_4\) coefficient: every shallow residue fiber
has four inputs. In particular three deeper arms suffice, and
without an assembled tag no **fixed pair** of deeper arms works
uniformly. For a fixed pair use the example
\((0,0,t)\) and \((t,t,0)\) for nonzero Teichmüller \(t\);
the first two \(y_i\) agree exactly and the last changes by \(-2t\).
The three choices of pair are conjugate by reindexing. There
are respectively 16, 40, 58 and 64 distinct coefficient
profiles when 0, 1, 2 and 3 fixed arms are read deeper on the
64 assignments. These are counts of the declared profiles, not
of all the input-labelled rows.

Within a shallow fiber the four inputs differ by common
translation in \(\mathbf F_4\). If a shallow row is zero,
its two other input labels coincide and that one deeper
arm distinguishes all four. For a nonzero row, the unordered
pair is either \(\{0,[b_i]\}\) or the complementary nonzero
pair, so the possible \(y_i\) are \(\pm[b_i]\).
The invisible translations are exactly the binary line
spanned by \(b_i\). If no row is zero, the three residues
are distinct: one deeper arm fails and any two suffice on
that fiber. There are ten fibers with a zero row and six
without. An adaptive choice can therefore use one or two
arms, unlike a fixed subset required to work on all fibers.

## Trace and numeric deduplication are different operations

If labels are kept, the linear row already reads \(u_i y_i\);
at a single common physical precision it becomes visible
before any higher degree with positive formal weights. For a
different, actual **summed** observation, apply the integral
all-ones projection on the retained seed leg. At \(b=2,m_2=4\)
the four labelled values satisfy
\(\sum1=4,\sum w=\sum w^2=1\). Thus the trace of the two
baseline-corrected rows is
\[
 4u_i y_i,\qquad u_i^2(4y_i^2+2d_i y_i).
\]
The odd root sum alone would instead give zero in the two
mixed moments. Keeping multiplicities when coalescing labels
retains these moments; *deduplicating* numerical values changes
them. It also changes the linear factor to three, a dyadic unit,
so this says the deduplicated **mixed** channel is absent, not
that every deduplicated observation is weaker.

For a concrete common physical clock normalize \(v_2(2)=1\)
and set the allowed formal valuations
\(v(u_i)=1/4,v(d_i)=1/2\) (the source weights are
\(A/b,B/b\), \(A=1/2,B=1\)).
For the sign witness above, the first differences of the two
traces have valuations \(13/4\) in degree one and \(3\)
in the mixed degree-two coefficient. Indeed its pure-square
difference vanishes. At any cutoff retaining valuations
strictly below \(N\) with \(3<N\le13/4\), the traced
quadratic coefficient sees the joint difference but the traced
linear coefficient does not. This is a declared finite trace
and cutoff, not a reconstruction of the analytic increment.

With several source prime slots at \(b\ge2\), the true trace
has \(\sum1=M=\prod m_q\), \(\sum w=\sum w^2=1\).
Each slot consists of a full root group of order at least
three and the extra one. Formal equality of the first two
traced rows for inputs \(y,y'\) is therefore exactly
\(M(y-y')=2(y-y')=0\) over any coefficient ring in which
the stated roots and seed trace are supplied. Without the
extra labelled one, the set of distinct numerical products
is the full root group of order
\(\operatorname{lcm}_q(m_q-1)\). Its low nonzero moments
are zero, including every mixed power below the maximal
permitted output degree \(b^2-1\). This is a changed
presentation. Conversely the actual labelled sensor already
contains degree three at \(b=2\); its traced formal
quadratic-in-\(d_i\) coefficient is \(3y_i\). Along with
the coefficient \(2y_i\) this recovers \(y_i\) as an exact
coefficient identity. Our loss at degree two does **not**
persist to the full sensor.

## A separate clustered finite matrix

There is also a controlled two-site Smith read if one explicitly
places the input-choice label and seed tap into a single cluster.
Use the two possible inputs \(y=0,\gamma\), keeping both labels,
and the actual seed labels separately. The matrix against output
indices 0,1,2 has columns
\((1,U z,U^2z^2)^t\) with \(z=y+D w\).
At a selected prime put \(a=v(U)>0\), \(d=v(D)>0\),
\(s=v(\gamma)\ge0\), and \(m=\min(d,s)\).
The least minor valuations for sizes one, two, three are
\(0,a+m,3a+d+2m\). For size two, use rows zero/one and
the difference of two \(z\)'s. Every triple has two
columns from the same input, giving one factor of valuation
at least \(d\) in the Vandermonde determinant; the other
two are at least \(m\). Three distinct seed values in the
selected root slot, two with zero input and one with \(\gamma\),
attain the bound. The variable \(D\) is formal, so equal
coefficient valuations cannot cancel across those monomials.
Thus the exact pivots are
\((0,a+m,2a+d+m)\), versus \((0,a+d,2a+2d)\) for the
zero-input baseline. This clustered read is blind exactly
when \(s\ge d\). For instance the actual CP391 input
\((1,1,-1)\) gives marks \((0,0,-2)\) at the source grade,
whereas the foreign compensation supplies the marked
\((0,0,1)\). For \(0<d\le v_2(2)\), the clustered third
arm is blind in the former case and distinguishes the latter.
The labelled coefficient observation can still detect the former
at sufficient precision. This is a declared clustered matrix,
not the price of the original separated placement.

[Exact controls](../../computations/check_window_sensor_joint_mark_fixture.py)
verify the actual labelled moments, normalized profile counts,
the sign and missing-arm witnesses, and the typed trace clocks.
