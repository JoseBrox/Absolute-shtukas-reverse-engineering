# CP397: the fixed marked \(d\)-row resolves a source-volume sign alias

**G2830.** On the same literal native input columns, the primitive rows \(\kappa+c\) and \(\kappa-c\) have identical scalar source log volumes in any one chosen Gaussian model, even with arbitrary fixed nonzero input profiles and shifts. Their inherited real fibre costs are different. Adding the already named row \(d=4c-7\kappa\) is enough to see the difference **in the joint local image**. A single actual old partial lift supplies the needed primitive border. This is a fixed labelled local comparison, not a reconstruction of the absolute real metric from those volumes.

## 1. Same scalar source data, different actual real fibre cost

Use as the two literal input columns the old integer \(U,V\), with primitive receiver \((\kappa,c)\) as in [G2820](cp397-integral-riesz-anchors.md). Let \(v_\pm=(1,\pm1)\), and attach any fixed source column labels \(a_U,a_V\), each consisting of its Gaussian profile and real shift. In one fixed source family the change \(v_+\mapsto v_-\) is multiplication on the input side by the diagonal unit \(\operatorname{diag}(1,-1)\). This does not permute slots or change labels. Apply the source [log-volume comparison axiom](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Foundations/RankModule/LogVolume.lean#L149-L156) in both directions. The row is surjective, so both \(J\) and each \(\Delta_{\mathfrak p}\) agree. The same applies to every identity-border cutoff by using the sign matrix on the two old slots and the identity on the border. The two row houses have the same sum, \(2\) before and \(3\) after a unit scalar border. This is invariance of a product of the given labelled source input lattices under a unit in a specified slot. It does not say the old two marked points or an arbitrary non-product native box are fixed.

By contrast, in the fixed real held space the least lift for \((\kappa,c)\) has Gram \(H\), and the fibre cost of the named scalar value \(e\) for the read \(v\) is
\[
           \min\bigl\{\|z\|^2:v\pi(z)=e\bigr\}
                =\frac{e^2}{\,vH^{-1}v^{\mathsf T}\,}.
\]
This follows from the actual Riesz dual of the fixed receiver, by Cauchy–Schwarz with equality on that vector. These are not primal norms of the two literal output vectors. For the two rows the squared dual lengths are respectively
\[
     v_+H^{-1}v_+^{\mathsf T}=\frac{54588947755}{7724852003},
     \qquad
     v_-H^{-1}v_-^{\mathsf T}=\frac{5997046715}{7724852003}.
\]
They differ because the actual off-diagonal entry of \(H^{-1}\) is nonzero. Thus matching all those scalar source volumes, the same labelled input powers, and the same row houses cannot by itself identify the old real fibre cost. Adding a separately fitted Gaussian label to represent the desired cost would not be a derivation of it.

## 2. Add the one fixed old row which separates the joint image

Append the same actual \(d\)-row, not a newly defined linear probe. The literal two-row matrices on \(U,V\) are
\[
 M_\pm=\begin{pmatrix}1&\pm1\\-7&4\end{pmatrix},\qquad
 L M_\pm=\operatorname{diag}(1,s_\pm)T_\pm,\quad
 L=\begin{pmatrix}1&0\\7&1\end{pmatrix},\
 T_\pm=\begin{pmatrix}1&\pm1\\0&1\end{pmatrix},
 \quad(s_+,s_-)=(11,-3).
\]
The common output shear is the literal rule \((v,d)\mapsto(v,d+7v)\). Both presentations have row masses \((2,11)\) and equal field \(J\) for every fixed two-column label list (the matrices are invertible over the coefficient field). They are not unbordered globally surjective over the ring of integers.

For the bounded zero-profile input box, the actual native depth-\(h\) read images have index in the full target cap \(p^{\min(h,v_p(s_\pm))}\). In particular at the old prime \(11\), every \(h\ge1\) has an extra digit for plus and none for minus. The original held vector \(11^{h-1}(V-U)\) is a literal witness: \(\kappa+c=0\) and \(d=11^h\), while \(\kappa-c=-2\cdot11^{h-1}\not\equiv0\bmod11^h\). The plus zero fibre has exactly \(11\) classes; the minus fibre is trivial at that depth. At \(3\) the extra digit is instead on minus. This is an actual marked preimage comparison, not just different abstract index sizes. If the literal preimage rather than a scalar index is retained, no extra row is needed just to distinguish signs: the fixed marked point \(U+V\) has \(v_-=0\) and \(v_+=2\), already distinct in the one-row zero fibres at old \(7\) depth one.

A fixed second row \(\kappa\) or \(\rho=7\kappa\) is unchanged by the input sign; a fixed \(c\)-row is restored by also changing the sign of its output slot. In each case independent product target balls and their uniform borders are stable under the required output sign. Those three literal alternatives do not distinguish the two source log-volume tests by this joint augmentation. Among the original four scalar names \(\kappa,c,d,\rho\), one additional \(d\)-row is enough, and no additional row was enough in §1. This is a minimum within that literal list and these specified product cuts, not an unrestricted classification of marked output boxes.

Notice the distinction at \(11\). The \(M_+\) lost direction is the **anti-diagonal**, while [the integral held metric probes in G2820](cp397-integral-riesz-anchors.md) lose the **diagonal**. They are not two presentations of the same missing digit. In fact \(d\bmod11=4(\kappa+c)\) complements the integral held probe \(\kappa-c\); the pair \((\kappa-c,d)\) has determinant \(-3\), a unit at every old tested prime. There is an actual same-depth held/strict-relaxed metric anchor pair for these very rows: take \(R(1,-1)\) and \(R(503,-404)+2T\) in the notation of G2820. Since \(503-404=99\) is divisible by 11, the second is semilocal integral and reads \(d\) exactly, relaxing only the strict fifth. These two witnesses read the literal \((\kappa-c,d)\) maps without an additional tested cap depth. That primitivity does not fix a global real scale.

## 3. Realize the primitive border by an actual old partial lift

Take the actual tied vector \(Z\) with root entries
\[
 0213=1,\quad0321=-1,\quad1032=1,\quad1320=-1,\quad3201=1
\]
and other roots zero. Use the prescribed tied duplicates; on the four expanded free slots in their old order put \((2,1,-1,-1)\). Its site aggregates are \(X=(0,0,0,1)\); the actual linear reads are \(Y=(0,0,1,1)\), so \(\kappa=c=\rho=0,\ d=1\). The four original common constraints pass. The strict contrast is \(-184+220=36\), cancelling its mean term \(-36\), and the expanded free value is \(186+110-111-117=68=17(c+4d)\). Thus both fifth holds remain exact; it is the old \(A=0\) restriction that is released, through the actual \(Y_{23}=1\). Retaining \(Y_{23}=0\) and releasing only \(Y_{12}\) cannot supply a literal vertical unit border: \(\kappa=c=0,d=1\) require \(X_0=X_1=0,X_3=1\), so \(Y_{23}=2X_2+1\ne0\) on integral columns.

The chosen \(Z\) has sharp inherited squared norm \(26\) among whole-integer lifts in this **specified** aggregate slice \(X=(0,0,0,1)\) with the old common and fifth holds. Its tag energy is \(19\) and its four-slot energy \(7\). For the tag lower bound, write \(D_3=3021-3102\) for the actual difference of those tag values. The strict equation modulo \(4\) forces \(4\mid D_3\) since all other contrast coefficients are multiples of \(4\). If it is nonzero then the site-three energy alone is at least \(3D_3^2/2\ge24\). Otherwise site three still costs at least \(3\) and contributes zero strict contrast. At total tag energy below \(19\), the zero-sum tags at sites zero and one can have at most two nonzero unit squares between them (the total number of squares counted with multiplicity is even and the weight is \(4\)). One such contrast has absolute value among \(20,184,204,368,388,408\) at site zero, or \(0,220,440\) at site one, never \(36\). The free lower bound follows from the expanded equation \(93a+110b+111c+117d=68\): with squared norm at most \(7\) each entry has magnitude at most \(2\). Writing the equation as \(110(a+b+c+d)-17a+c+7d=68\) forces the sum to be \(1\), then \(a=2,\ c=d=-1,\ b=1\). Thus the minimum is attained with the displayed vector. The actual raw triple Gram on \(U,V,Z\) is
\[
       \begin{pmatrix}
       19898&-960&36\\-960&5123047750&5691\\36&5691&26
       \end{pmatrix}.
\]
This is a physical norm for a literal primitive border in the stated slice, not a Gaussian row-house height or a minimum over other released observers.

The two matrices on the three actual columns \(U,V,Z\) are now
\[
                   \begin{pmatrix}1&\pm1&0\\-7&4&1\end{pmatrix}.
\]
They are globally onto, with unit minor on \(U,Z\), and their original row masses are both \((2,12)\). Give \(U,V\) zero labels at depth zero and the actual \(Z\) column the zero-profile shift \(-h\). After the same output shear and the unit elimination of the equal-depth first two columns, the last coordinate is exactly the primitive source scalar border \((s_\pm,1)\) with labels \(0,-h\). The fixed-model [rational-divisor calibration](cp397-literal-image-divisor-correction.md) gives
\[
                J=0,\qquad
                \Delta_{\mathfrak p}=-\min(h,\operatorname{ord}_{\mathfrak p}|s_\pm|).
\]
This means an exact equality of source bordered local value and the log of the stated native integer image index, with valuations matched at the same place. In \(\mathbb Q\) the depth is the usual rational prime depth; in a ramified extension the normalized local depths must be used. The result uses one actual old column where only \(A=0\) is relaxed, not an artificial target direction. A vertical unit border cannot come from the old \(A=0\) column span for the deficient map, because its image there is constrained by \(d+7v_\pm\in s_\pm\mathbb Z\).

For arbitrary fixed nonzero original Gaussian labels on \(U,V\), use the two actual coefficients for the identity border after shear: a duplicate **formal column** \(U\) at shift \(-h\), and the old \(Z\) just exhibited at the same zero-profile shift. This duplicates no physical axis; the formal input may name the same actual column twice. Both onto rows have the same original row masses \((3,19)\). Over the number field the \(+\) and \(-\) bordered presentations have equal \(J\) for exactly the same label list. In the sheared coordinates one takes
\(\operatorname{diag}(1,3/11)\) on the rows and
\(\operatorname{diag}(1,-1,1,11/3)\) on the columns in order \(U,V,U,Z\), giving the other matrix without moving a label to a new slot.

On the local side the [fixed-labelled border-limit result](cp397-literal-image-divisor-correction.md#fixed-gaussian-profiles-a-controlled-border-limit) applies in that same source family to \(M_\pm\). It keeps the original labels and bounds the finite clipping error. The limiting local values are
\[
               \beta_U+\beta_V-\operatorname{ord}_{\mathfrak p}|s_\pm| .
\]
In particular the distinction at \(11\) and \(3\) is present for sufficiently deep finite borders for each fixed profile list. This is a controlled limit, not a claim of exact finite values for arbitrary nonzero labels or of a limit uniform while the profiles grow. We never apply the unbordered surjective inequality to the nonsurjective \(M_\pm\).

The [arithmetic checker](../../computations/support/cp397-marked-d-volume-row.js) verifies the literal old lifts, the named cap kernels, the field matrix relation, and the exact held real fibre costs. These two source rows now have an explicit marked joint **local** test on the old carrier. It still does not select the original Gaussian labels, identify the native real polarized metric with the source \(J\), or provide the source near-height witness. In particular the scalar field values and row-house budgets alone are identical across the two signs.


## 4. An exact finite formula using only the actual vertical border

The single actual \(Z\)-border already admits a finite formula for fixed arbitrary labels, not just the two-border limit. At one place write \(A=U(a_U), B=U(a_V)\) for the actual labelled local lattices in the same model, and \(H_0=A\cap B\) (not the real held Gram \(H\)). Divide the actual sheared output into the first scalar \(\kappa\)-combination and the second scalar \(d+7v\): in the input coefficient variables \((x,y,z)\in A\times B\times B_h\) the rows are \(k=(1,\pm1,0)\), \(p=(0,s_\pm,1)\). The [PP log-volume rule](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Foundations/RankModule/LogVolume.lean#L171-L178) identifies the joint value minus the \(k\)-row value with the formula \(\operatorname{out}p\) on the \(k=0\) fibre. The first value is \(\operatorname{val}(A+B)\). On the zero fibre \(x=\mp y\), so \(y\in A\cap B\), and the actual formula for the last value is the bounded output sum \(s_\pm H_0+B_h\) in the local module. In particular we need no claim about an unbordered closed image. Thus
\[
             \Delta_\pm(h)=\operatorname{val}(A+B)
                             +\operatorname{val}(s_\pm H_0+B_h).
\]

Here is the finite rational shift needed for the latter term. For bounded \(X\subseteq B_t\) and \(t\le h-e\), with \(e=\operatorname{ord}_{\mathfrak p}|s|\), the prior exact scalar preimage rule gives \(X\cap s^{-1}B_h=X\cap B_{h-e}\). The [local modular law](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Foundations/Place/Basic.lean#L52-L58) then gives
\[
                    \operatorname{val}(sX+B_h)
                  = \operatorname{val}(X+B_{h-e})-e .
\]
This passes to the fixed Gaussian meet \(H_0\) by clipping both input lattices in the lattice metric. Indeed intersections are nonexpanding in each argument by modularity, and the map \(X\mapsto\operatorname{val}(sX+B_h)\) is nonexpanding on nested intervals: its increase between \(P\subseteq Q\) is the increase of \(\operatorname{val}(X)\) minus the nonnegative increase of the actual cutoff preimage length term. Join and meet extend this bound to arbitrary pairs. The ball-clipped \(A,B\) converge by the fixed-label Gaussian bounds already cited, so the exact equality holds at each finite \(h\) on this same meet.

In particular at the old prime \(11\), with no ramification (e.g. over \(\mathbb Q(i)\)), the actual one-border difference is
\[
      \Delta_-(h)-\Delta_+(h)
        =1+\operatorname{val}(H_0+B_h)
                  -\operatorname{val}(H_0+B_{h-1})\in[0,1] .
\]
The two signs reverse their roles at \(3\); at other places both divisors are units and the difference is zero. At \(11\) the difference tends to one, and for fixed labels with profile variances \(Q_i\) and shifts \(\beta_i\), the lower estimate at \(h\ge2\) is
\[
                     1-\sum_{i=U,V} e^{Q_i/2-(h-1)-\beta_i}.
\]
Indeed \(H_0+B_{h-1}\) is contained in \((A+B_{h-1})\cap(B+B_{h-1})\), and the two nested meet increments are bounded by the two individual lower clipping errors. This is a finite **formula**, not a claim that the difference is identically one for nonzero labels. The field \(J\)'s still agree at every finite border and every fixed label list, by the same diagonal equivalence with the duplicate horizontal column omitted. The computation attaches the exact joint local loss to the original \(d\)-read; it does not turn it into the old Euclidean fibre cost or derive a common Gaussian real witness.


For the ordinary equal-depth two-column border, the same PP calculation has an independent horizontal variable in \(B_h\). Its first row now gives \(A+B+B_h\), and its zero-fibre \(y\)-domain is \(H_h=B\cap(A+B_h)\). Thus its exact finite value is
\[
  \operatorname{val}(A+B+B_h)
       +\operatorname{val}(H_h+B_{h-e_\pm})-e_\pm.
\]
At \(11\) its gap has the same \([0,1]\) bound and preceding exponential lower bound: \(H_h\supseteq H_0\), and modularity makes the increment from joining the larger ball decrease as the base lattice grows. The two formulas do not identify their underlying labelled lattices, or assert that the image-sum lattice is a literal twist merely because two values agree.

With zero profiles and arbitrary fixed shifts \(\beta_U,\beta_V\), the one-column formula in particular reads
\[
   \Delta_\pm(h)=\max(\beta_U,\beta_V)
                    +\max\{\min(\beta_U,\beta_V)-e_\pm,-h\}.
\]
For integral shifts this is exactly the same marked fractional-depth native image of the literal columns \(U,V,Z\), allowing unequal prior depths without changing the original read. It extends the equal-zero-depth comparison, not the claimed Euclidean identification.
