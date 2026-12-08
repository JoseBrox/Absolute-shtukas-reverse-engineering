# F0.5c-A9 — An actual coupled Steinberg extension with bounded extra ramification

**Track:** F0.5c-A / S001. Continues [A8](F0-5c-A8-arithmetic-period-descent.md), base c467b6abe955075ae1a59097cfdcd1711826ee21. Uses the independent [C audit](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3059a2af8c060baaec2d077c5e505b7608d90669/research/additive-period-geometry/AUDIT.md). **Status:** explicit global nonabelian finite Kummer–Steinberg extension, actual cochain null-homotopy, no additional tame ramification, bounded normalized different cost, explicit Archimedean root estimate and coherent prime-to-ell power transport. These are intermediate results; no independent small-norm weight-changing map or GP/abc proof. C remains separate.

This uses the classical Heisenberg construction from a norm witness. We do not claim priority for that construction or identify it with the absolute period category. Its particular specialization to an additive triple gives a new benchmark for an arithmetic-dependent coupled object, unlike the split shear of A40.

## A43. Necessary correction to the global target

The later C audit correctly identifies a stronger obstruction than A8 initially recorded. Curtis Bright, *A new lower bound in the abc conjecture*, Canadian Math. Bull. 67 (2024), 369–378, DOI 10.4153/S0008439523000784, [arXiv:2301.11056v2](https://arxiv.org/abs/2301.11056), abstract and §1, proves infinitely many triples with
$$h-\log R>6.563\sqrt h/\log h,\qquad h=\log c,\quad R=\operatorname{rad}(abc).$$
The displayed exponent was checked in the PDF page image. Therefore AP2's exact joint local budget with O(log(2+h)) additional logarithmic cost CANNOT descend to a uniform nonzero global comparison of the type in AP3 or A8. The same applies to a trace-nonzero comparison from the independently positive codifferent whose total signed log norm (including the finite corrections) would imply h−log R=O(log(2+h)); the fixed-field or polynomial-in-h auxiliary-rank log terms do not repair this. This is not a contradiction to an epsilon-dependent bound. Any proposed extension descent must admit genuinely arithmetic-dependent loss, and prove that the normalized loss is at most epsilon h+C_epsilon for every epsilon>0. Merely declaring the local periods global would produce a false statement.

## A44. Explicit nonabelian coupling of the two Kummer directions

Let a,b,c be positive primitive rational integers, a+b=c>2, u=a/c, v=b/c, F=Q(mu_ell) for an odd prime ell>=5, with a chosen primitive root zeta. Assume the classes of u,v in F*/F*^ell are independent for the moment. Set
$$x^\ell=u,\quad y^\ell=v,\quad E=F(x,y),\quad f_i=1-\zeta^i x\quad(0\le i<\ell).$$
Thus [E:F]=ell². Let sigma and tau on E act respectively by x→zeta x and y→zeta y. The **actual additive relation** supplies the norm witness
$$\prod_i f_i=1-x^\ell=v.$$
Put
$$\omega=\prod_{i=0}^{\ell-1}f_i^i,\qquad z^\ell=\omega,\qquad L=E(z).$$
All factors are nonzero. Shifting the cyclic indices gives
$$\frac{\sigma(\omega)}{\omega}=\frac{f_0^\ell}{v},\qquad \tau(\omega)=\omega.$$

**Theorem A44.** L/F is Galois of degree ell³, with Galois group the Heisenberg group U_3(F_ell). It is a non-split central extension of the two Kummer directions by Z/ell. The central cochain explicitly trivializes their cup product on the absolute Galois group of F.

**Proof.** If z were in E, then sigma(z)=zeta^j f_0 z/y and tau(z)=zeta^k z for constants j,k modulo ell. The commuting automorphisms sigma,tau would give sigma tau(z)=zeta tau sigma(z), contradiction. Hence omega is not an ellth power in E and [L:E]=ell. The lifts
$$\widetilde\sigma(x,y,z)=(\zeta x,y,f_0 z/y),\quad
\widetilde\tau(x,y,z)=(x,\zeta y,z),\quad
\kappa(x,y,z)=(x,y,\zeta z)$$
are actual F-automorphisms, by the radicand identities. They have order ell (for the first one use the norm product v/y^ell=1), kappa is central, and tilde-sigma tilde-tau=kappa tilde-tau tilde-sigma. They generate ell³ automorphisms, the full degree. These relations identify the group with the upper unipotent 3 by 3 matrices, the first two generators corresponding to the (1,2) and (2,3) entries. For the homomorphism rho:G_F→U_3(F_ell) let A,B,C denote its entries (1,2),(2,3),(1,3). Matrix multiplication gives C(gh)=C(g)+C(h)+A(g)B(h); hence the inhomogeneous cochain equation delta C=−A cup B. The first two entries are the Kummer characters of u,v. The extension cannot split, since lifts of the two generators have nontrivial commutator. In particular C cannot factor through the abelian Kummer quotient. ∎

This specializes the known construction of J. Mináč and N. D. Tân, *Construction of unipotent Galois extensions and Massey products*, Adv. Math. 304 (2017), 1021–1054, [arXiv:1501.01346v4](https://arxiv.org/pdf/1501.01346), §2.2, Lemma 2.1 and Proposition 2.2 (PDF pp.7–8 checked directly). Their weighted radicand uses exponents ell−1−i rather than i; the product of the two radicands is v^(ell−1), an ellth power over E. Our choice is its inverse class and the commutator sign above follows from our chosen lifts. This is the actual Steinberg norm witness in this specialization, not merely the assertion that a symbol vanishes.

### Independence with subpower auxiliary-degree cost

At least two of a,b,c exceed 1. Choose one prime dividing each of two such entries, with exponents k_1,k_2. Both exponents are at most h/log 2. The two rows of valuations of (u,v) have nonparallel directions (1,0),(0,1),(-1,-1). Take an integer D>sqrt(h/log 2), D>=5. By Bertrand's postulate choose three distinct primes in (D,2D),(2D,4D),(4D,8D). Each k_i is divisible by at most one of them since a product of two exceeds k_i. One ell remains for which neither exponent is divisible by ell. In F the valuations are multiplied by 1 away from ell and by ell−1 at ell, so the two rows still have nonzero determinant modulo ell. This proves independence for that ell=O(sqrt(1+h)) on EVERY positive primitive triple c>2. No assumption of the abc conjecture enters.

### Choice and Frobenius transport

Replacing x by zeta^j x changes omega by an ellth power in E (iterate the shift identity). Replacing zeta by zeta^k replaces the radicand class modulo E*^ell by its k^(-1)-st power: reindex the factors and reduce their exponents modulo ell. Thus the extension field over E is independent of these root choices. Individual coordinates and chosen cochain lifts retain their specified choices. Along the prime-to-ell power isometries of A17/A40, E=F(x^m,y^m) and x,y are recovered by Bezout with ell using the original u,v. Transport the same norm witness and central class by these isomorphisms; compositions are coherent. This retains the ORIGINAL relation u+v=1 rather than claiming u^m+v^m=1. It is not a full system across all ell or noninvertible power maps.

## A45. No additional tame ramification and exact different accounting

Use integer valuations in the local fields. For p different from ell, F/Q is unramified. At p dividing abc write k=v_p(abc). The local Kummer index e of E/F is ell if ell does not divide k, and 1 otherwise. Indeed the only possible nonintegral valuation direction modulo ell is the corresponding one of (1,0),(0,1),(-1,-1); prime-to-p roots of units become available over an unramified extension. The unit factors and inertia can be tested after unramified base change without changing valuations.

At a prime of E over p≠ell:
- If p divides a, x has positive valuation and every f_i is a unit.
- If p divides b, x is a unit with x^ell≡1 in the residue field. Exactly one f_i is nonunit (the roots of unity are distinct in residue characteristic p), and its valuation is e k by the product identity. Thus ord(omega)=i e k.
- If p divides c, x has valuation −e k/ell, all f_i have this same valuation, and ord(omega)=−e k(ell−1)/2.
- At a good prime x and v are units, so all f_i are units by the product identity.

In every case ord(omega) is a multiple of ell, since ell divides e k and ell is odd. After removing an ellth power of a local uniformizer, the polynomial defining z is the ellth root of a unit, which is finite étale over the local integer ring at p≠ell. **Therefore L/E is unramified at every prime outside ell, including all the deep tame contact primes.** In particular its extra tame conductor and different costs are exactly zero, not just bounded by a multiple of the reduced support.

Define d_K=log|Disc K|/[K:Q] and r_K=(1/[K:Q]) sum of log Nv over primes v above the rational support of abc. At the possible ramified prime ell the degree-ell relative extension satisfies the standard local different bound delta/e'<=1−1/e'+ord_v(ell), where e' is its relative local ramification index. By transitivity of discriminants,
$$0\le d_L-d_E\le 2\log\ell,\qquad
r_L\le r_E,\qquad
r_L+d_L\le r_E+d_E+2\log\ell.$$
Indeed the normalized relative different increment is the sum over v|ell of f(v/ell) delta/e' log ell divided by [E:Q]. The contribution from ord_v(ell) is log ell, and the remaining constant term is at most log ell. The reduced support has exactly the same contribution at p≠ell (relative unramifiedness), and cannot increase at ell on degree normalization. These are actual absolute-field degree estimates, not an inference from the exponent of the abstract Galois group.

At every complex embedding |x|=u^(1/ell)<1, so |f_i|<=2 and
$$|z|\le 2^{(\ell-1)/2}.$$
This bounds its positive Archimedean log norm by O(ell). It is NOT a small integral generator globally: at p|c its normalized p-adic valuation is −k(ell−1)/(2ell), even when p=ell (the pole of x dominates every f_i). At other primes it is nonnegative. Consequently its absolute Weil height has the exact finite contribution ((ell−1)/(2ell))h and positive infinite contribution at most ((ell−1)/2)log 2. Thus h(z)=((ell−1)/(2ell))h+O(ell). Do not confuse the small complex root bound with a subpower global height.

## A46. What this supplies to the transverse comparison, and what it does not

The extension gives a genuinely coupled, non-split global finite arithmetic object, rather than a collection of local logarithms. It has no new tame primes and its extra different cost is logarithmic in ell. At good primes splitting in E its central Frobenius character can be evaluated from the residue ell-power character of omega; it is not determined by the two abelian Frobenius characters alone. For instance Chebotarev gives primes with each central Frobenius element in the finite Galois extension. This is not an independent bound on its transverse period norm.

For a precise comparison with A16–18 put M_K=the trace codifferent of K/F, R_K=the reduced radical above abc as an ideal, and T_K=c R_K^(-1) M_K for K=E,L. By transitivity of the different,
$$T_L=(T_E O_L)\cdot (R_E O_L)R_L^{-1}\mathfrak D_{L/E}^{-1}.$$
The correction ideal in this expression is the unit ideal away from ell. At ell its normalized excess is bounded by the relative different cost in A45, using delta>=e'−1 and the local ideal exponent formula. Relative trace M_L→M_E is onto and has RMS operator norm ell; the same is true of T_L→T_E using the actual local trace-of-ideal formula A17 (a reduced pole changes a floor by precisely one). At infinity the W-coordinate metrics use the same kappa as A16, so the norm is again exactly ell. The normalized codifferent source of L is independently semipositive by TN1, applicable to arbitrary finite étale algebras. But ordinary trace to the transverse line still satisfies TN2: because L is a field of degree ell³ over F, the optimal nonzero total log norm to T_F is −deg T_F+3 log ell. This contains the original height deficit.

Hence we have actually constructed the kind of nontrivial coupled **finite** extension sought in the C handoff, with bounded extra arithmetic ramification. We have NOT obtained the required absolute comparison, arithmetic logarithmic period descent to a common metrized rational line, or a new inequality on h−log R. Ordinary linear traces erase the new central direction; any nontrivial central character has trace zero. The missing operation must use the extension/cochain geometry, not merely increase the rank of the trace source.

## Next steps

1. Investigate compatible central extension classes at higher cyclotomic levels, including the actual q-Witt ramified corrections of Chapters 41 and 47. Construct a norm-controlled filtered or derived operation on the coupled extension, not a scalar optimization over the new field.
2. Seek independent quantitative bounds on the normalization losses using this Steinberg norm witness and the full local period/extension realizations. Require a trace-nonzero surviving class and account for the original finite pole contribution; retain the necessary Bright lower bound on possible error.
3. Keep C independent; use the two-nome analytic extension in B9 as a separate test, not an identification of the finite Kummer cochain with a full period motive.

## Verification

The accompanying standard-library script [check_steinberg_extension.py](../computations/check_steinberg_extension.py) was actually run with Python 3.13.5. Output: 978 primitive triples with 1<=a,b<=40 (excluding (1,1)); 4,872 valuation-certified triple/prime independence cases; 58,926 tame central valuation tests; 1,250 finite-field norm, shifted-radicand and root-of-unity choice tests; 4,023 Heisenberg exponent and center checks. All passed. These tests are arithmetic identities and finite models, not computation of all number field discriminants or a verification of the missing global norm inequality. SHA256 8dd15226441b4afd0d5902c5ad5e16563282196251832b600db7dbf795b0b015. Standard field theory, tame Kummer criterion and different/trace formulas are used as above; the explicit norm construction is credited to the cited literature. No independent review or Lean verification.
