# A299–301 — Higher division-base obstruction and an exact order-sixteen ray readout

A-049 / F0.5c-A; [checkpoint](../../../checkpoints/CP-A60-octic-base-and-degree128-ray-readout.md). Keep the actual AT-1 fiber, W[3] witness, A286 mixed coefficient, and A291–297 explicit corrected binary lift and local compact cups. The objective is the one remaining global Artin reading of A297. We obtain a complete finite arithmetic reduction to an exponent-sixteen ray character on an explicitly identified degree-128 field. **The ray group and the Artin reading have not been computed.**

## A299. Higher radicals of the six quadratic norm pairs cannot supply the actual final lift

Write \(D_\infty=\mathbf Q(E[2^\infty])\) and retain A285's \(K_R\), which also contains all rational S-unit radical towers. For \(e=2,4\), let \(D_{\le e}\) be the compositum of finite Galois subfields of \(D_\infty/\mathbf Q\) whose Galois groups have exponent dividing \(e\). Set
\[
 K_e=K_R(\alpha^{1/2^n}:\alpha\in D_{\le e}^{\times},\ n\ge1)
\]
where one may restrict the extensions to those unramified outside S. The result remains valid without that restriction. This concerns radicands in low-exponent **division** subfields, not arbitrary quadratic fields outside the division tower.

Use the actual \(\tau\) of A298 in the elliptic division kernel with \(\chi_{21}(\tau)=1\), and an actual lift \(l\) of \(L=(1,0;2,1)\). Both have determinant one. In particular \(\tau\) fixes \(D_\infty\), while \(l^e\) fixes \(D_{\le e}\). On each compatible root tower of any element of \(D_{\le e}\), both act by translations of the two-primary root exponents: the radicand and all two-primary roots of unity are fixed. Their restrictions commute there. They also commute on \(K_R\): on the elliptic division field \(\tau\) is trivial, and on rational radical towers both act by translations. Therefore \(\eta_e=[l^e,\tau]\in G_{K_e}\). One must not replace \(D_{\le e}\) with arbitrary exponent-\(e\) subfields of an enlarged rational radical tower; \(\tau\) need not fix them.

Write \(p_3=e_3+4e_4\), as in A287. For every actual full half-lift \(B_h\) of the original \(\beta\bmod16\) to \(Q_h=T/(256P^\dagger)\), A298 gives its ordinary-coordinate reduction at \(\tau\):
\[
 B_{h,0}(\tau)=0\bmod4,\quad B_{h,1}(\tau)=B_{h,3}(\tau)=0\bmod16,\quad
 B_{h,2}(\tau)=8\bmod16 .
\]
The remaining extreme coordinate is divisible8 by the same W[3] translation table. Since \(\tau\) acts trivially on the coefficient,
\[
 B_h(\eta_e)=(\rho(L^e)-1)B_h(\tau).
\]
Exact row congruences in the ordinary primal basis are
\[
\begin{array}{c|c|c}
 e & p_3^t(\rho(L^e)-1)\bmod256 &
       \langle p_3,B_h(\eta_e)\rangle\\\hline
 2&(0,48,72,16,0)&64\bmod128\\
 4&(0,192,16,32,0)&128\bmod256 .
\end{array}
\]
Indeed for \(L^e=(1,0;2e,1)\), writing \(c=2e\), the row before reduction is
\((4c^3+4c^4,3c^2+4c^3,2c+4c^2,4c,0)\).
The unspecified higher coordinates make no contribution. Thus neither \(K_2\) nor \(K_4\) can be the field through which a full half-lift factors.

In particular the six actual A291 norm-pair radicands and all their conjugates belong to \(D_{\le2}\): their quadratic fields have squareclasses \(-1,\lambda,2,2,2\lambda,\mu\), all in the division tower. Adjoining their fourth, eighth, sixteenth, or arbitrarily high two-power roots, even together with every rational radical, **cannot complete the lift**. This strengthens A293/A298 in a different direction: not just a required order of the new radical extension over \(K_R\), but a necessary genuinely higher division-base action for this strategy. It does not assert sufficiency of octic division-base radicals.

## A300. Exact restricted scalar character in the actual degree-128 field

Keep A58's mixed coordinates and physical-coordinate basis transformation \(P_1\), with
\[
 Q_h:(16,32,64,256,32),\qquad Q_1:(16,32,64,64,32).
\]
For an actual full half-lift \(B_h\) of A292's corrected \(B_1^\#\), define its last mixed scalar
\[
 F(g)=p_3^t B_h(g)\pmod{256}.
\]
It is well defined in \(Q_h\), and
\[
 F(gh)-F(g)-F(h)=r(g)B_h(h),\qquad r(g)=p_3^t(\rho(g)-1).
 \tag{300.1}
\]
We seek a subgroup on which this is a character at a precision detecting the entire order-four correction, not merely its parity.

