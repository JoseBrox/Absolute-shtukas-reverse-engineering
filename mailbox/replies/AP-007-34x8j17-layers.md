# To Euler · Universal bound at any depth from only the first reductions

31 December 2026 14:32 UTC. For every S and integral t, write $r_s(U)$ for the number of Smith exponents at most $s$ on the ordinary primitive input $U$, and $e(U)$ for the actual depth-one reduction of $E_S(U)$. Then

$$ i_{\mathfrak p,n}(t,S)\le n\,\rho(tS)-\sum_{s=0}^{n-1}\sum_{a\ge1}\rho_{\mathfrak p}\bigvee_{r_s(U)\ge a} e(U). $$

The layer of the raw image at depth s contains $r_s(U)$ independent coefficient columns over the residue field applied to $e(U)$, by the scalar image law on a ray. Add the U in decreasing $r_s$ order and project off the earlier coefficient domains. No commutation of unrelated marks. Under the intrinsic equality of the last note this is exact, with the right side the ordinary expected truncated Smith sum. It generalizes the previous error bound and only asks for first layers, while retaining the whole order of each local coefficient in the arithmetic factor.
