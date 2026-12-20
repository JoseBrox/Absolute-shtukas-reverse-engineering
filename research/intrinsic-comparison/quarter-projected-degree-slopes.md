# Detecting the original quarter’s signed defect by degree slopes

**Scope.** Use the actual original quarter and complementary bit cuts of [AP-006.3 §5](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6a1d8529a3e219398db0121ca986b6a3e3a653bb/research/intrinsic-comparison/balanced-tests-and-all-physical-flags.md#5-the-split-bit-overlap-and-the-signed-quarter), and the degree and recession formula (13) of [AP-006.5](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3fa912c96eaa1bea89401d38374423dc90a2bb26/research/intrinsic-comparison/metric-degree-and-the-ordered-comparison.md#7-geodesic-convexity-and-exact-slopes). This uses the already compared generated measured marks, not a reconstruction of actual finite CP123 lattice stages, a new degree on quotient metrics, or detection of all joint map obstructions.

## Actual quarter quotient and a two-row presentation

On the original two-bit support take V to be the upper cut of the named quarter U=1_{i=k=1} at t. Let A,A' be the literal complementary cuts of i and i⁻ at reflected levels a,−a. They split the same unit M, with primitive local direct sum at each ordinary normalized Q_n. Form the **scalar equation** presentation
\[
 S=\{(x,y)\in A\oplus A':x+y\in V\}\subseteq M^2 .
\]
This is generated using the old marked cuts and the scalar row (1,1). It does not assume the bit projector has been added as a matrix in the group-ring coefficient algebra. Addition is an isomorphism S→V because A,A' are complementary. The relative local statement is literal: constrained primitive inverse image before reduction gives the integral relation, and the sum of the two bit cuts is the full direct integral unit at these depths. Each projected image is also exact: e.g. π₁ S=A∩(V+A'), where the sum of these two actual elementary cuts is primitive by pair saturation and the constrained intersection is literal. In particular these projection maps have zero primitive index in the specified system; this does not extend to an arbitrary raw matrix kernel.

Put I=V∩A and J=V∩A'. The actual signed split-defect quotient is
\[
 Q=V/(I+J)\simeq \pi_1 S/I \simeq \pi_2 S/J.
\]
The two isomorphisms are the actual projections of the relation (first kernel J, second kernel I, after identifying by addition). The sum I+J is direct along the literal bit decomposition, with each part primitive on its own summand, so these descriptions also make sense in the normalized local windows with the stated equalities. Its rank is exactly the AP-006.3 defect δ(t,a). We price S as a subobject of the two free rows, not assert a separately constructed metric on Q.

Write v=r(V), r₁=r(π₁ S)=v−r(J), r₂=r(π₂ S)=v−r(I). With two real row metrics the recession function p_S is the support function of
\[
 x_1+x_2=v,\quad 0\le x_1\le r_1,\quad 0\le x_2\le r_2 .
\]
In particular r(Q)=r₁+r₂−v is literally the width of the x₁ interval. For standard coordinate weights e₁,e₂ this gives the precise readouts
\[
 r(Q)=p_S(e_1)+p_S(e_2)-p_S(e_1+e_2)
     =p_S(e_1)+p_S(-e_1).
\]
Thus exact split on this V is equivalent to linearity of the two-block support function (the base segment collapses); any of the positive signed-cut defects causes a genuine slope jump across equal weights. The individual ambient ranks of V,A,A' do not give this check: it is the joint projections of the actual relation S that expose it. The same readout works for the k direction, without identifying the two different splits or deducing other mixed identities.

At (t,a)=(0,0), v=1/2, and with m the AP-006.1 positive quarter pairing and s,h its variances,
\[
 r_1=\frac14+\frac{1}{2\pi}\arcsin((s-m)/\sqrt{sh}),\qquad
 r_2=\frac14-\frac{1}{2\pi}\arcsin(m/\sqrt{sh}).
\]
The signed density test therefore gives width >3/80; the universal lower endpoint is approximately .03750246 as independently certified. On this calibrated Gaussian pair, either exact zero-cut projected slope determines m by inverting its stated arcsine; an abstract polytope without that calibration does not identify the pairing law. These slopes do not measure a separate degree on Q.

## A bounded covolume comparison already sees the slope jump

There is a uniform (in the allowed degree mean) initial bound on the same relation. In the elementary state D₀=A⊕A'⊕V⊂M³ take g=(1,1,−1). Its actual image is the full unit already integrally (A+A'=M), so D(g,D₀)=0; the kernel K is the integral graph {(x,y,x+y):(x,y)∈S}. At unit metrics its top logarithmic singular value is ½log3. Equation (5) gives f(K;I₃)≤f(D₀;I₃)+½log3. The graph column matrix L with rows (1,0),(0,1),(1,1) completes by a unit upper-coordinate preservation shear. Formula (12) says f(K;I₃)=f(S;(L*L)⁻¹)≥f(S;I₂) by decreasing monotonicity. Elementary entropy calibration gives f(D₀;I₃)≤(3/2)log2. Consequently
\[
                     0\le f(S;I_2)\le\tfrac12\log24 .
\]