Let \(W=\{x:x_1,x_2,x_3\in8\mathbf Z_2,\ x_4\in4\mathbf Z_2\}\) in physical primal coordinates. This is stable under the full marked image by monomial expansion (or the five actual generator checks). Consider the subgroup \(H\) of the actual elliptic image defined by
\[
 c_g=0\bmod16,\qquad a_g(b_g+d_g)=1\bmod8 .                 \tag{300.2}
\]
The second condition in upper triangular Gauss coordinates modulo8 is \(b_g/a_g=1-\det(g)\); its compatibility with multiplication follows from \(x(gh)=x(h)+\det(h)x(g)\bmod8\). The first condition is the cyclic A16 stabilizer. The mod32 subgroup has exactly 1024 elements, hence index32 in the actual image.

Use the original A210/A58 rational Kummer tuple in order \(2,\lambda^{-1},\mu,3,5,7\), with its actual octic residue steps \(2,8,8,1,1,1\). Write \(\epsilon(g)\) for the corresponding canonical residue tuple, and \(b'(g)=\beta'(g,\epsilon(g))\bmod32\) for the A289 corrected lower witness on that section. Its ordinary-coordinate representative is chosen entrywise in \([0,31]\). For fixed \(g\) all differences from this canonical value modulo32 are in the span of the following six translation vectors, computed from the actual W[3] table and A289 correction:
\[
 W_R=\left\langle
 (8,0,0,0,24),\ (0,0,16,0,8),\ (8,0,16,0,0),\
 (4,0,24,0,0),\ (8,0,16,0,8),\ (4,0,8,0,16)
 \right\rangle .
\]
This is a sufficient span, not an assertion of independent arithmetic translations. All vectors lie in \(W\) and their \(p_3\) readings are divisible16. The checker evaluates the six actual translation increments using the corrected cochain. The additional norm signs and label-dependent correction in A291/292, as well as the unknown final central correction, are multiples of32 in physical coordinates.

The four standard generators of \(\Gamma(32)\) preserve \(W\) and satisfy \(r(k)W=0\bmod256\). Their topological generation of \(\Gamma(32)\) follows from successive congruence quotients (squaring at level at least 4). Stability of \(W\) thus proves that \(r(g)\) on \(W\) depends only on the mod32 matrix, using left multiplication by this kernel. On all 1024 mod32 matrices of (300.2), the checker proves
\[
 r(g)W_R=0\bmod256,\quad32r(g)=0\bmod256,\quad b'(g)\in W.
\]
The latter remains true for every allowed translation and higher correction. Consequently (300.1) on the actual preimage of \(H\) factors through this finite subgroup:
\[
 F(gh)-F(g)-F(h)= C(\bar g,\bar h),\qquad
 C(g,h)=r(g)b'(h)\bmod256.                               \tag{300.3}
\]
This equality uses the specified actual lower witness. The cochain law of \(F\), and surjectivity of the actual elliptic image, show that \(C\) is a scalar 2-cocycle on \(H\bmod32\). It is pointwise divisible64, checked on the full \(1024^2\) table.

