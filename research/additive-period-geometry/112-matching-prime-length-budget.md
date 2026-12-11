# AP179 — Matching-prime finite carrying lengths at growing weight

C35/C-036. Retain the actual primitive U -> J_{<=t} of AP155/161, with U the original three-channel common-bottom coefficient of rank 1+3k, and its actual Tate dual. This extends AP175 from off-matching to all matching **Tate** primes, not to potentially good dyadic reduction. It is a bound for the actual finite degree-one restriction obstruction, not the signed determinant of its full quotient complex.

## 1. Bound the obstruction by a small original coefficient

Work over Q_p with coefficient prime p, on the AP161 actual split Tate joint action (at 2 use its actual squared half-nome convention). Write

    E_p(k,t) = coker(H^1(J_{<=t}^D) -> H^1(U^D)).

For a lattice V put V_disc=V tensor Q_p/Z_p. The exact sequence of discrete modules from the primitive inclusion gives

    0 -> U_disc -> J_{<=t,disc} -> Q_{<=t,disc} -> 0.

The connecting homomorphism embeds the quotient of Q_disc invariants by the image of J_disc invariants in H^1(Q_p,U_disc). By AP155's integral local duality that quotient is precisely E_p(k,t)^vee. AP161 gives its annihilator p^a, where a=a_p(k,t) is the explicit maximum of the diagonal weight bounds. Consequently

    E_p(k,t)^vee -> H^1(Q_p,U_disc)[p^a]

is injective. For a=0 the group is zero. For a>0, the exact multiplication sequence of U_disc gives a surjection

    H^1(Q_p,U/p^a U) -> H^1(Q_p,U_disc)[p^a].

This uses the original U, not the much larger full mixed quotient; no bound proportional to the mixed rank is needed.

Put m=rank U=1+3k and M=U/p^a U. The finite-module local Euler characteristic formula over Q_p is

    log_p |H^1(Q_p,M)| = a m + log_p |H^0(Q_p,M)| + log_p |H^2(Q_p,M)|.

Local Tate duality identifies H^2 with the dual of the H^0 of the finite Cartier dual M^D, of the same order as M. Each end term is therefore at most am. These are the standard finite p-primary local Galois cohomology formulas, including p=2 (Milne, [*Arithmetic Duality Theorems*](https://math.stanford.edu/~conrad/BSDseminar/refs/MilneADT.pdf), I, Cor. 2.3 and Thm. 2.8, printed p.31, local Euler characteristic formula). No crystalline assumption on M is required. We get the depth- and t-independent-in-rank bound

    length_p E_p(k,t) <= 3(1+3k) a_p(k,t).

It bounds the entire finite obstruction, including its torsion components. No splitting of the Kummer representation is assumed in this argument.

## 2. Sum at growing weight

By AP161, for p odd and p>k the annihilator exponent is zero. For p<=k it is at most 1+floor(log_p k), and the dyadic Tate term is O(1+log k). Hence, using Chebyshev's bound for theta(k) and psi(k),

    sum_matching_p length_p E_p(k,t) log p
      <= 3(1+3k) sum_p a_p(k,t) log p
      = O(k^2).

Only actual matching Tate places occur in the sum; bounding by all primes is valid. In combination with AP175, this proves for all original primitive mixed filtrations t, at polynomially growing weights k<=C h^A, the Tate-place budget

    sum_{p in S_Tate} sum_ell length_ell E_(p,ell,t) log ell
       = O_{C,A}( k h log log(3+h)/log(2+h) + k^2).

On the original AP20 range k=O(h^(1/5)), and indeed uniformly for any k=o(h) with k polynomially bounded, division by kh gives a quantity tending to zero. This also supplies the corresponding upper bound for the actual finite restriction obstruction of the appropriate global homotopy pullback by AKS32, on its stated hypotheses. It is not an equality of global and local groups.

The full quotient determinant det RΓ(G_p,Q^D)[1], its AKS34 graded terms (including free components), the independent marked real metric/regulators, non-Tate wild terms, original theta/source ideals and derived overlap corrections are not estimated by this finite length. In particular no independent degree lower bound or central promotion follows. The proof uses local duality and the actual AP161 annihilator; no experimental group counts or extrapolated AT-1 profiles enter it.
