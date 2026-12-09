# A184. The modulus-32 marked digit and two good Frobenius tests

Use the weight-four fiber $E_{96/215}$, $L=(\operatorname{Sym}^4T_2E)^*$, $F_n=H^1(G_{\mathbf Q,S},L/2^n)$, $I_n=\operatorname{im}(F_n\to F_1)$ and $K=H^1(G_{\mathbf Q,S},L)$. For the odd residual $e_1\chi_{d_1}+e_3\chi_{d_3}$ write $v_p(d_i)$ for the valuation parity. The marks are the actual normalized $\eta,H',Z'$ of [CB76](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f9d3f3bba1fc0000b550c33fa067bb01a4386497/research/grh-comparison/55-actual-marked-evaluation-at-two.md).

**Theorem.** For every $n\ge5$, the evaluations of any class in $F_n$ at two, in the order $\eta,H',Z'$ and reduced modulo eight, are
$$
 4(u,u,v),\qquad u=v_7(d_1)+v_{17}(d_1),\qquad
 v=v_2(d_1d_3)+v_3(d_1d_3)\quad\text{in }\mathbf F_2.
$$
This computes the actual digit on every surviving residual at modulus $32$ and above. On the ambient $I_4$ the displayed linear extension has rank two and kernel dimension seven.

**Tame selection.** For any $y\in F_4$, contract its mod-eight cocycle with the untwisted invariant fourth powers of lifts of $P_0,P_1,P_0+P_1$. These contractions are divisible by four; dividing by four gives global quadratic characters $(A,B,C)$. For each given residual in $I_4$ the complete set of triples is a pair differing by $(1,10,10)$ in multiplicative squareclass notation, by [CB79](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f9d3f3bba1fc0000b550c33fa067bb01a4386497/research/grh-comparison/60-global-fourth-power-characters.md).

At five the actual toric vector $b$ reduces to $P_0+P_1$ (CB76). Contraction with the toric line gives an equivariant quotient $L/32\to\mathbf Z/32(-4)$, since the elliptic quadratic splitting twist disappears in the fourth power. For a local cocycle into this quotient let $x$ be its value on a generator of the pro-two tame inertia quotient. Wild inertia has zero image; inertia acts trivially on the quotient. Arithmetic Frobenius acts by $5^{-4}$ and conjugates tame inertia by its fifth power. Hence $(5^5-1)x=0$ modulo 32. Since $v_2(5^5-1)=2$, $x$ vanishes modulo eight. Any two lifts of this residual elliptic vector have the same fourth power modulo eight by expansion. Consequently, reducing the same inertia value to modulus eight gives $4v_5(C)$, which forces $v_5(C)=0$. This proof also shows independence from a coboundary on the tame quotient. The difference $(1,10,10)$ switches precisely this selection condition. Thus choosing the unique candidate with $v_5(C)=0$ defines a **linear** character map on $I_4$. On $I_n$, $n\ge5$, this map gives the three actual global characters.

**Calculation of the marked rows.** Use the [A175 positive norm representatives](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9ce77a050ea208f6a653479e05eb6aa4d7ab9682/checkpoints/F0-5c-A33-exact-global-modulus-sixteen.md). CB76 computes the digit of a candidate triple as
$$
 ((A,10)_2+(d_1,10)_2,\ (A,-1)_2+(C,-5)_2,\ (B,2)_2)
$$
in additive Hilbert symbols. The two candidate triples differ in digit by $(0,1,1)$. Applying the tame condition gives the following values on the four norm residuals.

| $d_1$ | $d_3$ | CB79 choice $(A,B,C)$ | Tame choice $(A,B,C)$ | Digit |
|---:|---:|---|---|---|
| $1$ | $-1190$ | $(1,1,-1190)$ | $(1,10,-119)$ | $(0,0,1)$ |
| $-34$ | $1$ | $(15,1,-510)$ | $(15,10,-51)$ | $(1,1,1)$ |
| $1$ | $-714$ | $(1,1,-714)$ | $(1,1,-714)$ | $(0,0,0)$ |
| $-510$ | $1$ | $(15,1,-34)$ | $(15,1,-34)$ | $(1,1,0)$ |

