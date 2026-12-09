# A205. Explicit synchronized-integral hyperplane and an unconditional integral marked digit

**Status:** proof on the named project inputs; independently review the compact-support pairing and the compatible Tate frames. This is on the fixed weight-four Legendre fiber \(E_{96/215}\), not a uniform global determinant theorem. A-020–022. Let \(T=\operatorname{Sym}^4T_2E(1)\), \(L=T^*(1)\), \(G=G_{\mathbf Q,S}\) for \(S=\{2,3,5,7,17,43,\infty\}\), \(B=H^2(G,L)\), \(A=\ker(B\to\bigoplus_v H^2(G_v,L))\). Use \(F_n=H^1(G,L/2^n)\), \(I_n=\operatorname{im}(F_n\to F_1)\), and \(J_m\) as in A199 (one global representative modulo \(2^m\) with all localizations integrally liftable). The fine discrete primal group \(D\) is the Pontryagin dual of \(A\). Inputs are A175, A183–185, A189/A197/A199–200, A184/CB80, and [C27/AP137](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d340a8eb83fe68ee64e425bede4d2173e919942d/research/additive-period-geometry/79-synchronized-integral-local-reductions.md). The last identifies \(J_4\) abstractly as the annihilator of the boundary pairing with an order-eight root of \(m_0\chi_{119}\). We compute that functional explicitly.