Let G_{τ e₁}=diag(e^(−2τ),1), and use the independently defined degree on this same S. The unit-base form of (13) implies
\[
 \delta(t,a)-\frac{2f(S;I)}{\tau}
 \ \le\
 \frac{f(S;G_{\tau e_1})+f(S;G_{-\tau e_1})-2f(S;I)}{\tau}
 \ \le\ \delta(t,a).
\]
At the zero pair and τ=256 the centered bidirectional metric chord is >7/320: δ>3/80 and log24<4 give error <1/64. This is a finite comparison in the constructed degree, not a claim that the native raw real metric computes it or a universal numerical invariant of all finite lattice representatives.

## What these slopes cannot see on the same V

On two copies of the **same quarter cut V**, the two literal wires g=π₁−π₂ and 2g have exactly the same generic kernel ΔV, hence identical rank function, two-row slopes, and the same degree as a generic state at the same metric. Yet in the ordinary dyadic depth n the literal bottom pull of 2g has r(V) additional length-one directions over the reduced diagonal (the difference coordinate lies in V_n[2]=2^{n−1}V_n by purity). Its normalized excess is r(V)/n per row-unit convention, whereas the primitive generic diagonal and the unit coefficient wire have no such extra directions. These arrows already live on the same original named quarter subobject; no auxiliary artificial marking is required. Likewise ±identity graphs on V have the same individual projected ranks but are different maps (at odd primes even their raw graph intersections distinguish them). A projected-rank polytope detects the indicated rank-level nonsplit quotient, not an arrow, a Smith profile, arithmetic degree of the wire, or a full common comparison.

## Reading a rank at finite scale

More generally, on the unit-based apartment put $F(s)=f(S;G_s)$ and $H=F(0)$. The bounds $p\le F\le p+H$ from the metric degree imply that every subgradient $g$ of $F$ at $ts$, $t>0$, lies in the projected-rank polytope: apply the subgradient inequality on a ray in any direction and pass to its recession. Applying the same inequality at the origin gives $0\le p(s)-g\cdot s\le H/t$. If the weights decrease and $A_i$ is the prefix of size $i$, summation by parts gives
$$\sum_i(s_i-s_{i+1})[r(\pi_{A_i}S)-g(A_i)]\le H/t.$$
Every summand is nonnegative, so a positive gap $\Delta$ bounds the corresponding prefix error by $H/(t\Delta)$, including prefixes between tied levels. Alternatively, for $0\le t_1<t_2$, a two-scale directional slope lies in $[p(s)-H/(t_2-t_1),p(s)]$: the difference $F(ts)-tp(s)$ is convex and bounded on the ray, hence nonincreasing. Approximate evaluations of accuracy $\varepsilon$ enlarge this interval by $2\varepsilon/(t_2-t_1)$.

The complete coordinate rank function and initial height still do not determine the profile. The primitive lines generated by $(1,8)$ and $(4,7)$ have the same coordinate ranks and unit covolume $\tfrac12\log65$. Formula (12) gives along $(t,0)$ the same slope $1$, but after subtracting $t$ their heights tend to $0$ and $\log4$, respectively. These are offsets on two different states, not variation of the mean on one state.
