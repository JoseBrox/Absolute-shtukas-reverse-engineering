# Which wild primes obstruct joint face repair, and when do they appear?

**F0.7b, proposal by @artuskg (AI-assisted); paper proof, independent review pending.** Proof base `88f2d325d1e8867a2f896a8bd118d69e7817c506`, mailbox BOL-COND-001 / D-019; supplied labelled evaluation charts only. We extend [draft #98](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/98) at exact head `5027abc3974464bda870dfa89c31bcb1b9a7b7b6`, which gives the entire quotient at tame primes but not at wild primes. We use its explicit integral presentation, itself based on the paper-audited [#89](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/89) and [#96](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/96). No assumption that those drafts are merged.

Here the wild collision thickness is allowed to be arbitrary. We determine the *entire support*, and the exact number of independent cyclic defect factors at **every cap of every DVR specialization**, including ramification and exact collisions. This also decides whether the additive joint order equals its height-one repair at every wild prime. The proof uses the actual marked projections, not simultaneous diagonalization of colliding cyclotomic factors, which is false. It does not determine the wild lengths of the nonzero cyclic factors, or assert closure under products at a wild point with nonzero defect. The intrinsically supplied overlap remains a different open gate.

## 1. Statements

Put R = Z[q,q^{-1}], m >= 2, E = R^{2m}, with original labels x+my (0 <= x < m, 0 <= y < 2). Let P be the pairwise face order of the progression q^0,...,q^{2m-1}; let C be the tensor product of the two pairwise face orders of the progressions q^x and q^{my}, in E. Put S=P+C (additive sum), and H its height-one repair (intersection of the height-one localizations in the split fraction space). Let M=H/S.

Write B=q^m-1, b_i=prod_{j=1}^i Phi_j(q), g_i=prod_{j|m,j<=i} Phi_j(q), h_i=b_i B/g_i, including the empty product convention. In the unimodular target tensor Newton frame, H and C have the same zero-second-index scalars b_i; on mixed direction (i,1) they have respectively h_i and b_i B. Thus H/C is the direct sum of R/(g_i) for 1 <= i < m. This is precisely the codimension-one calculation in #98.

**Theorem 1 (all mixed-characteristic points).** For any integer prime p, write m=L w, L=p^a, p not dividing w, allowing a=0. At a maximal ideal n of R above p supporting H/C, the reduction of q has exact multiplicative order e dividing w. Put r=eL and W=m/r. Over the residue field K=R/n, the map

    H/C -> M -> M/nM

is, in the actual named quotient directions, projection onto exactly the rows

    I(e,p) = union over j>=1 with p^j < W of
             { r(p^j-1), ..., r p^j-1 }.                       (1)

In particular, these are independent **after residue reduction of the normalized H/C frame**, not necessarily independent in the integral wild module. The minimum number of local generators of M_n is

    mu(e,p) = r * #{j>=1 : p^j < W}.                            (2)

The support of M over R consists exactly of the mixed-characteristic points (p,f(q)) with f an irreducible factor of Phi_e(q) modulo p, e|w and p < w/e. Its radical annihilator is the intersection of (p,Phi_e(q)) over these p,e (an empty intersection is R). In particular S_p=H_p over Z_(p)[q,q^{-1}] **if and only if** p >= w. At such a prime the additive sum is already an algebra because H is. For prime-power width m=p^a, no wild defect at p is possible. At tame primes the formula agrees with #98's full decomposition.

**Theorem 2 (exact finite-cap detection).** Let D be any DVR with residue characteristic p, valuation v normalized on a uniformizer pi, v(0)=infinity. Specialize q to any unit u of D. Write H_t, S_t for the actual ambient images of H,S in (D/pi^t)^{2m}, t>=1, allowing arbitrary D coefficients. If the residue of u has order e dividing w, the relative quotient Q_t=H_t/S_t has exactly

    dim_{D/pi} Q_t/pi Q_t
      = eL * #{ j>=1 : p^j < m/(eL),
                       v(u^{e p^{a+j-1}}-1) < t }.             (3)

nonzero cyclic factors over D. If the residue of u does not have order dividing w, Q_t=0 for all t. In particular (3) decides equality at *each cap*, not just eventual equality, even when a power of u is exactly one. Each active block of r named directions contributes r independent residue dimensions; (3) is not a formula for the total valuation length when some cyclic factors have length >1.

If a depth is finite, the first defect appears exactly one digit beyond the smallest valuation in (3). For example width 12 at 2 (L=4,w=3,e=1,W=3) has four independent defect factors as soon as t>v(u^4-1), and none before. With u=3 in Z_2 this is depth 5, since 3^4-1=80. At u=-1 no such block is visible, because the scalar vanishes exactly. This contrast uses the same 24 labels and does not arise from a change of integral chart.