The five integral torsion residual pairs are $(\mu,1),(-1,1),(\lambda,\mu),(1,-1),(1,\lambda)$, where $\lambda=1290,\mu=25585$ in squareclasses. Their marks vanish integrally by local duality. Together with the four norm rows they form a basis of $I_4$ by A175. Evaluating $u,v$ on this basis proves the formula. Its rank and kernel follow from the table. The image at each of moduli $32,64,128$ therefore has dimension at least one, since [CB77](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f9d3f3bba1fc0000b550c33fa067bb01a4386497/research/grh-comparison/56-division-field-and-primal-lifting.md) gives $\dim I_n\ge8$ there. The table computes the canonical extension on $I_4$ without assuming all four norm residuals lift to modulus 32.

**Integral marked lattice.** For every integral global dual class the evaluations on $\eta,H',Z'$ belong to $4\mathbf Z_2$, and the evaluation on $H'-\eta$ belongs to $8\mathbf Z_2$. Therefore every two-by-two minor of the $\eta,H'$ rows belongs to $2^5\mathbf Z_2$, and every normalized three-by-three determinant belongs to $2^7\mathbf Z_2$. Restoring the original scales adds four to the latter exponent, giving $2^{11}$ divisibility. These are lower bounds on the orders. If the integral free rank $r$ is four then $K/2$ fills $I_4$; the two functionals $\eta/4,Z'/4$ are independent modulo two, and so their combined integral evaluation map surjects onto $\mathbf Z_2^2$. There is then an integral class with $\eta=0$ and $Z'=4$ exactly, on which $H'\in8\mathbf Z_2$. This last argument leaves open an integral nonzero $Z'$ subject to *both* prescribed exact zeros.

**Unconditional detection by two explicit good primes.** The canonical global triple map on $I_4$ has rank five. Indeed CB79's six-dimensional image is cut by the one independent condition $v_5(C)=0$, and both members of each line occur before this condition. Thus its kernel has dimension four. Integral torsion maps onto the two-dimensional span of $(\lambda,1,-714)$ and $(1,\mu,-714)$ by the CB79 torsion formula. Reducing $K$ injects $K/2$ into $I_4$ with dimension $5+r$, where $2\le r\le4$ by CB76. The integral character image has dimension at least $1+r$, and its image modulo the entire torsion character image has dimension **at least $r-1\ge1$**. In particular a genuine integral free class is detected at precision eight by the global fourth-power characters. The same count locally at two gives lower bound $\max(0,r-2)$ modulo torsion there: the canonical image at two has dimension four, with the single globally nonzero locally invisible triple $(1,\mu,1)$, and the two torsion-image dimensions survive at two.

In fact the two unramified Frobenii $11,29$ detect the **whole** canonical triple image. Write $X_p$ for the Frobenius bit of a quadratic character $X$ at $p$. A basis of the five-dimensional global image consists of the two torsion triples above and the first three tame norm triples of the table. The following entries are elementary Legendre symbols.

| $(A,B,C)$ | $(A_{11},B_{11},C_{11})$ | $(A_{29},B_{29},C_{29})$ |
|---|---|---|
| $(1290,1,-714)$ | $(0,0,0)$ | $(1,0,1)$ |
| $(1,25585,-714)$ | $(0,1,0)$ | $(0,0,1)$ |
| $(1,10,-119)$ | $(0,1,1)$ | $(0,1,1)$ |
| $(15,10,-51)$ | $(0,1,0)$ | $(1,1,0)$ |
| $(1,1,-714)$ | $(0,0,0)$ | $(0,0,1)$ |

The five rows are independent. In these coordinates the three bits
$$
     C_{11},\qquad B_{29},\qquad B_{11}+A_{29}+C_{29}
$$
vanish simultaneously exactly on the torsion-character image. Thus these three explicit tests have rank at least $r-1$ on integral global duals modulo torsion. This proves an unconditional finite-prime detection of compatible global integral classes. It establishes no corresponding lower bound for $Z'$ after imposing both dyadic zeros.

The accompanying Python checker uses the dyadic Hilbert formula, both marked Tate frames, all 512 ambient residuals, the tame relation modulo 32 and both good-prime Legendre tables. It needs only the Python standard library.

**Reproduction.** Run `python3 computations/A34/check_canonical_marked_digit.py` from the branch root.
