# A288–290 — Vanishing of the actual finite fine obstruction and an explicit first higher lift

A-047 / F0.5c-A; [checkpoint and dependency pins](../../../checkpoints/CP-A57-fine-vanishing-and-first-higher-lift.md). All statements are on the actual AT-1 fiber, CB77 marked image and A210 W[3]/IR16 root and local-frame inputs. Retain the distinct strict-714 and strict-119 classes.

## A288. The finite fine groups of the reduced dual module and its next quotient vanish

Keep \(P\), \(P^\dagger\), \(Q\), \(J\) and \(X=2\beta\bmod32\) as in A286. Put \(V=P/16L\); write its elements in the following coordinates, with subscripts on the original dual basis starting at zero:
\[
 (a,c,d,b)\longmapsto 4c(e_1+e_2)+8d e_1+a(e_3+4e_4)+8b e_4
\]
where the moduli are respectively \(16,4,2,2\). These are coordinates on the actual lattice quotient, not freely acting scalar coefficient channels.

**Theorem on the pinned arithmetic inputs.** With modified real cohomology and the original \(S\),
\[
 \Sha^1_S(G,V)=0,\qquad \Sha^1_S(G,V/V[2])=0.                 \tag{288.1}
\]
In particular the actual finite fine obstruction to the full primal lift in A286 is zero. No class-field computation over an uncertified number field is used.

**Proof.** From the original dual action on the four coordinates, use the stable filtration \(W_0=V\supset W_1\supset W_2\supset W_3\supset W_4=0\) given by
\[
\begin{aligned}
 W_1&=\{a=0\bmod2\},\\
 W_2&=\{a=0\bmod4,\ c=0\bmod2,\ b=0\},\\
 W_3&=\{a=0\bmod8,\ c=d=b=0\}.
\end{aligned}
\]
Their orders are \(256,128,16,2,1\); the successive quotients are trivial binary modules. The exact action is obtained by expanding \(D(g)=\operatorname{Sym}^4(g^{-1})^t\) on the four displayed generators. For example, in the order \((a,c,d,b)\), the lower unipotent acts by \((9a,3a+c,c+d,b)\), the sign diagonal by \((15a,c,c+d,a+b)\), the two diagonals with 5 by multiplication of \(a\) by 13 and 5 respectively, and the upper unipotent by \((a+8c,c,d,a+b)\), in the indicated moduli. The checker verifies the filtration and triviality of its quotients on every one of the 2048 marked mod-16 matrices and every element of each layer.

Let a strict global class be represented by a cocycle taking values in \(W_j\). Initially \(j=0\). Its projected cocycle in \(W_j/W_{j+1}\) is a tuple of ordinary quadratic characters, hence rational S-unit squareclasses in the ordered basis \((-1,2,3,5,7,17,43)\). This exhausts \(H^1(G,\mathbf F_2)\) because a rational squareclass unramified outside \(S\) has even valuation outside the six finite primes. The localization of this character space at \(S\) is injective: the finite valuations and real sign already detect every nontrivial squareclass.

At each place \(w\), strictness in **the full module \(V\)** means that the local values equal \((D(g)-1)v_w\) for one \(v_w\in V\), not necessarily in \(W_j\). Enumerate all \(v_w\in V\) with these differences in \(W_j\) on the actual local image generators; project their values to \(W_j/W_{j+1}\). At odd \(p\) use the actual toric-first tame matrices \(F,I\), both A210 marked frame scales 1 and 3, and the leading cusp parameter of IR3. At 2 use the four A146/A210 generators and the actual shear \(2(c_2+85c_5)\); at infinity use the sign involution. Binary character evaluations on them are respectively the cusp-normalized residue bit and valuation bit, the sign/2/5 bits (the third dyadic generator has value zero), and the real sign. Both frame scales give identical projected pattern subspaces. A global conjugation to a local frame does not change the projected characters: their coefficient action is trivial and the conjugation coboundary of a \(W_j\)-valued cochain lies in \(W_{j+1}\).

