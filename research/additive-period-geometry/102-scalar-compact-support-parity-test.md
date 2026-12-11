# AP168 — Scalar compact-support computation for the prescribed parity

C33 / C-035. Use the actual A210 four-case primal cocycle certificate and the A223 boundary pairing at A39/A40, not the mod-four character-shadow candidate space. This supplies a new cochain reduction of the missing d parity and a precise limitation of the older rational-radical overgroup. It does NOT compute the parity or the exact two-zero scalar.

Let \(G=G_{\mathbf Q,S}\) for the actual AT-1 set \(S\) including 2 and the real place. Retain the integral primal \(T=\operatorname{Sym}^4 T_2 E(1)\), dual \(L=T^*(1)\), and evaluation cup to \(\mathbf Z_2(1)\). Write \(y=e_3\kappa_4(\mu)\) for the actual prescribed class, with \(\mu=119/215>0\). As in A223/AP163, let \(\beta\) be the actual A210 mod-32 primal cocycle in its applicable marked frame, so \(z=2\beta\bmod32\) is strict and represents the order-sixteen fine direction. The supplied local primitives satisfy \(d x_v=z_v\) modulo 32. We use A223's identification of the order-two value of the compact-support pairing of \(\delta_4(y)\) with this strict direction as \(d\bmod2\). The A210 auxiliary cocycles and frame conditions must still be retained if any computation is carried out uniformly over allowed frames.

Choose continuous cochain lifts \(\widetilde y\) to \(L\) and \(\widetilde\beta\) to \(T\). These may be the least-residue lifts of their five coordinates; they are not asserted cocycles. Put
\[
 D=\frac{d\widetilde y}{4},\quad
 E=\frac{d\widetilde\beta}{32},\quad \widetilde z=2\widetilde\beta .
\]
Thus \(D\) and \(E\) are integral degree-two cocycles. Use \(E_3\) for the coordinate \(m_3\) of \(E\bmod2\), a scalar two-cocycle since the residual action is trivial. The actual residual \(\beta\bmod2\) is \(m_0\chi_\mu+m_4\chi_\lambda\) (A210). Consequently
\[
 P=\frac{\widetilde y\smile\widetilde z}{4}
\]
is an integral scalar two-cochain with the Tate twist: the numerator is even from \(\widetilde z=2\widetilde\beta\), and its contraction after division by 2 is zero modulo 2 because \(e_3\) annihilates both residual extreme monomials. This uses the residual trivial action also on the second cochain factor in the inhomogeneous cup product. The cochain Leibniz identity gives, modulo 32,
\[
 dP=D\smile z-16(\chi_\mu\smile E_3).
\]
Here the last term is included from \(\mathbf F_2=\mu_2\) into \(\mu_{32}\) by multiplication by 16 in the chosen root-of-unity coordinates. Both products have the actual evaluation twist; do not identify the integral cyclotomic module with a trivially acted-on scalar.

