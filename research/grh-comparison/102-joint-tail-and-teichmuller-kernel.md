# CB105 — Sharpened joint precursor/exponent envelope and a higher Teichmüller–Bernoulli Fourier kernel

CP-080. Credit A229/CB103, A41/A233 and Support BT-P1/P2 for independent overlapping joint selection ideas. C33/AP169 supplies a different exact simultaneous evaluation method on the original logistic family. No asymptotic scarcity theorem is proved.

## 1. Combine the two actual selection improvements without a false abundance hypothesis

Fix A229/A233's calibrated pool of N distinct reduced smooth precursor ratios of height <= Hbar and J eligible odd prime exponents w, with common s, u_w=2^s w<=U. Let H* be an actual uniform upper bound for u_w log c_i on all pairs (use the actual construction-height cutoff, not an unverified equality h=H). At each w assume the previous exclusions leave at least beta_0 N precursors, beta_0 bounded away from zero (A233 gives N/2 on its pinned sieve inputs). All previous costs and the two separate calibrations are retained. The candidate pairs need not form a full Cartesian product.

For p>z, D_p=floor(2 Hbar/log p)+1. Determinant separation implies distinct precursor ratios modulo p^D_p. At most u_w of them have valuation of c_i^u_w-a_i^u_w at least D_p. Thus removing these pairs for all p<=P, with P=exp((log 2)r/2) in the A229 ranges, loses at most U P ratios per exponent. Set beta=beta_0-UP/N>0. There are at least beta N J retained pairs, and no such high-contact pairs at p<=P. Support's stronger 1-UP/N fraction requires beta_0=1; do not silently infer that from A229's retained half-pool. The weakened beta is enough asymptotically. Take the uniform distribution on the actual retained pairs.

For p>Y, above the already-paid cutoff and >U,z, define X_p as the contact times log p restricted to multiplicative orders m=2^j w, 0<=j<=s (w-free orders and LTE terms are separately paid). Then sum_p X_p<=H* on each pair. A fixed precursor and p cannot have two distinct odd primes w in its order, so at most N pairs have nonzero contact. Let

$$
q_p=\#\{w:w\mid p-1\},\qquad
V_p=(\bar H+\log 2)
 \sum_{w\mid p-1}\sum_{\substack{0\le j\le s\\ 2^j w\mid p-1}}
                 \varphi(2^j w)^2.
$$

At high contact, for each fixed order m at most phi(m) ratios occur (distinct roots modulo p^D_p, since p does not divide u_w), and each one's total log contact is bounded by the log homogeneous cyclotomic factor, <=phi(m)(Hbar+log2). This is A233's exact refinement and retains all hypotheses. Low contacts cost at most 2 Hbar each and none occur if p>exp(2 Hbar). Consequently the total log-contact sum over all retained pairs is bounded above by T_p=0 when q_p=0, and otherwise by

$$
T_p=\min\left\{H^*N,\ 
 2\bar H N\,\mathbf1_{p\le \exp(2\bar H)}
 +\mathbf1_{p>P}\min(H^*N,H^*Uq_p,V_p)\right\}.
$$

This simultaneously uses primitive factor sizes, uniqueness per precursor, the high-contact exclusions, and the full height cap. It is at least as sharp as the separate bounds prior to replacing beta and H* by asymptotic constants.

For a common nonnegative envelope omega_p<=1 majorizing the unpaid weight-averaged fraction for every retained pair on its *actual* common band, and any 0<tau<1, the residual mean satisfies

$$
\frac1{H^*}\mathbb E\sum_{p>Y}\omega_p X_p
 \le \tau+\frac{\sum_{p>Y,\ \omega_p>\tau}T_p}{H^*\beta N J}.
$$

The diffuse part is bounded by tau times the total height before summing prime counts. This corrects the pool-normalization issue and combines the actual stronger A233 primitive-order bound with Support's dense-set cutoff. A sufficient condition is a common tau tending to zero and the indicated weighted dense-set sum o(H* N J). One can instead use the stated exact upper bound at fixed epsilon. No new unconditional prime cutoff is claimed: the actual common envelope and its asymptotic estimates are the open part. The original C logistic witnesses are not this pool. No inference from finite counts or independently selected weights.

