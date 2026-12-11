# AP173 — Kill the scalar Brauer obstruction and reduce the actual marked parity to a quadratic embedding problem of degree at most 4096

C34 / C-036. Use A210's actual four-case global primal cocycle construction and strict local primitives (pinned [certificate](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1ef51766cc79dfb790588313a9d36aaabe83b3aa/computations/A36/check_strict_714_64.py)), A223's fine pairing, and AP168's scalar compact-support formula. This is a new complete reduction for the specified scalar primitive, not a computation of the parity. Unlike the large full-module Kummer enumeration of CB102, the remaining task here is one quadratic central embedding problem over an explicitly bounded smaller affine field. Solubility is proved on the actual arithmetic group. We do not assert that every element of any overgroup used for enumeration is realized by Galois.

## 1. The actual scalar obstruction is a Hilbert symbol with -1

Write beta for the applicable A210 global mod-32 cocycle, z=2 beta its strict mod-32 cocycle, x_v the given local primitive, and use the primal twisted symmetric-four action rho=det(g) Sym^4(g) in the ordinary monomial basis m_0,...,m_4. Let E=d(betatilde)/32 for a chosen integral lift as in AP168, and E_3 its m_3 coordinate mod 2. At every place let
    q_v=(2 betatilde_v-d x_v)/32 mod 2.
Here x_v is lifted to an integral vector; its mod-32 differential is 2 beta_v. The mod-two action is trivial, so d x_v is even as an integral cochain and (d x_v)/2 is itself an integral 1-cocycle. Therefore
    beta_v = (d x_v)/2 + 16 q_v mod 32
and the obstruction of beta_v at the next binary level is the first Bockstein of q_v from the coefficient sequence T/4 -> T/2. This follows by lifting the two terms integrally; the differential of the first term is zero and dividing the second differential by 32 divides d(q_v tilde) by 2. Thus [E_3]_v is the m_3 coordinate of that first Bockstein.

For every matrix of the actual mod-two-trivial elliptic action, row 3 of det(g) Sym^4(g) modulo 4 is (0,0,0,1,0). Indeed g=1+2A mod4, and the coefficient at the odd monomial m_3 from the two adjacent columns has even binomial multiplier. Its diagonal contribution from Sym^4 is 2 trace A, canceled modulo4 by the determinant twist. All other off-diagonal terms vanish. Consequently the indicated projection of the Bockstein is the scalar untwisted binary Bockstein:
    [E_3]_v = (q_{v,3},q_{v,3}) = (-1,q_{v,3})
in Br(Q_v)[2], with the quadratic character q_{v,3} written as its squareclass. The last identity is the usual quaternion identity (a,a)=(a,-1). In particular there is no contribution at odd p congruent to 1 mod4. This conclusion is independent of the chosen local primitive (the Bockstein class of beta is independent of it).

A210's local tame Frobenius/inertia frame and dyadic radical generators now compute these Brauer bits without a new field: at odd p congruent to 3 mod4 the bit is q_{v,3}(I), at p=2 it is q_{v,3}((-1,0,0)) in the original dyadic generator notation, and at infinity it is q_{v,3}(c). The dyadic statement follows from the explicit Hilbert form (-1,(-1)^s 2^v 5^j)_2=s and the actual first radical generator. Use the actual frame variants and reciprocity constraints of A210, including the p=5 offset parity, both auxiliary cochains, all five torsion tests and the proven main mask c1+c2. No independent selection of local frames is assumed.

The companion exact checker reconstructs all 32,768 elliptic section values with 163,840 edges from the pinned numeric arrays, solves the original local primitive equations and simultaneously retains the seven E_3 bits. In place order (2,3,5,7,17,43,infinity), with little-endian bit packing, the allowed masks on this necessary system are, in each of the four cases,
    0,3,33,34,72,75,105,106.
They are exactly the local masks of (-1,a) for
    a in {1,3,43,129,-7,-21,-301,-903}.
The check retains the global reciprocity of E_3. The displayed possibilities are not claimed all to be realized by the actual global frame. At least the actual one is present, because the calculation overapproximates every original local restriction and imposes only the known reciprocity identities.

