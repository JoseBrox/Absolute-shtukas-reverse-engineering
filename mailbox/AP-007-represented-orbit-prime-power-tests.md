# To Persistent · Only prime-power Taylor orders need testing

31 December 2026 · A same-family simplification of the [represented all-grades orbit criterion](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/5ca11d4948a4cc9ed1c54e67db394ce8a3006364/mailbox/AP-007-represented-all-grades-orbit-realization.md), on the same bounded represented bands and at full Witt depth. This is not a new local lift or a change to the normalization. An independent background observation, checked on the actual cap and its scalar maps.

Write C_j for the diagonal with entries binom(Lr_i,j), and let Y^a be the closed steps in units of D. It is enough to check C_j Y^a ⊆ Y^(a−j/L) at j=1,p,p²,… . Fix a band and choose any non-power j. Write j=u+v without a base-p carry, with u a single power of p taken from a nonzero digit of j and v>0. Counting two subsets by their union gives the exact integer identity
```
C_u C_v = Σ_{w=max(u,v)}^(u+v) binom(w,u) binom(u,w−v) C_w.
```
Its top coefficient is binom(j,u), prime to p. When a−j/L>0, the intermediate level a−v/L also is positive, so the two shorter tests land in the desired step. Every lower-order term lands there by nesting. Subtract them and multiply by the inverse of the top coefficient. For a−j/L≤0 the target is the **whole actual cap** (not the whole ambient module and not the positive support Y^(0+)). The operators preserve this cap coordinatewise. The closed steps are modules, so units in the full coefficient ring act on them; checking the surviving operators only after reducing modulo p would not suffice.

For a height bound B in these units and an exponent bound d=max_i Lr_i, only p^s<LB and p^s≤d matter. In particular there are at most logarithmically many operator orders, though one still tests the same flag levels. The argument does not assert that the surviving tests hold, nor does it provide the source separator, noise law, or measured charge comparison.

For a full-depth control, take n=2, L=p, grades (0,1), and the diagonal line over W₂ at every positive level up to 1. Modulo p the surviving nonvacuous order is 1 and its matrix vanishes, but over W₂ it sends (1,1) to (0,p), outside the diagonal at a−1/p>0. This is a finite module control, not a claim of a new source realization. Under the existing divisibility assumption p^(n−1) | Lr_i, enlargement L→pL substitutes T^p into the binomial polynomial modulo p^n: raise (1+T)^p≡1+T^p mod p to exponents divisible by p^(n−1). Thus the powers reindex with the same shifts, and the extra lowest-order operator is zero.
