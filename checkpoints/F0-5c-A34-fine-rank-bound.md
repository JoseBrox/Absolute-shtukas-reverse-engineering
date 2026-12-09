# A189. An order-eight fine factor and a rational rank bound

In the notation of the [A185](F0-5c-A34-simultaneous-fine-lifts.md), put $c=m_0\chi_{119}\in K_1[2]$. Then
$$
                    c\in 4K_1[8]\setminus 8K_1[16].
$$
Together with the two elementary fine factors and the independent fourth root of $m_2\chi_{714}$, this proves that the reduced group has an exact-order-eight cyclic factor and that $\operatorname{corank}_{\mathbb Z_2}K_1\le1$. In particular CB63's dual rank formula gives
$$
        2\le\operatorname{rk}_{\mathbb Z_2}H^1(G_{\mathbb Q,S},L)\le3.
$$
The calculation below uses only the places $2,3,5$ for the obstruction. The positive fourth root is the global octic Kummer class in the [A185](F0-5c-A34-simultaneous-fine-lifts.md).

## Global source and its full indeterminacy

Write $l=1290$, $d=-119$, $K=\mathbb Q(\sqrt l)$ and $\alpha=71+2\sqrt l$. The norm of $\alpha$ is $d$. Over $K$ the untwisted $m_0$ is fixed modulo sixteen by the CB72 elliptic derivative and the fourth-power expansion. Hence
$$
         b=\operatorname{cor}_{K/\mathbb Q}\big(m_0\kappa_{16}(\alpha)\big)
                \in H^1(G_{\mathbb Q,S},T/16)
$$
is defined; the integral unit $\alpha$ is supported over $S$. Its reduction is $m_0\chi_d$, equal in $H^1(W)$ to $c$ by the global invariant boundary $m_0\chi_{-1}$. If $c$ has an eightfold division in $K_1[16]$, the coefficient sequence $0\to T/16\to W\xrightarrow{16}W\to0$ gives a global representative. Its mod-two reduction may be arranged to equal $m_0\chi_d$ by adding an integral invariant boundary, since the kernel in $H^1(T/2)$ is $H^0(W)/2$ and $H^0(G,T[1/2])=0$. Thus every such representative is $b+2P_3$, up to an integral torsion class, with $P_n=H^1(G_{\mathbb Q,S},T/2^n)$.

AP123 gives $J_3=\operatorname{im}(P_3\to P_1)$: the extremes are unrestricted and the four independent middle residuals are $-1,l,1-\lambda,15$. The first three middle directions are reductions of integral torsion after adding extremes, and integral torsion is locally zero in $H^1(W)$. For the last direction take AP123's specified $c_8$, with its two quadratic sign cochains. Subtracting these and the extreme Kummers leaves $2P_2$ in $P_3$. The image of $P_2$ consists residually of all even columns, with quartic Kummer lifts. What remains comes from $2P_1$. Consequently the entire relevant freedom in $b+2P_3$ consists of
$$
 2\sum_{j=0,4}m_j\kappa_8(z_j)
 +4\sum_{j=0,2,4}m_j\kappa_4(y_j)
 +8\sum_{j=0}^4m_j\chi_{w_j}
 +2e c_8,\qquad e\in\{0,1\},
$$
where all radicands range over the global $S$-unit group. Different lifts of global torsion give the same criterion after allowing the remaining corrections.

## The middle correction cannot be locally fine at two