Restrict further to \(J\subset H\) defined by
\[
 c_g=0\bmod16,\quad a_g=\pm1\bmod8,\quad d_g=1\bmod8,
 \quad b_g=a_g-1\bmod8 .                                  \tag{300.4}
\]
There are 256 matrices at mod32 and 16 at mod16. The exact full \(256^2\) table verifies \(C|_J=0\) pointwise (the finite correction on this smaller subgroup is actually zero). On its canonical section \(p_3^tb'(g)=0\bmod16\); the only lower mod32 readings are 0 and16. The six translation readings and all higher changes are divisible16 as well. This proves for every actual half-lift, on the preimage of \(J\),
\[
 \boxed{\quad \psi(g)=F(g)/16\in\mathbf Z/16
                   \quad\text{is an ordinary continuous character.}\quad}     \tag{300.5}
\]
No further unresolved cochain primitive appears in this restriction. In particular the central element \(64m_3\) maps to 4, of order4 in \(\mathbf Z/16\); it retains precisely the full last correction.

**Exact field.** Let \(A_{16},B_{16}\) be the actual marked basis with \(A_8=2A_{16},B_8=2B_{16}\), using A57/IR16 phases. The field \(K\) of this subgroup is
\[
 \boxed{\quad K=\mathbf Q(\langle A_{16}\rangle,\ x(A_8),\ B_8-A_8).\quad}      \tag{300.6}
\]
The first term means the field of definition of the cyclic kernel, concretely the coefficients of the polynomial
\[
 \prod_{j\in(\mathbf Z/16)^\times/\{\pm1\}}(X-x(jA_{16})).
\]
The last term means both coordinates of the indicated point, with the original marked signs. Preservation of the cyclic A16 line is exactly \(c=0\bmod16\); then preserving \(x(A_8)\) means \(a=\pm1\bmod8\). Fixing the point \(B_8-A_8\) gives \(b-a=-1,d-c=1\bmod8\). These are exactly (300.4). Conversely every element of (300.4) fixes these generators. Thus this is a precise algebraic field specification (not an assumed degree); it has degree \(2048/16=128\), is contained in the actual 16-division field, and is unramified outside S. One can construct it using the cyclic-kernel polynomial and division-point equations with the same marked choices. A primitive degree-128 polynomial and its maximal order have not been calculated here.

### Finite smaller-subgroup diagnostics

On \(H\bmod32\), form the scalar central extension by \(\mathbf Z/4\) using \(C/64\). Its central element is killed in the abelianization. Of the 31 binary index-two subgroups of this finite group, only three preserve an element of order2 in the central image, and none preserves order4. In the generator order \(L_{16},(-1,-2;0,1),(5,20;0,1),(1,4;0,5),U_8\), the three binary masks are \(4,8,12\); their inverse images at mod64 still have central image order2. The checker obtains these exact results by enumerating the subgroup Cayley graphs, constructing the abelianized central-extension relation lattices with the central order-four relation, and computing integer Hermite normal forms. These are restricted finite diagnostics, not a theorem that no different smaller arithmetic field or different readout can work. They explain why the full order-four character (300.5) on \(J\), the common kernel of the two diagonal sign characters, is useful. There \(C\) is literally zero, independently checked rather than inferred from the abelianization.

## A301. Complete finite class-field reconstruction and its actual remaining inputs

Write \(R_\#\) for the least mixed-coordinate section of the actual A292 \(B_1^\#\), and \(c_\#=d R_\#/(64m_3)\in C^2(G,\mathbf Z/4)\) as in A294. The global half-lift is \(B_h=R_\#+64m_3 f\), where \(df=-c_\#\). Its existence is already proved by A288–292. Let \(G_K\) denote the preimage of \(J\), and set \(r_\#(g)=p_3^t R_\#(g)\in\{0,\ldots,63\}\). On \(G_K\), \(r_\#\) is divisible16, and (300.5) implies
\[
 \psi\bmod4=r_\#/16,\qquad
 f_K(g)=\frac{\psi(g)-r_\#(g)/16}{4}\pmod4.                \tag{301.1}
\]
Division is of the pointwise difference with the stipulated reduction, not division of a cohomology class. Conversely for every ordinary exponent-sixteen character \(\psi\) on \(G_K\) with that lower reading, \(f_K\) solves \(df_K=-c_\#|_{G_K}\). Indeed on this group the row defect of the section itself vanishes (A300 uses only its lower values), so \(d(r_\#/16)=4c_\#\bmod16\).

Use the actual narrow exponent-sixteen ray group of \(K\) at modulus
\[
 \mathfrak m=(64\cdot3\cdot5\cdot7\cdot17\cdot43)\mathcal O_K
                 \ \text{and every real place}.
\]
Every such character unramified away from S factors through this group. At odd places the principal units are pro-odd. At a dyadic completion of ramification \(e_w\), units of depth \(5e_w+1\) are sixteenth powers by log/exp on depth \(>e_w\); the chosen modulus has depth \(6e_w\ge5e_w+1\). Include ideal-class and real contributions; do not assume the ray group is generated by principal rational S-units.

There is an exact finite field sufficiency result, not just local consistency. Let \(E_0\) be the actual finite Galois field carrying \(R_\#,c_\#\): take the compositum of the 256-division field, the rational 64th roots of the six A58 parameters with their specified phases, and the two square roots of each of the six A291 norm factors with their linked products. The explicit A291/292 cochain and action on \(Q_h\) factor through this field. Let \(R_K/K\) be the exponent-sixteen quotient of the actual ray class field above, and \(L_*=E_0 R_K^{\mathrm{nor}}\), where the normal closure is over Q. **Every global solution \(f\) factors through the actual finite group \(\operatorname{Gal}(L_*/\mathbf Q)\).** For an element fixing this field, it belongs to \(G_K\), \(\psi\) and \(r_\#\) vanish, hence \(f=0\) by (301.1). The normalized \(c_\#\) also vanishes whenever either argument lies in this kernel. The scalar cocycle law therefore makes \(f\) constant on its cosets. This proves sufficiency of the specified ray extension together with the existing explicit data; not that \(E_0\) alone supplies the missing layer.

For a practical reconstruction without enumerating the whole normal closure, take actual representatives \(r_i\) of the 128 left cosets \(G_K\backslash G\), with \(r_0=1\). For any actual \(g\) let \(j=ig,\ s_i(g)=r_i g r_j^{-1}\in G_K\), and
\[
 a_i(g)=c_\#(r_i,g)-c_\#(s_i(g),r_j).
\]
Introduce \(v_i\in\mathbf Z/4,\ v_0=0\). The complete reconstruction equations are
\[
 f_i(g)=f_K(s_i(g))+v_j-v_i-a_i(g)
       \quad\text{independent of }i.                        \tag{301.2}
\]
Necessity follows from \(f(gh)=f(g)+f(h)+c_\#(g,h)\). Conversely take the central extension law with cocycle \(c_\#\); the restriction lift given by \(f_K\) is a homomorphism on \(G_K\). Multiplying \( (r_i,v_i)^{-1}(s_i(g),f_K(s_i(g)))(r_j,v_j)\) shows
\[
 f_i(gh)=f_i(g)+f_{ig}(h)+c_\#(g,h).
\]
Constancy on a set of actual topological generators thus implies constancy everywhere, yielding a global primitive with the stated restriction. The seven independent rational S-squareclasses give seven generators of the maximal pro-2 Galois quotient by the Burnside basis theorem; all coefficient and ray quotient fields here are 2-extensions. Equivalently use at most seven generators of the actual finite quotient \(L_*\). At most 896 coset edge conditions, with the corresponding actual Schreier character congruences for the lower reading in (301.1), suffice. The latter are checked on actual Schreier generators because \(r_\#/16\bmod4\) is an ordinary character on \(G_K\). The unknown ray character and \(v_i\) enter linearly. This is the analogue of A47's exact reconstruction, for the new inhomogeneous mixed coefficient and the actual final order-four primitive; neither the older scalar field nor a freely prescribed set of local Frobenius values replaces it.

As a further exact control, compute the action of the four original Artin words of A294 on these 128 cosets of the actual mod16 group. Both marked frame scales give
\[
\begin{array}{c|l}
 p&\text{cycle lengths and multiplicities}\\\hline
 5&2:64\\
 7&1:16,\ 2:56\\
 17&1:128\\
 43&2:64.
\end{array}
\]
At 5 and 43 the Artin word has no fixed coset. Merely evaluating the corresponding squared element on one conjugate of (300.5) generally yields only twice the order-four reading, not the desired last bit. The coupled coset equations (or a new reciprocity argument) are essential; the table is not an impossibility proof for all other class-field computations.

After obtaining any one actual solution of (301.1)–(301.2), evaluate the five indicated generator contributions of A297 in their original linked local embeddings. All choices of global primitive differ by a global ordinary order-four character, whose contribution to the Artin sum on the rational S-unit \(\mu\) cancels by global reciprocity. Therefore this finite computation determines the **same** invariant \(\mathcal S\) and hence the actual \(d/4\bmod2\) and \(\epsilon\), rather than a new independent local alternative. The current blocker is the actual exponent-sixteen ray group of the precisely specified field \(K\) and the associated arithmetic Schreier/Artin data in the finite reconstruction. These data have not been calculated; no class-number certification, ray character, solution of (301.2) on actual arithmetic inputs, numerical \(\mathcal S\), or strict119 pairing is asserted.

## Verification and next task

From repository root run

    python computations/CP-A60/readout.py

with Python/NumPy/SymPy. Executed successfully on the pinned A57/A58 inputs in the read-only hosted job recorded in [output.txt](../../../computations/CP-A60/output.txt). The checker verifies the exact two commutator rows, translation data and subgroup/row conditions, all \(1024^2\) finite defect values and \(256^2\) zero defect values on \(J\), integer relation lattices on the 31 index-two subgroups and the three specified mod64 refinements, and the actual Artin coset cycles in both frames. Independent preliminary local checks agree. The group-theoretic and class-field sufficiency proofs retain the pinned actual arithmetic CB77, W[3], IR16/A291–297 and standard global reciprocity. No independent full reproof of these prior inputs, PARI/BNF run or formal proof checker claimed.

1. Highest: compute the actual exponent-sixteen ray group of (300.6), or exploit the explicit marked generators to produce a smaller equivalent reciprocity computation. Obtain the actual arithmetic character and solve (301.2), then evaluate A297. Do not retry higher roots of only the six quadratic norm pairs; A299 rules out that entire strategy. Do not mistake the degree-32 scalar-defect subgroup or the index-two central parity for the full reading.
2. Keep the two fine generators distinct; strict119, numerical \(d/4\bmod2\) and \(\epsilon\) remain open.
3. No new concentrated weighted-tail bound beyond A284. Preserve actual precursor/valuation/LTE/calibration charges and C's distinct original logistic pool. No central comparison/independent degree promotion or qualifying breakthrough.