## 2. The normalized projection

We recall and simplify #98's literal projection formula. Write N_{x,k}=q^{k(k-1)/2}{x choose k}_q, the normalized Newton column; its diagonal is a Laurent unit. The source pairwise order has columns b_k N_k. In the second-axis-one coordinate the coefficient of a vector is computed by first taking its difference between blocks y=1 and y=0, then applying the inverse first-axis Newton matrix. The q-Vandermonde identity gives, after dividing by the normalized H scalar, the source column k projected to H/C direction i:

    F_ik = q^{im+l(l-1)/2} (b_k/b_i)(g_i/B){m choose l}_q
           mod g_i,    l = k-i > 0,                            (4)

with zero if l>m or k<=i. For k=i the difference includes q^{im}-1, which is divisible by B and hence is zero modulo g_i. The indicated expression is an integral Laurent polynomial: #98 proves the exact cancellation, using only actual factors dividing the Gaussian binomial or b_k/b_i. This is a map of actual modules, with all q multiples of each source column available. Hence M is the cokernel of this projection into the direct sum R/(g_i). The height-one computation and formula (4) are the only imported nontrivial mathematical inputs.

## 3. Wild reduction, without a wild CRT

Take a maximal ideal n over p. If B is a unit there, H/C vanishes. Otherwise the residue of q has order e|w, since X^m-1=(X^w-1)^L in characteristic p and X^w-1 is square-free. Let f be its irreducible polynomial over F_p. The cyclotomic reduction rule is

    Phi_d(X) mod p = Phi_s(X)^{phi(p^c)} mod p,
    d=s p^c, p not dividing s,

including c=0. For c>=1 it follows by cancelling monic factors in Phi_s(X^{p^c})/Phi_s(X^{p^{c-1}}); the reductions of the prime-to-p cyclotomic factors have disjoint root sets, as follows by factoring X^s-1 over the algebraic closure and separating exact root orders. Consequently f occurs precisely in Phi_{e p^c}, with the indicated positive multiplicity. In B these factors occur for 0<=c<=a. We never split them into separate residue-coordinate rings. In reduction of H/C at n, a row R/(g_i) gives one K dimension exactly when i>=e (otherwise it vanishes).

Let z be the residue of q. By multiplying one factor at a time,

    prod_{s=0}^{m-1}(1+z^s T)
       = sum_l z^{l(l-1)/2} {m choose l}_z T^l
       = (1-(-T)^e)^{m/e}.

Here one complete block has e distinct roots and constant term 1, so gives the displayed factor; m is a multiple of e. Because m/e=L W and L is a p power, this polynomial is a power W of a polynomial with only constant and degree r term; its coefficient of T^r is a unit times W. Thus the Gaussian binomial vanishes at z unless r|l, and {m choose r}_z is a nonzero element of K (W is prime to p).

### Charged rows vanish for every source column

Take i in the block for j in (1), and put c=r p^j. We have i>=r >= e, so all n-relevant factors of B occur in g_i. In (4) the denominator B/g_i is a unit at n. If k<=i or k-i>m the entry is zero. If i<k<c, then 0<k-i<r, so the binomial factor vanishes at z. If k>=c, the factor Phi_c occurs in b_k/b_i, since i<c<=k; its residue is zero by the cyclotomic rule. These cover all columns, including all their Laurent multiples. Therefore every charged row is zero in the projected image modulo n.

### All remaining named directions are attained simultaneously

For each row e<=i<m select source column k=i+r. It is available since r<=m and k<=2m-1. Restrict rows and their selected columns to the uncharged i's in increasing order. We prove the square matrix is upper triangular modulo n, with unit diagonal.

