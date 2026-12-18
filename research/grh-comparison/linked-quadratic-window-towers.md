# Linked quadratic windows, sharp overlap and an Euler-product obstruction

**Status.** Actual nested multiquadratic towers can preserve old marked local factors while each new quadratic direction equilibrates against its parent on a new finite window. Positive overlap has a sharp weighted-median obstruction. Separately, a deterministic compatible local limit can satisfy stronger-than-square-root centered window estimates *at all scales* without even a meromorphic quadratic Euler function. Neither construction is fixed-field ERH/GRH or Artin holomorphy.

Use the [original Alpöge moment](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M29208.lean#L18-L58), its kernel [M40988:12–16](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M40988.lean#L12-L16), and the [compact-filter](alpoge-finite-prime-band.md) and [prefix-conditioned](quadratic-prefix-conditioned-windows.md) notes. Thus \(K_t(v)=\Phi(t/v)/t\), \(\Phi(z)=\int_0^z[1-(1-u)_+^4]du/u\), and the paired moment uses the positive weights \(a_p(t,q)=\log p[K_t(p)-K_{qt}(p)]\). For a compact observation use \(w_p(T)=\log p\,\psi(\log(T/p))/(M p)\), with \(M=\int\psi\), where \(\psi\) is the explicit nonnegative compact filter of the preceding note, positive on \((-\log R,0)\). All centered estimates below compare with the **same arithmetic data**, not a rational-prime asymptotic with an unproved error.

## 1. A nested finite tower with relative equilibration

Fix an actual multiquadratic \(F/\mathbf Q\), let \(G=\operatorname{Gal}(F/\mathbf Q)\), and fix a finite prefix cutoff \(L\) containing all ramified primes of \(F\) and all previously observed primes. For an odd squarefree quadratic radicand \(d\) with \(K_d\not\subset F\), write \(F'=F K_d\), \(G'=G\times\{+,-\}\). Let \(b^F_g(p)=1\) if \(p\) is unramified in \(F\) with Frobenius \(g\), and zero otherwise. For an odd prime the exact source-convention identity is
$$
 b^{F'}_{g,\sigma}(p)-\tfrac12 b^F_g(p)
 =\tfrac12 b^F_g(p)\big[\sigma(d/p)-\mathbf1_{p\mid d}\big]
 \qquad(\sigma\in\{1,-1\}).
$$
Indeed for a prime unramified in both fields the two Galois readings are independent coordinates of the *same* local Frobenius. If it ramifies in the new quadratic, both child weights are zero; the Jacobi symbol is zero and the ramification subtraction accounts for both halves. If it ramifies in the parent, all weights here are zero. At 2 we use a split extension and keep the exact local copy statement.

Take constants \(A\ge1\), \(0<\gamma<1\), \(0<\delta<\gamma/2\), and take \(x\) sufficiently large depending on \(F,L\); put \(U=x^A\). Take a prime \(q\in[U,2U]\) completely split in the fixed parent, by ordinary fixed-field Chebotarev. In the prefix-collision construction use the split reference. Thus \(d=rs\) is a product of two distinct primes in the same Legendre bucket, with the bucket imposing equality mod 8 and at all odd primes through \(L\) and at \(q\), and with \(r,s\asymp U^{\gamma/2}\) both larger than \(L\). The family has size \(\gg_L U^\gamma/(\log U)^2\). Its radicands avoid the support of the finitely many squareclasses defining \(F\): as all their ramified primes are below \(L\), and the positive new squareclass has a fresh odd valuation at \(r\), it is independent of them. At every \(p\le L\), \(\mathbf Q_p(\sqrt{d})\) as a quadratic étale algebra is split; hence
$$
 F'\otimes_{\mathbf Q}\mathbf Q_p\simeq
 (F\otimes_{\mathbf Q}\mathbf Q_p)\times(F\otimes_{\mathbf Q}\mathbf Q_p)
$$
as the marked parent algebra. The factors' local orders/completions, decomposition and inertia, and marked Frobenius are copied, not averaged.

For each fixed \(g\), apply the earlier quadratic-large-sieve and Sobolev-in-scale proof with coefficients \(a_p(t,q)b^F_g(p)\) and their scale derivatives instead of \(a_p(t,q)\). Deleting primes by this actual parent mark only reduces their squared norms. The collision subfamily costs \(O_L((\log U)^2)\) density; all ramification and cutoff errors are unchanged. Thus outside a power-small fraction one gets
$$
 \sum_p a_p(t,q)b^{F'}_{g,\sigma}(p)
   =\frac12\sum_p a_p(t,q)b^F_g(p)+O(t^{-\delta})
 \qquad(x\le t\le U)
$$
for both signs. The finite union over \(g\in G\) still leaves passing fields because \(F\) is held fixed before choosing \(x\). The cited large sieve is [Heath-Brown, Theorem 1](https://matwbn.icm.edu.pl/ksiazki/aa/aa72/aa7234.pdf#page=2); no theorem about the parent distribution at the target power scale is used. The auxiliary \(q\) is split in the child as well.

**Iteration.** Starting at \(F_0=\mathbf Q\), choose the \(n\)-th scale sufficiently large after the entire previous stage. After choosing \(F_{n+1}\), take \(L_{n+1}\) at least \(q_n U_n^2\), all old cutoffs, every ramified prime of \(F_{n+1}\), and \(n+1\). Repeat. This produces a genuine nested tower of degree doubling with fresh ramified primes at each stage. The relative moment estimate on stage \(n\)'s window is frozen on its finite observation as all later steps split at those primes. The infinite union has finite stabilized local completions at every rational prime; its Galois group is a product of quadratic groups. A decomposition group at a fixed \(p\) is already carried by a finite stage because all later quadratic coordinates are local squares there. The extension as a whole is not a number field and has infinitely many ramified rational primes.

There is a linked **diagonal quadratic** variant on the same tower. Let \(D_n\) be the product of the chosen independent positive quadratic radicands through stage \(n\); its squarefree part equals the product here because the supports are disjoint. At stage \(n+1\) in the sieve add the bounded prime coefficient \((D_n/p)\) to the finite test list. Outside the old ramified primes, the new diagonal character is exactly \((D_n/p)(d/p)\); the old ramification costs a fixed finite low-prime contribution, and new ramification has the same height bound. Hence one can choose the next stage so the diagonal quadratic has centered moment \(O(t^{-\delta})\) against half the actual rational-prime moment on its new window as well. Future stages copy that entire finite local observation. The diagonal fields themselves are not inclusions, and the diagonal local limit ramifies at all fresh prime pairs; no fixed quadratic realizes it.

## 2. Two exact limits on what can propagate

**Weighted-median overlap threshold.** For a fixed parent label \(g\) and a positive compact observation, let \(A_g=\sum_p w_p(T)b^F_g(p)\). Force the new twist to split on a prefix through \(L\), and, if imposed, at the separately prescribed split \(q\). Let \(P_g\) be the part of \(A_g\) on this forced-split set. For the split child row,
$$
 E_{g,+}=\sum_p w_p(T)b^{F'}_{g,+}(p)-A_g/2\ \ge\ P_g-A_g/2 .
$$
If \(P_g\ge A_g/2\), equality is attainable: force inertness at every unforced prime in this compact observation (CRT), keeping the full recorded split prefix and any designated split \(q\). Enforce one fresh ramified odd prime outside the finite observation to ensure independence from the parent (e.g. impose that valuation exactly 1). If \(P_g<A_g/2\), choose a subset of the remaining positive weights that raises the split child mass to within one largest unforced weight of \(A_g/2\), by taking weights one by one up to the first crossing. Prescribe these primes split and all other active primes inert. Thus the exact lower bound on the minimum absolute error is \((P_g-A_g/2)_+\); it is attained in the overshoot regime, and the only error needed otherwise is \(O_\psi(\log T/T)\). This comparison does not impose a new discriminant cap on the extremizing field. For the paired kernel truncating and then letting the artificial terminal point tend to infinity makes the same statement for the infimum, up to the explicit discarded-tail error.

When \(F\) is fixed, ordinary Chebotarev and partial summation give \(A_g\to1/|G|\). If \(L/T\to\lambda\in(1,R)\), the prefix fraction tends to \(M^{-1}\int_{-\log\lambda}^0\psi(y)dy\), irrespective of the one separately frozen prime. Because \(\psi>0\) in the interior, there is a unique median cutoff ratio. Freezing more than this ratio forces a positive, asymptotically constant centered error at that label: no new relative balance is possible in that overlapped window. Freezing below it has no such obstruction in the absence of a height cap. This rules out a model that both copies all old observations and rebalances every new independent coordinate on the same observations.

**Heredity is semantically exact for actual Artin factors.** In the source convention, summing child labels gives the parent row minus those primes newly ramified, so even absolute child estimates at a later scale only imply a parent estimate once that discrepancy and the sum of errors are controlled. In actual Artin formalism, if \(\rho\) is a representation of \(G\) and is inflated to \(G'\), the local Euler factors agree **at every prime**, including ramified ones: inertia in the larger decomposition group maps onto inertia in the smaller group, its invariant space for the inflated representation is the same, and arithmetic Frobenius acts there by the same quotient element. Thus the actual logarithmic-derivative coefficients for a fixed pulled-back character cannot be improved by passing to finer splitting fields. Summing over the child rows with a fixed parent character, with the correct source ramification correction, recovers that fixed character's test; there is no dimension averaging of its residue order. This does not turn the relative equilibration in §1 into an absolute estimate for old characters on future scales. A later uniform absolute estimate which would do that is precisely further fixed-arithmetic input.

## 3. All-scale local consistency and power saving still do not supply a field

Choose any finite set of distinct prime completions from a real reference at the start. Optionally require an infinite sparse collection \(\mathcal R=\{r_j\}\) of additional odd ramified primes, with \(r_{j+1}>r_j^2\), disjoint from the initial finite set; pick either ramified unit class there. Or keep only the finite original ramified set, which may be empty. At all remaining primes in increasing order prescribe quadratic split and unramified-inert **alternately**, assigning signs \(\xi_p\in\{1,-1\}\); at ramified primes set \(\xi_p=0\). Initial finitely many signs may be as in the reference. Then the partial sums of the signed prime list are bounded. Every finite prefix of these full local quadratic algebras can be realized by a real quadratic via the residue/valuation CRT construction of the preceding prefix note. To ensure a true field when all existing primes are split, prescribe one fresh ramified prime outside that prefix. One can choose successive realizing fields to agree exactly through all earlier cutoffs, including earlier **prescribed** ramified types. These moving fields need not retain any auxiliary ramification outside the data already frozen.

**All-scale deterministic improvement.** Write \(w_{1,*}(p)\) for 1 at split primes and zero at inert or ramified primes. For \(v\le t\),
$$
 \log v\,K_t(v)=\frac{\log v}{t}(25/12+\log t-\log v);
$$
its variation over \([2,t]\) is \(O((\log t)^2/t)\). For \(v>t\), \(K_t(v)\le4/v\) and \(|\partial_v K_t(v)|\le4/v^2\), giving variation \(O(\log t/t)\) on that part. Thus bounded signed partial sums and Abel summation give
$$
 \left|\sum_p\xi_p\log p[K_t(p)-K_X(p)]\right|
   =O((\log t)^2/t)\qquad(X\ge t\ge3)
$$
uniformly, since \((\log X)^2/X\ll(\log t)^2/t\) for \(X\ge t\ge3\). For the compact weight the same argument gives \(O_\psi(\log T/T)\) by total variation on the finite band. The actual identity-label centered weight is \((\xi_p-\mathbf1_{\{p\ \mathrm{ramified}\}})/2\). Sparse ramified primes cost only these same orders: their \(\sum_{r\le t}\log r\ll\log t\) by repeated squaring, and their \(\sum_{r>t}\log r/r\ll\log t/t\) by a dyadic count of a bounded number per block. In any fixed-ratio band there are only \(O_\psi(1)\) sparse primes. The finitely many original primes contribute within the same bounds. Thus both centered moments have power saving for every \(\delta<1\), at **every** large scale, regardless of the growing realization fields. The paired statement in fact holds for all \(X\ge t\), so in particular for any split auxiliary prime with \(X=qt\).

For any finite range of observations one realizing quadratic can match them jointly: at compact upper endpoint \(RU\) freeze the prefix through that endpoint, or for all paired observations \(t\le U\), \(q\le t^B\), freeze through \(P\ge U^{B+2}\). The difference from the limit on the paired full moment is at most the unsigned discarded tail \(O(qt/P)\le O(1/t)\). This follows from the sharp elementary tail bound in the earlier finite-band note, and does not require the realizing field's unknown local signs beyond \(P\). At controlled but much larger height, such a lift can be made with \(\log|\mathrm{Disc}|=O(P)\): use the prescribed local CRT progression, whose modulus logarithm is \(O(P)\), choose the progression length a sufficiently large absolute multiple of its modulus for a positive squarefree count, and include one fresh ramified prime \(\asymp P\) if needed. No claim is made that these simultaneous lifts meet the polynomial discriminant height of §1.

**Analytic incompatibility even with plausible local ramification.** Consider the formal nontrivial local quadratic product
$$
 L_*(s)=\prod_{p:\xi_p\ne0}(1-\xi_p p^{-s})^{-1}\qquad(\Re s>1).
$$
The first-power Dirichlet series \(\sum_p\xi_p p^{-s}\) is holomorphic on \(\Re s>0\) by bounded signed partial sums and compact-uniform summation by parts. The terms of logarithmic prime-power degree at least three converge absolutely on \(\Re s>1/3\). The term of degree two is \(\frac12\sum_{p:\xi_p\ne0}p^{-2s}\), since every nonzero sign squares to one. Subtract the degree at least two expansion of \(\log\zeta(2s)\), which converges absolutely for \(\Re s>1/4\), and the finite or sparse ramified-prime sum, holomorphic for \(\Re s>0\). It follows that
$$
 L_*(s)^2=\zeta(2s)\exp H(s),\qquad H\text{ holomorphic on }\Re s>1/3,
$$
initially on the domain of the Euler product and then for the continuation of its square. The right side has a simple pole at \(s=1/2\); a meromorphic square has even local order. Hence \(L_*\) has no meromorphic continuation across that point. Equivalently its logarithmic derivative, continued by the square relation, has a half-integral residue there, unlike a genuine Artin factor. This obstruction also holds with **only the prescribed finite reference ramification**, not merely in the easy infinite-ramification case. It isolates the missing global spectral order/integrality constraint: even all complete local prefixes separately realized over number fields, linked restrictions, and strong centered prime-linear estimates on every scale do not force a global quadratic L-function.

## 4. A square-root lower obstruction in every fixed true quadratic

Let \(\chi\) be the actual nontrivial real Dirichlet character of a fixed quadratic field, and set
$$
 B_\chi(T)=\sum_p w_p(T)\chi(p),\quad
 J_\psi(s)=M^{-1}\int\psi(y)e^{-sy}dy,quad
 m=\operatorname{ord}_{w=1/2} L(w,\chi)\ge0 .
$$
For the same compact filter, **unconditionally**
$$
 \liminf_{T\to\infty}\sqrt T\,B_\chi(T)
 \ \le\ -(m+1/2)J_\psi(-1/2).
$$
Here \(J_\psi(-1/2)>0\). For the centered split-label moment the right constant is divided by two, since beyond the finitely many ramified primes this moment is \(B_\chi(T)/2\). In particular the deterministic \(O_\psi(\log T/T)\) of the compatible local limit is impossible on all sufficiently large scales of any genuine fixed quadratic.

For the proof put \(D_\chi(w)=\sum_p \chi(p)\log p/p^w\). Near and to the right of \(w=1/2\), its meromorphic continuation is
$$
 D_\chi(w)=-L'/L(w,\chi)-
              \sum_{p\ \mathrm{unramified}}\log p/p^{2w}
              -\sum_{p,j\ge3}\chi(p)^j\log p/p^{jw}.
$$
The last term is holomorphic on \(\Re w>1/3\). The middle term is the first-prime logarithmic derivative of the rational zeta at \(2w\), up to a holomorphic higher-power correction and a finite ramified correction; it has residue \(+1/2\) at \(w=1/2\) and is holomorphic to the right. Thus the residue of \(D_\chi\) at \(1/2\) is \(-m-1/2\), and all real poles to its right have negative residue, from zeros of the entire nontrivial Dirichlet L-function. The Mellin transform of \(B_\chi(T)\) over \(T\ge1\) equals \(J_\psi(s)D_\chi(1+s)\) plus an entire initial correction, initially \(\Re s>0\). The multiplier is positive on the real axis; no Mellin-zero issue enters this residue test.

Suppose \(B_\chi(T)\ge-C T^{-1/2}\) eventually. Apply the same nonnegative-transform Landau principle used in [Chapter 61](../../manuscript/61-prime-sum-landau-transfer.md) to the ultimately nonnegative function \(B_\chi(T)+C T^{-1/2}\), replacing its finite initial interval as necessary. If the abscissa of convergence were above \(-1/2\), it would be a real singularity, and the meromorphic formula has only poles of negative residue there. Approaching along the real axis from the convergent side would force negative values near that pole, contradicting nonnegativity. The abscissa is at most \(-1/2\). At the boundary the residue is \(C-(m+1/2)J_\psi(-1/2)\), which by the same nonnegativity cannot be negative. Thus every such eventual lower-bound constant is at least the displayed value, proving the liminf inequality. This is a fixed-field obstruction from the square term and integer central order, not a proof of the opposite inequality, critical-line zero location or a two-sided estimate. In particular it applies without assuming that off-line zeros are absent.

**Verification boundary.** The previous prefix, positive-band and small-height work supplies the finite kernels and unconditional averaging inputs; no external fixed-field GRH has been assumed here. The exact controls check the inherited split-parent distributions, overlap extremizers, alternating-kernel variation controls, and the degree-two prime sign pattern in the formal product. They are not a Lean replay or an approximation to an actual meromorphic L-function. The [exact control checker](../../computations/check_linked_quadratic_window_towers.py), run with Python 3.12.16, verifies these finite cases.