The remaining scalar three-cocycle \(C=\chi_\mu\smile E_3\) admits an actual continuous scalar primitive \(H\in C^2(G,\mathbf F_2)\). Indeed the restriction in degrees \(\ge3\) to the real decomposition group is an isomorphism for this finite \(G_S\)-module of S-unit order, by high-degree global localization. On that group \(\chi_\mu=0\) because \(\mu>0\). This proves existence of a primitive, NOT its values or existence on any specified finite overgroup. Reference for exactly this G_S statement: Brian Conrad, *Étale cohomology of algebraic number fields*, Theorem 1.2.1, p.5 (statement inspected: https://math.stanford.edu/~conrad/BSDseminar/Notes/L4.pdf#page=5).

Use compact-support cochains in the cone-minus-one convention, with differential \((a,b_v)\mapsto(da,a_v-db_v)\) and modified real term. Then the compact cup \(D\smile (z,x_v)\) is represented by \((D\smile z,D_v\smile x_v)\) because \(D\) has even degree. Subtract the boundary of \((P+16H,0)\). This yields the actual local scalar two-cocycles, at modulus 32,
\[
 \omega_v = D_v\smile x_v-P_v-16H_v.
\]
The desired order-two value is therefore given by the explicit reduction
\[
 \boxed{\quad \frac{d\bmod2}{2}\ \equiv\
          \sum_{v\in S}\operatorname{inv}_v([\omega_v])
                   \pmod{\mathbf Z}.\quad}
\]
The possible overall compact-support sign has no effect on a value of order two. The local invariant is the actual Brauer invariant under the \(\mu_{32}\) realization. At the real place the positive degree local computation is also the usual one under the modified compact-support convention. Changing \(H\) by a global scalar two-cocycle does not change the sum, by the reciprocity of the global Brauer class after inclusion in \(\mu_{32}\). Changing representatives and primitives leaves the prescribed fine pairing unchanged by A223. The cochain proof does not divide a mod-32 equality without first choosing the integral lifts.

In particular the unresolved arithmetic computation can be made with the supplied mod-32 strict witness, the prescribed mod-four Kummer class, the actual elliptic action to precision 64 (for \(E\bmod2\)), and ONE scalar degree-two nullhomotopy of the specified three-cocycle. This does not require first constructing an entire \(L/128\) lift. To finish by this route one must still give an actual primitive (or a proved equivalent method of computing its local invariant sum) and evaluate the seven local classes using the actual arithmetic action; high-degree vanishing alone does not compute that sum. No proved size bound for a finite quotient supporting the primitive is asserted. The reduction is not a replacement for CB102's complete but potentially enormous finite lifting algorithm.

## A sharp failure of one tempting simplification

It would suffice to construct a scalar primitive for \(E_3\) itself, in which case \(H\) could be taken as the negative cup of \(\chi_\mu\) with that primitive. But that primitive cannot be constructed just by lifting A210's cocycle at coordinate 3 on its rational-radical overgroup at precision 64.

More precisely take the semidirect residue-constrained overgroup of A210 at level 64 (with the same six translation congruences), and seek a lift of the given \(\beta\) with coefficients
\[
 T/64\big/\langle32m_i:i\ne3\rangle .
\]
This quotient is stable since the mod-two coefficient action is trivial. A primitive for the projection \(E_3\) on this overgroup is equivalent to such a lift: one can correct the chosen 0..31 lifts by \(32\) times a scalar one-cochain in the \(m_3\) coordinate. The translation by step 4 in the \(\lambda^{\pm1}\) coordinate has \(m_3\)-value 16 modulo 32 in ALL four A210 main witness arrays. The diagonal elliptic generator \(g=\mathrm{diag}(-1,1)\) of the overgroup conjugates this translation to its inverse, because its determinant is -1. In \(T\) the matrix \(\det(g)\operatorname{Sym}^4(g)\) acts by +1 on \(m_3\). A lifted cocycle must therefore have \(m_3\)-value \(v_3\) on that translation satisfying
\[
 v_3=-v_3\pmod{64}.
\]
This follows from the cocycle conjugation formula since the translation acts trivially on the coefficient; the section value cancels. But \(v_3\equiv16\bmod32\) implies \(2v_3\equiv32\bmod64\), a contradiction. This check is independent of the choices of high bits in the other coordinates, the diagonal section's value, and the four local phase cases. It is an obstruction on the overgroup, not on its actual image: the needed pure translation need not be realized independently in the true Galois group. It does not preclude the scalar **three-cocycle** primitive \(H\) on that overgroup, a different actual extension, or any of the genuine prescribed lifting alternatives of AP163.

The same translation entry is checked directly in the pinned A210 certificate at \`computations/A36/check_strict_714_64.py\`, ref 1ef51766cc79dfb790588313a9d36aaabe83b3aa. The four main rows have entry 16 at index \(5\cdot1+3\) (zero based). The exact one-line diagonal obstruction is also the relevant coordinate of the modular conjugation check; no new arithmetic field solver was executed. This partial obstruction is separate from A40's strict-primal lift obstruction and expanded norm-pair overgroup search.

**Status:** the new scalar cochain reduction and its overgroup limitation are proved with the pinned A210/A223 duality input. The actual scalar nullhomotopy and invariant sum remain to be computed, so neither \(d\bmod2\), the next \(b\) digit, nor the exact two-zero ideal is established here.
