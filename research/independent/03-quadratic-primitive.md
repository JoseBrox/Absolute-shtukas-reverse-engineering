# IR2c — An explicit primitive over the quadratic field

BN-05, F0.5c-A. Keep $K=\mathbb Q(r)$, $r^2=\lambda=96/215$, $H=G_{K,S_K}$, $u=-r$, $z=1-r$ and $\mu=119/215$. Use the marked roots in IR2a–b. Set $\nu=2^6\cdot5^4/u$ and let $\{a,b\}=\kappa_8(a)\smile\kappa_8(b)$ as a cochain, so its value is $\kappa_8(a)(g)\chi(g)\kappa_8(b)(h)\bmod8$, with $\chi$ the cyclotomic character. The coefficient module for the cup is trivial modulo eight since $\chi(g)^2\equiv1\pmod8$. This note constructs a scalar cochain $F$ with values in the trivial module $\mathbb Z/32$ and

$$
dF=-c,\qquad c=4\bigl(\{\mu z^4,\nu\}+4\{u,42\}+4\{z,2z\}\bigr).
$$

The outer $4$ is the coefficient inclusion from $\mathbb Z/8$ to $\mathbb Z/32$. The local evaluation of this primitive is a further step in the $d/2$ calculation. [IR2a–b](02-quadratic-transfer.md)

## The tensor identity

Use the ordered list $(v_0,\ldots,v_8)=(-1,2,3,5,7,17,43,u,z)$ with formal vectors $E_i$. Eliminate $43$ by $43=2^5\cdot3/(5u^2)$. In particular $\mu=u^2\cdot7\cdot17/(2^5\cdot3)$. Extend from the chosen eighth roots multiplicatively to the listed monomials. Choose the root of $-1$ to be $\zeta_{16}$, with $\zeta_{16}^2=\zeta_8$ in the marked orientation. Choose $u^{1/8}=(\zeta_{16}\Lambda_{16})^{-1}$ with $\Lambda_{16}^2=\Lambda_8$ and $\Lambda_{16}^8=r^{-1}$, and choose $z^{1/8}$ with fourth power $i f_1(A_8)$. Define the root of $17$ by the requirement that the displayed product for $\mu$ has root $M_8$. This gives the pointwise Kummer cocycles of the target tensor with their specified roots. [IR2a–b](02-quadratic-transfer.md) · [A43](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/36349a876d18607f906ea2a5fc79bfbfb010cde9/checkpoints/CP-A43-exact-prescribed-boundary-zero.md)

For $a$ and $1-a$ with vectors $A,B$, write

$$
\begin{aligned}
X(i,j)&=E_i\otimes E_j+E_j\otimes E_i, & M(i)&=E_i\otimes(E_0+4E_1),\\
S(a)&=A\otimes B, & I(a)&=(-A)\otimes(E_0+B-A),\\
J(a)&=(-B)\otimes(E_0+A-B).
\end{aligned}
$$

Thus $I(a)$ and $J(a)$ are the Steinberg tensors for $a^{-1}$ and $(1-a)^{-1}$. For $a=u$ use $1-u=\mu/z$ and for $a=r$ use $r=-u$ and $1-r=z$.

The 31 weighted terms below sum to the tensor for $\{\mu z^4,\nu\}+4\{u,42\}+4\{z,2z\}$ over $\mathbb Z/8$. The equality holds in the full matrix of ordered pairs with the formal $E_0$ coordinate retained, so the chosen Kummer root of $-1$ is carried through the pointwise identity.

| $(i,j)$ | Coefficient of $X(i,j)$ | $(i,j)$ | Coefficient of $X(i,j)$ |
| --- | ---: | --- | ---: |
| $(2,1)$ | 6 | $(5,3)$ | 6 |
| $(3,1)$ | 6 | $(7,1)$ | 1 |
| $(4,1)$ | 6 | $(7,2)$ | 5 |
| $(4,2)$ | 4 | $(7,4)$ | 7 |
| $(4,3)$ | 6 | $(7,5)$ | 7 |
| $(5,1)$ | 2 | $(8,0)$ | 7 |

| $i$ | 2 | 7 | 8 |
| --- | ---: | ---: | ---: |
| Coefficient of $M(i)$ | 4 | 4 | 1 |

| $a$ | $S(a)$ | $I(a)$ | $J(a)$ |
| --- | ---: | ---: | ---: |
| $u$ | 5 | 4 | 0 |
| $r$ | 1 | 0 | 4 |
| $1/2$ | 2 | 0 | 0 |
| $1/3$ | 6 | 4 | 0 |
| $1/5$ | 6 | 0 | 0 |
| $2/5$ | 2 | 0 | 0 |
| $1/7$ | 4 | 0 | 0 |
| $2/7$ | 2 | 0 | 0 |
| $3/7$ | 2 | 0 | 0 |
| $2/17$ | 2 | 0 | 0 |
| $5/17$ | 6 | 0 | 0 |
| $3/43$ | 2 | 0 | 0 |
| $8/43$ | 2 | 0 | 0 |

