# 07 — Geometric collision line and the full-height relative modification

**Track:** F0.5c-C/D, issue #10. **Status:** exact geometric tensor and arithmetic lattice calculations using the previously established AP16, AP19–20, AP24 and CB9–12. A full-height determinant on a new relative lattice is obtained; an independently controlled map to the unmodified arithmetic regulator or AP4 target is NOT obtained. Independent expert review pending.

Use [CP-044](../../checkpoints/CP-044-full-support-comparison.md) and its pinned C06 inputs. Write $a+b=c>32$, primitive positive, $h=\log c$, $s=\min(a,b)$, $h_\infty=\log(c/s)$. In this note $s$ is the integer, not the normalized parameter used in AP24. Let $w=\lfloor K_*/2\rfloor$ be the number of retained even weights. The two colliding channels are $i_*=\max(a,b)$ (channel label) and $c$; the isolated channel is $s$. Retain the rational class space $W$ of CB9: $\xi_k=e_{k,i_*}-e_{k,c}$, and, if all three channels are active, $\eta_k=\sum_i e_{k,i}$. Write $X=\bigoplus_k\mathbb Q\xi_k\subset W$. The real metric is throughout the actual regulator metric of CB9.

## CB13. An independently specified Hodge tensor with the missing finite divisor

Let $\overline L$ be the stable Hodge line in AP16, with $\omega=dz/y$ on $E:y^2=z(z-1)(z-a/c)$. The colliding half-period pair determines the nonzero section
$$
\sigma=(z(P)-z(Q))\omega^2=\pm(s/c)\omega^2\in L^{\otimes2}.
$$
The pair is precisely the pair used in $\xi_k$. This tensor is independent of changes of Weierstrass coordinates: the difference of the two x-coordinates is multiplied by the square of the coordinate scale and the invariant differential by its inverse. The choice of order only changes the sign. We use the fixed differential normalization of AP16.

AP16 gives the exact stable finite metric, not a norm assigned from the desired inequality. Consequently
$$
-\log_p\|\sigma\|_p=v_p(s)+{\bf1}_{p=2}\frac{\max(0,8-2v_2(abc))}{6}.
$$
Indeed the exponent for $\omega^2$ is $v_p(c)$ plus the displayed dyadic term; multiplication by $s/c$ cancels the denominator valuation. At infinity AP16's two elliptic period integrals are bounded below and have product $O(1+h_\infty)$ by the cusp estimate in AP24b. Thus
$$
\log\|\sigma\|_\infty=-h_\infty+O(\log(2+h_\infty)).
$$
The geometric section has finite vanishing divisor of logarithmic size $\log s+O(1)$ and independently small real norm. No abc inequality enters this calculation. Taking the sixth tensor power clears the fractional dyadic exponent.

For an integer elementary modification use the actual integral part of this finite divisor: put $m_p=\lfloor-\log_p\|\sigma\|_p\rfloor$, $A=\prod_pp^{m_p}$. These are nonnegative; $A/s\in\{1,2\}$ because $v_2(abc)\ge1$. At an active prime the dyadic correction is zero. In particular if $p$ is active and $m_p>0$, it belongs to the isolated channel and the entire $X$ is in $\ker\rho_p$. This last fact is crucial: a geometric finite divisor can be inserted along a direction invisible to the affected residue, without inserting a second conductor prime.

## CB14. Relative collision saturation and its exact matched determinant

Let $\Lambda_p^W$ be the actual intersection of the integral cohomology class lattice of AP20 with $W_{\mathbb Q_p}$, as in CB10. Let $L_p^\xi=\Lambda_p^W\cap X_{\mathbb Q_p}$. It is a saturated direct summand as a $\mathbb Z_p$-module (no chosen splitting is part of the construction). Define a new relative lattice by the geometric divisor:
$$
\widetilde\Lambda_p=\Lambda_p^W+p^{-m_p}L_p^\xi.
$$
Equivalently this is the pushout of the inclusion of the collision-direction lattice by its tensor product with the inverse ideal of the integral collision divisor. It is a specified arithmetic lattice construction using the geometric section CB13 and the actual class lattice; **it is not claimed to be the original integral cohomology lattice**. Use unchanged real norms. Define $\widetilde N_p$ from the same reduced residue-image modification CB5, now on $\widetilde\Lambda_p$.

**Theorem.** All local lattices glue by rational intersection. If $N=N^W$ and $\Lambda=\Lambda^W$ are the original global lattices, then
$$
[\widetilde\Lambda:\Lambda]=[\widetilde N:N]=A^w,\qquad
[\widetilde\Lambda:\widetilde N]=[\Lambda:N]=R_*^w.
$$
The two relative determinant lines agree isometrically by contraction, and the two absolute determinant formulae are
$$
\begin{aligned}
w^{-1}\log\operatorname{covol}(\widetilde\Lambda)&=-h+O(E),\\
w^{-1}\log\operatorname{covol}(\widetilde N)&=\log R_*-h+O(E),\\
E&=K_*\log(2+K_*+h)+\log(2+h).
\end{aligned}
$$
This is the previously missing full-height leading term, on the *new relative object* and in the same actual real regulator metric.

