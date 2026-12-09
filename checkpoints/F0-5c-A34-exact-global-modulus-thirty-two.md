# A197. A strict order-sixteen double norm and the exact modulus-32 image

Put $l=1290$, $u=25585$, $d_0=u$ and $d_4=20640=16l$. Take the global elliptic four-division frame of AP123. Thus with $r^2=\lambda$, $s^2=1-\lambda$, the global halves $A_4,B_4$ have respective $x$-coordinates $r,1+s$. Set $\sqrt l=24/r$ and $\sqrt u=215s$. The signs of the points above the specified $x$-coordinates do not change their fourth powers. A change of lifts beyond $E[4]$ has no effect on a fourth power modulo sixteen. Write $K_a=\mathbb Q(\sqrt a)$. The two algebraic integers
$$
 \alpha_0=215+4\sqrt l,\qquad \alpha_4=215+\sqrt u
$$
have norms $d_0,d_4$. The untwisted $m_0$ is invariant modulo sixteen over $K_l$ and $m_4$ over $K_u$, by the CB72 fourth-power expansion. With the primal Tate twist, define
$$
\begin{aligned}
 b&=\operatorname{cor}_{K_l/\mathbb Q}(m_0\kappa_{16}(\alpha_0))
   +\operatorname{cor}_{K_u/\mathbb Q}(m_4\kappa_{16}(\alpha_4)),\\
 z_0&=-5^3 17^2 43^7,\qquad z_4=2\cdot3^7 5^4,\qquad y_2=3^2 7^2,\\
 \beta&=b+2m_0\kappa_8(z_0)+2m_4\kappa_8(z_4)
      +4m_2\kappa_4(y_2)+8(m_1+m_3)\chi_6 .
\end{aligned}
$$
This is a global $T/16$ class. The norm and the rational radicands have support in $S$, the quadratic fields are unramified outside $S$, and the displayed coefficient maps are equivariant at their indicated precisions.

**Theorem.** $2\beta\in S_5$ has order sixteen. In particular $\dim I_5=9$ and $I_5=I_4$ for the dual coefficient $L$. The full dual residual image \(I_5\) at precision 32 is therefore the nine-dimensional A175 space at sixteen. The strict primal class \(2\beta\) itself has zero reduction modulo two. Together with the strict obstruction for the three nondivisible order-two options at $S_4$, this gives $S_5\simeq\mathbb Z/16\oplus(\mathbb Z/2)^3$. On the discrete primal fine group the results of the two accompanying notes now give
$$
 K_1[16]\simeq\mathbb Z/16\oplus\mathbb Z/8\oplus(\mathbb Z/2)^2,\qquad
       8K_1[16]=\langle m_2\chi_{714}\rangle.
$$
Thus the only possible two-torsion in the divisible part is the specified 714 line. The precise integral dual rank is either two or three.

## Local evaluation in a marked four-division frame

Let $v_0=m_1+m_2$, $v_4=m_2+m_3$. The two coefficient vectors in the $j$th trace are $m_j$ and $m_j+8v_j$. Choose sixteenth roots of $\alpha_j,\alpha_j'$ whose product is a prescribed sixteenth root of $d_j$. The sum of the two Kummer exponents is $\kappa_{16}(d_j)$. The other exponent needed is just its parity $c_j(g)$ on the root whose target under $g$ is $\alpha_j'$. Thus the trace contribution is $m_j\kappa_{16}(d_j)+8v_jc_j$ whenever the representative supplying the $m_j$ coordinate has the specified four-division mark. A local change of Kummer roots in this induced construction changes the whole cocycle by a local principal coboundary.

If $d_j$ is a local square, let $r_j$ be the eighth power of its chosen sixteenth root. The product of the square roots of $\alpha_j,\alpha_j'$ is $r_j$. They are permuted with common sign, detected by their sum whose square is $2(215+r_j)$. In this case $c_j=\chi_{2(215+r_j)}$. Changing the lift of the marked elliptic basis by identity modulo two alters $m_j\bmod16$ by $8v_j$ at most, which has zero contribution since $\chi_{d_j}=0$. If instead the quadratic coefficient field splits and its root is chosen so that the specified global fourth point is the chosen Tate fourth point up to sign, take $c_j=\chi_{\alpha_j'}$ directly. A sign change on the elliptic fourth point does not change $m_j\bmod16$. These two conventions are applied separately to the two trace summands. In particular the square root of the *scalar norm* in the first transfer is part of the choice of its Kummer representative; it need not be the marked coefficient radical of the second transfer.

