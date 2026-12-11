# RA176 — Full joint symmetric coefficient: exact exceptional dual restriction

## 1. Scope and actual coefficient

Use the AT-1 fiber 96/215, k=4, and the actual three local period characters of AKS22–23, including their unit parts and the squared half-nomes. At residue p write H_i for the extension with bottom B=Z_l(1), top Z_l, and character kappa(q_i), q_i=t_i^2. The index i ranges over the original and the two genuine Frobenius endpoints; none of these is replaced by a normalized endpoint. Let H be their common-bottom pushout, U the common-bottom pushout of Sym^4 H_i(1), and J=Sym^4 H(1). The notation in this note follows the covariant Tate convention of AKS25; changing the convention simultaneously changes the duals.

The map U -> J is primitive: in a basis b,e_0,e_1,e_2 of H, U consists of precisely the ordinary monomials involving at most one top label. Both the common bottom and the original inclusions are retained. The free quotient Q=J/U has the 22 mixed monomials, and ranks of U,J are 13,35. Its filtration by bottom degree has positive Tate weights. This argument does not require the period relation to split integrally, at p=l or at p!=l. In particular at the off-coefficient primes with nontrivial unit torsion no bottom carry is necessary. At the matching prime this is the full relation jet in AKS25, not its rank-25 first jet. The extra free directions have not been removed.

We compute the cokernel of the **entire integral local degree-one dual restriction**
\[
 H^1(G_p,J^D)\longrightarrow H^1(G_p,U^D),
\]
where D means Tate dual. In particular this gives a sufficient bound for restrictions of integral-image lattices. It is not the possibly smaller adjustment ideal of RA171 after imposing marked conditions and erasing the lost relation.

## 2. Finite invariant computation is exact

Dualize the primitive inclusion, giving 0 -> Q^D -> J^D -> U^D -> 0. Local Tate duality identifies the Pontryagin dual of the displayed cokernel with
\[
 (Q\otimes\mathbf Q_\ell/\mathbf Z_\ell)^{G_p}
 \big/\operatorname{im}\big((J\otimes\mathbf Q_\ell/\mathbf Z_\ell)^{G_p}\big).
 \tag{176.1}
\]
Indeed the cokernel is the kernel of H^2(Q^D) -> H^2(J^D). These modules have no rational invariants, by their positive Tate filtrations; in particular the rational degree-one dual restriction is onto. The quotient in (176.1) is finite. We compute its complete finite elementary-divisor profile, not merely a sufficient denominator from the weights of Q. No conjectural global dual is involved.

In the original top bases the action is b -> chi(g)b, e_i -> e_i+c_i(g)b. On the monomials of J use the ordinary symmetric-power action multiplied by chi(g), with the coefficient in the row with bottom exponent b' computed by the binomial theorem. On Q take the mixed-monomial block. The projection J -> Q in these bases really is the coordinate projection, even though no equivariant splitting is asserted.

## 3. Generators of the actual local image

For p=l odd the local free Kummer basis is p,1+p. Write the half-nome coordinates as (d_i,u_i), with u_i the discrete principal-unit exponent in base 1+p. Then c_i=2(d_i c_p+u_i c_{1+p}) after compatible choices of Kummer frames; the Teichmuller part is killed in p-adic Kummer theory. On the cyclotomic kernel the two basic cocycles have full translation image Z_p^2. To see this, any finite linear combination vanishing there modulo p^a inflates from the cyclotomic quotient; its H^1 with coefficients Z/p^a(1) vanishes by a central element whose character minus one is a unit. The Kummer basis implies that this combination was zero modulo p^a. Duality of finite free modules then proves full translation image. Subtract translations from a cyclotomic generator to arrange c_p=c_{1+p}=0. For p=3,5 use chi=2; the maximal valuation of 2^j-1 for 1<=j<=5 is 1, so all invariants of J and Q in rational modulo integral coefficients are killed by p. For p>=7 choose a primitive residue generator: all these diagonal entries are units. In this last case all invariants vanish without computing higher digits.

At p=l=2 use the free Kummer basis 2,5. The sign of a half-nome disappears on squaring. The image of the cyclotomic kernel in the two free Kummer coordinates is 2Z_2 x Z_2. Here the central-element argument with -1 kills the relevant inflated H^1 by 2, so the elementary divisors of the image divide 2. Modulo 2 exactly the 2-coordinate vanishes: sqrt(2) lies in Q_2(mu_8) and sqrt(5) gives the unramified quadratic extension, whereas the cyclotomic extension is totally ramified. Consequently the closed translation image is as claimed. For the lifts of chi=-1 and chi=5 the first coordinate is respectively even and odd, by their actions on sqrt(2). Subtract translations to choose representatives (chi,c_2,c_5)=(-1,0,0),(5,1,0); the translations are (1,2,0),(1,0,1). These generate the local image topologically. The original columns are c_i=2(d_i c_2+u_i c_5), with principal exponent u_i in base 5. Squaring the lift of 5 gives first coordinate 6; subtract the permitted translation to get the diagonal element chi=25. All weights 1 through 5 have v_2(25^j-1)<=5. Thus precision 2^5 suffices for the **entire** invariant groups in (176.1), not just an approximation from a fixed-level lower bound.