Impose the resulting local subspaces on the tuple of rational characters by binary row elimination. The quotient coordinate order and the computed full global necessary space are below (hex masks in the seven-unit basis, not decimal radicands):
\[
\begin{array}{c|c|c|c}
 j &\text{quotient coordinates}&\text{basis of global character tuples}
      &\text{size of projected global coboundaries}\\ \hline
0&a\bmod2&0&1\\
1&(a/2,c,b)\bmod2&(1,4e,79)&2\\
2&(a/4,c/2,d)\bmod2&(1,4e,0),(0,0,4f)&4\\
3&a/8\bmod2&1&2
\end{array}
\]
The right column is obtained by enumerating the global primitives \(v\in V\) whose differences on the five marked matrix generators belong to \(W_j\), then projecting their differences. These are true global coboundaries on \(G\). They lie in the computed necessary spaces, and their size is exactly the dimension count \(2^{0},2^1,2^2,2^1\). This equality of spaces uses the injectivity of rational character localization noted above. In particular no nontrivial global character tuple passes the local tests except those obtained by global coboundaries. Subtract the corresponding global coboundary to arrange values in \(W_{j+1}\), without changing strictness in \(V\). Induction ends at zero. This argument proves vanishing of the actual fine group without needing to enumerate all of \(H^1(G,V)\) or assuming that local primitives glue independently.