For all odd places use a normalized Tate root $t$ and bottom-first Tate basis. Under the reorderings $x\mapsto x$ at 3, $x\mapsto1-x$ at 7 and 17, and $x\mapsto x/\lambda$ at 5 and 43, the three marked coordinates are $0,1,z$, corresponding to Tate parameters $t,-1,-t$. In normalized coordinates write
$$
 X(w)=\frac{x_T(w)-x_T(t)}{x_T(-1)-x_T(t)}.
$$
The Tate series gives $X(-t)=16t(1+O(t))$. Consequently $t$ is $z/16$ times a principal unit, whose compatible prime-to-$p$ roots can be chosen canonically. This fixes the cusp sign even at 5 and 17. To normalize Kummers take a primitive residue element $G$, the smallest positive primitive generator in the checker, and a primitive $16(p-1)$st root $P$ with $P^{16}=G$ after Teichmüller lift. Choose the Tate primitive sixteenth root $P^{p-1}$, normalized inertia multiplying $t^{1/16}$ by this root and Frobenius fixing $t^{1/16}$. The Kummer generator values of $d$ are $(k,n)$, with $n=v_p(d)$ and $k=\log_G\overline{d/t^n}$. Thus a normalized sixteenth root has leading term $P^k t^{n/16}$. This is a genuine simultaneous choice of bases and generators. Changing the local frame of the final common Tate twist scales every value by the same unit, which preserves the principal-coboundary test. The untwisted vectors of the individual transfers are matched as follows.

At 3, $d_0$ is a square unit; use $r_0\bmod3=G^{k_0/2}$. The toric point $B_4$ is the half with $s\equiv1\bmod3$, since $x=1+s$ is away from the node zero. Thus $\sqrt u\equiv215\bmod3$. At 7 and 17 the toric half $A_4$ has $r\equiv-1\bmod p$ because the node is at 1. This gives $\sqrt l\equiv-24\bmod p$. The other norm $d_4$ is a square unit at both places, with the corresponding $r_4\bmod p=G^{k_4/2}$. At an odd prime the two halves of the toric point in the identity component of the Tate curve are precisely the opposing primitive toric fourth points, so these conditions identify the marked fourth power. The checker Hensel lifts the indicated quadratic roots and checks sufficient precision for their local squareclasses.

At two the norm $d_0$ is a square. The representative using $2,5,-1$ has norm square root $r_0\equiv1\bmod4$: write $d_0=5^h v^{16}$ with $h$ even and $v\in1+4\mathbb Z_2$, and use $r_0=5^{h/2}v^8$. For the other source the toric fourth point is the half $B_4$ with $v_2(1+s)=1$. Indeed the Tate series at $i$ has leading term $-1/2$, the value at $-1$ has leading term $-1/4$, and $x_T(t)$ is integral. Thus $v_2(X(i))=1$, characterizing $s\equiv1\bmod4$, and $\sqrt u\equiv3\bmod4$. The resulting correction characters at two are those of 864 and $-80$ in the two sources. Use the actual Tate shear $2(a+5b)\bmod32$ from the theta computation in [A189](F0-5c-A34-fine-rank-bound.md), where $a=\kappa_{16}(2)$ and $b=\kappa_{16}(5)$.

## The ramified odd roots at 5 and 43

Here the top is $A$ and the bottom is $A+B$. In the chosen frame their marked elliptic halves $A_4,B_4$ are represented by $t^{1/2}$ and $i/t^{1/2}$ respectively, taking matching signs of the global coefficient radicals. The Tate series has $X(t^{1/2})\sim-4t^{1/2}$ and $X(i/t^{1/2})=X(t^{1/2}/i)\sim4it^{1/2}$, where $\sim$ denotes quotient a principal unit. Recall $X=x/\lambda$ and $t\sim1/(16\lambda)$. Substitution in $\sqrt l=24/r$ and $\sqrt u=215s$ gives
$$
                   \sqrt l\sim-96t^{1/2},\qquad
                   \sqrt u\sim384i t^{1/2}.
$$
This chooses the representative matching the *same* global definition for each norm orbit. Equivalently one may choose the opposite local embedding: it interchanges the two norm summands and the corresponding marked coefficient vectors together. The local frame may be chosen so the full marked four-division representatives agree up to signs; their symmetric fourth powers modulo sixteen then agree. An initial choice of local embedding cannot independently prescribe the two signs when $l$ and $u$ have dependent local squareclasses. The trace is nevertheless independent of either labeling: if the actual embedded radical is the opposite one, the corresponding $m_j$ changes by $8v_j$ modulo sixteen, and reversing the two Kummer exponents simultaneously adds $8v_j\chi_{d_j}$, exactly canceling the coefficient change. This follows also by taking the sum over the two local roots as an unlabeled orbit with the coefficient section specified by the half-point $x$-coordinate. Hence each trace can be evaluated with its plus label corresponding to the chosen Tate fourth point.

