# CP-049: absolute integral lifting and actual marked degree-one endpoints

Scope: D/main; refinements of A96, GT21–23, and the actual marked model of C10/AP40 and A19/A98. These statements do not identify the full higher geometric elliptic polylogarithm lattice. All uses of higher evaluated AP38 coordinates retain the explicit AP47 dependency.

## GT24. A sharper absolute lifting estimate

**Normalization corrected in CP-062 (A172).** For $s\ge1$ put $b_s=\lfloor s/(p-1)\rfloor$ and $K_p(s)=b_s+v_p(b_s!)$. With $\tau=\log[\epsilon]$, the normalized integral kernel generator is $\tau^{\{s\}}=\tau^s/(p^{b_s}b_s!)$. Thus $\mathbb Q_p\cap\tau^{-s}A_{\rm cris}=p^{-K_p(s)}\mathbb Z_p$. A rational multiple of $\tau^s$ in $A_{\rm cris}$ lies in its $s$th filtration by saturation, and Frobenius acts on it by $p^s$. The exact absolute kernel gives the equality. The earlier floor-only kernel estimate fails for $s\ge p(p-1)$. [A172 proof and source locations](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/934a173aaa329cc77f01643fbdf5803fa9032158/checkpoints/F0-5c-A33-absolute-period-kernel.md) · [Colmez–Nizioł, §2.4.3](https://webusers.imj-prg.fr/~pierre.colmez/logvanishing3.pdf).

Retain the actual Kummer representation T_q=Sym^k H_q(1) and the zero-projected-valuation rational H^1 parametrization by its k+1 Hodge-adapted coordinates. These are the absolute Kummer-representation exponential coordinates, not a formula for the relative Eisenstein primitive. In the proof of A96, the integral vectors in a uniform cube of these coordinates are lifted via the logarithms of [p^\flat]/p and [v^\flat]/v. Truncating their products modulo Fil^{i+1} and expressing them in divided powers clears at most p^i in monomial i. Correct a p^{i+1}-multiple of that representative by an element of Fil^{i+1} using the absolute p^{i+1}-surjectivity. This gives a Frobenius eigenlift after a factor p^{2i+1}, just as in A96. Using a common multiplier p^{2k+1}, the resulting cochain is in T_q\otimes\tau^{-(k+1)}A_cris, and its cocycle is rational. The preceding kernel calculation therefore proves
$$
 p^{C^-_{p,k}}\mathbb Z_p^{k+1}\ \subseteq\ \Lambda_{q,0},
 \qquad C^-_{p,k}=2k+1+K_p(k+1)
$$
in the same absolute Hodge-adapted coordinates. Here and below a lattice is written in its indicated rational parameter space. Equivalently, clear the stated power to lift a vector to actual integral local cohomology. The binomial change to the eigenframe is integral with integral inverse and gives the cube assertion in that frame too.

A172’s sharper all-prime cube exponent is $k+1+\lfloor k/p\rfloor+K_p(k+1)$ under its named absolute comparison inputs. It recovers the *original numerical cube* $2k+1+\lfloor(k+1)/(p-1)\rfloor$ at every odd prime, since $\lfloor k/p\rfloor+v_p(b_{k+1}!)\le k$. Indeed $p\ge3$ bounds the two terms by $k/3$ and $(k+1)/4$. At two use the corrected A172 exponent. At $p>k+2$ CB69 gives the sharper optimal uniform exponent $k+1$. The factorial correction is $O(k)$ per dyadic kernel exponent. Local moment specialization remains a separate input.

## GT25. Match actual marked degree-one and tensor-generated lattices over the good-reduction field

Let L=Q_2(E[3]) at potentially good reduction, as in GT21–23 and AP40; its ramification index divides 24. Write B=O_L, and take the smooth proper good model \mathcal E/B of the elliptic curve. The marked generic curve has punctures O,T_1,T_2,T_3, where the three T_i are nonzero two-torsion. AP40 constructs the equivariant semistable separated marked model X of this curve, and an actual degree-one logarithmic de Rham lattice H with the pure lattice F=H^1_dR(\mathcal E/B) and residue quotient B^3 (in the fixed twist convention).

Use the actual rational splitting given by the three functions f_i with divisor 2(T_i-O): the residue basis lifts are one half of the corresponding logarithmic classes dlog f_i. This splitting is defined on the marked curve, equivariantly; it is not chosen by optimizing a norm. Denote the direct sum of pure and residue lattices in this splitting by H_0. AP40 proves
\[
 2H_0\subseteq H\subseteq\tfrac12 H_0.
\]
Similarly put T=H^1_et((E-\{O,T_1,T_2,T_3\})_{\bar L},Z_2)(1), with its actual rational split residue lifts given by one half of the Kummer classes of f_i. If T_0 is the pure plus trivial-residue split lattice in the same rational representation, AP40's integral residue sequence gives
\[
 2T_0\subseteq T\subseteq\tfrac12 T_0 .
\]
For clarity, the étale comparison with twist (1) is the corresponding de Rham Tate twist; the logarithmic forms and residue bases above identify this comparison in the fixed Tate frame. The bounds follow from the residue maps and the integral double lifts, not from an assumed integral open-curve period comparison.

Both T and T_0 are crystalline over L, because the rational splitting is the direct sum of the good elliptic pure representation and the three trivial residue representations. Bhatt–Scholze, *Prismatic F-crystals and crystalline Galois representations*, Examples 4.6 and 4.9 and Theorem 5.6 (https://people.mpim-bonn.mpg.de/scholze/PrismaticCrystals.pdf), give the F-crystal realization of crystalline lattices; for a smooth proper elliptic scheme the torsion-free degree-one cohomology realizes its actual pure étale representation. The relevant comparison with actual geometric cohomology is the **Frobenius-pullback** comparison, not equality with the raw unshifted prismatic module. Specifically use Bhatt–Scholze, *Prisms and prismatic cohomology*, Theorem 1.8(1),(3) and Theorem 6.4 (arXiv:1905.08229v4, 12 Jan 2022): base change after Frobenius pullback gives crystalline at the crystalline prism and de Rham at the de Rham endpoint. The smooth proper cohomology comparisons and the trace pairing are compatible with the dual and Tate conventions. In particular at the Breuil–Kisin prism, the pulled-back pure endpoint modulo its prism ideal is the actual geometric F in the indicated pure Tate convention (identify H^1(1) with the dual using the elliptic trace pairing). The trivial residue endpoints have their unit lattices. The Kummer rational comparison identifies the split residue lifts with their dlog classes. This uses only the proper smooth pure comparison and the rational split maps for the marked degree-one representation.

Here is the integral step without invoking a general exact integral realization of the open-curve log crystal. Apply the Z_2-linear F-crystal equivalence to the two integral maps T_0->T and T->T_0 given by multiplication by 2 in their common rational splitting; their composites are multiplication by 4. Evaluate at the pulled-back Breuil–Kisin de Rham endpoint. Their composites remain 4 on the finite free modules. They are therefore injections after identifying the rational endpoints by the split maps. Writing P for the evaluated lattice of T and P_0 for the split endpoint of T_0, we obtain
\[
 2P_0\subseteq P\subseteq\tfrac12 P_0,\qquad P_0=H_0.
\]
The identification is rationally the one just specified by the actual pure comparison and the Kummer functions. This proves an independently normalized lattice sandwich
\[
 4H\subseteq P\subseteq\tfrac14 H .
\]
The same argument applies to the actual j-fold tensor-generated lattices, with factors 4^j. For any common rational subspace use saturated intersection, and for a quotient use its image lattice, which inherit these bounds. If symmetric invariants are compared with symmetric quotients by the averaging projector, charge j!; no claim of an integral symmetrization without that factor.

For equivariant descent one may use the intersection of all Galois-conjugate pulled-back endpoint lattices inside the common rational D_dR over L (with the specified splitting comparison); if the evaluated lattice is already equivariant this does not change it. Since the geometric H is equivariant, each conjugate satisfies the same sandwich, and so does their intersection, a finite free B-lattice. Invariants in the original Q_2 space preserve the inclusion bounds. GT22 gives the uniform base extension defect for those invariants, killed by 2^4, with the corresponding tensor bound 2^{4j} if comparing tensor products of invariants with invariants of tensor products. This construction is a specified invariant comparison, not an assertion that the raw endpoint of every choice of uniformizer equals a canonical original-model log-prismatic lattice.

AP40's actual degree-one geometry and A98's tensor-generated objects thus have a common controlled integral endpoint comparison at potentially good 2. The pure and residue structures and the actual rational splitting, rather than a single norm estimate, make this possible. **Limitation:** the genuine higher logarithm/polylogarithm extension is not known to be these tensor-generated pieces or a subquotient with independently bounded denominators. No full higher extension comparison on the original marked bad model follows. In particular we have not proved the AP38/AP47 relative vertical comparison-ring identification, nor ordinary crystalline descent on the original bad model. Keep the unshifted and Frobenius-pullback endpoints distinct.

The source passages in Colmez–Nizioł and both Bhatt–Scholze papers were inspected from the original page images. AP40 and A96 are pinned inputs, not blanket independently reviewed proofs of all higher comparison claims. No global lower determinant bound or AP4 is attempted.