For l=2 and odd p the unramified and tame generators suffice. Write p-1=2^v s, s odd. Choose a primitive residue generator and its 2-primary root-of-unity projection consistently for the inertia generator. On a tame inertia generator take chi=1, c_i=2d_i. Choose arithmetic Frobenius fixing the compatible roots of the uniformizer, with chi=p; its unit column c_i is the residue discrete logarithm of q_i/p^(2d_i) modulo 2^v, using the corresponding residue generator. Any representative of that logarithm is valid up to a change of integral Kummer frame: the change in c_i(Frob) is a multiple of p-1, which generates 2^v Z_2. Principal units are uniquely 2-divisible. From the inverse nome product, the squared-period unit residue is exactly the square of the unit part of the corresponding parameter divided by 16. The checker uses these residues, not artificial zero phases. Wild and prime-to-2 tame inertia act trivially on these Tate extensions. A sufficient precision is 2^N for N=sum_{j=1}^5 v_2(p^j-1): the filtered Frobenius matrix has scalars p^j on its grades, so successive elimination bounds the invariant exponent by this sum, independently of multiplicities.

These choices only change integral frames, and do not identify the three distinct Galois representations. They implement the actual nome columns from FL4 and AKS22 on their stated Tate charts.

## 4. Certified results at weight four

The checker check_e22_full_jet_invariants.js uses exact BigInt arithmetic. For matching primes it inverts the nome product at precision p^12, extracts the discrete principal-unit exponents by successive digits, and retains the precision required above. For off-coefficient primes it uses the exact residue logarithms just described. It constructs all monomial action matrices and computes the joint modular kernels of the generator-minus-identity maps.

The modular Smith routine chooses a nonzero pivot of least valuation, clears its row and column by integral elementary operations, and retains the column transformations to generate the full kernel. For the images under coordinate projection, the same computation gives the length of their span. To determine elementary divisors of the quotient, compute the lengths of p^e times the invariant group modulo the image by adjoining the projected generators; their first differences count the factors of exponent exceeding e. All computations are over a finite ring with the above proved annihilator, so no stabilization heuristic or guessed rational rank enters. The checker validates its returned kernel generators and compares 320 small modular kernel cases with exhaustive enumeration. It executes 1653 generator rows.

Matching coefficient and residue prime (each row: length of inv J, length of inv Q, length of image, nonzero elementary exponents of cokernel):
- 2: 42,30,25; (1,1,1,2).
- 3: 4,1,0; (1).
- 5: 1,0,0; none.
- 7,17,43: all zero.

For coefficient 2 at odd residue primes:
- 3: 51,32,31; (1).
- 5: 63,41,36; (1,1,1,2).
- 7: 57,36,35; (1).
- 17: 96,66,58; (1,1,1,2,3).
- 43: 51,32,31; (1).

The unit-log columns at residue primes 3,5,7,17,43, in the chosen frames, are respectively (0,0,0),(2,2,2),(0,0,0),(8,8,8),(24,24,24). In particular the 5 and 17 phases are not discarded. These are exact local integral-cokernel computations on the fixed fiber. They apply to the full unmodified joint symmetric coefficient; they do not prove a stronger conclusion about the old compressed quotient.

## 5. Consequence for the actual global comparison

Replace each local jet in AKS27 by this full joint coefficient and keep all original global and local matching maps via the indicated restriction. The comparison on H^1 of the homotopy pullback has cokernel killed by 8 at coefficient 2, since each specified local H^1 datum after multiplication by 8 lifts and the actual matching homotopy can be carried through the commuting square. Equivalently the obstruction map into the degree-one cohomology of the comparison cofiber factors through the sum of the **images** of the local degree-one connecting maps, each computed in (176.1). This does not claim that 8 kills the entire comparison cofiber in every degree. Its obstruction subgroup has length at most 5+1+5+1+8+1=21, rather than a claimed exact global Smith profile.

The price is rank 35 instead of the smaller jet rank, and the 22 extra local monomial directions remain part of the higher coefficient and any determinant. This gives an alternative to computing the exceptional old compression ideal in RA171; it does not compute that ideal or remove the additional directions. In particular it provides cheaper simultaneous integral lifting of the original cup evaluations and relation readout, but no independent metric or degree for this enlargement.

The numerical arithmetic is specific to AT-1. The proof of (176.1), the primitive monomial inclusion, and the finite invariant method are general; the explicit small bounds are not claimed for arbitrary period columns, other weights, or the full supported FW–Nygaard complex.
