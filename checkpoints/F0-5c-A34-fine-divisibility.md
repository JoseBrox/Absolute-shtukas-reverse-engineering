# A183. Two permanent order-two factors in the primal fine group

On the Legendre fiber at 96/215 use the ordinary lattice \(T=\operatorname{Sym}^4 T_2 E(1)\), \(L=(\operatorname{Sym}^4 T_2 E)^*\), \(W=T[1/2]/T\), and \(G=G_{\mathbb Q,S}\) for \(S=\{2,3,5,7,17,43,\infty\}\). Write \(K=\ker[H^1(G,W)\to\bigoplus_v H^1(G_v,W)]\) and \(S_n\) for the corresponding strict kernel with coefficients \(T/2^n\). Let \(v_j=P_0^{4-j}P_1^j\) in the marked basis. In order, use the four quadratic classes
\[
w_{17}=v_0\chi_{17},\quad w_{15}=(v_2+v_4)\chi_{15},\quad
w_{714}=v_2\chi_{714},\quad w_{119}=v_0\chi_{119}.
\]

**Theorem.** These form a basis of \(K[2]\), and \(K[2]\cap2K=\langle w_{714},w_{119}\rangle=K[2]\cap4K\). Thus
\[
 K[4]\simeq(\mathbb Z/4)^2\oplus(\mathbb Z/2)^2,\qquad
 K[8]\simeq(\mathbb Z/8)^2\oplus(\mathbb Z/2)^2.
\]
There are exactly two cyclic factors of order two and none of order four in the cofinitely generated discrete group. The two other factors could terminate later or be divisible.

**Inputs.** [A173–175](F0-5c-A33-exact-global-modulus-sixteen.md) and [main CB77](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f9d3f3bba1fc0000b550c33fa067bb01a4386497/research/grh-comparison/56-division-field-and-primal-lifting.md) give strict representatives of order eight above \(w_{714},w_{119}\) at precisions 16 and 128 respectively. Indeed the former generates the cyclic summand of \(S_4\); the latter is \(16\gamma\) with \(\gamma\bmod2=w_{119}\). The inclusions into \(K\) are injective: the kernel in global cohomology is the boundary of \(H^0(G,W)/2^n\), and restriction to 2 on these invariant quotients is an isomorphism by CB72. A173 and A175's successive strict two-torsion spaces have bases \(w_{714},w_{15}\) at four, with \(w_{17}\) added at eight. The \(w_{119}\) direction lies outside the space at sixteen by the normalized Frobenius calculation at seventeen in CB77. [C26/AP124](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6b7cba9a155a42a00b8c985e0654f043d2689d92/research/additive-period-geometry/68-primal-lifting-and-the-fine-boundary.md) gives \(\dim K[2]=4\).

**Negative direction, including arbitrary denominators.** A half of a specified \(w\) in \(K[2]\) is represented by a global \(\alpha\in H^1(G,T/4)\). Its reduction can be arranged to equal the indicated residual representative: the possible discrepancies are the global invariant boundaries and the boundaries from \(H^0(G,W)/4\) reduce onto those from \(H^0(G,W)/2\). The three even monomials embed \(\mu_4\) equivariantly modulo four. Thus all possible representatives are covered by
\[
 \alpha=\sum_{j=0,2,4}v_j\kappa_4(d_j)+2\sum_{j=0}^4v_j\chi_{z_j}.
\]
Here \(d_j\) is the corresponding product of the displayed radicands in the chosen mask and the \(z_j\) range over all seven-dimensional \(S\)-unit squareclasses. This uses the exact coefficient sequence, not a restriction to named global extensions.

A locally fine class in \(T/4\) becomes principal after inclusion into \(T/64\) at the finite odd places and into \(T/8\) at two. Indeed its local class comes from \(H^0(G_v,W)/4\). The odd invariant groups have exponent dividing sixteen by the Tate inertia and Frobenius matrices of AP124, and at two the exponent is two. At infinity the mod-two correction on the positive eigensummands \(j=1,3\) must vanish on conjugation. All four leading radicands are positive and the integral real eigenbasis can be chosen lifting the marked basis.

