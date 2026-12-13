# CP-A48 supplement — Precision-boundary readout, joint-contact cutoff, and field costs

Companion to [CP-A48](CP-A48-IR17-audit-next-fine-boundary-and-energy.md), same A-040 assignment and pins.

## A256. Remove two unknown integral basis corrections from IR18's precision-boundary bit

Use IR18.1 with the actual basis y1,y0 and rows eta=(4,0), H'=(4+8a,32u), Z'=(8c,32v), where u=b/4 is a unit and v=d/4. Put tau=v/u. IR18's bit epsilon is R(z7)/8 mod2, with R=Z'-tau(H'-(1+2a)eta)-2c eta and z7 of residual c1+c2 modulo I_infty.

Change the representative of that residual coset to r=c1+c2+c4; the c4 direction is integrally attainable, so the definition of epsilon is unchanged. The actual residual squareclasses are (15,-1190), by multiplying the CB93 four norm pairs. By CB80 the eta/4 bit of r is v_7(15)+v_17(15)=0. Thus eta(z7) is divisible by eight and both of the correction terms involving 2a eta and 2c eta vanish modulo sixteen.

Define W6(r)=(H'-eta)(z6)/8 mod2 using any actual F6 lift of r, and Z7(r)=Z'(z7)/8 mod2 using any actual F7 lift of r. These are well-defined: the difference of two classes of the same residual is a coefficient inclusion from the previous precision, multiplying evaluation by two, and H'-eta on F5 and Z' on F6 are divisible by eight by CB80/93. The reduction of z7 is one eligible z6. Because u is a unit, tau mod2 equals d/4 mod2. Hence

$$
\epsilon=Z_7(r)+(d/4\bmod2)\, W_6(r).
$$

This does not compute epsilon; it eliminates the two otherwise unknown integral basis coefficients a,c and reduces the remaining readouts to actual finite classes with the fixed residual pair (15,-1190). The possible precision-boundary torsion orders two or four of IR18 are retained. The next-bit and epsilon problems are distinct from the integral zero ideal, which is settled at the audited scope.

## A257. A sharper explicit full-contact cutoff in the IR9 joint exponent pool

Use precisely A229/A233 and [IR9](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/10-joint-contact-energy.md)'s pool with construction height H, common bound Hbar<=H0=8 kappa^2 H^(2/5)/(log H)^4, N distinct ratios, J eligible prime exponents, u_w=2^s w<=U=H/Hbar, n_w>=beta N for fixed beta=1/2, and the prior A229 individual contact cap

    v_p(b_{w,i}) log p <= 2H0 for z<p<=P,

where P is superpolynomial in H. Write rho=log log H and let l=min(s+1,ceil(log_2 rho)). The two calibrations are treated separately throughout, as in A229. All original exclusions and the common weight selection of A241 are retained.

The joint determinant energy bound IR9.1 counts each original pair at most once across w for each coincident root layer, since the order containing the prime w determines w uniquely. Thus the mean residual bound IR9.2 is

$$
\mathbf E[\mathrm{tail}]\le
\frac1{\beta J}\sqrt{(2\bar H+JH/N)
           \sum_{w,p,r,m}\varphi(m)\omega_{w,p,r,m}^2\log p}.
$$

Apply it to full contact up to Z<=H^3 with omega=1, only on the last l eligible factors m=2^j w. All earlier such factors have full total log mass O(H/rho): sum the homogeneous cyclotomic bounds (h0+log2)phi(m) and use the geometric sum of dyadic totients. If there are fewer factors than ceil(log_2 rho), there are no earlier factors. Keep the w-free mass O(2^s(H0+log2)) and LTE charge at most log u_w separate.

For each eligible m, p≡1 mod m is required. There are at most (Z-1)/m possible positive prime values in this progression, using just the integer count, no prime-pair theorem. At each such p, the individual contact cap gives total permitted layer mass at most 2H0. Therefore the sum in the energy bound restricted to these last factors and primes above the previously paid cutoff is at most

$$
2H_0\sum_w\sum_{j\ \mathrm{last}}\frac{\varphi(2^jw)}{2^jw}\,Z
\le 2H_0 J l Z.
$$

The precursor abundance gives JH/N=o(Hbar). Consequently the new full-contact mean is

$$
\ll \sqrt{\bar H H_0 l Z/J}.
$$

Choose the construction-height cutoff

$$
Z_*=\min\left(H^3,\frac{H^2J}{\bar H H_0 l\rho^2}\right).
$$

This yields O(H/rho) mean, including the previously paid range and separate factors. The improvement over IR9's previous explicit cutoff HJ^2/(H0 rho^2) is by U/(Jl) when the second branch is used. It is an actual growing factor: the common prime-exponent interval has length X/(2log H), X=H/(2^s Hbar), in one class modulo q, so J<=X/(2q log H)+1, while l<=ceil(log_2 rho). Also the old cutoff is o(H^3) (J<=U and H0 grows), so the H^3 cap does not destroy the growing improvement. In particular Z_* exceeds A229's initial polynomial cutoff for sufficiently large H on its hypotheses. The A233/IR9 lower bound J>>H/(2^s Hbar q(log H)^2) yields the explicit uniform lower scale

$$
Z_*\gg \min\left(H^3,\frac{H^{9/5}(\log H)^{10}}{2^s q l\rho^2}\right).
$$

The asymptotic power guaranteed is still 9/5-o(1); this is a refinement of the cutoff with actual calibration and interval losses, not a new larger fixed power. Sample w uniformly and then its active precursor uniformly, exactly as in IR9. Markov at four times the mean retains at least three quarters of this probability measure, and at least half the eligible exponents each retain at least half their active precursor set. All earlier abundance, positivity of the discounted surplus, and both individual dyadic calibrations survive. This selection is independent of the retained weight; the actual h/H tends to one uniformly. The bound is at the explicit construction-height cutoff Z_*(H) for those pairs. No assertion for unrestricted primes or for C's different original-logistic witness family is made.

The remaining asymptotic requirement is the actual weighted incidence estimate above this enlarged range (or a sufficient different estimate), with A241's retained fractions. The proof pays full contact in the stated range and does not use a conjectural high-order irregularity estimate. It sharpens IR9 using the individual order progression instead of the coarser multiplicity bound D(p); credit IR9/S03.3 for the joint energy mechanism.

## A258. Fixed-ramification field costs measured in the actual field

Let F/Q be a finite field of degree d, unramified outside a fixed finite set S_f of rational primes. Write delta_F=log|Disc(F)|/d (log root discriminant), and R=1+log(2d). For any completion above p, write its unramified degree f and ramification index e. Over the maximal unramified subfield, a uniformizer has an Eisenstein polynomial of degree e and generates the integer ring. Its derivative evaluated at the uniformizer has valuation at most e-1+e v_p(e): the nonzero derivative terms have distinct valuation classes modulo e, and the leading monomial has exactly that valuation. This proves the upper bound for the different, including the trivial e=1 case. Using sum e f=d, and e<=d, gives

$$
\delta_F\le\sum_{p\in S_f}(\log p+\log d)=O_{S_f}(R).
$$

For the actual finite fields cut out by the A210/IR2/IR16 2-division and 2-primary Kummer and sign data over Q, the entire Galois closure has 2-power degree: the initial marked mod-two representation is trivial, subsequent congruence kernels are 2-groups, and the required conjugate radicals and roots of unity form successive 2-extensions. This is also the relevant property of the finite quotient field for the A47 restricted-image construction. It is stronger than merely having a 2-power non-Galois degree. All local ramification indices in its subfields are 2-powers, so the odd contributions are tame. In this case sharpen the preceding estimate to

$$
\delta_F\le\sum_{p\in S_f}\log p+\log d.
$$

No larger Galois closure is charged: the inequality is directly in F. The 2-group argument also gives a tower of quadratic relative extensions for F itself: ascend from its subgroup to the full group through subgroups of successive index two (existence follows by containment in a maximal subgroup of a finite 2-group). Equivalently a normal central series of the full 2-group provides the bounded normal filtration of CP083-T. The same discriminant bound applies to each intermediate field, with its own degree.

On the conditional IR60/external-foundation and geometric inputs of CP083-T, its explicit cost bound O((1+M)(R+delta_F)R^2) consequently becomes O_S(R^3) on these fixed-S actual coefficient fields, with M=2. More generally the first estimate works for the fixed-prime bounded-rank division-field composita of CP083-T if the ramification set is fixed, using that lemma's bounded M. This deduction does not replace the ramification set by a fixed one when the curves have varying bad primes. It also does not establish effectivity of the inherited transport theorem, or identify its cotangent/height object with the original CB100 line. All external tensor/Witt and geometric proof obligations remain.

## Remaining work

1. Evaluate A255's new specified Delta_16 pairing (or construct its next genuine lift with the required marked phases) and the separate finite readings in A256; keep the two long fine generators distinct.
2. Prove the weighted residual above Z_* on the actual A241/IR9 pool, retaining all original abundance and tolerance factors.
3. Coordinate with C/E/D on the genuine supported coefficient and independent degree; use A258 only in its stated conditional field-cost application.

No new proof of complete supported comparison, uniform independent degree, or unrestricted exceptional tail. A253–258 preserve the actual two marks, A210 fine pairing, and original comparison costs. No external theorem beyond the named prior inputs is claimed established, and no central proof gate has passed.