## Cochain formulas

Use $df(g,h)=f(h)-f(gh)+f(g)$ for the scalar cochains. For $X(i,j)$, the pointwise product $\kappa_8(v_i)\kappa_8(v_j)$ has differential $-\{v_i,v_j\}-\{v_j,v_i\}$ by the Kummer law and $\chi(g)^2\equiv1\pmod8$. Use four times that product in $F$. This agrees with the swap convention of CB106 at order two, where the minus sign equals the plus sign. [CB106](../grh-comparison/104-explicit-steinberg-primitives-for-massey-correction.md)

For $M(i)$, choose the sixteenth root with square the chosen eighth root of $v_i$. Use $F_{M(i)}(g)=2\chi(g)^{-1}\kappa_{16}(v_i)(g)\bmod32$. The differential is

$$
2\chi(g)^{-1}\bigl(1-\chi(h)^{-1}\bigr)\kappa_{16}(v_i)(g).
$$

Since $\chi(g)^{-1}\equiv\chi(g)\pmod8$ and $1-\chi(h)^{-1}$ is even, the first inverse can be replaced by $\chi(g)$ in the scalar coefficient modulo 32. The identity $\chi(h)^2\equiv1+8\chi_2(h)\pmod{16}$ then gives $-4\chi(g)((\chi(h)-1)/2+4\chi_2(h))$ for that coefficient. Here $\kappa_8(-1)(h)=(\chi(h)-1)/2\bmod8$ and $\kappa_8(2)(h)\equiv\chi_2(h)\pmod2$, where $\chi_2$ is the quadratic character of $2$. Consequently $dF_{M(i)}=-4(\{v_i,-1\}+4\{v_i,2\})$.

For each Steinberg term, take its actual first argument $a$ and put $b=1-a$. Write $A_8'=a^{1/8}$ and take $h_j^8=1-\zeta_8^j A_8'$ for $j\in\mathbb Z/8$. Impose $\prod_j h_j=b^{1/8}$, possible by adjusting one root by an eighth root of unity. Define $t_j(g)$ by

$$
g h_j=\zeta_8^{t_j(g)}h_{\chi(g)j+\kappa_8(a)(g)}.
$$

The product gives $\sum_j t_j(g)=\kappa_8(b)(g)$. Composition gives $t_j(gh)=\chi(g)t_j(h)+t_{\chi(h)j+\kappa_8(a)(h)}(g)$. In the second term use $j=\chi(h)^{-1}(\ell-\kappa_8(a)(h))$ in the sum weighted by $j$. Together with $\chi(g)^2\equiv1\pmod8$, this shows that $\sigma(g)=\chi(g)\sum_j j t_j(g)$ satisfies

$$
\sigma(gh)=\sigma(g)+\sigma(h)-\chi(g)\kappa_8(b)(g)\kappa_8(a)(h).
$$

Thus $d\sigma=\{b,a\}$ and $d(\sigma+\kappa_8(a)\kappa_8(b))=-\{a,b\}$. This is the ordered cochain identity used in the construction. At every place outside $S_K$, the roots are of units in odd residue characteristic. In particular each factor $1-\zeta_8^j A_8'$ is integral there and their product is the unit $b$. Each factor is therefore a unit, so adjoining all indicated roots preserves unramifiedness outside $S_K$. The formula uses the same product-root principle as the binary norm-pair primitive in CB106/CB107. [CB106](../grh-comparison/104-explicit-steinberg-primitives-for-massey-correction.md) · [CB107](../grh-comparison/106-prescribed-boundary-independent-replay.md)

Use $4(\sigma+\kappa_8(a)\kappa_8(b))$ for each Steinberg entry of $F$. Summing these, the included swap primitives and the $F_{M(i)}$ with the table coefficients proves $dF=-c$ pointwise on $H$. Any two global choices of the auxiliary roots with the same prescribed Kummer representatives give primitives whose difference is a global scalar character. A local Artin evaluation uses compatible embeddings of one such global choice.

From the repository root, `python3 computations/CP-IR02/check_primitive.py` checks all 81 tensor entries and the finite identities for the action, the $M(i)$ congruence and the Steinberg relabelling. The Python 3.12.14 standard-library run passed. [Verifier](../../computations/CP-IR02/check_primitive.py)