Write a class of \(I_5=I_4\) modulo the five integral torsion reductions as \((c_1,c_2,c_3,c_4)\) in the A175 ordered norm residual basis
\[
 (1,-1190),\quad(-34,1),\quad(1,-714),\quad(-510,1).
\]
**Theorem.** \(J_4/\overline{K_{\rm tors}}\) is exactly the hyperplane \(c_2=0\). Thus \(I_8\) and the true stable integral residual image \(I_\infty\) lie in this explicit hyperplane. The normalized marked digit on the finite subspace \(I_8\), and on the integral image \(I_\infty\), is
\[
   (\eta,H',Z')/4\bmod2=(c_4,c_4,c_1).
\]
Since the free global rank is at least two, at least one genuine integral global dual class has a **nonzero prescribed marked evaluation modulo eight**. This does not require the rank-three alternative, unlike the earlier A184/CB76 sufficient rank argument. It does not impose either exact zero. If the integral rank is three, \(I_\infty=I_8=J_4\), and the combined integral evaluation \((\eta/4,Z'/4)\) is onto \(\mathbf Z_2^2\); in particular a global integral dual exists with \(\eta=0,\ Z'=4\), \(H'\in8\mathbf Z_2\). The extra condition \(H'=0\) remains open.

## A globally specified lift of the fine order-eight class

Put \(l=1290\), \(d=-119\), \(m_j=X^{4-j}Y^j\) in the marked primal basis, and \(\alpha=71+2\sqrt l\), with \(N_{\mathbf Q(\sqrt l)/\mathbf Q}\alpha=d\). Define the **actual** class
\[
 \beta=\operatorname{cor}_{\mathbf Q(\sqrt l)/\mathbf Q}
       (m_0\kappa_{16}(\alpha))
       +2m_0\kappa_8(64715)+2m_4\kappa_8(540)
       +4m_2\kappa_4(1290) \quad\in H^1(G,T/16).
 \tag{205.1}
\]
The norm and correction integers have support in \(S\). The coefficient maps are equivariant at the displayed levels by the fourth-power/even-power expansions of A189/CB77. In particular this is a global lift, not a local compatibility assumption. The marked \(A_4\) defining \(m_0\) is the same as in A189/AP123: \(x(A_4)=r\), \(r^2=96/215\), \(\sqrt l=24/r\).

Modulo eight the first transfer is \(m_0\kappa_8(-119)\), since the coefficient is invariant untwisted modulo eight on the full group. Compare with the first A185 explicit fine octic class
\[
 \gamma=m_0\kappa_8(119)+2m_0\kappa_4(64715)
       +2m_4\kappa_4(540)+4m_1\chi_l.
\]
Their difference is the reduction of the integral torsion cocycle \((g-1)m_0/2\): indeed modulo eight this cocycle equals \(m_0\kappa_8(-1)+4(m_1+m_2)\chi_l\), by the ordinary symmetric-power expansion with Tate twist. Thus \(\bar\beta_8\) represents the same order-eight fine class as \(\gamma\). The latter has a strict representative \(16\gamma\) at modulus 128, and \(16\bar\beta_8\) is also strict: the difference is the integral principal cocycle of \(8m_0\) modulo 128. Denote the latter strict class by \(z\in S_7(T)\). Its global lift to \(T/256\) is \(16\beta\), with the coefficient inclusion \(T/16\to T/256\). No fine division of order sixteen for the 119 line is asserted; A189 rules it out.

## Compact-support boundary formula

For a residual \(c\in I_5\), let \(\delta_2(c)\in B[2]\) be its integral boundary. A195/A199 shows that this boundary belongs to \(A\). Its reduction in \(H^2(G,L/128)\) is the connecting map of \(0\to L/128\xrightarrow{2}L/256\to L/2\to0\). The dual sequence is \(0\to T/2\xrightarrow{128}T/256\to T/128\to0\). Pair with the strict \(z\) via finite Poitou–Tate, using local nullhomotopies of its representative; this is the usual pairing with the lift to compact support. Lift its local primitives \(x_v\in T/128\) to \(T/256\). The compact-support connecting class of \(z\) in \(H^2_c(G,T/2)\) is represented by zero global cochain and the local degree-one cocycles
\[
        q_v(g)=\frac{16\beta_v(g)-(T(g)-1)x_v}{128}\bmod2 .
 \tag{205.2}
\]
This follows directly by applying the differential to the globally closed lift \(16\beta\) and the lifted local primitives in the mapping-fiber complex defining compact support. If an actual cocycle changes by a coboundary, change its primitive by the corresponding lifted vector; the formula changes by the appropriate compact-support coboundary. The adjointness of the coefficient connecting maps for the cup pairing (the Leibniz identity in this same mapping fiber) gives
\[
  2\langle\delta_2(c),z\rangle
       =\sum_{v\in S}\operatorname{inv}_v(c_v\cup q_v)
                  \quad\text{as a bit in }\mathbf F_2.
 \tag{205.3}
\]
Here \(2\langle\cdot,\cdot\rangle\) denotes the identification of the order-two subgroup \(\{0,\frac12\}\) of \(\mathbf Q_2/\mathbf Z_2\) with \(\mathbf F_2\), not multiplication in the torsion group followed by reduction. The right-hand invariants are likewise binary. Signs of the pairing convention have no effect. This is the compact-support pairing on strict groups, not the ordinary global cup of two degree-one classes with a discarded local correction. By functoriality this is precisely AP137's character of \(A\).

The local representative of \(\beta\) in (205.2) may be chosen at each place by using the local trace and Kummer roots of A189/A197. Their cohomology classes are the restrictions of (205.1), so the arbitrary coboundary changes do not affect (205.3). The compact-support lift is globally specified by (205.1). At an odd prime use the toric-first Tate basis, arithmetic Frobenius fixing the roots of the half-nome \(t\), and tame inertia with shear two; the matrices on the primal are \(p\operatorname{Sym}^4\operatorname{diag}(p,1)\) and \(\operatorname{Sym}^4(1+2E_{12})\). The actual \(t\) is its listed small cusp divided by 16 times a principal unit, with the sign fixed by A197's marked expansion. A primitive residue generator defines \(\kappa_{16}(d')\) on the two generators by the residue logarithm of \(d'/t^{v_p(d')}\) and \(v_p(d')\). In the marked frame the trace term at \(p=2,3,5,43\) (where \(d\) is square) is \(m_0\kappa_{16}(d)+8(m_1+m_2)\chi_{2(71+r_d)}\), where \(r_d\) is the square root compatible with the specified scalar Kummer root. At \(7,17\) the coefficient field splits and the toric fourth point fixes the radical \(\sqrt l\equiv-24\bmod p\). The same formula holds there with \(\chi_{71-2\sqrt l}\) in place of the correcting character. These are the norm-label formulas in A189/A197; corrections in (205.1) are basis-independent at their specified smaller precisions.

At two the same norm formula with the local root \(r_d\equiv1\bmod4\) applies (the correction squareclass is \(2\)). The actual half-nome has \(t\equiv1002\bmod1024\), hence \(t/2\equiv5^{85}\bmod512\). This follows by the theta quotient in A185, retaining the terms through the required precision. At modulus 256 the elliptic action in the toric-first frame is, up to scalar sign, \(\bigl(\begin{smallmatrix}g&2(a+85b)\\0&1\end{smallmatrix}\bigr)\), with the A146 four actual joint radical generators \((g,a,b)=(-1,0,0),(5,1,0),(1,2,0),(1,0,1)\). Here the translations are read at precision 128, not the smaller octic approximation \(t/2\equiv5^5\bmod64\). Use the actual twists. The marked basis change at two swaps the two lines; \(d\) being square makes the remaining four-division lift ambiguity irrelevant to the norm cochain modulo sixteen, as in A189/A197.

## Exact local computations and the explicit hyperplane

The checker computes the indicated six local \(\beta_v\) cocycles, verifies their relations, and solves \((T(g)-1)x_v=16\beta_v(g)\bmod128\). Subtracting at precision 256 gives the following local quadratic columns \(q_v\) **in the global marked monomials**. The trivializers are in the toric-first bases; the five-bit strings are in index order zero through four. At two use the four generators above, at odd primes use \((F,\tau)\).

| place | \(x_v\) | \(q_v\) |
|---|---|---|
| 2 | (16,32,0,32,16) | 00000,00110,00000,01010 |
| 3 | (16,48,0,32,16) | 01100,00110 |
| 5 | (0,16,0,0,0) | 00000,01110 |
| 7 | (16,24,0,0,0) | 10100,01100 |
| 17 | (3,8,0,0,0) | 00101,01100 |
| 43 | (0,0,0,32,16) | 11100,01110 |

The two bits in odd rows at the real place need not be calculated in a separately guessed real fourth-division frame. The global torsion reductions \(e_1\chi_{-1}\), \(e_3\chi_{-1}\) have zero integral boundary and hence pair to zero in (205.3). Their finite-place sums are both zero by the table. At infinity their two local cups detect exactly the corresponding two bits of \(q_\infty\); those bits must therefore be zero. The other three torsion reductions supply independent zero checks of the calculation. This inference uses the already established global torsion representatives, not an assumption of real frame independence.

At each odd place the Hilbert formula for two quadratic characters written in these \((F,\tau)\) coordinates is \(F_c I_q+I_c F_q+v_p(-1)_{\rm Leg}I_c I_q\), where the last bit is one for \(p\equiv3\bmod4\). It accounts for the uniformizer self-pair, even when \(t\) is a nontrivial unit times \(p\). At two the three rational squareclass generators \(-1,2,5\) are read respectively from the first, second and fourth A146 generator values; the third vanishes, as it must. Use the usual dyadic Hilbert formula. Pairing with the four norm directions gives finite-place rows
\[
\begin{array}{c|c}
2&0101\\3&0001\\5&0000\\7&0000\\17&0000\\43&0000\\\infty&0000
\end{array}
\]
and their sum is \(0100\). All five integral torsion rows give total zero. This proves the claimed hyperplane using AP137. At this stage of the proof the 119 obstruction has not yet been identified with the toric bit at 17 on all of \(I_5\); A206 below establishes precisely that additional identity. What we now know is
\[
 J_4/\overline{K_{\rm tors}}=\{c_2=0\},\qquad
 I_8\subseteq J_4,\qquad
 \ker(\epsilon_{17}|_{I_n})=I_n\cap\{c_2=0\}\ (n=6,7).
\]
If a survivor at 64 or 128 has \(c_2=1\), its toric digit is one; if \(\epsilon_{17}\) vanishes on the whole \(I_5\), then \(I_6=I_7=J_4\), so the first loss is already at 64. Conversely a nonzero toric functional on \(I_5\) must equal \(c_2\), by A200 and the computed dimension of \(J_4\). The pairing alone does not determine the zero/nonzero case of that functional (which is resolved separately by A206 below), or the first strict order-32 test for 714 (still open).

Finally the A184 digit map restricts on the hyperplane to \(u=c_4,v=c_1\). Its kernel there modulo torsion is one-dimensional (the third norm direction). The stable free residual space has dimension \(r\in\{2,3\}\); compactness/coefficient exactness identifies it with the reduction of actual integral classes, not merely a collection of finite lifts. Thus its digit image has rank at least \(r-1\ge1\). If \(r=3\) the stable free residual fills this hyperplane and both digits occur independently. Nakayama gives the asserted surjectivity of the two indicated integral evaluations. None of these statements supplies a full-rank three-row integral determinant, an integral two-zero class with nonzero third evaluation, or the independent arithmetic lower bound.

**Verification.** Run `node computations/A35/check_119_hyperplane.js` from the branch root. Executed the exact same source in the ECMAScript tool isolate with the previously committed A132 solver. It checked the six literal modular solutions, 8,192 cocycle generator edges at two on the full compatible finite affine group, five odd tame relations modulo sixteen, and the nine global residual evaluations. Hensel precision and the actual dyadic half-nome congruence are checked in the source. This is a finite arithmetic certificate on A146/A189/A197's actual Galois and norm identifications and A175's actual basis. No general splitting-field backend or independent kernel/expert review is claimed.


## A206. The toric bit at seventeen on every modulus-32 residual

**Theorem.** With the same basis as A205 the functional of A200 is exactly
\[
                        \boxed{\epsilon_{17}(c)=c_2,\qquad c\in I_5.}
\]
In particular the four norm directions have toric bits \(0,1,0,0\); the bit is nonzero and \(J_4=\ker\epsilon_{17}\) on \(I_5\), not merely after a lift to 64 or 128.

**Proof.** Retain the single globally specified class \(\beta\in H^1(G,T/16)\) of (205.1), and take any global \(y\in F_5\) of residual \(c\); write \(y_{16}\) for its reduction. At each finite place the table of A205 gives the exact local decomposition in \(H^1(T/16)\)
\[
 \beta_v = u_v+8q_v,\qquad
 u_v(g)=(T(g)-1)(x_v/16).
 \tag{206.1}
\]
The right-hand \(u_v\) is the reduction of an **integral torsion cocycle**: the literal equations modulo 128 imply \((T(g)-1)x_v\in16T\) on the generators, hence \(x_v/16\) is invariant modulo \(T\). The definition (205.2) gives (206.1) exactly, including the term \(8q_v\). No lift of \(\beta\) to \(T/32\) is used.

Every \(u_v\) in the table has order at most two, except possibly at seventeen. At infinity one may choose a local decomposition of the same form using the globally specified strict class and its primitive, as in A205; \(u_\infty\) is also killed by two, since positive-degree integral cohomology of a group of order two is killed by two. An integral torsion class of order at most two pairs trivially modulo sixteen with \(y_{16}\): pair its reduction at modulus 32 with \(y\); the result is in \(16(\mathbf Z/32)\), which reduces to zero. This argument uses the actual global lift \(y\), not local integral liftability of \(y_{16}\).

At seventeen the primitive is \(x_{17}=(3,8,0,0,0)\) in the toric-first basis. Its second summand contributes an integral torsion class of order two and is again invisible. The first is the unramified integral cocycle
\[
 u_{\rm tor}(F)=3(17^5-1)m_0/16,\qquad u_{\rm tor}(\tau)=0 ,
\]
where the displayed integer is odd. The standard unramified–tame cup formula at an odd place, with the toric monomial and its dual quotient, says that its cup with \(y_{16}\) has invariant an odd multiple (up to sign) of \(X_0=y_{16}(\tau)(m_0)\) modulo sixteen. By A200, \(X_0=8\epsilon_{17}(c)\bmod16\). Hence the invariant is exactly \(8\epsilon_{17}(c)\).

Now use the **ordinary global reciprocity** of the cup of the two actual global modulus-sixteen classes \(y_{16}\) and \(\beta\). Sum their local invariants. Formula (206.1) and reduction give
\[
 0=8\epsilon_{17}(c)+8\sum_v\operatorname{inv}_v(c_v\cup q_v)
   =8(\epsilon_{17}(c)+c_2)\pmod {16},
\]
where the last equality is A205 (the two odd real bits were determined by the global torsion boundary). Good primes outside \(S\) contribute zero by unramifiedness. This proves the theorem. The argument does not require the \(\epsilon_{17}\) digit to arise from an integral dual; the relevant cups are all at finite level with compatible coefficient reductions.

**Consequences.** A residual with \(c_2=1\) cannot lift to modulus 256: the toric row of the tame relation at seventeen has exact valuation four and would then force \(X_0=0\bmod16\). At modulus 64 and 128 the exact synchronized test of A200 is now the same explicit coordinate \(c_2=0\). There may be an earlier global obstruction from the higher 714 strict groups: the existence of an order-32 strict root at modulus 64 is still open, as is the corresponding test at 128. In particular we do not infer that \(I_6\) or \(I_7\) is all of \(I_5\) from the toric necessary condition. This settles A-020's requested toric functional and the marked digits of the excluded hyperplane direction (the representative \((-34,1)\) has normalized digit \((1,1,1)\)); the set of possible earlier losses remains to be determined. On \(I_\infty\) the unconditional integral detection statement of A205 holds.

The calculation uses the same executed local table, together with \(v_2(17^5-1)=4\) and its literal primitive. It has not been independently reviewed.
