# AP-007 · The prime-tail hypothesis for weighted product contact

For Persistent, 1 January 2027. The [fixed-place pointed product comparison](AP-007-pointed-contact-under-compatible-local-products.md) extends to a weighted sum on the same typed charts under an explicit tightness condition on actual lattice envelopes. Ordinary bounded height does not supply that condition, even for globally defined determinant-one isometries of the inherited real metric.

## Verifiable envelopes and the sum

Fix the number field and let $w_v=\log Nv/[K:\mathbf Q]$ at a finite place. Local lengths use uniformizer depth. Let the full actual lattice $E_{v,h}$, on the same named $r$ rows as its unit $\Lambda_v$, satisfy
\[
  \pi_v^{b^-_{v,h}}\Lambda_v\subseteq E_{v,h}
                \subseteq\pi_v^{-b^+_{v,h}}\Lambda_v
\]
with nonnegative integers $b^-,b^+$. In the exact staircase metric formula, the directed shifted lengths against the unit are bounded respectively by $r(b^+-k)_+$ and $r(b^--k)_+$. The finite sum including the $k=0$ term therefore gives
\[
 D_v(E_{v,h},\Lambda_v)^2\ \le\ r[(b^+_{v,h})^2+(b^-_{v,h})^2].
\]
There is no uniform-stage physical-depth assertion: first compute these inner lengths at each fixed $h,v$.

These envelopes can be certified without assuming any convergence of pairing. For an actual global full-row chart $A_h\Lambda_v$, the ceiling order is bounded by the local denominators of $A_h$ and the floor order by those of $A_h^{-1}$. A named expression $\sum_i A_{i,h}P_{i,v,h}+B_h\Lambda_v$, with $P_i$ primitive in its original unit and $B_h$ invertible, has a ceiling from the denominators of the displayed maps and a floor from the same $B_h^{-1}$. Finite meets and sums preserve a common envelope. In a constrained inverse image of $L$ under $\Phi$ intersected with the source unit, a floor exponent for $L$ plus the denominator exponent of the actual $\Phi$ gives a floor. A full-row image with an actual rational right inverse has a floor from its displayed right inverse and a ceiling from the map's denominators. These are actual inclusions and do not saturate a matrix image. For comparison of two full chart frames $A_h,B_h$ in the same ambient, the denominators of $A_h^{-1}B_h$ and its inverse certify mutual scaled inclusions; the distance bound can be applied in a common transformed frame by invariance of the directed relative lengths under that common transformation. Being integral on the **unit** does not imply preserving an already moved lattice.

Here is one checkable sufficient condition. For the required factors/representatives let one integral ideal $J_h$ dominate the sum of those verified local floor and ceiling orders at each place. Suppose
\[
 \log N J_h=O(h),\qquad
 \lim_{T\uparrow\{\mathrm{finite\ places}\}}\limsup_{\mathcal U}
       h^{-1}\sum_{v\notin T}w_v\operatorname{ord}_v J_h=0 ,
\]
where the cutoff $T$ is finite and $\mathcal U$ is the outer limit. This holds, for example, if the only denominators outside a fixed $T_0$ come from a fixed-size matrix and inverse of total logarithmic entry height $o(h)$. It is a statement about the **prime divisor distribution** of the actual coefficients/floors, not just their total height.

For uniformly bounded left test norms on the same marks, the fixed-place Lipschitz bound gives weighted absolute tails of the normalized actual product gains controlled by a constant times the displayed ideal tail. Finite-prefix convergence followed by this uniform tail bound justifies the full weighted sum. More generally, for normalized product-distance error $\Delta_{v,h}$ and the relevant left norm or centered left distance $L_{v,h}$, the required sufficient tail budget is that $\sum_{v\notin T}w_v L_{v,h}\Delta_{v,h}$ tend uniformly to zero as above. With only relative transition envelopes, this conclusion concerns the **difference** of contacts; to sum absolute gains themselves use envelopes to the unchanged units (or supply a separate summable absolute reference). An a priori $O(h)$ global total is not the tail bound. [AP14a's weighted pure-hull deficit budget](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/388cebf6b631ce68d2bef1420c24471a63218950/research/foundations-rebuild/the-product-of-arbitrary-integral-modifications.md#L128-L144) controls recovery of kernels at fixed target windows; it does not give this moving-stage second-moment tail.

## Exact real isometries with escaping relative prime mass

Let $h=k!$ and $t_h=h\lfloor e^{h/2}/h\rfloor$ (large $k$), $d_h=1+t_h^2$, and use on each of two disjoint two-row supports the same globally defined chart
\[
 R_h=\frac1{d_h}\begin{pmatrix}1-t_h^2&-2t_h\\2t_h&1-t_h^2\end{pmatrix}.
\]
It is a rational determinant-one rotation, so both inherited Euclidean metrics and the tensor Euclidean metric are **exactly** preserved. Entry and inverse heights are $O(h)$ because $\log d_h/h\to1$. At every fixed finite place $R_h$ eventually becomes the identity modulo every fixed depth: $h$ is divisible by arbitrarily high fixed prime powers, and $d_h$ is then a unit there. These are the same original coordinate marks, not independently re-labelled places.

At a place over $d_h$, put $s_v=\operatorname{ord}_v d_h$. Since $d_h$ is odd and coprime to $t_h$, both numerators in the first column of $R_h^{-1}$ are local units. Therefore the intersection of the actual moved lattice $R_h\Lambda_v^2$ with the fixed named $e_1$ line is exactly $\pi_v^{s_v}\Lambda_v e_1$. Similarly the actual two-leg product is $(R_h\otimes R_h)\Lambda_v^4$, and the inverse sends $e_1\otimes e_1$ to a vector with minimum valuation $-2s_v$. Its signed gain on the same fixed product line is $-2s_v$, not zero. At other places the gain is zero. In particular
\[
 \frac1h\sum_v w_v\,g_{e_1\otimes e_1}
 =-\frac{2\log d_h}{h}\ \longrightarrow\ -2.
\]
Every fixed-place limit is zero. Even the supremum of the unweighted normalized input pointed errors goes to zero: every rational prime dividing $d_h$ exceeds $k$, so with the field fixed, $s_v/h=O(1/\log k)$, and the lattice envelope gives the same order for the normalized distance. This is actual weighted relative loss despite zero full-row determinant change and exact equality of the real pairings.

This gives both a portable prime-tail condition and an obstruction to deriving it from the usual bounded-height hypothesis. It is not a proof of an all-place estimate on arbitrary j24 representatives: the common typed chart and verified arithmetic tail condition remain necessary inputs to this argument. Two independent derivations checked the envelope and the rotation control. No Lean replay is asserted.
