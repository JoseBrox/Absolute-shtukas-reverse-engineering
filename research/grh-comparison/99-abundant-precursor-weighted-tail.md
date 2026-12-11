# CB103 — Separate moderate and ultralarge exceptional primes by abundant-precursor averaging

CP-078, on A40/A229 2bd23eb3d395f4c7099839ce9e540430e18863de, the actual CB87/92/94/96–A221 calibrated family, not the separate AP151/AP157 original logistic family. This is a new elementary sufficient reduction for the remaining tail. It does not assert the distribution of the exceptional primes.

Use A229's fixed calibration group, fixed eligible common exponent u=2^s w, and height bound h_0<=Hbar<=H_0. Take the actual set of good reduced coprime precursor ratios left after its exclusions, of cardinality N with N>=exp((log 2-o(1))r) on its stated inputs. In particular every retained ratio keeps the actual dyadic calibration, surplus, size and previously paid full-contact/truncation budgets. All comparisons below take place **after** the common exponent and that group have been chosen; they do not count one prime as identifying a unique exponent across different precursors.

Write b_i=c_i^u-a_i^u for the resulting difference, with 0<b_i<exp(H). At p>z the precursor endpoints are p-units. Set

$$
d_p=\left\lfloor\frac{2\bar H}{\log p}\right\rfloor+1.
$$

For two distinct reduced ratios the cross determinant is a nonzero integer of absolute value <exp(2 Hbar); hence their reductions modulo p^(d_p) are distinct. At odd p the unit group modulo this power is cyclic, and the number of roots of X^u=1 is at most u. Consequently for every p>z, not just primes in a polynomial range,

$$
\#\{i:v_p(b_i)\ge d_p\}\le u.
$$

This is A229's injectivity method with the actual group height Hbar. It remains valid for p|u. If p>exp(2 Hbar), then d_p=1 and at most u of the entire precursor pool have even one contact with p. This last assertion does not depend on the sum of all possible prime forms.

Let Y be A229's full-contact cutoff, and let 0<=omega_p<=1, Y<p<=exp(H), be a common nonnegative weight envelope **independent of the choice of precursor inside this pool**. In the intended application it majorizes the proportion of retained weights at which the actual intrinsic order at p exceeds the already-paid threshold, for every member of this pool; one must verify such a common envelope, not interchange the chosen bands. It can be zero at primes that cannot occur for the common exponent. A residual contribution bounded at each p by its full contact times omega_p then satisfies the exact bound

$$
\begin{aligned}
\frac1N\sum_i\sum_{p>Y}\omega_p\,v_p(b_i)\log p
 &\le 2\bar H\sum_{Y<p\le\exp(2\bar H)}\omega_p
       +\frac{Hu}{N}\sum_{Y<p\le\exp(H)}\omega_p .
\end{aligned}
$$

Indeed for nonexceptional i at p the contact is at most 2 Hbar (and zero if d_p=1); for the at most u exceptional i the contact is bounded by H. Sum the nonnegative estimates. This requires neither pairwise independence nor a prime-density conjecture.

In particular it suffices to prove the **two separate** bounds

$$
\sum_{Y<p\le\exp(2\bar H)}\omega_p=o(H/\bar H),
\qquad
\sum_{p>\max(Y,\exp(2\bar H))}^{p\le\exp(H)}\omega_p=o(N/u).
$$

The first also bounds its contribution to the second summation in the previous estimate, because H u/(N Hbar) tends to zero on the stated A229 size ranges. Averaging then selects a precursor with o(H) residual while preserving the original calibration and previously paid budgets; no additional thinning of the weight band is invoked. The ultralarge prime threshold allows exponentially many exceptional prime weights in r, rather than requiring a polynomial bound there. More generally the same inequality supplies a precise quantitative cost for a proposed weighted incidence theorem; the elementary bound is not an asymptotic theorem on the actual omega_p.

This criterion complements A225's factor-weighted maximum criterion. It exploits the ability to select among A229's many precursors after fixing the common exponent, and cannot be substituted into a fixed-precursor estimate without that abundance. It gives no unconditional improved cutoff beyond A229, no bound for the actual sums of higher cyclotomic orders, and no assertion about the separate original logistic family. Establishing these common weighted envelopes or a stronger aggregate estimate remains the prime-tail task.