For an explicit residue calculation let $N=16(p-1)$ and use exponents to base $P$. The exponent of $i$ is $I=4(p-1)$ and the exponent of $-1$ is $J=8(p-1)$. Write $R$ for the exponent of the leading unit of the relevant coefficient radical: respectively $16\log_G(-96)$ and $16\log_G(384)+I$. For $\alpha_+=215+y\sqrt h$ with $y=4,1$ respectively, the term $215$ has higher valuation. Square roots of $\alpha_+,\alpha_-$ then have leading terms $P^A t^{1/4}$, $P^B t^{1/4}$ where
$$
 A=(16\log_G(y)+R)/2,\qquad B=8k_d-A.
$$
The product agrees with the prescribed square root of $d$. Principal-unit factors have unique square roots, so these residue exponents detect the full quadratic signs. Frobenius preserves the two labels precisely when $(p-1)R=0\bmod N$. Its negative-target sign exponent is $(p-1)B$ in that case and $pA-B$ otherwise. On inertia it is $A+I-B$. In each case divide the residue $0$ or $J$ by $J$ to obtain the bit. This computes the two ramified rows in the table.

## Literal strict witnesses

In the table the two correction rows are evaluated on $(F,\tau)$ at tame places and A146's four generators at two. The last column is in bottom-first Tate coordinates. For the compressed radicands above the program directly substitutes each vector $x_p$ in $(T(g)-1)x_p=2\beta(g)\bmod32$.

| $p$ | $c_0$ | $c_4$ | $x_p$ |
|---|---|---|---|
| 2 | 1101 | 1001 | $(2,7,0,8,0)$ |
| 3 | 11 | 01 | $(2,15,8,8,0)$ |
| 5 | 00 | 10 | $(2,1,4,6,3)$ |
| 7 | 10 | 11 | $(12,1,8,8,10)$ |
| 17 | 10 | 10 | $(0,5,0,0,0)$ |
| 43 | 00 | 00 | $(10,9,4,6,7)$ |

At the real place all four conjugate norm units $215\pm4\sqrt l,215\pm\sqrt u$ are positive. Choose their positive real sixteenth roots on both fibers, giving zero for both traces. All added odd-row quadratic terms have positive radicand. The remaining even monomials at their respective precisions are independent of elliptic lifts by identity modulo two and lie in the negative real eigenspace because of the final Tate twist. Twice their value is therefore a principal coboundary. This proves $2\beta\in S_5$.

In $H^1(W)$ the residual of $\beta$ is $m_2\chi_{714}$ modulo genuine invariant boundaries, as in [A185](F0-5c-A34-simultaneous-fine-lifts.md). It is nonzero, so $2\beta$ has exact order sixteen in $S_5$ and its image in $H^1(W)$ has exact order sixteen. Reduction maps this order-sixteen element of $S_5$ to an order-eight element in $S_4$ by coefficient inclusion injectivity on strict groups. The strict generator criterion gives $I_5=I_4$. The order-sixteen root and the exact-order-eight obstruction for 119 now give the discrete group assertions. The computation also gives the first two compatible stages $S_4\leftarrow S_5$ on this cyclic factor; its further lifting at modulus 64 remains a separate question.

**Frame cross-check.** Fix the local cyclotomic generator. At the ramified odd cusps the two target elliptic halves may be negated independently without changing their fourth powers or their x-coordinates. For any discrepancy matrix 1+2M on the marked halves these two sign changes remove both diagonal entries of M modulo two. The remaining pure off-diagonal change occurs in the CB77 mod-four Galois image with determinant one modulo four. Its lift can have any prescribed determinant congruent to one modulo four, by multiplication by a diagonal element in the full principal subgroup of level four. Thus the x-coordinate matching can also be effected by a Galois embedding fixing the chosen sixteenth root of unity. The simultaneous unlabeled trace argument above gives the same local cohomology class.

**Reproduction.** Run `python3 computations/A34/check_strict_norm32.py` and `python3 computations/A34/check_dyadic_714.py` from the branch root. The first uses the A183 Tate and Kummer routines and substitutes the six tabulated witnesses directly. The second uses an independently implemented polynomial action, uncompressed correction radicands, and a single dyadic trivializer on all 2,048 compatible tuples.
