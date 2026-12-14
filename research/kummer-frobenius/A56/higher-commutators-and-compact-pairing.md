# A285–287 — Actual higher commutators and a smaller compact-support pairing problem

A-046 / F0.5c-A. Work on the actual AT-1 fiber, not on an abstract elliptic/Kummer overgroup. All pins and verification scope are in [CP-A56](../../../checkpoints/CP-A56-higher-commutators-and-compact-pairing.md). Write \(G=G_{\mathbf Q,S}\) for the actual group, \(E=E_{96/215}\), \(L=(\operatorname{Sym}^4T_2E)^*\), \(T=L^*(1)\), \(D(g)=\operatorname{Sym}^4(g^{-1})^t\) and \(\rho(g)=\det(g)\operatorname{Sym}^4(g)\). Use ordinary primal monomials \(m_i\) and their dual basis \(e_i\). All commutators have convention \([g,h]=ghg^{-1}h^{-1}\). Scalar matrix lifts are actual elements of \(G\); CB77 proves the full two-adic marked image, not just its finite truncation.

Let
\[
 K_R=\mathbf Q(E[2^\infty],\,a^{1/2^\infty}:a\in\mathbf Z[1/S_f]^\times),\qquad H_R=G_{K_R,S_R}.
\]
The root towers are compatible, and all roots of unity of two-power order already lie in the division tower. This is the actual Galois compositum. The kernel \(H_R\) is the intersection of the elliptic kernel and the kernels of all the indicated Kummer coordinates. The expression is not an assertion that all independent Kummer coordinates occur in the image. On the elliptic kernel the cyclotomic character is one; conjugation by a lift of an elliptic matrix \(g\) multiplies the rational Kummer coordinates by \(\det(g)\).

## A285. An explicit nonzero original dual restriction beyond *all* rational Kummer radicals

Choose actual lifts \(\sigma,u,l\) of the matrices \(5I,U=(1,2;0,1),V=(1,0;2,1)\), respectively. Their existence with the exact indicated matrices follows from CB77. Set \(\gamma=[\sigma,u]\), so \(\gamma\) is in the elliptic kernel. On that kernel a cocycle with the original dual coefficients is additive. In particular, for any actual cocycle \(Y\) lifting A255's \(y_{16}^{\#}\) to modulus at least 128,
\[
 Y(\gamma)=(1-D(U))Y(\sigma)+(5^{-4}-1)Y(u).
\]
The identity holds in the actual group by the cocycle rule, because the two elliptic matrices commute. The scalar \(5^{-4}-1\) is divisible by 16. The prescribed lower readings on \(\sigma\) give
\[
 Y_0(\sigma)=0\bmod16,\quad Y_1(\sigma)=Y_2(\sigma)=4\bmod8,\quad
 Y_3(\sigma)=0\bmod4.
\]
Indeed \(j(\sigma)=1\), \(m(\sigma)=4\bmod8\) by IR16.7, and use IR16.3 and the first pure projection. These conditions also hold for the actual integral \(Y\) of IR16, irrespective of its unknown odd-coordinate binary corrections. Expansion of \(D(U)\) now gives
\[
 Y(\gamma)=8e_3\bmod16.                                           \tag{285.1}
\]
For clarity, its rows modulo 16 are the reductions of
\[
 (1,0,0,0,0),\ (-2,1,0,0,0),\ (4,-4,1,0,0),\
 (-8,12,-6,1,0),\ (16,-32,24,-8,1).
\]
The row-three contraction gives \(12\cdot4-6\cdot4=24=8\bmod16\) and the other off-diagonal contractions vanish.

