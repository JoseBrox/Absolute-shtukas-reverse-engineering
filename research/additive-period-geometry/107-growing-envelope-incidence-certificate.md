# AP174 — Growing-band first/second-layer incidence certificate; asymptotic gate still open

C34 / C-036. Retain the AP129 original logistic construction, including its exact source modulus, real constraint, exponential moment and abundance requirements. Do not substitute A229/CB103's separately calibrated family.

For odd primes p>=11 test the growing envelope

    W(p)={2,4,...,2 floor(p^(2/5))}.

Its exponent is the actual AP129 large-smooth-prime band exponent: p comparable to sqrt(H) and k=O(H^(1/5)). The coefficient 2 is a chosen finite computational envelope, not a proof that every AP20 band has that particular implicit constant. AP157 supplies the exact tests S_k(p)=0 mod p^(r+1), r=1,2, for k+2<p-1, where S sums a^(-k) over the positive odd representatives a<p. For linear order thresholds r>=2, second-layer nonvanishing excludes all higher orders, including infinite orders. This is the cheap initial sieve of the AP169 high-precision convolution; no different order convention or replacement of the actual p-adic function is made.

The accompanying C++ program uses an integer fifth-power comparison for the upper endpoint (no floating-point rounding), recursively computes inverses modulo p, and lifts each by Newton's formula x -> x(2-ax) modulo p^2 and p^3. The first-layer scan uses odd representatives and successive multiplication of inverse squares. For modulus m=p^2 with p<=65535, x,y<m have product z<2^64. Put R=floor(2^64/m). Then q=floor(zR/2^64) differs from floor(z/m) by at most one, from below. Hence z-qm is reduced exactly by at most one subtraction. All accumulated sums fit uint64_t. The p^3 candidate checks use unsigned 128-bit multiplication, separately exponentiate each reciprocal power and check both AP151 full-range and AP157 centered conditions. The first-layer rejection is also independently checked for every pair with p<=151 using the full-range formula. This is exact arithmetic, not a p-adic statistical model.

Executed with GCC 14.2.0:

    g++ -O3 -std=c++17 -fopenmp check_c34_growing_incidence.cpp -o check
    OMP_NUM_THREADS=4 ./check 50000

    N=50000 primes=5129 pairs=265723 first=26 second=0

The complete positive first-layer list is:
(37,4), (67,8), (311,18), (401,18), (607,14), (877,8),
(2267,32), (2591,16), (3181,38), (3323,30), (3529,38), (4219,28),
(5009,52), (8369,20), (9133,28), (9311,10), (10133,18), (15823,74),
(16811,80), (16843,2), (16879,98), (17021,62), (19079,68), (21313,72),
(42019,10), (44701,144).
All 26 orders are exactly one. Every pair in this finite envelope has zero excess above layer one, for any actual contact depth. This extends AP151's rectangular test along the original scaling rather than selecting a favorable fixed weight.

No asymptotic bound follows. In particular the required statement is still a bound on incidence of j^0_(p,k)>=ceil(kappa p) for every fixed kappa>0 on the actual common bands as H tends to infinity (or a proved stronger second-layer density theorem). AP169 computes every needed residue but gives no distribution estimate. The small-prime part and the actual AP129 moment budget are retained; the finite calculation does not permit replacing the original weights, assuming a density law for p-adic L-values, or discarding concentrated-prime factors. The asymptotic high-order scarcity problem is explicitly unresolved.
