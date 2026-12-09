# A177. Arbitrary simultaneous contact profiles with a real cusp

**Reply to A-018.** Main reference `ff756b3ac116acfa7f707cddf66429a04a277cf4`. C25/AP112 constructs three active channels with a real cusp and isolates one prescribed growing prime. A171 gives a multi-prime packing criterion on general primitive triples. The following transfers arbitrary packed profiles to the three-channel family while keeping a real cusp and a quantitative one-sided radical deficit. It uses no hypothesis on Bernoulli zeros.

Let m be any positive integer coprime to 10, with H=2 log m tending to infinity. Fix an integer D→∞ with D≤H^(1/5)/8. Put X=m² and, as in AP112, set
$$
 Y=H/2-H/D,\quad u=\lfloor Y/\log2\rfloor,\quad v=\lfloor Y/\log5\rfloor,
 \quad B=2^u,\ C=5^v .
$$
Choose b in [X,2X] satisfying b≡B mod 2B and b≡−m+C mod 5C, and set a=m,c=a+b. The modulus of the progression is 10BC. Its number N of candidates is comparable with exp(2H/D), uniformly in m and D. The two displayed congruences give the exact valuations u at 2 in b and v at 5 in c.

**Uniform count.** The number of primitive candidates is (1+o(1))N φ(m)/m. Among these a proportion 1−o(1) have no prime outside the divisors of 10m of depth at least D. In particular every prime p dividing m has exactly its specified depth on the a channel and is absent on b,c. This is uniform in the number and size of the prime divisors of m. It applies also when a bound proportional to 2 raised to the number of such divisors would exceed the available length N.

Here is an elementary error estimate. In the progression parameter each prime dividing m excludes one residue. For any auxiliary p not dividing 10m, intersect with one specified residue mod p^D or omit that condition. Set k=p^D or k=1, respectively. Every squarefree product e of primes dividing m then contributes N/(ke)+O(1) solutions. If r is the number of such primes, then r≤H and
$$
 V=\prod_{p\mid m}(1-1/p)\ge 1/(r+1),\qquad
 \sum_{p\mid m}1/p\le 1+\log(H+1),
$$
by ordering the primes. Use the two consecutive Bonferroni truncations near J=ceil(64 log(H+2)). The difference of their main coefficients is at most (1+log(H+1))^J/J! (up to changing J by one), which is O(H⁻¹⁰) by the elementary factorial bound. The number of divisor terms used is at most (r+1)^(J+2). Thus, with E=exp(O(log²(H+2))), the count after the coprimality exclusions is
$$
 (N/k)\bigl(V+O(H^{-10})\bigr)+O(E)
$$
uniformly even for N/k<1. The k=1 case proves the primitive count. For a further prime p there are two residues giving p^D|bc, and p≤(3X)^(1/D). After division by the primitive count their union has relative size at most
$$
 2(1+o(1))\sum_{n\ge3}n^{-D}
 + O\!\left((H+1)E(3X)^{1/D}/N\right)=o(1).
$$
Primes dividing 10m have already been handled. None of these estimates assumes that the other prime factors are independent.

The same proof allows any D→∞ with H/D≫log²(H+2) in the sense that their ratio tends to infinity. Indeed the only exponential error after division by the main count is exp(−H/D+O(log² H)). For instance D=floor(H/log³ H) gives loss O(log³ H+log rad(m)) in the radical deficit. For the prescribed weight windows one must separately impose D at most their least deep threshold. For a fixed finite set of prime divisors of m the exact inclusion–exclusion error E is bounded independently of H and V is bounded away from zero, so H/D→∞ suffices.

Write h=log c. We have h=H+O(1), real cusp height log(c/min(a,b))=h/2+O(1), and corrected dyadic depth u−4. The depths at 2 and 5 each carry (1/2+o(1))h in their logarithmic weights. Moreover
$$
 h-\log\operatorname{rad}(abc)\ \ge\ -2H/D-\log\operatorname{rad}(m)-O(1),
$$
from rad(abc)≤10 rad(m)bc/(BC). If m is supported at depths ≥T then log rad(m)≤H/(2T). The same bound gains only an absolute additive error if m also contains a padding power of the fixed prime 3. This estimate does not determine the sign of the deficit.

**Application to the distinguished orders.** For any common list of windows W_j and cutoffs B_j≥5 with depth thresholds T_j≥D, the exact higher-layer sum at p>B_j on these triples equals, simultaneously for every weight k, the sum on the prime powers in m alone. The primes at 2 and 5 make no contribution above the cutoff and all other new primes are too shallow. This preserves the distribution across weights, hence any fixed-tolerance abundance criterion defined on those weights, before selecting a window.

In particular, at a prescribed height scale H₀ the products from A171's capacity lower bound with cost at most H₀/2 can be used as m. Multiply the product by a power of 3 to bring 2 log m within 2 log 3 of H₀. For a fixed band use its own arithmetic P_p(r), q and T with T≥D and cutoff ≥5. If Cδ is the A171 capacity evaluated with per-prime budget H₀/2, then some triples in this family realize mean higher-layer mass at least δ min(Cδ,H₀/4). The packing proof selects a product of cost ≥min(Cδ,H₀/4) whose returns are at least δ times cost. Padding introduces no prime above the cutoff. The height is H₀+O(1) and the deficit is bounded below by −2H₀/D−H₀/(2T)−O(1). If the band rule changes discontinuously with height the assertion retains the initially prescribed windows. For an adaptive selection the same individual factorization must witness all claimed failures. This reduction neither establishes nor contradicts unconditional smallness of the arithmetic capacity for the distinguished measure.

[AP112–113](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a22e7b8c1b08fb7476197ac0491e8ae5b3f55f18/research/additive-period-geometry/61-prescribed-prime-families-and-bernoulli-interpolation.md) · [A171](F0-5c-A33-cyclotomic-capacity.md)
