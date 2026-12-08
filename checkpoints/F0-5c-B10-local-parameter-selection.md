# F0.5c-B10 — Arithmetic selection of continuation profiles

**Track:** F0.5c-B, secondary to the nonabelian route. Continues [B9](F0-5c-B9-double-nome-gamma.md), base 48c14026fd6b9a6164b6af207c54f0f396bf434c. **Status:** exact compatibility bounds for multiple local presentations of one nonrational A-analytic germ, a gamma cone-subdivision identity, and a restriction on interpreting complex modular reparametrizations as rational local parameters. No new conductor-sensitive capacity lower bound. No GP or abc proof.

## B61. Selection budget

Let f be a nonrational formal germ at a rational point P of a smooth projective curve over Q, with A-analytic formal graph. Fix a rational tangent frame. For each of finitely many presentations j suppose actual adapted adelic tubes Omega_{v,j} carrying that SAME f are proved, and write x_{v,j}=log rho_{v,j} for their logarithmic capacitary radii. Use the same model tube at almost every prime. Put Delta_j=-sum_v x_{v,j}. Bost–Chambert-Loir Theorem 7.9 gives Delta_j>=0.

**Theorem B61.** One has
$$\sum_v\max_j x_{v,j}\le0.$$
In particular for two presentations,
$$\sum_v|x_{v,1}-x_{v,2}|\le\Delta_1+\Delta_2.$$
The sum of all gains of the best local choice over any fixed presentation is at most that presentation's deficit.

**Proof.** Choose the best domain separately at every place. The selected family is again adapted: the original family is finite and uses standard model tubes at almost all primes. There is no need to glue functions on a union at any one place. Every selected continuation is of the same formal f. Theorem 7.9 would give rationality if the sum were strictly positive. For two profiles use 2 max(x,y)=x+y+|x-y|. Subtract the sum of any fixed profile to get the gain bound. This also applies to limiting profiles approximated by actual adapted tubes with all nonstandard radii supported on a fixed finite set: pass to the limit in the finite sum. No attained maximal open tube is assumed. ∎

For two proposed B9-type profiles with coefficients A,B>1 and the same positive integer m, the limiting radii have logs m v_p(A) log p/(3m+1) and -log A/3 at infinity, and similarly for B. The deficits are log A/[3(3m+1)] and log B/[3(3m+1)]. With g=gcd(A,B), B61 requires
$$3m\log(AB/g^2)+(3m+1)|\log(A/B)|\le\log A+\log B.$$
The finite absolute difference is m log(AB/g²)/(3m+1). If m is of order h and log A,log B=O(h), then AB/g² is bounded. An identity giving both near-neutral profiles for one nonrational A-analytic germ could not independently shift a large portion of the prime-depth budget between the descriptions. This is a necessary condition, not a sufficient one.

For three profiles indexed by the pairwise coprime a,b,c of a primitive positive triple a+b=c, suppose actual tube logs satisfy x_{v,j}>=-log|j|_v/d-e_{v,j}, j=a,b,c, with d a positive integer and e nonnegative. Put E_j=sum_v e_{v,j}. Choose the presentation with best IDEAL profile at each place and apply B61. The best ideal profile contributes log(abc)/d at the finite places and -log min(a,b,c)/d at infinity. Therefore
$$E_a+E_b+E_c\ge(\log c+\log\max(a,b))/d\ge(2h-\log2)/d.$$
At fixed d, separate almost-neutral boundary presentations cannot simply be combined with sublinear aggregate error. This is analogous to AP2/AP3's distinction between separate local period estimates and a global comparison. These inequalities test a proposed identity; they do not prove an independent abc lower estimate.

## B62. An actual alternative gamma product identity

Retain the normalized product
$$G(q,r,X)=(1-X)\prod_{i,j\ge0}\frac{1-q^{i+1}r^{j+1}/X}{1-q^i r^j X}.$$
There is an exact subdivision
$$(1-rX)G(q,r,X)=G(q,qr,X)G(r,qr,rX).$$
For the denominators split the nonnegative lattice into i>=j and j>i; for the numerators split the positive lattice into i>j and j>=i. The monomial shifts in the formula are exactly these bijections of lattice points. Removing the initial denominator factors gives the displayed rational correction. The proof holds by normal convergence and as formal products of finite contributions in each degree for q,r of positive order and X a unit. The rX substitution into the normalized factor is interpreted after algebraically canceling r in the numerators; these then still have positive order. The formula also holds with q,r interchanged. Applying it to the quotient of X,Y,XY gives an identity between the original quotient and the products of the three shifted factors, with multiplier (1-rXY)/[(1-rX)(1-rY)].

This identity supplies genuine alternative presentations but no enlarged continuation domain: the usual small-nome conditions on BOTH factors require |q|<1 and |r|<1; then |qr|<1 automatically. Moreover B58's uncanceled poles already exclude crossing the bad-prime outer boundary for B9's particular scalar.

## B63. Complex modular transformations and the formal mark

Felder–Varchenko, *The elliptic gamma function and SL(3,Z) x Z³*, Adv. Math. 156 (2000), 44–76, Theorem 4.1, and Narukawa, *The modular properties and the integral representations of the multiple elliptic gamma functions*, [arXiv:math/0306164](https://arxiv.org/pdf/math/0306164), equation (1), p.2 (page image checked), give the three-term modular transformation including its polynomial exponential. It uses transformed additive periods such as -1/tau and ratios of periods, with q=exp(2pi i tau), r=exp(2pi i sigma).

For B9's q=A t³, r=A^m t^(3m+1), the transformed nome exp(-2pi i/tau) equals exp(4pi²/log(A t³)) on a chosen complex logarithmic sector. Its limit is 1 and its first nonconstant variation is of inverse-logarithmic order, not a positive Puiseux power. It is neither meromorphic nor algebraic-Puiseux at the mark. Likewise log r/log q=(m+1/3)-(log A)/(3 log q) has inverse-logarithmic variation for A>1, and so does the ratio-period nome. These transformations do not themselves give new rational formal nomes around the same point. Combined cancellations are not ruled out; a common scalar realization and A-analyticity would have to be proved. The complex identity is not a p-adic continuation theorem.

Also, finite-dimensional invertible matrices satisfying YX=q(t)XY over a characteristic-zero function field necessarily have q(t)^rank=1 by determinants. A variable rational nome cannot be inserted into A10's finite cyclic quantum representation while preserving invertibility and its Weyl relation. This does not exclude nilpotent or infinite-dimensional models.

## Next steps

1. Require an actual common scalar identity with independently controlled deficits before attempting place-dependent parameter selection.
2. Investigate relative dilogarithm extension geometry linked to A10, rather than keep altering B9's fixed gamma products.
3. No new conductor-sensitive lower estimate was obtained; prioritize the nonabelian extension route.

## Verification

Run [check_local_selection.py](../computations/check_local_selection.py). Actual exact Python execution: 1,296 truncated finite-field gamma subdivision coefficient checks, 1,000 rational profile max/difference identities, 555 primitive positive boundary-profile cases with a,b<=30. All passed. SHA256 b4dfef1fd701ecef79b159bf17ed74da928717bee8eb570d2c52ca1919bd93ff. Tests complement the proofs; they do not prove analytic continuation by numerical sampling. Essential rationality input: Bost–Chambert-Loir, [arXiv:math/0702593v3](https://arxiv.org/pdf/math/0702593), Theorem 7.9, printed p.48 (checked in page image). The modular identity is used only to inspect the proposed parameter change. No independent review or Lean verification.
