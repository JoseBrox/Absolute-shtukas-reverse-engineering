# A193. Mixed Frobenius evaluation and unbounded local orders on the CB72 fiber

Let \(E=E_{96/215}\), \(L=(\operatorname{Sym}^4 T_2 E)^*\), \(S=\{2,3,5,7,17,43,\infty\}\). Write \(F_n=H^1(G_{\mathbf Q,S},L/2^n)\), \(I_n=\operatorname{im}(F_n\to F_1)\), and \(K=H^1(G_{\mathbf Q,S},L)\) of free rank \(2\le r\le3\) ([A189](F0-5c-A34-fine-rank-bound.md)). For a class in \(F_n\), \(n\ge4\), let \((A,B,C)\) be its three binary CB79 characters, obtained by contracting its mod-eight cocycle with \(X^4,Y^4,(X+Y)^4\) and dividing by four. The possible second triple for the same residual differs by \((1,10,10)\), so the product squareclass \(D=ABC\) depends only on the residual in \(I_4\). Squareclasses below use multiplicative notation.

**Theorem.** Four explicit families of good primes detect every class of \(I_4\) outside its five-dimensional torsion residual subspace. For each such integral class, one family gives arbitrarily large orders of its unramified localizations in \(H^1(\mathbf Q_p,L)\). A specified scalar quotient of the localization has exact order \(2^{v_2(p^2-1)-1}\). For a detected class in \(F_n\), \(n\ge4\), the finite scalar quotient has exact order \(2^{\min(n,v_2(p^2-1))-1}\). Four fixed procyclic subgroups give an integral evaluation map which, after dividing by two, identifies the entire global free lattice with a direct summand of \(\mathbf Z_2^4\).

**A quadratic eigenvector.** Take any good prime \(p\equiv-1\bmod8\). Let \(g=\left(\begin{smallmatrix}a&b\\ c&d\end{smallmatrix}\right)\) be its arithmetic Frobenius in the marked basis. Then \(\det g=p\) and CB72's mod-four image gives \((b/2,-c/2,(d-a)/2)\equiv(\chi_\mu(g),\chi_\lambda(g),1)\bmod2\). In the ordinary symmetric algebra define
\[
 Q_g=uX^2+vXY+wY^2,\qquad (u,v,w)=(b/2,(d-a)/2,-c/2).
\]
Direct expansion with \(gX=aX+cY,\ gY=bX+dY\) gives \(gQ_g=pQ_g\). Thus \(Q_g^2\) is a primitive eigenvector of eigenvalue \(p^2\), giving an equivariant surjection from L on the unramified decomposition group to the inverse-eigenvalue scalar lattice.

Write \(z_j=\langle z(g),X^{4-j}Y^j\rangle\) and \(A_p,B_p,C_p\) for the quadratic Frobenius bits. We have \(z_1\equiv\chi_{d_1}(g),\ z_3\equiv\chi_{d_3}(g)\bmod2\) on the odd residual. CB79 gives \(z_0=4A_p,\ z_4=4B_p\bmod8\), and
\[
 6z_2\equiv4(C_p-A_p-B_p-z_1-z_3)\pmod8.
\]
Thus \(z_2\equiv2(C_p-A_p-B_p-z_1-z_3)\bmod4\). The five coefficients of \(Q_g^2\) are \((u^2,2uv,v^2+2uw,2vw,w^2)\). As v is odd, this gives the mixed digit
\[
 \langle z(g), Q_g^2\rangle\equiv2\big[\chi_D+
 (1+\chi_\mu)\chi_{d_1}+(1+\chi_\lambda)\chi_{d_3}\big](g)\pmod4.\tag{1}
\]
Adding an integral coboundary changes the evaluation by a multiple of \(p^{-2}-1\), which is divisible by eight. The unramified scalar coinvariants over \(\mathbf Z_2\) are \(\mathbf Z_2/(p^{-2}-1)\), and over \(\mathbf Z/2^n\) have order \(2^{\min(n,v_2(p^2-1))}\). Equation (1) gives both exact order assertions when its bit is one.

**Four independent families.** Choose seeds \(p_0=127,383,2111,863\). For each seed and each \(N\ge5\), take good primes p satisfying
\[
 p\equiv p_0\pmod{3\cdot5\cdot7\cdot17\cdot43},\qquad
 p\equiv-1\pmod{2^N}.
\]
The Chinese remainder theorem and Dirichlet's theorem give infinitely many primes in this reduced residue class. All seeds equal \(-1\bmod32\); quadratic reciprocity preserves all signed S-unit characters and \(v_2(p^2-1)\ge N+1\). Use the five torsion residuals and four A175 positive norm residuals forming a basis of \(I_4\), in CB76/79 order. The four residual pairs are \((1,-1190),(-34,1),(1,-714),(-510,1)\); their products D are respectively \(-1190,-34,-714,-510\). On torsion, (1) vanishes: the residuals come from half-integral global coboundaries, and \(v_2(p^{-2}-1)\ge3\). Directly using the five tuples gives the same answer. The seed matrix on the four norm generators is

