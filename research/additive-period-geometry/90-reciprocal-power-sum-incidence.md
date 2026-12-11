# AP151 — Exact reciprocal-power-sum incidence test on the original logistic bands

Retain AP129, AP142 and AP147, in particular H the construction height, h the attained height, the actual fixed witness modulus and the same common band k=O(H^(1/5)). Do not replace these by A217/CB96's different calibrated powered witnesses. This note gives a faster exact high-order arithmetic test; the asymptotic scarcity theorem remains open.

## A direct all-depth congruence

For an odd prime p, positive even k and 1<=r<=p-3 with k+r<p, set
    H_s(p)=sum_(a=1)^(p-1) a^(-s) in Z_p.
Let G_b(k) be the actual intrinsic unsmoothed interpolation of AP113, so j^0_(p,k)=v_p(G_b(k)) on this nontrivial even branch. Then
    -k p G_b(k) = sum_(i=0)^r binom(-k,i) p^i B_i H_(k+i)(p) mod p^(r+1).       (*)
In particular j^0_(p,k)>=r iff the right side is zero modulo p^(r+1). This involves only ordinary Bernoulli numbers through index r, not the longer windows around r(p-1).

Proof. Put n_m=(p-1)p^m-k for sufficiently large m, positive even. The AP113 interpolation at n_m, followed by continuity as m tends to infinity, gives
    G_b(k)=lim_m (1-p^(n_m-1)) B_(n_m)/n_m.
For every positive n the classical Bernoulli polynomial multiplication identity sum_(a=0)^(p-1) B_n(a/p)=p^(1-n) B_n gives, after separating a=0,
    p(1-p^(n-1)) B_n = sum_(a=1)^(p-1) sum_(i=0)^n binom(n,i) p^i B_i a^(n-i).
For i>=r+1 the summands vanish mod p^(r+1): if i<p-1, B_i is p-integral (von Staudt–Clausen, B_0=1, B_1=-1/2, odd B_i=0 for i>1); if i>=p-1, v_p(B_i)>=-1 so i-1>=p-2>=r+1. This bound is uniform in n. For each of the retained indices binom(n_m,i) tends to binom(-k,i), and a^(n_m-i) tends to a^(-k-i) in Z_p since a^(p-1) is 1 mod p. The left side tends to -kp G_b(k); p does not divide k. This proves the claimed exact equivalence without assuming a distribution of valuations.

For a band k<=K with K+r<p, compute all needed H_s by the successive powers of a^(-1) modulo p^(r+1), one inversion per nonzero residue a. This takes O(p(K+r)) modular multiplications. Bernoulli numbers through r can be computed modulo p^(r+1) by the usual triangular recurrence with denominators i+1, all units, in O(r^2) modular operations. Computing the remaining coefficients and sums costs O(Kr) using successive binomial factors. Total O(p(K+r)+r^2+Kr) modular multiplications/arithmetic operations plus O(p) modular inversions (and unit inverses for the short recurrence); no huge rational Bernoulli computation or exponential residue enumeration. In the actual linear-depth regime r=ceil(kappa p) for fixed 0<kappa<1, p asymp sqrt H, k=O(H^(1/5)), these hypotheses hold eventually. This improves the AP147 band algorithm by removing the factor r in the power-sum computation. Bit complexity still depends on r log p; the bound is a count of modular operations. The exact test is not a bound for how frequently it vanishes.

## Cheap first and second order tests

If k+2<p-1 then
    j^0_(p,k)>=1 iff H_k(p)=0 mod p^2,
    j^0_(p,k)>=2 iff H_k(p)=0 mod p^3.
For the second identity, expand a -> p-a to obtain
    2 H_(k+1) = -(k+1)p H_(k+2) mod p^2.
Here H_(k+2)=0 mod p by summing a nontrivial character power over F_p^x. Thus H_(k+1)=0 mod p^2. The terms i=1,2 in (*) vanish mod p^3; at r=1 the same argument gives the first identity (or just use the mod-p vanishing of the odd power). These tests keep the exact order convention of AP113. They are reciprocal-power-sum congruences, not replacements of the actual order by a different p-adic L-value.

Executed independent verification: check_c30_harmonic.py compared (*) with AP147's Bernoulli-window/Lagrange interpolation, all primes 5<=p<=97, 1<=r<=min(8,p-3), positive even k with k+r<p: 3,676 exact residue equalities; 470 of the simplified depth-two identities. The earlier finite check and this test are not independent proofs of the actual interpolation input, but independent exact arithmetic computations using it.

Compiled check_c30_harmonic.cpp with g++ -O3 and executed: all 2,243 primes 68<=p<=20,000, all 32 even weights 2<=k<=64; 71,776 pairs, 24 positive orders, all exactly one; none of order >=2. The program first computes H_k mod p^2 using lifted inverses, and only for the 24 positive pairs computes H_k mod p^3 using two Newton inversion steps and exact 128-bit multiplication. All integer products and modulus bounds are safe at the stated cutoff. This finite rectangle covers every actual logistic incidence in that rectangle regardless of the witness contact, but does not estimate the asymptotic density of such incidences.

## The remaining asymptotic task

For the original bounded-gain AP129 witnesses, the exponential moment bound gives sum_p x_p u_p <= C H I log(16/I), with x_p=d_p log p and I the average incidence. At large smooth primes the exact test (*) with r=ceil(kappa p) now gives a directly computable necessary and sufficient vanishing condition for each contributing intrinsic order. What remains is to prove that the corresponding incidence I_kappa is o(1) for every fixed kappa>0 on the actual common bands while retaining the original abundance and surplus. The conditional implication to the o(h) residual budget is AP129's; neither this proof nor the finite check proves the density hypothesis. In particular aggregating first-order irregular counts, extrapolating the finite rectangle, or substituting A217's calibrated family does not give the needed asymptotic. The remaining concentrated factor tail must be controlled as well. No determinant gate is closed.