Now take the actual element
\[
 \gamma_R=\sigma\gamma\sigma^{-1}\gamma^{-25}.
\]
Every rational Kummer coordinate of \(\gamma_R\) vanishes, at every two-power precision: the elliptic action on \(\gamma\) is trivial and the conjugation on the scalar Kummer kernel is exactly multiplication by 25. Thus \(\gamma_R\in H_R\). But the actual dual action on the kernel is multiplication by \(5^{-4}\), not 25. Consequently
\[
 Y(\gamma_R)=(5^{-4}-25)Y(\gamma)=64e_3\bmod128,                  \tag{285.2}
\]
since \(v_2(5^{-4}-25)=3\). This is a fixed nonzero value of every such lift, independent of the still unknown bit, of local frame choices and of coboundary changes (on \(H_R\) all coefficient coboundaries vanish). A255 already proves that the prescribed \(y_{16}^{\#}\) admits global lifts to modulus 256; hence (285.2) is not just a conditional obstruction to a possibly nonexistent lift. It is an actual nonzero higher restriction on every one of them.

**Consequence.** The prescribed mod-16 class cannot be lifted to modulus 128 through the *actual* elliptic division tower with arbitrary rational \(S\)-unit Kummer radicals adjoined, even when arbitrary mixed-coordinate cocycles on that compositum are allowed. This is distinct from A277's restriction to scalar invariant-row transfers. It also strengthens the relevant CB77 division-tower obstruction by explicitly exhibiting a nonzero marked coefficient on a word in the larger kernel. Do not equate this new kernel with a free scalar Kummer group, or assume that adjoining any finite list of additional rational radical powers resolves it. An actual higher nonabelian field is required.

As a simpler consequence of the same commutation relation, \(\mu^{1/16}\) is not in the division tower alone. Otherwise its Kummer cocycle modulo 16 would descend to the actual elliptic image, and commutation of \(5I\) with \(U\) of determinant one would give \(24m(U)=0\bmod16\), whereas \(m(U)\) is odd. This does not conflict with the already identified eighth root in the division field.

## A286. Exact small-coefficient compact-support formula for strict 714

The actual reference \(y=y_{16}^{\#}\) of A255 takes values in \(P/16L\), where \(P\subset L\) is the stable lattice
\[
 P=\langle16e_0,\ 4(e_1+e_2),\ 8e_1,\ e_3+4e_4,\ 8e_4\rangle_{\mathbf Z_2}.
 \tag{286.1}
\]
Indeed \(v_0=0\bmod16\), \(4\mid v_1,v_2\), \(v_1=v_2\bmod8\), and \(v_4=4v_3\bmod8\), by IR16.3–5 and the reference construction. The same conditions hold for the actual integral \(Y\) modulo 16. In particular \(16L\subset P\). Stability under the actual action follows from the mod-16 expansion on all five generators of this lattice (the checker verifies it on all 2,048 actual matrices, so no additional lift hypothesis is needed). This lattice is a sufficient stable span; no claim of its minimality as the exact span of the arithmetic reference is made. Its index in \(L\) is \(2^{12}\) and its Smith factors are \(1,4,8,8,16\).

Use the dual fractional lattice with the Tate twist
\[
 P^\dagger=\{t\in T\otimes\mathbf Q_2:\langle P,t\rangle\subset\mathbf Z_2(1)\}.
\]
The integral mixed primal quotient
\[
 Q=T/(512P^\dagger)
\]
has invariant factors \(32,64,64,128,512\), order \(2^{33}\), and a natural map to the *full* original \(T/32T\), since \(512P^\dagger\subset32T\). The latter point is essential: merely lifting a projected strict witness is not enough. In the exact coefficient sequence
\[
 0\longrightarrow J=T/(16P^\dagger)\xrightarrow{32}
 Q\longrightarrow T/32T\longrightarrow0,
 \tag{286.2}
\]
\(J\) has order \(2^8\), and its finite Tate dual is \(P/16L\) with the actual actions. Pairing them is well defined by the original lattice pairing modulo 16. This is not a split scalar decomposition of \(P\) or \(J\).

Let \(X=2\beta\) be the actual strict-714 cocycle modulo 32 from A210 case W[3], with its original strict local primitives \(v_w\) satisfying \(X|_w=dv_w\). Suppose a continuous global cocycle \(\widetilde X\) in \(Q\) reducing to \(X\) has been constructed. For a cohomology lift one can arrange this exact representative by a lifted coefficient coboundary. Lift each \(v_w\) to \(Q\), with no local condition on the lift, and set
\[
 q_w=(\widetilde X|_w-d\widetilde v_w)/32\in Z^1(G_w,J).
\]
The division is the inverse of the injective kernel map in (286.2). The compact-support trace \(\mathcal A_{16}\) of \(\Delta_{16}\) against the original strict class satisfies
\[
 \boxed{\quad \mathcal A_{16}=-2\sum_{w\in S}\operatorname{inv}_{16}
                 (y|_w\cup q_w)\pmod {32}.\quad}                \tag{286.3}
\]
Use the usual modified real cohomology and a common reciprocity sign as in IR2/A230. The overall sign is immaterial for the final order-two value. Here \(y|_w\) is the actual reference in \(P/16L\), not the four or five independent projected scalar characters.

**Proof.** Lift the reference continuously to a \(P\)-valued one-cochain \(a\); then \(da=16\Delta_{16}\) in \(L\). The original pairing of \(P\) and \(Q\) takes values in \(\mathbf Z/512(1)\). By Leibniz,
\[
 d(a\cup\widetilde X)=16\,\Delta_{16}\cup X
\]
where the right-hand side is included from precision 32 by multiplication by 16. On the compact-support mapping fiber use differential \((dA,\operatorname{loc}A-dB)\). A representative of the included pairing has global component \(16\Delta_{16}\cup X\) and local component \(da\cup\widetilde v_w\). Subtract the mapping-fiber differential of the pair \((a\cup\widetilde X,-a|_w\cup\widetilde v_w)\). Its global component cancels, and its remaining local component is
\[
 -a|_w\cup(\widetilde X|_w-d\widetilde v_w)
 =-32\,y|_w\cup q_w
\]
under the genuine \(P/16L,J\) pairing. In the local term both \(16L\) and \(16P^\dagger\) give zero, exactly as required. Compatibility of the compact trace and local invariants with coefficient inclusion gives
\(16\mathcal A_{16}=-32\sum_w\operatorname{inv}_{16}(y|_w\cup q_w)\bmod512\); divide by 16 to prove (286.3). This uses the same compact-support convention as IR2.9.

By A255 the trace is 0 or 16 modulo 32. Hence the sum in (286.3) is 0 or 8 modulo 16, and its normalized bit is \(d/4\bmod2\). This is a direct arithmetic pairing formula with a 256-element local mixed coefficient and the original full strict witness. It reduces the primal global lift from a \(2^{45}\)-element full modulus-512 module to the \(2^{33}\)-element \(Q\). A sufficient (not necessary) way to construct \(\widetilde X\) is to lift \(\beta\bmod16\) into \(T/(256P^\dagger)\), of order \(2^{28}\), then multiply by two. No identification with a scalar transfer or with independent local primitives has been used.

**Precise remaining existence test.** Let \(\partial_Q(X)\in H^2(G,J)\) be the boundary in (286.2). Its localizations are zero because \(X\) is strict. By finite Poitou–Tate its vanishing is equivalent to annihilating the strict group \(\Sha^1(G,P/16L)\) under the perfect fine pairing (with all original places in \(S\)). This gives the exact test for existence of the global lift required by (286.3), rather than treating local liftability as global liftability. Neither this fine group pairing nor the global \(\widetilde X\) has been computed. If the boundary is nonzero, the proposed particular formula cannot be evaluated via such a lift and a different compact-support primitive is required. Strict119 remains a separate pairing.

For comparison, the A55 opposite-bit difference cannot be lifted through \(M/64M\) with its other prescribed residual projections: its image in \(L/64L\) would have residual \(e_1\Delta\delta_1+e_3\Delta\delta_3\) in \(I_6\), but A255 and CB93 give \(c_1+c_2=1\) on this opposite-bit direction in \(I_5\), and \(I_6=\ker(c_1+c_2)\). This is the inherited exact obstruction on the full residual, not an evaluation of the inhomogeneous \(\Delta_{16}\) or a new numerical digit. It explains why (286.3) targets the actual inhomogeneous reference rather than attempting to produce a full opposite-bit shift.

## A287. The sufficient mixed primal lift also requires an actual higher nonabelian layer

The direct route of A286 cannot be completed on \(K_R\) either. This uses the actual A210 witness, not an overgroup nonexistence test.

Use \(C=[\sigma,l]\) with the actual lower unipotent \(l\) defined above. Its elliptic action is the identity. In the rational Kummer coordinates \((2,\lambda^{-1},\mu,3,5,7)\) of the A210 model the commutator has
\[
 k(C)=24k(l)\pmod {32}.
\]
This holds on the actual group for every choice of lifts, by the Kummer law, since \(\det(l)=1,\det(\sigma)=25\). Write \(k_2,k_\lambda,k_5\) for the three coordinates of \(k(l)\); \(k_\lambda\) is odd by the actual marked quartic (indeed binary) phase of the lower unipotent. For an elliptic-identity translation the A210 W[3] table has fourth coordinate in its six translation columns \((24,4,0,0,8,0)\), with steps \((2,4,4,1,1,1)\). These are the literal undoubled \(\beta\) entries, not values of the strict \(X=2\beta\). Thus
\[
 \beta_4(C)=24(24k_2/2)+4(24k_\lambda/4)+8(24k_5)=8\bmod16,
 \qquad X_4(C)=16\bmod32.                                      \tag{287.1}
\]
The representatives modulo32 before the step divisions can be used without affecting this identity. Only the exact Kummer law, the actual elliptic-identity translation formula of the pinned witness and its marked parity are used.

Now \(\eta=[u,C]\in H_R\): its elliptic image is trivial, and a determinant-one element acts trivially on every rational Kummer coordinate of the elliptic kernel. For *any* global mixed primal lift \(\widetilde X\) from A286, the actual cocycle law gives
\[
 \widetilde X(\eta)=(\rho(U)-1)\widetilde X(C).
\]
Pair with the actual \(p_3=e_3+4e_4\in P\). The monomial expansion gives the exact row identity
\[
 p_3^t(\rho(U)-1)=8m_4^*, 
\]
where \(m_4^*\) denotes coordinate extraction in the ordinary primal basis. Hence
\[
 \boxed{\quad
 \langle p_3,\widetilde X(\eta)\rangle
       =8\widetilde X_4(C)=128\bmod256.\quad}                   \tag{287.2}
\]
The left side is defined modulo 512 by the quotient; its mod256 reduction is therefore well defined. The last congruence uses reduction to the *full* original \(X\bmod32\). It is nonzero even after allowing arbitrary higher-coordinate adjustments. The analogous statement for a lift of \(\beta\bmod16\) in \(T/(256P^\dagger)\) has value 64 modulo 128. All coboundaries vanish on \(\eta\).

Consequently no mixed lift sufficient for (286.3) can factor through \(K_R\), at any depth in the rational radical tower. This is an obstruction on the actual group and its actual subfield, stronger than inconsistency on a chosen overgroup presentation (which would not by itself imply an actual arithmetic obstruction). No claim that such a lift exists over a different larger field is made. It identifies exactly a commutator reading which any new higher-coefficient arithmetic construction must preserve on the primal side as well as (285.2) on the dual side. In particular extending the number of rational Kummer coordinates, or their precision, is not a solution to this direct compact-pairing route.

## Verification and next task

Run `node computations/CP-A56/check.js` from repository root. Executed exact finite arithmetic in the ECMAScript tool: 2,048 matrices, 10,240 basis stability tests, 32 dual commutator alternatives, 16,384 primal translation congruences, the exact dual lattice pairing and row identity. The mathematical commutator arguments use CB77, IR16/A255 and A210 W[3] on their actual pinned scope; the checker does not construct an elliptic splitting field or verify Poitou–Tate independently. In particular the 128-precision dual value is on *every* existing lift, while the primal higher value is a necessary condition on a lift whose global existence remains open. No unverified degree-eight BNF assertion.

1. Highest: compute the actual finite fine obstruction in (286.2) and, if zero, construct the lift over a genuinely nonabelian field retaining the reading (287.2), then evaluate (286.3) on the actual local data. Alternatively construct a direct compact-support primitive without this global primal lift. Keep both strict generators. No further rational radical tower extension or isolated scalar computation as a purported solution.
2. The normalized bit \(d/4\bmod2\) and \(\epsilon=1+d/4\bmod2\) remain unresolved. The original fixed two-zero ideal stays zero as established in A253; no change in its decision.
3. No new bound beyond A284 on the actual concentrated tail. Preserve the earlier precursor, valuation, LTE and calibration charges and C's distinct original logistic pool. No promotion of the higher supported comparison, independent degree or central foundation.