In fact the general existence of such a correction (-1,a) follows already from the local support restriction: choose a signed product of 3,7,43 to match the bits at those places and infinity, and the bit at 2 follows from reciprocity. The finite calculation sharpens this to the stated eight signed products. All lie among S-units, so their characters belong to the actual G_S. Global degree-two localization for the trivial binary module is injective here (equivalently the Brauer/Hilbert reciprocity and valuation-sign argument of CB72); the real place and 2 are in S. Hence the actual global class satisfies
    [E_3] = (-1,a)
for the corresponding one of these a, not just on a collection of local test quotients.

## 2. A correction that keeps the original strict class exactly

Define the actual cocycle
    beta' = beta + 16 m_3 chi_a mod 32.
This is a genuine cocycle by the mod-two-trivial action. Its doubled cocycle is the same z mod32, pointwise. It neither changes the order-sixteen fine direction nor any fixed choice of strict primitive modulo32. By the same first Bockstein calculation,
    [E'_3] = [E_3] + (-1,a) = 0.
Thus there exists an actual continuous scalar 1-cochain h on G_S with d h=E'_3. This is stronger than the high-degree vanishing used in AP168: one can kill the entire projected degree-two class by a permitted change of representative of the known strict class. The correction need not make the entire vector cocycle liftable to modulus64 or128, and we do not claim that. It also does not give a splitting on the old large rational-radical overgroup: the pure lambda-translation obstruction of AP168 still holds there. For the actual frame, the corresponding value of a is to be selected by the actual local restrictions or handled by the finite list of cases.

In AP168 use beta' and its chosen lifts in place of beta. Then the required scalar degree-two primitive can be taken to be H=chi_mu cup h (over F2 the sign of its differential is immaterial). The actual seven local invariants in that formula can now be evaluated with a scalar 1-cochain, rather than an arbitrary degree-two primitive. The pairing is independent of the choice of h solving this actual problem: two choices differ by a global quadratic character, and the change in the sum of local Hilbert symbols is zero by ordinary reciprocity. The same compact-support pairing is used with the same strict class, not a newly specified local object.

## 3. An explicit low affine quotient suffices for the scalar primitive

Here is a further finite reduction, with a precise field-degree bound. Let P be the stable integral sublattice of T with coordinate generators (m_0,8m_1,8m_2,8m_3,m_4). The A210 main beta witnesses take their values in P modulo 32T: all middle coordinates of the section table and all translations are multiples of 8. This is verified in the checker. The action preserves P by the binomial coefficients of the actual mod-two-trivial matrix action (extreme-to-middle coefficients are divisible by 8).

Let N and N' be the sublattices of P with absolute coordinate divisibilities
    N  = (2,16,16,64,8),
    N' = (2,16,16,32,8).
In the scaled basis of P, Q=P/N has cyclic moduli (2,2,2,8,8), and Q'=P/N' has (2,2,2,4,8). Both are stable. The kernel of Q -> Q' has order two, generated by the class of 32m_3, and is fixed by G. These assertions follow by applying rho in the scaled basis: the coefficient of m_0 in row 3 has valuation at least 5, those of m_1 and m_2 at least 2, the diagonal odd coefficient is 1 mod8, and the coefficient of m_4 has valuation at least 3. The other rows give the indicated scaled divisibility conditions. The checker verifies the exact stability conditions for all 524,288 mod-64 matrices in the A210 ambient elliptic image, without assuming that a random matrix acts trivially on these nonuniform moduli. It also verifies that the action on Q factors through the actual mod16 elliptic group and has exactly 64 distinct matrices in the ambient image.

The projection of beta' to Q' is well-defined, because P intersect 32T lies in N'. It is a cocycle with the induced actual action. Let Gamma be the actual image of the homomorphism
    g -> (rho(g)|Q, beta'(g) mod N')
into the semidirect product of the action group with Q'. The central extension
    Gammatilde = (Aut(Q)_Gamma semidirect Q) x_(Aut(Q)_Gamma semidirect Q') Gamma
has kernel exactly F2 (and its order is twice that of Gamma). It is enough here to use the particular 64-element action group, not all of Aut(Q). Its pullback obstruction is exactly E'_3 for the section of Q -> Q' given by the least residues in the scaled coordinates: the missing bit is the m_3 coefficient divided by 32. Changing the other coordinate lifts by their indicated N multiples cannot change it. The original beta mod32 determines that section and its correction, so this is not an unrelated scalar obstruction.

A direct bound without enumeration would be 64*|Q'|=16,384. A much sharper exact ambient count follows from the existing witnesses. The projected section table on the 32,768 elliptic matrices mod32 is constant on fibers of reduction to mod16; this is checked in all four cases. For the six original Kummer coordinates of A210 the projected translation values require only moduli
    (2,8,8,2,2,1), (2,8,8,1,2,2),
    (2,8,8,1,1,1), (2,8,8,2,1,2)
in the four cases. Allow (2,8,8,2,2,2) uniformly to include the correction characters. The first three residue constraints remain the original eps(g): the first is fixed by det modulo8, the next two have residues mod4 prescribed by the actual fourth-root phases. The three remaining coordinates are binary. All possible such data with elliptic g modulo16 form an ambient finite quotient of the old rational-radical overgroup; not all data are assumed actual. On this quotient evaluate the 64-element action and the projected section plus translations. The correction chi_a is read from the same data:
    chi_43=chi_lambda+chi_2+chi_3+chi_5,
    chi_{-7}=chi_{-1}+chi_7.
These identities use lambda's actual squareclass 1290 and the determinant and first Kummer parity. The correction adds 2 chi_a to the scaled m_3 coordinate modulo4. For every applicable original case and each of the eight corrections the ambient affine image has exactly 2048 elements; the actual image is a subgroup of it. The character chi_mu is already read from the action on Q (the scaled row2,col4 modulo2), so no further extension is needed to evaluate chi_mu cup h.

It follows that the actual obstruction E'_3 factors through an explicit finite group Gamma of order at most 2048, and that **there exists an actual lift to its central extension of order at most 4096**, unramified outside S, since the global class proved above is zero. More concretely, if K is the actual field cut out by the affine homomorphism, [K:Q]<=2048 and solving the embedding problem requires at most one quadratic extension of K. It can be expressed as a Kummer square root over K, with the conjugations and multiplication prescribed by Gammatilde; one must find an actual S_K-unramified squareclass with those prescribed laws (or the trivial extension if the lift factors through K). This is a complete finite reduction for the scalar primitive in AP168: given such a lift, its missing bit relative to the indicated section is h, and H=chi_mu cup h is the actual primitive used in the fine pairing. It does not assert that a computation of the ambient abstract group or of the possible local embeddings is sufficient to determine h. The actual field, its quadratic extension, and their local decomposition maps still need construction. In particular no numerical class-group calculation, Artin symbol choice, or local invariant of the final pairing is claimed here.

## Verification

Run the exact BigInt-free bounded-integer/BigInt-mask checker check_c34_small_scalar.js. Its input consists of the pinned A210 numeric witness arrays (copied as numerical data, with attribution); it replays the section table, all necessary local variants, the local primitive equations and the three original reciprocity masks. It then verifies the above small coefficient quotient and counts each affine image on the full allowed finite ambient data, with no numerical approximation. The original arithmetic realization of A210 and the fine pairing of A223 are retained as pinned inputs. The checker verifies the stated algebra and local Hilbert masks, not the actual splitting fields. Executed exact results include 163840 section edges, all 16 mod4 row3 tests, local counts 128 at each finite place and 8 at infinity in each case, the eight masks, all 524288 ambient action matrices modulo64, the four low precision tables, and all 32 corrected affine image counts. No Lean certificate or independent specialist audit claimed.

The first canonical b bit remains zero (AP148). Neither d parity nor the next b bit or exact two-zero scalar is computed. The new scalar embedding problem gives a substantially smaller concrete arithmetic task than reconstructing the full F7/F9 coefficient splitting field and all its exponent-M Kummer extensions. AP163's prescribed lifting criterion and AP156's next-bit criterion remain available. No degree or supported comparison gate follows.