For the second group, \(V[2]\) is the trivial module \(8\langle e_1,e_2,e_3,e_4\rangle\) of order 16. The quotient \(V'=V/V[2]\) is represented by \((a\bmod8,c\bmod2)\), with action
\[
 g(a,c)=(\chi(g)a,c+\chi_\lambda(g)a)
\]
where \(\chi=\det g\) and the second coordinate is modulo two. Use the filtration \(V'\supset\{a\ {\rm even}\}\supset\{4\mid a,\ c=0\}\supset0\). Again its successive quotients are trivial binary modules. Repeating the exact full-primitive test gives basis spaces \(0,\ (1,4e),\ 1\) on the three layers \((a\bmod2),(a/2\bmod2,c),(a/4\bmod2)\), respectively. The projected global coboundary sizes are \(1,2,2\), so the same induction proves the second vanishing. This completes the proof.

**Consequence for the actual strict-714 lift.** In A286's exact sequence
\[
 0\longrightarrow J\longrightarrow Q\longrightarrow T/32T\longrightarrow0
\]
the boundary of the actual strict \(X\) is locally zero because its local classes are coboundaries. Finite Poitou–Tate duality (the original modified real convention) identifies the kernel of localization in \(H^2(G,J)\) with the dual of \(\Sha^1_S(G,V)\). By (288.1) that kernel vanishes. Thus \(X\) **does have a continuous global mixed lift** \(\widetilde X\) into the \(2^{33}\)-element \(Q\) of A286, reducing to the full original \(X\), after a lifted coboundary if necessary. This settles its exact finite fine obstruction, rather than only testing local existence.

The smaller sufficient lift of the undoubled \(\beta\bmod16\) into \(Q_h=T/(256P^\dagger)\) also exists. Indeed, at each place take the original strict primitive \(v_w\) modulo32 and any integral representative. The integral cocycle \((\rho(g)-1)v_w/2\) is well defined since \(\rho\equiv I\bmod2\); it reduces to \(\beta\bmod16\) on that local group. Hence the boundary for \(Q_h\to T/16T\) is locally zero, has coefficient kernel \(J\), and is globally zero by (288.1). Doubling gives the required full primal lift. These existence statements do not construct its arithmetic values, and the A287 nonzero commutator continues to be compulsory for every full lift.

## A289. An explicit corrected intermediate witness with a four-bit remaining kernel

Use the integral quotient \(Q_h\) in the coordinates
\[
 (x_0,x_1,x_1+x_2,x_3+4x_4,x_4)\quad\text{of moduli }(16,32,64,256,32).
\]
This follows from the basis of \(P^\dagger\) in A286: its scaled relation lattice \(256P^\dagger\) has generators \(16m_0,64m_2,32(m_1-m_2),256m_3,32m_4-128m_3\). Reducing the last four coordinates to modulus 32 defines \(Q_0=T/(32T+256P^\dagger)\) of order \(2^{24}\). The kernel \(Q_h\to Q_0\) is \(2J\) of order 16. It is dual to \(V'\), and in the two coordinates \((A,C)=( (x_3+4x_4)/32,(x_1+x_2)/32)\) of moduli \((8,2)\) on that kernel the action is
\[
 (A,C)\mapsto(A+4\chi_\lambda(g)C,C).                         \tag{289.1}
\]

**Theorem.** The following specific global \(Q_0\)-valued cocycle has a global lift to \(Q_h\):
\[
 \bar\beta'=\beta+16(m_2\chi_{43}+m_3\chi_2+m_4\chi_7)\quad
     \text{in }Q_0 .                                         \tag{289.2}
\]
The corrections are legitimate binary cocycles, since the four-dimensional kernel of \(Q_0\to T/16T\) is trivial under \(G\). They do not change \(X=2\beta\bmod32\). They are coupled corrections, not A247's earlier single-coordinate correction (which held the other coordinates fixed).

**Proof.** By local duality for \(0\to2J\to J\to J/2J\to0\), the image of \(H^1(G_w,J)\) in \(H^1(G_w,J/2J)\) is precisely the annihilator of
\[
 \ker[H^1(G_w,V[2])\to H^1(G_w,V)]
 =\delta[(V/V[2])^{G_w}].
\]
The right-hand side can be calculated entirely in the actual 256-element module: enumerate \(v\in V\) with \((D(g)-1)v\in V[2]\) on the local generators, and retain the four binary entries in the basis \(8e_1,\ldots,8e_4\). This includes all primitive changes. For any chosen original strict primitive \(v_w\), the difference between \(\beta\bmod Q_0\) and the projection of the half-coboundary constructed above is the tuple of characters in \(J/2J\) given by
\[
 q_w=(2\beta-(\rho-1)v_w)/32\bmod2,
\]
coordinates 1 through 4. The quotient by the zeroth coordinate is essential. The local lifting condition for a tuple of rational binary corrections \(r=(r_1,\ldots,r_4)\) is that \(q_w+r|_w\) annihilate the displayed boundary subgroup. Changing \(v_w\) alters the difference by a liftable local cocycle and does not change the obstruction. The binary Hilbert form on the actual normalized tame coordinates is \(F(a)I(b)+I(a)F(b)+((p-1)/2)I(a)I(b)\), at 2 the ordinary form in \((-1,2,5)\) (with the third radical generator zero), and at the real place the sign product.

The checker evaluates the actual W[3] witness via its Gauss-section/Kummer translation law, solves and substitutes every strict primitive equation modulo32, then divides the difference modulo64. To retain the true marked phase, reconstruct both eighth roots using the A54/IR16 actual finite-field points at 2857, checking all 2048 matrices. Require the exact signed octic Kummer residues of both \(\lambda^{-1},\mu\) on each local generator, not only the older quartic constraints. At \(5,7,17,43\) also use the pinned actual leading AP182/A238 frame offsets already used in A247/A47; offsets differing by the original translation steps merely transport the primitive. At \(2,3,\infty\) the linked octic residues remove the broad ambiguity without imposing a new unproved choice of phase. All retained alternatives agree at each place, so no independence of local frames is assumed.

In the 28-bit variable \(r\), with four consecutive seven-bit squareclass slots, the exact local linear equations are listed by their nonzero row masks (the third in each row is the sum of the first two). The packed RHS includes the leading zero row, then the three printed masks in order:
\[
\begin{array}{c|r|l|r}
 w&\text{retained cases}&\text{nonzero row masks (hex)}&\text{packed RHS}\\ \hline
2&16&1b,\ 154000,\ 15401b&0\\
3&16&2b,\ 10000,\ 1002b&0\\
5&8&23f7e,\ 1dbf00,\ 1f807e&10\\
7&8&40000,\ b4010,\ f4010&0\\
17&8&70000,\ 3800000,\ 3870000&12\\
43&8&7c05f,\ 100000,\ 17c05f&10\\
\infty&2&1,\ 4000,\ 4001&0
\end{array}
\]
These are 66 checked local configurations, not 66 independently realizable embeddings. Elimination gives rank 12, an affine space of dimension 16, and a particular correction \((0,40,2,10)\) in hex masks, namely the squareclasses \((1,43,2,7)\). This is (289.2). It passes every local lifting test on the pinned actual inputs. The boundary of \(\bar\beta'\) to \(H^2(G,2J)\) is consequently locally zero. Its localization kernel vanishes by the second assertion of A288 and finite Poitou–Tate. This proves global lifting of the **specified** intermediate witness, with the remaining kernel of just four bits. No explicit full \(2J\)-valued correction cochain has yet been evaluated.

## A290. Explicit construction of one first higher binary layer; companion obstruction in this restricted construction

Let \(Q_1\) be the intermediate quotient of \(Q_h\) in the coordinates of A289 with moduli \((16,32,64,64,32)\). Its two extra binary coordinates over \(Q_0\) are the reductions of \(C,A\) in (289.1), and both are fixed at this precision. Write \(Q_{1A}\) for the quotient retaining just \(A\), thus moduli \((16,32,32,64,32)\). These are actual stable quotients (on the kernel this is (289.1), and all underlying maps are quotients of \(Q_h\)). The primal values of the specified \(\beta'\) are in the stable lattice with \(x_1,x_2,x_3\) divisible by eight. This follows by the symmetric-power expansion with even off-diagonal entries; the extreme-column middle coefficients are divisible by eight. The \(Q_1\) action on this restricted image factors through mod32: on the four matrices \(1+32E_{ij}\), the differences in the mixed coordinates can only involve multiples of 32 of middle coordinates, which are divisible by eight. Direct expansion suffices modulo64, the maximum modulus in \(Q_1\). Thus the first two binary lifting computations may be made over the finite A246 strengthened actual octic overgroup (G32 plus six rational Kummer coordinates of steps \(2,8,8,1,1,1\)). Only a map from the actual group to that overgroup is needed.

For the restricted search allow a rational binary cup defect with arbitrary coefficient on the 28 ordered pairs \(i\le j\) of the seven quadratic characters
\[
 (-1,2,\lambda^{-1},\mu,3,5,7).
\]
Also allow an independent binary correction to each of the eleven generator values (six translations and five elliptic-section lifts, in order lower unipotent, sign, first 5 diagonal, second 5 diagonal, upper unipotent). Start with the least ordinary representatives of the actual \(\beta'\) generator values, then transform to the mixed coordinates. In each of the two central coordinates this gives 39 binary variables. The twisted group law adds the selected ordered cup \(C(g,h)\); it is associative because the kernel is fixed and \(C\) is a two-cocycle. Use the same Gauss normal words as A210/A246, with the actual octic residue on each elliptic section, and append right translations to recover the entire Kummer tuple. Compare the twisted values on each defining normal-word/section edge, the translation powers, commutations and section/translation conjugations. This suffices for a section when all equations hold: any word is built by right multiplication by those generators, the conjugations move a translation into the right translation block, and the checked edges return to its unique normal form.

The exact calculation checks 163891 relations, of which 163840 are section edges. The coefficient rank is 24. In the coordinate \(A\), all the equations are consistent and elimination gives the following **literal** solution: add one in the second and third translation generators, zero in the other nine generator corrections, and use the cup
\[
\begin{split}
 C_A={}&\chi_{-1}\cup\chi_2+\chi_2\cup\chi_\lambda+
 \chi_2\cup\chi_\mu+\chi_\lambda\cup\chi_\mu\\
 &+\chi_\lambda\cup\chi_3+\chi_\lambda\cup\chi_7.
\end{split}
\]
Here \(\chi_{\lambda^{-1}}=\chi_\lambda\). The complete mask (first 11 bits generator corrections, then ordered pairs in lexicographic order) is \(\mathtt{0x16181006}\). The code checks the full reduction to \(Q_0\) at all section vertices, not only the binary kernel relations. Therefore the successful solution gives a genuine \(Q_{1A}\)-valued twisted cochain \(R\) on the overgroup with
\[
 R(gh)=R(g)+\rho(g)R(h)+32m_3 C_A(g,h).
\]
The mixed fourth-coordinate change \(32m_3\) is indeed central at this precision.

The arithmetic correction to the twisted law is explicit over \(G\). In the ordered tensor of rational quadratic characters,
\[
 C_A=\chi_{-1}\cup\chi_2+\chi_\lambda\cup\chi_\mu+
       \chi_2\cup\chi_2+\chi_2\cup\chi_{17}+\chi_{645}\cup\chi_{21}.
\]
This is the A246 tensor identity plus the two indicated terms (use \(\lambda\mu\) of squareclass 714 and \(2\lambda\) of squareclass 645). All five terms have actual norm-pair primitives, from
\[
 1^2-(-1)1^2=2,\qquad 1-\lambda=\mu,\qquad
 2^2-2=2,\qquad 5^2-2\cdot2^2=17,\qquad 27^2-645=4\cdot21.
\]
Use the target-indexed signs of the linked two square roots of \(x+y\sqrt u\) and \(x-y\sqrt u\) with product \(z\sqrt v\) when the norm is \(vz^2\), exactly as IR16/A246. All radicals are unramified outside \(S\), since the paired factors are integral away from \(S\) and their product is an S-unit. Their binary cochains have the required cup differentials by composition of the two target-indexed actions. Let \(f\) be their sum; \(df=C_A\). Consequently
\[
 B_{1A}=R+32m_3 f
\]
is an explicit **actual arithmetic** \(Q_{1A}\)-valued cocycle, with the corrected reference (289.2) retained pointwise. This is a genuine first higher mixed-coordinate lift, not just an existence conclusion from duality. It is not yet a lift to \(Q_h\); the nonzero A287 reading is at a higher precision than \(Q_{1A}\) retains.

For the companion coordinate \(C\), the exact same restricted 39-variable search has 57344 inconsistent relation rows after elimination (all in this companion, none in \(A\)). The printed formal pivot solution for that coordinate is NOT a solution of all equations. This is a negative result only on the specified octic overgroup and for the specified correction (289.2) with rational binary cup defects. It is **not** an arithmetic nonexistence theorem, which would contradict the global existence already proved in A289. It does not exclude other global corrections in the 16-dimensional affine space, more general field-dependent cups, or a different explicit primitive. Moreover, although some full lift above (289.2) exists, we have not proved that this particular \(B_{1A}\) lifts unchanged. Keep those two assertions distinct.

## Reproducibility and next task

From repository root, run `python computations/CP-A57/fine.py`, `python computations/CP-A57/correction.py`, `python computations/CP-A57/lift1.py`. All three exact scripts were executed locally with Python 3.13.5 / NumPy 2.3.5; their source blob identities match the executed files. The full local pattern and elimination outputs and the successful and unsuccessful relation counts are recorded with the checkpoint. The mathematical inputs are the pinned actual Galois image, local Tate/phase data, W[3], and standard finite Poitou–Tate/local Tate duality (as in A210/A286). This is not a reproof of those inputs, no independent field/class-group or Lean certification claimed.

1. Highest: construct the companion \(C\) bit in the actual arithmetic field (possibly change the explicit correction within A289's affine space), extend the coupled cochain to the remaining order-four precision of \(A\) retaining A287's required value, and evaluate A286.3 on the original strict-714 compact-support pairing. The global finite fine obstruction is now known to vanish, so a failed restricted construction is not a new local/global ambiguity. The two fine generators remain distinct.
2. Numerical \(d/4\bmod2\) and \(\epsilon=1+d/4\bmod2\) remain unevaluated. No new central comparison, independent degree or qualifying breakthrough alert.
3. No new concentrated weighted-tail bound beyond A284; preserve all precursor/valuation/LTE and calibration charges separately from C's original logistic pool.