| seed | \(\chi_\lambda\) | \(\chi_\mu\) | norm row 1 | norm row 2 | norm row 3 | norm row 4 |
|---:|---:|---:|---:|---:|---:|---:|
| 127 | 1 | 1 | 1 | 1 | 1 | 1 |
| 383 | 1 | 1 | 0 | 1 | 1 | 0 |
| 2111 | 1 | 1 | 1 | 0 | 1 | 0 |
| 863 | 1 | 0 | 1 | 0 | 0 | 0 |

The first three rows have kernel spanned by \((1,1,1,1)\), whose residual is \((15,15)\) and D is trivial. The last row detects it. The joint kernel on \(I_4\) is exactly the five-dimensional global torsion residual space.

**Integral procyclic evaluations.** For each seed choose \(\sigma_i\in G_{\mathbf Q,S}\) with cyclotomic character exactly \(-1\) and all signed S-unit quadratic characters equal to those at the seed. Such elements exist by compactness, since at every precision the closed character conditions are realized by the preceding Frobenii. Write \(g_i=\rho_E(\sigma_i)\). Now \(g_iQ_{g_i}^2=Q_{g_i}^2\) exactly. For an integral global cocycle z let
\[
 f_i(z)=\tfrac12\langle z(\sigma_i),Q_{g_i}^2\rangle.
\]
The calculation of (1) is algebraic and applies at these elements, showing integrality of \(f_i\) and the displayed residue matrix. Every rational coboundary pairs to zero because \(Q_{g_i}^2\) is fixed. The \(f_i\) induce genuine \(\mathbf Z_2\)-linear functionals on \(K/K_{\rm tors}\), given by restricting to the closures of the cyclic groups generated by \(\sigma_i\). The residual inclusion \(K/2K\hookrightarrow I_4\) and CB76/79's five independent torsion residuals imply that \((K/K_{\rm tors})/2\) injects into the quotient of \(I_4\) by these residuals. The four-row matrix proves that \((f_i)\) has mod-two rank exactly r there. An r-row minor is a unit. Thus this normalized integral evaluation is split-injective with primitive rank-r image. Every nonzero integral free class is a fixed power of two times a primitive one, so even after that fixed scaling some family has unbounded local orders. These procyclic evaluations do not identify the three prescribed dyadic geometric evaluations.

**The remaining dual fine candidate.** For a high lift with residual \((1,714)\), the CB79 triple selected by the necessary tame condition at level 32 is \((1,\mu,1)\); its product already represents D at level 16. Equation (1) detects this residual at the first three seeds. At 127, \(v_2(127^2-1)=8\), so the integral scalar localization of any compatible integral lift would have order 128. For an octic representative \(z\) of any such lift, local strictification by \(2^k\), meaning \(2^kz=(g-1)x\bmod2^{k+3}\) with integral x, requires \(k\ge v_2(p^2-1)-1\), by evaluating this congruence on \(Q_g^2\). The required multipliers across good primes are unbounded, already for this fixed octic representative.

At the places in S the whole five-character tuple \((d_1,d_3;A,B,C)=(1,714;1,\mu,1)\) agrees locally with an integral torsion boundary. Number the five global torsion boundaries \((g-1)e_j/2\) for \(j=0,\ldots,4\). Use \(j=4\) at 2 and 3, \(j=3\) at 5 and 43, \(j=2\) at 7 and 17, and zero at infinity. Equality follows by the valuation and residue squareclass tests on all five coordinates using the CB79 torsion formulas. The checker verifies each equality. Thus these five characters provide no exclusion of high fine division from tests at S alone. Moreover at a good prime all unramified classes become zero in \(H^1(\mathbf Q_p,L[1/2]/L)\): all Frobenius eigenvalues on the rational representation have complex absolute value \(p^{-2}\) by the Weil bound for the elliptic curve, so \(g-1\) is invertible over \(\mathbf Q_2\) and surjective on the discrete quotient. The unbounded good-prime orders measure failure of a *uniform* strictification across good primes. The discrete fine group permits a different trivializer at each place, so further high divisibility of this candidate remains open.

**Verification.** Run `python3 computations/A34/check_frobenius_orders.py`. The standard-library checker verifies the seven full local shadow equalities, the four seed rows and the kernel, and 8,192 exact finite comparisons of the mixed digit with its fourth-power character formula. The identity \(gQ_g=pQ_g\) and congruence (1) above supply the general proof.

**Integral localization.** The inverse image of the bounded-order part of the product of the unramified local groups on these four families is exactly the global torsion. Localization into that product is injective even on global torsion: a nonzero such class is represented by the boundary of a nonintegral rational vector. At each good prime Frobenius minus one is rationally invertible, so its value there cannot equal the boundary of any integral vector.
