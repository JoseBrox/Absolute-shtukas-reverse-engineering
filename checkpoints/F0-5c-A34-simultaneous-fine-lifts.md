# A185. Simultaneous global and local lifts of the two divisible fine residuals

Use the CB72 Legendre fiber at $\lambda=96/215$, the primal lattice $T=\operatorname{Sym}^4T_2E(1)$ and the seven places $S=\{2,3,5,7,17,43,\infty\}$. Put $W=T[1/2]/T$, and let $K_1$ be the kernel of localization on $H^1(G_{\mathbb Q,S},W)$. Let $S_n$ be the strict kernel with coefficients $T/2^n$. Use the marked primal monomials $m_j=A^{4-j}B^j$ with their common Tate frame. Write $l=1290$ and $u=25585$ for the squarefree representatives of $\lambda$ and $1-\lambda$.

**Theorem.** Two independent elements of $K_1[2]$, represented by $m_0\chi_{119}$ and $m_2\chi_{714}$, have independent fourth roots in $K_1[8]$. Both roots admit representatives in $H^1(G_{\mathbb Q,S},T/8)$ which lift globally to $T/16$. For the 714 root, twice the chosen representative is already strict modulo sixteen. For the 119 root, sixteen times its representative is strict modulo 128. No assertion about a further everywhere locally trivial lift follows from global liftability at sixteen.

In the notation of CB77 take the following two classes:
$$
 \gamma(a,b;z_0,z_2,z_4;w)=m_0\kappa_8(a)+m_4\kappa_8(b)
    +2\sum_{j=0,2,4}m_j\kappa_4(z_j)+4m_1\chi_w.
$$

| Residual in $H^1(W)$ | $(a,b)$ | $(z_0,z_2,z_4)$ | $w$ | Strict multiplier $M$ |
|---|---|---|---|---|
| $m_0\chi_{119}$ | $(119,1)$ | $(64715,1,540)$ | $1290$ | 16 |
| $m_2\chi_{714}$ | $(25585,1290)$ | $(5831,-46440,216)$ | $25585$ | 2 |

The extreme monomials are cyclotomic modulo eight and the even monomials are cyclotomic modulo four by CB77. All the radicands are $S$-units, so these formulas give global classes. The second residual equals $m_2\chi_{714}$ in $H^1(W)$ because the two integral invariant boundaries are $m_0\chi_u+m_2\chi_l$ and $m_2\chi_u+m_4\chi_l$, while $lu$ has squareclass 714. The first and second residuals are linearly independent modulo the five global invariant boundaries. Explicitly, on the full even-coordinate triple the five global boundary generators are $(-1,1,1),(1,-1,1),(1,1,-1),(u,l,1),(1,u,l)$. A relation giving the pure extreme pair $(119^i u^j,l^j)$ would require absence of the middle characters $-1,l,u$, which are independent. This eliminates the last two boundary generators. Independence of $119,u$ modulo the sign character and $l\ne1$ in the squareclass group then gives $i=j=0$.

For the global obstruction, let $h$ denote the local additive Hilbert symbol. Set $x=h(l,a)$, $y=h(u,b)$, $s=h(u,z_2)$, $t=h(l,z_2)$. AP123's three coefficient expansions give the actual obstruction of the specified representative, with no remaining choice of lift at eight:
$$
 (s+h(u,w),\ x+s+h(-1,w),\ x+y+h(l,w),\ y+t,\ t).
$$
At each of the seven places this tuple is zero in both cases. Away from $S$ it vanishes by unramifiedness. Localization detects $H^2(G_{\mathbb Q,S},T/2)$ by the CB72 squareclass kernel calculation, so the two global lifts exist.

At two one can identify the shear to the full required precision. Write $t$ for the Tate square root corresponding to top $P_0$ and bottom $P_1$. For a parameter $T_0$ of valuation one, Jacobi's theta product gives $\lambda(T_0)=\theta_2(T_0)^4/\theta_3(T_0)^4$ and
$$
 \frac{\lambda(T_0)}{16T_0}
 \equiv\frac{(1+T_0^2)^4}{(1+2T_0+2T_0^4)^4}\equiv1\pmod {32}.
$$
Indeed the numerator and denominator both reduce to $1+4T_0^2$ modulo 32. The two small Legendre cusps are $\lambda$ and $\lambda/(\lambda-1)$, corresponding to the two signs of the Tate square root by the classical $\lambda(-T_0)=\lambda(T_0)/(\lambda(T_0)-1)$ identity. The branch giving $\lambda$ has $t/2\equiv3/215\equiv21\equiv5^5\pmod{32}$. Thus its squareclass is $10$, precisely the branch specified in the CB76 marked basis. In $\mathbb Q_2^\times/(\mathbb Q_2^\times)^8$ this gives $t=2\cdot5^5$. Choose compatible roots accordingly. With $g=\chi(\sigma)\bmod16$, $a_2=\kappa_8(2)(\sigma)$ and $b_2=\kappa_8(5)(\sigma)$, the actual elliptic matrix up to scalar sign is $\left(\begin{smallmatrix}g&2(a_2+5b_2)\\0&1\end{smallmatrix}\right)\bmod16$. The CB77 basis-independence expansion permits the simple marked-to-Tate swap in every term of $\gamma$. The checker verifies $(T(\sigma)-1)v=2\gamma(\sigma)\bmod16$ on every one of the 256 tuples with $a_2\bmod2$ prescribed by $g$ acting on $\sqrt2$. Literal witnesses for the two rows are $(2,4,0,4,3)$ and $(2,3,2,2,2)$ respectively. Since the assertion holds for the entire allowed set, the size of the actual Kummer image is immaterial.

At odd places use CB77's normalized Frobenius and inertia matrices, and evaluate the extreme, even and residual summands in the marked basis at their respective precisions. The certificate checks, for each class, the 112 systems resulting from every compatible cusp sign and both odd orientation multipliers modulo eight, confirming that $M\gamma$ is a coboundary modulo $8M$. At infinity the only nonpositive radicand occurs in an even coordinate. The real eigenbasis splits, and every resulting value is in the negative eigensublattice, where multiplying by $M$ gives a coboundary. This proves both asserted strict memberships. Under $T/8\to W$ the image of $\gamma$ is therefore fine. Multiplication by four on it gives the image of its residual, proving the fourth-root statement.

Combining these positive witnesses with the two independent nondivisibility directions for $m_0\chi_{17}$ and $(m_2+m_4)\chi_{15}$, as proved in [A183](F0-5c-A34-fine-divisibility.md), determines its first three torsion layers. AP124 gives $\dim K_1[2]=4$. Nondivisibility of all three nonzero combinations of that second pair forces $\dim(2K_1[4])\le2$, and the displayed roots attain dimension two even in $4K_1[8]$. Hence $K_1[4]\simeq(\mathbb Z/4)^2\oplus(\mathbb Z/2)^2$ and $K_1[8]\simeq(\mathbb Z/8)^2\oplus(\mathbb Z/2)^2$. An order-eight root with a global unrestricted lift does not determine the divisible corank of $K_1$.

**Reproduction.** Run `python3 computations/A34/check_simultaneous_fine.py` from the branch root. The program imports the local routines from the A183 certificate and needs only the Python standard library. The theta quotient is [NIST DLMF 23.15.6](https://dlmf.nist.gov/23.15#E6); the series are [DLMF 20.2](https://dlmf.nist.gov/20.2).