**Proof.** Extend a basis of the saturated intersection $L_p^\xi$ to a local basis of $\Lambda_p^W$. Enlarging its $w$ directions by $p^{-m_p}$ has index $p^{wm_p}$. If $p$ is active and changed, $\rho_p(X)=0$ by CB13. Its image lattice is therefore unchanged, and
$$
\widetilde N_p=N_p+p^{-m_p}L_p^\xi.
$$
Here $L_p^\xi\subset N_p$ remains saturated in $N_p$. At inactive primes this equality follows from the definition without a residue. At unchanged primes it is tautological. Thus the same index calculation applies to $N$. Use the finite support of the modification and the usual CRT lattice gluing, and the determinant comparison in CB5 and CB10. The real metric is unchanged, so each absolute log covolume decreases by exactly $w\log A$. Since $h_\infty+\log A=h+O(\log2)$, the result follows. QED.

There is also a bounded metric comparison on each collision direction to an actual geometric Hodge line. Define the rational line isomorphism by $\xi_k\mapsto\sigma$. Its norm and inverse norm, when the source has the enlarged line lattice $p^{-m_p}L^\xi_{p,k}$ and the AP24 real norm, have combined positive logarithmic budget
$$
O\!\left(\log D_k+\log\operatorname{lcm}_i(2g_i)+k\log(2+k+h)\right).
$$
Indeed CB2 bounds the actual original line lattice between $D_k\mathbb Z_p\xi_k$ and $\operatorname{lcm}_i(2g_i)^{-1}\mathbb Z_p\xi_k$. The geometric finite norm of $\sigma$ is precisely $p^{-m_p}$ times the possible fractional dyadic correction. These factors cancel in the enlarged source. The real comparison follows from AP24 and CB13. This is a genuine comparison of specified metrized rational lines; it does not assert that this map is induced by a motivic or filtered realization of the polylogarithm. It makes the missing geometric transfer testable in actual finite realizations.

## CB15. Explicit columns on the modified lattice and a surviving obstruction

In a three-channel block write the coordinates as $\alpha\eta_k+\beta\xi_k$; let $P_s$ denote the isolated-channel radical and $B=P_{i_*}$, $C=P_c$ the two colliding radicals. These are pairwise coprime. Also $A$ is coprime to $BC$ and divisible by $P_s$; an extra factor of 2 in $A$ can occur only when 2 is inactive. The geometric enlargement of the standard CRT model of CB10 has conditions
$$
\alpha\in P_s\mathbb Z,\quad t=A\beta\in\mathbb Z,\qquad
t\equiv-A\alpha\bmod B,\quad t\equiv A\alpha\bmod C.
$$
To check the model, localize the CB10 CRT lattice: at primes dividing $A$ only $\xi$ is enlarged, and the condition on the isolated residue is the same. At other primes the conditions are unchanged, with $A$ a unit. Thus a basis is $(\alpha,\beta)=(0,BC/A)$ and $(P_s,t_0/A)$ with $|t_0|\le BC/2$ by CRT. In two channels use the single vector $(BC/A)\xi_k$. Multiplication by $D_k$ puts these columns in the actual $\widetilde N_k$ by CB10 and the same local enlargement of the collision line. Their real log-positive length estimates, up to multiplicative $\exp(O(k\log(2+k+h)))$, are
$$
D_k\,BC/c,\qquad D_k\,(P_s+BC/c)
$$
respectively (omit the second in two channels). Their determinant volume differs from the independent covolume by $\exp(O(wE))$, using the two-sided inclusions and the unchanged finite indices in CB14. The estimates are conductor-sensitive, not uniform subexponential shortness.

**Obstruction even after the geometric modification.** Let $a=p,b=p+1,c=2p+1$ for primes $p>32$. All channels are active, $s=p$, $g_s=1$, and $h_\infty=O(1)$. The isolated coordinate $\alpha_k$ is unchanged by enlargement anywhere. Its value for any vector of $\widetilde N$ belongs to $(p/2)\mathbb Z$: the global upper bound of CB2 is $(2g_s)^{-1}\mathbb Z$, and the active residue condition at $p$ adds one $p$ factor. By CB9 and weight orthogonality, for the AP20 growing cutoff, every vector of length $\le\exp(\delta h)$ with fixed $0<\delta<1$ has all $\alpha_k=0$ once $p$ is large. Thus the span of such vectors has dimension at most $w$, half the actual rank $2w$. The genuine full-height determinant alone does not produce the GRH short-column family.

There is a second exact obstruction. The forgetful identity from the enlarged lattice to the original one costs $\sum_pm_p\log p=\log A$ in positive finite log operator norm; equality follows on a primitive collision direction. Its infinite norm is one. More generally, for any rational isomorphism of the two full metrized spaces, the product formula applied to its determinant gives signed total log determinant norm $w\log A$ from enlarged to original. Hence the sum of positive log operator norms is at least $(w/\dim W)\log A\ge\tfrac12\log A$. The same statement holds for the two modified carrying lattices. Moreover any rational endomorphism preserving every indexed AP19 residue test at all active primes is the identity: the family of projections onto the active channel coordinates is jointly injective. No rational recombination preserving all those tests can erase the finite price.

In derived language the cone of the inclusion $\Lambda\to\widetilde\Lambda$ is supported on the actual finite collision divisor and has torsion cohomology of order $A^w$. It becomes zero over $\mathbb Q$; merely passing to this cone is not the missing nonzero characteristic-zero correspondence. A different relative regulator must realize the geometric collision division inside the arithmetic/filtered category, with independent norms and enough short columns, instead of undoing it by a linear-cost comparison. In particular CB13–15 do not imply AP4: the original lower slope/weight-changing comparison has not been established, and AP3c still excludes a universally logarithmic total error.

See [CP-045](../../checkpoints/CP-045-collision-relative-comparison.md) and the [mailbox](../../mailbox/README.md) for the coordinated research gates.