Let $M=\mathbb Q_2(\mu_{2^\infty},2^{1/2^\infty},5^{1/2^\infty})$ and $K'=\mathbb Q_2(\sqrt{15})=\mathbb Q_2(i)$. All rational Kummers in the display and the symmetric-power Tate action factor through $M$; the square root of the local Tate parameter is a product of an integral power of 2, a sign and a 2-adic power of 5. Each finite-level Kummer therefore factors through $M$. The class $b$ does as well by the local formula below. A146's actual radical image gives three topological generators for $\operatorname{Gal}(M/K')$, namely $(5,1,0),(1,2,0),(1,0,1)$, in coordinates $(\chi,\kappa(2),\kappa(5))$. Indeed the first generates the cyclotomic projection $1+4\mathbb Z_2$ and the other two generate its exact kernel. Thus $M$ contains at most three independent quadratic extensions of $K'$.

The squareclasses $i,5,1+i$ in $K'$ give three such extensions. For the third, $(1+i)^2=2i$, so a fourth root of 2 times a suitable root of unity supplies a square root of $1+i$. The odd normalized valuation of $1+i$ gives independence from the other two. The squareclass of $i$ equals that of 2, and $2,5,10$ remain nonsquares in $K'$ since none has squareclass $1$ or $-1$ over $\mathbb Q_2$. Their norms, together with the norm of $1+i$, span only $\langle 2\rangle$ in the rational squareclass group. But $45+7\sqrt{15}$ has norm $1290$ of dyadic squareclass $10$. Therefore $\sqrt{45+7\sqrt{15}}\notin M$.

On an automorphism fixing $M$ that moves this square root, AP123's second sign cochain is nonzero. Its contribution to $2c_8$ is $8(m_3+m_4)$; the only other possible nonzero sign term lies on $8(m_0+m_1)$, so cannot cancel it. The coefficient action is trivial there, hence every principal coboundary is zero there, including after passage to $W$. This excludes $e=1$.

## The norm cochain and the three local systems

Put $v=m_1+m_2$, and use $\kappa_n$ with coefficient order $n$. The two vectors attached to $\alpha$ and $\alpha'$ in the trace are $m_0$ and $m_0+8v$ modulo sixteen, by the fourth-power expansion. At each of $2,3,5$ the norm $d$ is a square. Choose roots of $\alpha,\alpha'$ of order sixteen whose product is a chosen root of $d$, and let $r$ be the product of their eighth powers, so $r^2=d$. The two square roots of $\alpha,\alpha'$ are permuted up to a common sign: their product $r$ is rational locally. Hence the quadratic sign on either root is the quadratic character of their sum, whose square is $2(71+r)$. The local corestriction cocycle is consequently represented by
$$
          m_0\kappa_{16}(d)+8v\chi_{2(71+r)}.
$$
Changing the sign of $r$ changes the correcting radicand by squareclass $l$, since $4(71+r)(71-r)=16l$. Both choices are tested. This also accommodates changes of the chosen scalar Kummer representative at $d$: the extra term on multiplying a scalar coboundary by $m_0$ has character $\chi_l$. Changing an elliptic basis lift by identity modulo two alters the coefficient $m_0$ modulo sixteen by $8v$ at most, and $\chi_d=0$ locally. The remaining monomials have the CB77 basis-independence at their stated precisions. These facts allow the marked-to-Tate matrices of CB77 without assuming any global alignment of local roots.

At two the theta formula used in the [A185](F0-5c-A34-simultaneous-fine-lifts.md), now modulo 128 for the parameter, gives $t\equiv106\bmod128$, or $t/2\equiv5^5\bmod64$. To verify the truncation, substitute $t$ of valuation one in $t(1+t^2+t^6)^4/(1+2t+2t^4)^4$ modulo 128; every omitted theta term vanishes. The only possible such $t$ satisfies $106\equiv t\bmod128$. For one choice of $r$ we have $r\equiv29\bmod32$, hence $2(71+r)$ is in the squareclass of 2. At 3 and 5 the checker computes each quadratic radicand by a square root modulo $p^3$, with precision verified by valuation. The Kummer values use CB77's normalized Frobenius and inertia; each compatible cusp sign and each odd orientation multiplier modulo sixteen are allowed independently.

For $f$ the norm source plus the free corrections with $e=0$, a necessary condition for local triviality in $H^1(W)$ is the existence of integer columns $x_p$ for the systems
$$
 (T(g)-1)x_2=2f(g)\bmod32,\qquad
 (T(g)-1)x_p=16f(g)\bmod256\quad(p=3,5).
$$
Indeed local $H^0(W)$ has exponent two at two by CB72 and exponent dividing sixteen at both tame places by the CB73/A173 Tate invariant enumeration. For a fine class the $T/16$ representative belongs to the boundary from $H^0(W)/16$. These equations are the corresponding necessary principal-coboundary tests on A146's four generators and the two tame generators. Conversely necessity alone suffices here.

The global variables are the exponents of $-1,2,3,5,7,17,43$ in each free radicand, a common list of 70 columns shared by the three places. Multiply the dyadic equations by eight to use the common modulus 256. Eliminate only the five local columns from each block. This yields respectively two, two and four distinct local augmented systems after normalizing rows by odd scalars. All sixteen combinations over the three places are inconsistent. The elimination retains the multiple $(256/d)$ of a pivot row with a nonunit pivot $d$, so it loses no divisibility condition. The final inconsistency tests use CB77's separate diagonalization algorithm. Thus $c\notin8K_1[16]$.

The group $K_1$ is cofinitely generated. The dimensions of $2^{j-1}K_1[2^j]$ count cyclic factors of length at least $j$, including its divisible factors. With the two independent nondivisible residuals and the positive fourth roots, that dimension is two for $j=2,3$. The exclusion of $c$ drops it to at most one for $j=4$. Hence at least one summand has exact order eight and at most one divisible summand survives. This does not decide the remaining order-sixteen direction or exhibit a compatible integral class on the prescribed marking.

**Reproduction.** Run `python3 computations/A34/check_fine_rank_bound.py` from the branch root. Inputs used are the published A146 radical image, the CB72–77 Tate and degree-zero calculations, and AP123's global primal lifting classification. The elementary factors used in the rank conclusion are the independent nondivisibility directions from [A183](F0-5c-A34-fine-divisibility.md).