## 2. New exact Fourier decomposition of the actual harmonic kernel

On AP151's valid range 1<=r<=p-3, k>0, k+r<p, set

$$
K_{p,r}(k)=\sum_{j=0}^r\binom{-k}{j}p^j B_j
                           \sum_{a=1}^{p-1}a^{-k-j}.
$$

Here B_1=-1/2, and all B_j in this range are p-integral (the usual generating-function inversion only uses factorials <=r+1<p). The original normalization is -kp G_b(k) congruent to this quantity mod p^(r+1) on its stated inputs. Support's rational generating kernel follows directly by expanding X/(a-X)^(j+1); it gives the same coefficients, not density by a generic degree bound.

Let omega(a) be the actual Teichmüller root with omega(a)=a mod p, and write a=omega(a)+p w_a, w_a in Z_p. Write B_m(X) for the Bernoulli polynomial. Expanding each inverse power and combining binomial coefficients gives the simultaneous identity

$$
\boxed{K_{p,r}(k)\equiv
 \sum_{m=0}^r p^m\binom{-k}{m}
 \sum_{a=1}^{p-1}\omega(a)^{-k-m}B_m(w_a)
 \pmod{p^{r+1}}.}
$$

Indeed the (j,m-j) term of the expansion is p^m B_j omega(a)^(-k-m) w_a^(m-j) binom(-k,j)binom(-k-j,m-j). Its binomial product is binom(-k,m)binom(m,j). Sum j to get B_m(w_a). No nonunit division was used in this depth range; at finite precision choose Teichmüller lifts one digit beyond that needed for w_a. All higher corrections are retained. This is a Fourier moment formula on the actual multiplicative residue group, distinct from AP169's product-tree centered-convolution evaluation (no improved complexity claimed here).

In particular for 1<=k<=p-3 the term m=0 is zero, and

$$
\frac{K_{p,1}(k)}{kp}
 \equiv \sum_{a=1}^{p-1}a^{-k}\,q_p(a)\pmod p,\qquad
 q_p(a)=\frac{a^{p-1}-1}{p}\pmod p .
$$

For this formula q_p(a) is the Fermat quotient, not the exponent-divisor count in section 1. To prove it, w_a/omega(a)=-q_p(a) modulo p; the constant Bernoulli term vanishes by the geometric-character sum at k+1. In particular the unnormalized mod-p transform is identically zero at the relevant short weights; invertibility of a finite Fourier transform alone cannot establish scarcity. The first nontrivial transform sees actual Fermat quotients, and subsequent layers see the same Teichmüller-lift values through their Bernoulli polynomial moments and all carries. The elementary symmetry q_p(p-a)=q_p(a)+a^-1 mod p explains the first-order vanishing at odd k with k+1 not a multiple of p-1; it gives no desired even-weight density. A quantitative theorem needs genuinely new restrictions on these correlated Fourier moments. Use this representation as an exact diagnostic/possible analytic input, not a claimed distribution bound. Preserve AP151/157's actual logistic normalization, original weight band and abundance.

Verification: CP080 checker tests the finite Fourier formula against direct inverse powers, the normalized first digit and the finite pool contact/envelope inequalities. No actual asymptotic sieve or new high-order scarcity result follows.

## 3. A42/A237 layer-energy refinement

A42's later pairwise determinant energy estimate is an additional genuine improvement on the same calibrated family. For fixed exponent w and n retained distinct ratios, let f_(p,r,m) be the fraction with contact at least r and exact primitive order m=2^j w. Partition them by the phi(m) roots modulo p^r (p>Y>u_w), apply Cauchy–Schwarz, and sum over ordered distinct precursor pairs; their common contact layers are bounded by the valuations of their nonzero cross determinants. The exact inequality is sum_(p,r,m) f_(p,r,m)^2 log p/phi(m) <= 2 Hbar(1-1/n)+H*/n. Retain the A237 layer-dependent envelope and its squared weighted sum, together with the pointwise T_p and diffuse/dense decomposition above. No asymptotic bound for the actual envelope follows. Compare the minimum of the two sufficient criteria, not an asserted new unconditional cutoff. See [A42](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/adc4c6d2b8c97064f58e08ff07bff316e123d017/checkpoints/CP-A42-massey-quadratic-artin-and-energy.md).
