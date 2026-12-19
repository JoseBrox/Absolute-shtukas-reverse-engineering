# Two balanced literal cuts do not optimize as their union

On the actual placed old atlas, \(d\) alone is the literal cut
sites \(0+,3+\), and \(e\) alone is \(0+,2+\). Their union is
the literal cut \(0+,1-\), keeping exactly \(d,e\).
These are the [reciprocal metric](real-quotients-on-literal-cuts.md)
and [physical half graph](relative-balanced-half-graph.md),
not a choice of new independently supplied normalized representatives.

In any named relative receiver write \(w=V\) or \(U^p\),
\(\eta=1+w^2\), \(M=I_5\cap(I_7:2)\), and let \(M_h\)
be its physical reduction. Let \(x_{4i},x_{5i}\) be the two
physical readings of \(i=d,e\), and \(y_i=w^2x_{4i}+x_{5i}\).
The singleton primitive equations are \(4\eta t_i=y_i\),
with \(t_i\in M_h\) and old total \(B_i=2t_i\).
The true union equation is instead
\[
  5\eta t_{de}=y_d+y_e .
\]
This follows from the actual real minimum formula with \(m=2\)
and then reduction of its integral primitive graph; it is not
obtained by dividing the finite singleton equations by \(2\).

## Three different ways to glue

1. **Existence of a common singleton-feasible total.**
   For individually admissible rows, one such total exists
   exactly when \(y_d=y_e\), since a single solution \(t\)
   may be used for both. Then all prescribed first values fit
   an old section of total \(2t\). If the two singleton halves
   were already selected, their totals agree precisely when
   \(2(t_d-t_e)=0\), a stronger condition than agreement of
   their observed rows or their coarse tags.
2. **Optimization on the union.** At 2 or 3 both \(5\) and
   \(\eta\) are units. Any two individually admissible rows
   have a union optimizer \(t_{de}=(4/5)(t_d+t_e)\).
   If a common total \(B\) was selected, the corresponding
   union total is \((8/5)B\). The chosen total itself is
   optimal on that union precisely when \(3B=0\).
   Over the real model its forced use adds exactly
   \(36(1+w^2)|B|^2/(5w^{10})\) in the all-chart squared
   energy: the union curvature in total is
   \(8\cdot5(1+w^2)/(2w^{10})\), and the difference of totals
   is \((3/5)B\). Thus existence in the old equalizer does
   not imply minimization on the larger cut.
3. **Gluing both full singleton optimizers.**
   In the *actual* charts \(0231\to0321\) and
   \(0213\to0312\), common untouched \(af\) values in the
   short and long pairs force \(t_d=t_e=t\). Charts \(0123\)
   and \(0132\) read respectively \(d\) short/\(e\) long
   and \(d\) long/\(e\) short. Matching both singleton
   predictions requires all four retained values to equal \(t\).
   Then the singleton equation is \(3t=0\).
   These conditions also suffice, giving the constant physical
   section of value \(t\) in every word. Over the real or integral
   order, or at 2, only zero glues; at finite 3 the exact family
   is \(M_h[3]\).

A literal hostile example for the last distinction gives \(d,e\)
the same numerical physical readings \((w^4,-w^6)\) and selects
\(t_d=t_e=0\). Both singleton optima and the true union have
zero total, yet each complete optimizer gives zero at its
untouched words where the other prescribes a nonzero read.
The actual two mixed charts detect this as soon as \(w^4\) survives.
At the auxiliary prime 5 both \(w\) and \(\eta\) are units in
the named orders. The two individually admissible choices
\(t_d=t_e=1\) give \(y_d+y_e=8\eta\), and the true union
primitive equation has no solution already at depth one.
Hence the implication from two admissible singletons to an
arithmetic union above explicitly uses that 5 is inverted.
In the original integral setting its additional test is
\(t_d+t_e\in5M\).

## Exact observation and marked receivers

At either 2 or 3 put \(P=4\eta M_h\), \(L=I_{5,h}\).
The pairs of primitive observed numerators admitting the true union
are \(\Sigma^{-1}(M_h)\subset L^2\), for the sum map \(\Sigma\);
the independently balanced ones are \(P^2\); the common-singleton
ones are \(\operatorname{diag}P\). These statements are exact
images because \(y_i\) is onto \(L\) on physical cut data
(set \(x_{4i}=0\)). The two quotients are therefore
\[
 \Sigma^{-1}(M_h)/P^2\simeq (L/P)\oplus(M_h/P),
 \qquad P^2/\operatorname{diag}P\simeq P .
\]
Use \((y_d,y_e)\mapsto(y_d,y_d+y_e)\) for the first.
At 3 the second summand of that first expression is zero.
The simple pair \(y_d=-y_e\) outside \(P\) gives a union
optimizer zero but neither singleton admissible.

For separately supplied absolute or coarse marks \([B_i]_J\)
(\(J=J_5\) or \(J_4\)), the equality of primitive data *and*
mark tests factors exactly through the difference receiver
\[
 \Omega_J=\{(2\eta b,[b]_J):b\in H_h=2M_h\}
          \ \simeq\ H_h/(H_h[2]\cap J).
\]
Its projection to \(P\) has kernel the fixed-cut ambiguity
\(A_J\) of [CP382](balanced-absolute-long-marks.md);
equality of coarse observations reduces the remaining mark
difference to \(\ker(A_{J_5}\to A_{J_4})\).
Equality of tags does not replace equality of physical totals.
For example at dyadic native depth four the total \(4V^5\)
has zero absolute tag but nonzero primitive numerator
\(8\eta V^5\). At the same depth in saturation a fixed-cut
absolute ambiguity can exist even though coarse equality implies
equality of the primitive numerator (since \(2J_4\) vanishes).
At dyadic saturated depth four the projection
\(\Omega_{J_5}\to P\) is modeled by
\(U^{17}/U^{24}\to U^{17}/U^{21}\). This is not
\(T_h\)-linearly split: \(U^4\) kills the lowest target class
but acts nontrivially on any lift of it. It is split as an
\(O\)-module. A coarse-to-absolute lift also cannot simply
discard the conditional tail.

## Finite whole-glue exceptions

At 3 the old \(w=U\) whole-diagonal module has seven
coefficient layers from depth 2 onward. For changed native
\(w=V\) it has seven from depth 4 onward. The embedded
receiver has \(3,5,7\) layers at depths \(4,5,\ge6\);
saturation has seven from depth 4. In all cases below the first
listed depth it is zero. Indeed at 3 the half ideal is \(I_7\).
The diagonal consists of its surviving monic classes killed by
multiplication by 3. In the native changed basis these are the
seven coefficient slots \(3^{h-1}V^j\), \(0\le j<7\);
after embedding they land at exponent \(7(h-1)+3j\), with
only the first three surviving. The embedded module instead
contains all supported exponents in its top interval of width
seven; direct truncation in its semigroup gives the stated
\(3,5,7\). Saturation uses the entire interval.
Thus native to embedded is not onto on *whole-glued* sections
at depths at least five, even though it was onto for each
single cut separately. All these finite triadic diagonal classes
vanish under one-depth reduction. A constant physical value
does not identify the two old reciprocal weights: requiring
that additional untyped equality would force \((w-1)t=0\),
hence \(t=0\) locally at 2 or 3.

[Exact finite controls](../../computations/check_cp384.py) check named instances of the relevant formulas; the general scoped statements are derived above.