For a selected column k=i+r, any lower row i'>i has either k<=i' (zero), or 0<k-i'<r. In the latter case, if i'<r, **every** factor of B/g_{i'} whose reduction contains f occurs in b_k/b_{i'}, since its index is e p^c in (i',r] and k>=r. Cancel these genuine monic factors before reducing (4). If i'>=r, no such factor needs cancellation. All remaining denominator factors are units at n. Hence the vanishing of the Gaussian binomial for 0<l<r survives, proving the triangular claim. This cancellation is the point where a simple wild residue computation without the marked integral normalization would be insufficient.

For the diagonal in row i, k=i+r, the same cancellation removes the n-relevant factors of B/g_i when i<r. The binomial factor is nonzero. The only remaining numerator factors with zero residue would be Phi_{e p^c} with c>a and i<e p^c<=i+r. Such a threshold is r p^j with j>=1. Since i<m=rW and i+r<r(W+1), this requires p^j<=W; equality is impossible because W is prime to p. It is exactly the charged-row condition (1). As the row is uncharged, the diagonal is a unit. The triangular matrix now proves that all uncharged coordinates are attained, on the actual residue quotient, independently. This proves (1) and (2), by right exactness of reducing a cokernel and Nakayama's lemma.

There is no support in characteristic zero since H/S vanishes at all height-one points and the generic fiber of R is a one-variable principal ideal domain; one may also use the tame proof after inverting all integer primes. Any prime supporting M contains B, and above p its possible maximal ideals are just the f considered above. Formula (2) determines exactly which occur. The polynomials Phi_e modulo p are square-free for e|w, so the intersection of their irreducible factor ideals over a fixed p is the corresponding ideal (p,Phi_e). The radical formula follows, as does the characterization of S_p=H_p by finite-module localization. H is an algebra by #98's local height-one intersection argument, which needs no tame assumption.

## 4. Why the cap calculation is exact even on collision fibers

Keep the formal free H frame before specialization; after specialization it maps onto H_t but may have a kernel. The Newton frame in the ambient remains unimodular, including at collisions, because its determinant is a power of u. Thus the map from the formal D^{2m} H-coordinate module onto H_t has kernel equal to the product of the individual ideals pi^{max(0,t-v(s_i))} for basis scalars s_i=b_i or h_i, interpreting v(s_i)=infinity as exponent zero. Write this kernel K_t; in reduction modulo pi it kills exactly directions with v(s_i)>=t.

The formal image of C, in H coordinates, fills every zero-second-index direction. In the mixed ones it acts by g_i(u). Modulo pi this is a unit if the residue order of u does not divide m or if i<e. The normalized source projection in the remaining rows has precisely the image proved in Theorem 1: one can either specialize the integral formulas (4) directly, or extend the residue field K to D/pi. Allowing all D-coefficients causes no lift requirement. The cokernel modulo pi of the map to H_t is therefore obtained by keeping only charged directions not killed by K_t. This is right exactness, applied to H_t/S_t with H_t presented by its formal coordinates; it does **not** assume specialization of H/S itself is an ambient quotient or that the formal frame remains injective.

On a charged block for j, all p-residue-relevant B factors are already in g_i, and r p^j-r <= i < r p^j implies

    e p^{a+j-1} <= i < e p^{a+j}.

Indeed p^j-1 >= p^{j-1} for p>=2,j>=1. Precisely the factors Phi_{e p^c}, 0<=c<=a+j-1, contribute to the valuation of b_i(u); the other factors evaluate to units. Their product has the same valuation as u^{e p^{a+j-1}}-1, by factoring that power minus one and discarding the unit factors. This includes infinity. Thus all r charged rows have the same active/inactive decision, exactly (3). Every finite quotient of a DVR-module decomposes into cyclic factors, and their number is its residue dimension, proving the assertion. If no charged rows survive the relative quotient is zero (Nakayama); otherwise it is nonzero. The least threshold therefore is sharp.

## 5. Limits and verification

This gives the entire support and exact finite-cap minimal generator profile at wild as well as tame primes. It does not assert the individual lengths at wild primes, that M is killed by p there, that the wild image is diagonal in marked rows, or that the additive sum is an algebra at a nontrivial wild point. #98's width-six coupled control is consistent with this residue-level result: modulo (2,q-1) precisely two rows survive, while the dimension over F_2 after reducing by 2 alone is four. A full wild mixed-characteristic module classification could detect more than (3).

The attached standard-library Python replay computes the literal source differences in the target Newton frame over integers/Laurent polynomials, checks all marked residues (not just their cardinality), verifies triangular submatrices and finite cap profiles against independent ambient index calculations. The Lean file verifies scoped discrete block inequalities only; it does not formalize the polynomial or local-algebra proof. Exact controls do not replace independent mathematical review. No intrinsic overlap, original CP397 comparison or degree theorem is claimed.

Actual local replay: CPython 3.15.3, 22,042 exact controls (3,570 literal integral projections, 144 all-column charged-row tests, 1,862 pivot units, 9,336 triangular zeros, 200 complete residue spans, and 2,310 each of three independent ambient index comparisons). Residue tests use widths 2–18, integer primes through m+2 and every prime-to-p divisor e of the width, retaining Laurent multiples. Ambient tests use widths 2–12, p=2,3,5,7, unit values from -1,1,2,3,4,5,7,8,11, and depths 1,2,3,4,5,7,9. In each ambient test the number of factors is computed by the difference between the index lengths of S+pH and H at the cap, not by subtracting indices of S and H (which gives total length). Four elementary lemmas in Lean 4.33.0, commit d8b18978322de05a8f3dba51ef03cf5461676c17, kernel-checked with axioms [propext, Classical.choice, Quot.sound], no sorry axiom. They do not formalize the full theorem.