At odd \(p\) let \(B_p\) carry marked coordinates into the toric-first Tate basis in CB77. For each of its allowed parameters \(t=\pm z_p^{\rm cusp}/16\), the two normalized evaluations of \(\kappa_4(d)\) are the residue logarithm of the unit \(d/t^{v_p(d)}\) and \(v_p(d)\), allowing independent odd orientation factors. Compute the five values after the change \(\operatorname{Sym}^4(B_p)\). Even columns modulo four depend only on the elliptic change modulo two. For both generators combine the evaluations into \(\alpha_p\). With \(D_p\) the stacked matrices of \(F-1,\tau-1\) from CB77, the necessary test is \(D_p b_p=16\alpha_p\bmod64\). Allow different orientations independently at each prime, retaining the same 35 unknown global bits throughout.

At two the change swaps the marked lines. In the actual joint radical coordinates \((g,a,b)=(\chi,\kappa_4(2),\kappa_4(5))\) use the four A146 generators \((-1,0,0),(5,1,0),(1,2,0),(1,0,1)\). The half nome has class \(2\cdot5\) modulo fourth powers: \(\lambda/(16t)\equiv1\bmod16\) by the integral modular lambda expansion, and \(3/215\equiv5\bmod16\). The sign is fixed by the marked top squareclass 10. Therefore the elliptic action modulo eight, up to scalar sign, is \(\left(\begin{smallmatrix}g&2(a+b)\\0&1\end{smallmatrix}\right)\), using compatible radicals. For \(d=(-1)^s2^m5^h\) the local quartic cocycle is \(s(g-1)/2+ma+hb\). Stack all four equations \((T(\sigma)-1)b_2=2\alpha(\sigma)\bmod8\).

The [standalone checker](../computations/A34/check_fine_four.py) eliminates the local \(b_v\)'s over the indicated residue rings with the 35 global correction bits still symbolic. A pivot of valuation \(k\) requires divisibility of its right hand side by \(2^k\); the correction bits enter multiplied by half the modulus, hence disappear from all such divisibility tests. Subtract pivot rows and apply the remaining zero-row constraints by binary Gaussian elimination. Union the allowed alternatives at each place. The only masks surviving at modulus 64 have both first bits zero, and every excluded mask already fails after the combined tests at infinity, two, three, five and seven. The two independent positive classes were established above by actual global witnesses. Replacing only the odd modulus by 16 or 32 leaves just the \(w_{714}\) line. The proof of the negative assertion requires only the modulus 64 calculation.

**Exact dichotomy at the next strict level.** For the dual residual space \(I_n=\operatorname{im}(H^1(G,L/2^n)\to H^1(G,L/2))\),
\[
\begin{array}{c|c}
\dim I_5 & S_5\\ \hline
8 & \mathbb Z/8\oplus(\mathbb Z/2)^3\\
9 & \mathbb Z/16\oplus(\mathbb Z/2)^3 .
\end{array}
\]
Indeed \(S_4\simeq\mathbb Z/8\oplus(\mathbb Z/2)^2\). The reduction image in \(S_4\) contains \(2S_4\) and by finite Poitou–Tate has index \(2^{11-\dim I_5}\); CB77 proves \(8\le\dim I_5\le9\). Its order is four or eight. Its two-torsion cannot contain an element outside the \(w_{714}\) line, because such an element includes \(w_{17}\) or \(w_{15}\) and its lift would supply a half in \(K\). Thus this image is cyclic in either case. Under the injective inclusions into \(K\), reduction agrees with doubling. Since \(\dim S_5[2]=4\) this gives both structures. Deciding between them amounts to testing whether any order-eight generator in \(S_4\) lifts strictly to 32. The proof here does not decide that question.
