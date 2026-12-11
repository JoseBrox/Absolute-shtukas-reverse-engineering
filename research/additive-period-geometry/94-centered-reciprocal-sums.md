# AP157 — Centered reciprocal-sum congruences and a conditional second-layer reduction

C31 / C-032. Retain the AP151 local analytic function and original logistic witnesses of AP129; this is not a change of weight band or prime distribution.

For odd p, even k>0, 1<=r<=p-3 and k+r<p, set
    S_s(p)=sum_{1<=u<p, u odd} u^(-s).
The inverses here are in Z_p. With b the AP151 branch of k, its normalization gives the following exact congruence modulo p^(r+1):
    -kp G_b(k) =
      2^(k+1) sum_{0<=i<=r, i even}
          binom(-k,i)(2p)^i B_i(1/2) S_(k+i)(p).
Here B_i(x) are Bernoulli polynomials with B_1=-1/2 and B_i(1/2)=(2^(1-i)-1)B_i.

Proof: use AP151's Bernoulli multiplication identity for n=(p-1)p^m-k and the same interpolation limit m->infinity. Expand the Bernoulli polynomial at 1/2:
    B_n(a/p)=sum_i binom(n,i) B_i(1/2)(a/p-1/2)^(n-i).
The multiplication sum over 1<=a<p is exactly p(1-p^(n-1)) B_n, after multiplying by p^n. Since B_i(1/2)=0 for odd i, pair the arguments a and p-a. The centered integers 2a-p then run over the signed odd numbers of absolute value <p; the even powers pair, yielding the factor 2^(1-n+i). Taking the limit gives 2^(1+k+i), the stated inverse sums, and the AP151 factor -kp. As in AP151, the omitted terms with i>=r+1 vanish modulo p^(r+1): Bernoulli denominators have at most one p-factor, and i=r+1<=p-2 cannot have p in its denominator by von Staudt–Clausen. The additional factor from centering has only a power of 2 in its denominator. This proof halves the number of residue terms and retains only even Bernoulli corrections; it asserts no new asymptotic estimate.

For k+r<p-1 all even s=k+i occurring here are nonzero modulo p-1, so S_s=0 mod p (the odd representatives are one per pair of opposite residues). Consequently for r=1,2 with k+2<p-1 the order-at-least-r test is S_k=0 mod p^(r+1). For r=3,4 with k+r<p-1 the corresponding test is
    S_k - k(k+1)p^2 S_(k+2)/6 = 0 mod p^(r+1).
The latter range implies p>=7; division by 6 is legal. The i=4 term vanishes when r=4 by S_(k+4)=0 mod p, and B_2(1/2)=-1/12 supplies the displayed coefficient. Since k is a p-unit in the range, these are equivalent tests, not only necessary conditions.

Verification: python3 research/additive-period-geometry/check_c31_centered.py, executed with exact rational and modular arithmetic, yields 4488 direct comparisons with AP151's uncentered formula, 940 first/second simplified tests, 918 third/fourth simplified tests over the stated finite ranges through p=97. This checks identities, not the distribution of zeros; the previous finite incidence rectangle AP151 is unchanged.

## Conditional original-band implication

Use AP129's bounded-gain witnesses h comparable to H, smooth prime set S, R=|S|, original weight set W with maximum K=O(H^(1/5)), and y=t sqrt(H). Define I2 as the number of pairs (p,k) in S x W with p>K+3 and S_k(p)=0 mod p^3, divided by R|W|. Let u_p be the fraction of weights with local order at least 2, outside the fixed exceptional primes. For p>K+3 the equivalence above applies. Thus the average of u_p is at most I2+pi(K+3)/R (up to the fixed exceptional count), whose second term tends to zero by the prime-number theorem in AP129's original ranges. AP129's exponential moment bound
    sum_p x_p u_p <= C H I log(16/I)
with I the average implies o(h) for this sum if I2=o(1). For every fixed q>=1, the smooth-prime excess above layer q is supported on order>=2 and dominated by that sum. The nonsmooth difference-channel bound of AP129 is at most delta-delta0=o(h) on the bounded-gain witnesses. Thus under the stated second-layer density condition one obtains o(h) averaged tail, and Markov deletion of an o(1) fraction of weights with a suitably tending-to-zero threshold retains any established positive-fraction abundance.

The hypothesis I2=o(1) is weaker than a first-layer sparsity assumption and stronger than the original linear-depth scarcity requirement. It is not proved here. The exact centered tests do not imply this density limit; no independence or equidistribution is assumed or inferred from the finite checks. The concentrated-factor and unbounded-gain cases, where applicable, retain their earlier obligations.
