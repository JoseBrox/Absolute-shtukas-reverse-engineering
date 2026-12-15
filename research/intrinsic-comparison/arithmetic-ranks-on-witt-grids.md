# CP101-R. Simultaneous arithmetic ranks on grids and vanishing modulo relations

15 December 2026 · Main/D · [CP-101](../../checkpoints/CP-101-witt-grids-and-seven-flags.md). [CP101-G](witt-grid-multiplicity.md) supplies the interpolation estimates. [CP100-W,N,P](finite-arithmetic-rule-and-vanishing.md) supplies the conventions and the local rank proof.

The input problems are those of Alpöge, Anonymous and Claude, pinned [project-11](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P). In particular we use [M67108](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M67108.lean#L38-L92), [M56484](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M56484.lean), [M09895](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M09895.lean#L48-L102) and [M71072](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M71072.lean#L53-L104). The graph, copies, grid and recursion are theirs. Our argument uses a sufficient condition in an auxiliary polynomial quotient and directly compares the actual finite jet ranks. It bypasses the released existence theorem for these specializations. The condition is additional. See [CP096](../../checkpoints/CP-096-released-lean-proof-foundations-audit.md) for provenance.

## 1. The row estimate for one rule

Take the entire polynomial space $V$ of normalized degree $<N$, in the actual Witt digits of all the labels. For a jet keep selected order strictly above the threshold times $N$. A degree cut is strict in the other direction. Interpret formal joins by intersection and meets by sum, writing $W_P$ for the resulting subspace. Put
$$
 d(A,P)=\dim W_P-\dim(W_A\cap W_P),\qquad
 L(A,P)=\frac{d(A,P)}{\dim V_{<3\epsilon N}} .
$$
Use $N>0$ and the actual multiplier dimension, with $\epsilon=1/E$ and $E\ge4$. The local predicates `w877795` follow from CP100-W at every positive depth. In particular these definitions do not depend on a particular rule or its parameter space.

Use the notation
$$
 \begin{aligned}
 A&=t(z,T,w), & B_f&=t(z,\{i_f\},\theta),\\
 W_K&=V_{\omega,<\gamma N}\cap
       \bigcap_f\big(W_{P_f}+W_{t(o,\{i_f\},g_f+\theta)}\big).
 \end{aligned}
$$
The label $i_f$ is shallow (depth one), $o$ is the origin and $g_f,\theta\ge0$. Use nonnegative charges $\mu_f$, in particular $g_f\log y_{z,i_f}/J$ for admissible positive numerators. Write $D_\beta$ for the coefficient of the increment monomial in Witt translation. The rows of the jet map are $(D_\beta F)(z)$ for $\beta$ of total weight below $N$ and selected weight at most $wN$. The latter includes arbitrary exponents outside $T$ subject to the ambient cutoff. Its rank on $W_K$ is $d(A,K)$.

Let $\pi$ be any algebra map out of the digit ring into a nonnegatively filtered algebra $R$, with evaluation at $z$ factoring through $\pi$. All stages and tests refer to the same fixed input and base field. Require the following.

1. $\pi$ sends the $\omega$-degree cut into the same strict degree cut of $R$.
2. For every jet row $\beta$, $\pi D_\beta W_{P_f}=0$ for every factor under consideration.
3. Put $V_f=\pi(X_{i_f})$. For every subset $S$ with $\sum_{f\in S}\mu_f>\gamma+u$, the intersection of principal ideals $(V_f^{\lceil g_f N\rceil})$ for $f\in S$ contains no nonzero element of degree $<\gamma N$. Here $u\ge0$.

**Conclusion.** The same length satisfies
$$
 \left(\sum_f\mu_f-\gamma-u\right)L(A,K)
       \le\sum_f\mu_f L(A,B_f).                                    \tag{1}
$$
In particular this implies `w903476` with zero additive slack, since the omitted charges $L(A,P_f)$ are nonnegative. When every $i_f\in T$ and $w\le\theta$, a positive coefficient on the left forces **zero image**. For this last conclusion the ideal test is needed only for the full factor list.

**Proof.** For $F\in W_K$, write $F=G_f+H_f$ as prescribed by each factor. The term $H_f$ is divisible by $X_{i_f}^{\lfloor(g_f+\theta)N\rfloor+1}$. On a row with $\beta_{i_f}\le\theta N$ the derivative of this term is divisible by $X_{i_f}^{\lceil g_fN\rceil}$, since this digit uses ordinary addition. After applying $\pi$ the $G_f$ term disappears. Also $D_\beta$ never increases $\omega$-degree by homogeneity, including at the deeper labels. Apply condition 3 to the set of factors low on this row. If their charge exceeds $\gamma+u$, the entire row vanishes on $W_K$.

Choose $d(A,K)$ independent rows on $W_K$. Each must have high factors of total charge at least $\sum\mu_f-\gamma-u$. For fixed $f$, the number of ambient rows high in $i_f$ is exactly $d(A,B_f)$. In translated coordinates they are precisely the available monomials of $W_{B_f}$ in the quotient. Sum and divide by the common multiplier dimension. This proves (1).

One may omit a factor from conditions 2 and 3 whenever $d(A,P_f)\ge d(A,K)$. Its full charge is then paid by the corresponding term on the right of `w903476`. This observation also handles a zero left coefficient or an empty list in the expected way.

## 2. How different deep centers enter

Suppose a summand of $W_{P_f}$ is the intersection of jets at a grid of small points from some integral polynomial list $\Xi$ of degree at most $e_0$, selected on $T$ at threshold $c>w$. For all rows in Section 1 the Hasse coefficient of an element of this summand has selected order $>(c-w)N$ across the grid. Substitute $\Xi$ on $T$ by the Witt map of CP101-G, leaving other labels free. For a side with direct minimum-order bound $\lambda$ and
$$
                          \lambda e_0\le c-w,                        \tag{2}
$$
the resulting polynomial is identically zero. Indeed translation on the other labels is an invertible change in the coefficient space. Each coefficient there is a polynomial on the parameter grid of degree at most $e_0 N$ with order $>(c-w)N$. For a constant graph the image vanishes directly. We can now pass to any further quotient of that parameter ring. The order bound at side two in depth two is (6) of CP101-G. At larger depth we can use (3) there. The external one-parameter transfer alone guarantees integer evaluations and need not give this identity.

### A genuine two-center instance

Use depth two $Y$, shallow $X,Z$, and $T$ all three labels. Take $k=N=100$, $E=200$, $w=\theta=0.02$, $\gamma=0.015$, $g=0.10$, $\omega_X=\omega_Y=1$, $\omega_Z=0$, all $\tau=1$. The single factor is $X$. Its $P_f$ is the formal join of the two jets at
$$
                 (X,Y,Z)=(t+1,t,0),\qquad t=0,1,\qquad c=0.80 .
$$
Thus the two deep centers are different in every characteristic. Use denominator prime $q=3$, $M=1$, $J=2l$ for a large positive integer $l$, and target parameter $b=(2^l-3^l)/3^l$. The two nonzero coordinates have denominator exponent $l$ and numerators $2^l$ and $2^l-3^l$. Use the origin and both grid points as small points with exponent zero. This satisfies [M44363](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M44363.lean#L14-L24) for every fixed $Q$ and sufficiently large $l$, since $2\log 2<1.98$, $\log 3<1.98$ and the rational coordinates have absolute value at most one. All threshold, count and depth requirements of M67108 hold.

In the universal length-two parameter ring use normalized weight one on the parameter. Send $Y$ to the tuple itself, $X$ to $(t_0+1)^p$ and $Z$ to zero. Evaluation factors by the Witt cast of $b$ using the inverse of 3, for every representative in the prescribed congruences. Equation (2) holds for every prime $p>N^3$. Every nonzero multiple of the tenth power of the displayed image of $X$ has degree at least 10, above the strict cut 1.5. We have $\mu=(\log2)/20>0.015+2/E$. Thus $d(A,K)=0$ with $u=0$ at every such prime.

The source of the map is nonzero and the sum inside $K$ matters. In fact $Z^{78}$ passes the cut and lies in neither summand. Choose the polynomial $R(X)$ of degree at most five representing the inverse of $X^{13}$ modulo $(X-1)^3(X-2)^3$. Then
$$
        Z^{78}= Z^{78}(1-X^{13}R(X)) + Z^{78}X^{13}R(X).
$$
The first term has order at least 81 at both points and the second is in the origin factor strip. Both have total degree at most 96. This witnesses cancellation inside the actual bounded spaces. It does not rely on any chosen lift of a modular change-of-center matrix.

## 3. Simultaneous application to the recursive grid

Use the structure of `w055378`, `w661823` and `w462499` of M71072. Write $\alpha$ for M09895 `w004386`, $w_i$ for the selected target jet thresholds and $\gamma_i$ for the rule cuts. Suppose $0\le w_i\le\alpha$ and $w_i$ is nonincreasing. These include the choices in [M67705](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M67705.lean#L68-L95) under its size hypotheses. The selected sets $T_i$ are nested. At stage $i$ the grid jet threshold is $2\alpha$, the factor threshold is $\alpha$ and the relation strip threshold is $\alpha$.

In the ring of the original length-$n$ parameters impose all digits of the integer relations $\rho=0$, or pass to a further quotient compatible with the target evaluation. Call the result $R$. At stage $i$ substitute the following on $T_i$.

- Use the original Witt parameters and the identical parameters for the copies with index at most $i$.
- Use zero on the relation labels and the last dummy label.
- For each shallow factor label $(j,f)$ use $\overline{u_{jf}}(t_0)^{p^{n-1}}$, the bottom polynomial to its normalized Frobenius power. This includes the factors from other stages.

Keep later copies free, with weight zero, forming a polynomial ring over $R$. This is precisely the grid substitution followed by the quotient on selected labels. At the target require a common parameter point giving the specified selected values, as in `w193424` with the relations zero modulo $p^n$. The unselected copies may be evaluated separately. Assume the parameters have weights bounded by the assigned original and copy weights, and the factor images have degree at most their assigned weight one. Thus condition 1 holds. The relation strip dies after each allowed derivative, since its selected order was strictly greater than $\alpha N$ on labels now set to zero.

**Theorem.** Suppose each stage has the grid identity of Section 2, for example by (2) with $c=2\alpha$ and $e_0$ bounding all the source degrees. Require for each stage that in $R$ no nonzero element of degree $<\gamma_i N$ be divisible by all
$$
              \overline{u_{if}}(t_0)^{p^{n-1}\lceil g_{if}N\rceil}
                     \quad\text{for active factors }f .            \tag{3}
$$
Here $g_{if}$ is the actual real rule exponent. This property persists after adjoining the free variables of weight zero by taking coefficients. Then every selected jet of every $K_i$ is zero after substitution. Consequently $L(A_i,K_i)=0$ for all $i$ with the same full polynomial length. This proves the arithmetic rule on this family, even with both tolerances zero.

Indeed the grid and the relation strip give condition 2 for the initial step. Every earlier $K_j$ is in the pre-existing sum. The induction conclusion is a polynomial identity on its free copies after each allowed derivative. A row selected at stage $i$ was also allowed at $j$, because $T_j\subset T_i$ and $w_j\ge w_i$. Specializing the additional copies preserves the identity. This proves condition 2 at stage $i$. All active factors are selected and $w_i\le\alpha$, so the proof of (1) with (3) kills every derivative in the quotient before evaluation, completing the induction. In the case of no factors condition (3) requires the strict cut in the quotient to be zero.

This is a common-prime statement whenever the hypotheses hold at one prime. Conditions (2) and (3) can hold for all sufficiently large primes at fixed data. The proof does not give the existential conclusion for arbitrary admissible $y,e$ in `w731778`. In particular the required polynomial graph through the target and the low-degree common-multiple test are substantive requirements.

## 4. Two verifiable criteria for the common-multiple test

### A. Small polynomial parametrizations, including a common denominator

One may substitute the parameters of Section 3 further by weighted polynomial parametrizations as in [CP100-P](finite-arithmetic-rule-and-vanishing.md), provided the original relations then vanish identically and the degree bounds hold. For clarity write $v_f$ for the resulting ordinary nonzero factor polynomials in $m$ parameters, with weights $\sigma_j\ge0$. If
$$
     \deg_\sigma\operatorname{lcm}_f(v_f^{\lceil g_fN\rceil})\ \ge\ \gamma N
                                                                      \tag{4}
$$
over $\mathbf Q$, then (3) follows outside a finite set of primes **independent of depth** for fixed ordinary data. As in CP100-P, test for a nonzero common multiple of weight $<\gamma N$ and ordinary degree at most the sum of the factor degrees after exponentiation. The lcm divides the product, so this finite test suffices. Preserve the ranks of the joint multiplier system and its projection and the individual degrees by good reduction. The Frobenius power of the resulting lcm divides the image in the full digit ring, with the original normalized weight. This argument uses polynomial identity on the parameter grid before reducing to the new variables.

There is an arithmetic way to certify (4). Put $s_f=\lceil g_fN\rceil$ and take $b_j=a_j/q^{e_j}$ with $\log^+|b_j|\le J/Q$ and $e_j\log q\le \sigma_jJ$. Assume $v_f$ integral of degree at most $h$ and log coefficients at most $J/Q$, $v_f(b)=y_f/q^{a'_f}$ with $y_f>0$ pairwise coprime and prime to $q$. Put
$$
 H=h\sum_f s_f,\quad D=\binom{m+H}{m},\quad R=(1+\#f)D,\quad
 C=1+(\max_f s_f)(1+\log\binom{m+h}{m}).
$$
Use maximum zero for an empty list, and $J\ge Q\ge1$. A sufficient condition is
$$
             \sum_f\mu_f>\gamma+
       \frac{H+\log D+R(C+\log R)}{NQ}.                            \tag{5}
$$
If the lcm had smaller weight, it would be a common polynomial nonzero at $b$ since the product is nonzero there. Solve the homogeneous system for it and all multipliers at the ordinary cutoff $H$, imposing the strict weight cut on the common polynomial. Its at most $R$ columns have log coefficient bound $CJ/Q$ by convolution. A kernel generator with integral coefficients and integral multipliers, log size $\le R(C+\log R)J/Q$, is nonzero at $b$ by the Cramer argument of CP100-W. Clear the common $q$-power denominator of its evaluation, of log size at most $\gamma NJ$. The resulting nonzero integer has log size at most
$$
       \gamma NJ+(H+\log D+R(C+\log R))J/Q .
$$
But it is divisible by every $y_f^{s_f}$, so its log size is at least $NJ\sum_f\mu_f$. This contradicts (5). The same proof applies to any subset required in Section 1.

### B. Quotients with regular pairs

An alternative works without a polynomial parametrization. Give the original labels positive rational weights $\sigma$. Suppose the relation polynomials are weighted homogeneous. Their Witt digit polynomials are homogeneous for the corresponding digit weights, since each monomial has the same weighted degree before taking digits. Form the graded quotient $R$ by the relation digits. Suppose the ordinary active factors are monomials up to units in the bottom parameters. Write $a_{fl}$ for their ordinary exponents. Require the bottom variables used to be non-zero-divisors in $R$ and any two distinct ones to be a regular sequence in either order. Then the minimal normalized weight of a nonzero common multiple in (3) is exactly
$$
                \sum_l\sigma_l\max_f(a_{fl}\lceil g_fN\rceil).      \tag{6}
$$
In particular comparison with $\gamma N$ is a scalar test.

Indeed divisibility by each monomial implies divisibility by the indicated largest individual powers. If $x,y$ are a regular pair, $y$ stays a non-zero-divisor modulo $x^r$ by the filtration with quotients $R/(x)$, using injectivity of multiplication by $x$. Therefore a product of powers of the other variables is a non-zero-divisor modulo this power. One can successively extract the product of all required powers. It is itself nonzero, and homogeneity gives the precise weight including cancellation of the bottom normalization against the Frobenius power. This proof does not require the quotient to be a domain.

The same calculation proves an **all-depth vanishing theorem directly for M56484 `v285448`** on such data. Use the actual integer stage exponents $g_{jf}$ in (6) in place of $\lceil g_fN\rceil$, original weights $\sigma_l\le\tau_l$, and require the answer strictly greater than $\gamma_j$ at each stage. The strict comparison here is because the null recursion uses weak cuts. Every relation digit is zero in $R$, so the bounded relation span has zero image. Each new element maps into all the required principal ideals by its bounded multiplier representations and induction. Its degree forces zero. Specialization at the given Witt tuple proves vanishing. In the case of disjoint factor supports, unit coefficients $\pm1$ and the original size bounds $\log^+|z_l|\le\sigma_l J$, the required strict inequality follows from the actual source gap $\gamma_j+1/k$ by summing the monomial log bounds. No unconstrained multiplier space is substituted into the recursion.

## 5. A family with a singular relation, and the precise failure at three powered terms

Use disjoint nonempty groups of variables and the relation
$$
          \sum_{v=1}^r c_v\prod_{l\in I_v}X_l^{e_l}=0,\qquad
          E_v=\max_{l\in I_v} e_l,                                  \tag{7}
$$
with positive integer exponents and coefficients prime to $p$, $p>\max E_v$. Choose positive weights equalizing the monomial weights. Suppose $r\ge3$ and
$$
             \sum_{v=1}^r\lceil j/E_v\rceil\ge j+2
                     \quad(1\le j\le n).                           \tag{8}
$$
Then every pair of distinct bottom variables in the length-$n$ digit quotient is regular in either order. In particular (8) holds at **every depth** if one of three groups is squarefree, or if $r\ge2+\max E_v$. It also holds for four quadratic groups. For the latter, $4\lceil j/2\rceil\ge j+2$. More generally a failure at some $j$ only limits this sufficient test.

**Proof.** Let $a$ be the total number of variables. In the $an$-dimensional affine digit space stratify each input by its Witt valuation $d_l$ (first nonzero digit, or $n$ at zero). Put
$$
              j=\min(n,\min_v\sum_{l\in I_v}e_l d_l).
$$
This stratum before imposing the equation has codimension $\sum d_l$. If $j<n$, the equation costs at least $n-j$ further dimensions. To see it, fix all variables except one in a minimizing group. Over the algebraically closed field identify a nonzero tuple with $p^{d_l}$ times a unit modulo $p^n$, with the unit known modulo $p^{n-d_l}$. Dividing the equation by $p^j$ determines the $e_l$-th power of that unit modulo $p^{n-j}$, or there is no solution. There are finitely many roots for the bottom digit, each lifting uniquely to the requested precision by the unit derivative. The remaining $j-d_l$ digits are free. This counts dimensions as well as points. The shift by $p^{d_l}$ on unit coordinates is a shift of the digits with Frobenius powers, a finite map preserving dimension onto the indicated stratum. Equivalently, on each irreducible component work over the algebraic closure of the function field of the other coordinates. The constrained digits are algebraic there and only $j-d_l$ can be transcendental. At $j=n$ there is no extra equation.

Now set two distinct bottom coordinates to zero. At $j=0$ the two zeros already give $\sum d_l\ge2$. For $j>0$, each group costs at least $\lceil j/E_v\rceil$. Hence in every stratum the total codimension is at least $n+2$. The ideal generated by the $n$ Witt digit equations and the two bottom coordinates is proper at the origin and generated by $n+2$ elements, so it has exactly that codimension there. The polynomial ring localized at the origin is Cohen–Macaulay, with its coordinate regular sequence. Apply the [regular sequence dimension criterion, Stacks 02JN](https://stacks.math.columbia.edu/tag/02JN). This proves regularity in either order, globally by positive homogeneity. Indeed a nonzero homogeneous witness to a kernel cannot disappear upon localization at the homogeneous maximal ideal, since a multiplier with nonzero constant term preserves its lowest component. We use the usual perfect-field description of Witt vectors, [Hesselholt, Theorem 2.1](https://www.math.nagoya-u.ac.jp/~larsh/papers/004/paper.pdf#page=18), as in CP100-N.

**Arithmetic example.** Take $X^2+Y^2=Z^2+W^2$ with equal weights $1/4$, $X=2^l,Y=3^l,Z=3^l,W=2^l$, $J=4l\log3$, $k=16$. Use $X,Y$ as the two factors, powers one, $\gamma=1/4$. The normalized combined log is $\log6/(4\log3)>5/16$ by $6^4>3^5$. Thus for every fixed size constant and sufficiently large $l$ the height conditions hold. The quotient proof works on the whole quadratic relation at all depths and all odd primes, also for every other point satisfying the same hypotheses. This instance only illustrates the hypotheses. The symmetry of this particular point makes it easier than the general family.

**Boundary relevant to abc.** In [M41697, lines 16–38](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M41697.lean#L16-L38), eliminate the two original Witt labels using the first two graph equations. Substitution of those tuples and its inverse projection identify the relation quotient with a three-group signed equation of type (7). When each group has an exponent at least two, at depth two choose one such variable from each and set those three bottom digits to zero. All three group monomials then vanish modulo $p^2$. Both digit equations vanish on this entire codimension-three linear subspace. Appending the first two chosen bottom variables to the two digit equations therefore gives codimension at most three instead of four. The two equations themselves have codimension two by the same stratum count without appended variables ($\sum d_l\ge j$ for $j=1,2$). Consequently the chosen pair really fails regularity in the quotient. A universal regular-pair proof breaks here. This does **not** show failure of the weighted common-multiple bound or of the much smaller bounded recursion.

## 6. CP101-C. The actual lower cutoff restores a two-group product bound

Here is a way past that last obstruction at depth two. It is important to distinguish a quotient giving a sufficient test from the relations actually allowed in the bounded problem.

Take three disjoint monomials with coefficient one, with relation $\rho=A+B-C$. Let $A,B,C$ now denote the **bottom** monomials. Assign positive rational weights $\sigma_l$ to the variables equalizing the three monomial weights at $W>0$. Use $S$ for the polynomial ring in all bottom and second digits. Write $F_0=A+B-C$ and $D$ for the two digits of the relation. In [M56484 `w783971`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M56484.lean#L79-L103) a monomial of the single relation tuple must have normalized relation weight **at least one**. Thus every permitted term belongs to
$$
             I=(F_0^p,D),\qquad \text{both generators of weight }W .
$$
In particular $F_0$ alone is not permitted. This makes the quotient $S/I$ larger than the auxiliary quotient of Section 5. We prove a stronger conclusion in this larger ring.

**Theorem.** Assume $p$ odd, $p>\max e_l$ for the branch exponents. Let $X_*,Y_*$ be bottom monomials supported respectively on the $A,B$ groups, with exponents $a_l$ satisfying
$$
                         0\le a_l\le (p-1)e_l .                    \tag{9}
$$
In $S/I$, any nonzero common multiple has normalized weight at least
$$
                    w(X_*)+w(Y_*)=\sum_l a_l\sigma_l/p .           \tag{10}
$$
For an inhomogeneous polynomial use the highest weight of its nonzero homogeneous components in the quotient. The product realizes the bound. One may combine a whole list of monomial factors in these two groups by taking the largest individual exponent on each variable. This includes lifts of ordinary powers through $e_l-1$ on each variable. The statement concerns the two groups together. It does not impose a separate degree limit on the representations in this quotient.

### Proof of the carry estimate

Take a homogeneous element $H$ with weight strictly smaller than $w(X_*)+w(Y_*)-W$. We claim
$$
         HD\in (X_*,Y_*,F_0^p)\quad\Longrightarrow\quad
         H\in (X_*,Y_*,F_0^p).                                    \tag{11}
$$
If either monomial is a unit the assertion is immediate. Otherwise the ideal on the right is $(X_*,Y_*,C^p)$, since $X_*\mid A^p$ and $Y_*\mid B^p$. It leaves the second digits free. The part of $D$ of degree zero in the second digits is the ternary carry
$$
 K(A,B,C)=\frac{A^p+B^p-C^p-(A+B-C)^p}{p}\pmod p ,
$$
where division is in the integral polynomial ring before reduction. All the other terms are linear in the second digits by the second ghost equation. It suffices to show multiplication by $K$ injective on the indicated low weights modulo the monomial ideal. Then the component of smallest second-digit degree of any surviving $H$ cannot cancel in $HD$.

Every bottom monomial factors uniquely as $M A^i B^j C^k$ where $M$ is divisible by none of $A,B,C$, since their supports are disjoint. Fix $M$ and a second-digit monomial. Multiplication by $K$ respects this decomposition. For nonempty remaining blocks the surviving exponents satisfy
$$
      0\le i<c,\quad 0\le j<d,\quad 0\le k<p,\qquad
      c=\max_{l\in I_A}\left\lceil\frac{a_l-\deg_l M}{e_l}\right\rceil
$$
with $d$ defined on the $B$ group. We have $1\le c,d\le p-1$. Indeed the first $i$ making $M A^i$ divisible by $X_*$ is $c$, and similarly for $B$. Fix the degree $t=i+j+k$ in this block. By homogeneity it is fixed once $H$, $M$ and the second-digit monomial are fixed. The weight bound gives
$$
              t<c+d-p .                                           \tag{12}
$$
To see this multiply by $p$ and use $\sum_{l\in I_A}a_l\sigma_l\le c W+\sum_{l\in I_A}(\deg_l M)\sigma_l$ and the corresponding inequality for $B$. All omitted weights are nonnegative.

It remains to show that multiplication by $K$ on degree $t$ in
$\mathbf F_p[A,B,C]/(A^c,B^d,C^p)$ is injective under (12), also after field extension. Replace $C$ by $-C$ to use three positive signs. Write the input as $\sum h_{ijk}A^iB^jC^k$. For an output triple $(r,s,v)$ within the box and summing to $p+t$, its coefficient multiplied by $r!s!v!$ equals
$$
                 \sum_{i+j+k=t} h_{ijk}(r)_i(s)_j(v)_k,            \tag{13}
$$
where $(x)_i=x(x-1)\cdots(x-i+1)$. Indeed each allowed carry coefficient is $-(p-1)!$ divided by the three factorials, and $-(p-1)!=1$ in the prime field by pairing inverses. Entries requiring a negative exponent vanish via the falling factorial. Pure $p$-th powers cannot enter these rows.

On the plane $v=t-r-s$ in the field, (13) is a polynomial of degree at most $t$. The available output rows contain the triangle
$$
      r=c-1-i',\quad s=d-1-j',\quad v=p+t-r-s,\qquad
      i',j'\ge0,\quad i'+j'\le t
$$
**provided** $c+d-2\le p+t$. If that upper bound fails, reduce the two corner coordinates to integers $r_0\le c-1,s_0\le d-1$ with $r_0+s_0=p+t$, each at least $t$. More uniformly, choose their sum to be $\min(c+d-2,p+t)$. This sum is at least $2t+1$ by (12) and $t\le p-3$, and each capacity is at least $t$. Consequently for the triangle with corner $(r_0,s_0)$ the last coordinate ranges from a nonnegative integer to at most $p-1$. A polynomial of degree at most $t<p$ vanishing on this entire triangle is zero, by successive restriction to the parallel rows and division by their linear equations. Finally evaluate the zero polynomial on all nonnegative triples summing to $t$. At $(i,j,k)$ only $h_{ijk}i!j!k!$ survives. This proves injectivity and (11).

### From the carry estimate to the bounded problem

For a common homogeneous class of weight below (10) write
$$
          X_*P-Y_*Q=H D+F_0^p R
$$
with all terms homogeneous in the indicated weight. By (11), write $H=X_*H_1+Y_*H_2+F_0^p H_3$ homogeneously. Absorb the first two pieces into $P,Q$. We now have a common multiple modulo $F_0^p$ alone. The pair $X_*,Y_*$ is regular there. Indeed $X_*,Y_*,F_0^p$ cut out codimension three because on their first two zero sets the last equation is $C^p=0$ up to sign, on disjoint variables. Apply the same dimension criterion as in Section 5 in the order $F_0^p,X_*,Y_*$. Thus their intersection is their product and the low-weight class is zero. This proves (10).

For completeness, individual variables from the same group remain regular pairs in $S/I$. Setting two such variables to zero leaves $F_0^p$ equal up to sign to the $p$-th power of a difference or sum of the other two monomials. A second-digit coefficient of $D$ from either remaining branch is a nonzero scalar times a monomial, relatively prime to that difference or sum. Hence $D$ avoids every irreducible divisor of the remaining bottom equation, giving codimension four in total. The dimension criterion in either order applies. The same argument after setting just one variable to zero proves its non-zero-divisor property. This justifies combining the powers in each group as in Section 4. The product itself is nonzero, including when a group contributes only the unit. Relabeling the three branches only changes signs in the carry proof, removable by sign changes in the formal monomial variables.

**Application.** For the actual one-relation integer recursion at depth two, let each stage use factors supported in at most two of the three groups, satisfying the caps above after multiplying their ordinary exponents by the stage powers and $p$. If the sum of the two maximum weights exceeds the stage cut, the whole null space has zero image in $S/I$ by induction. This applies in particular with disjoint supports and the source height gap at weights $\sigma\le\tau$ controlling the input log sizes. The relation span maps to zero and every original multiplier representation maps to an ideal membership. At an integer solution evaluation factors through $S/I$. No size constant depending on the prime enters. For the graph presentation of M41697 one may first substitute the two original labels by the first two monomials as Witt vectors. The first two graph relations disappear, the third becomes the signed relation, and the same lower relation cutoff survives on the remaining monomials. The substitution must respect the degree cut. The general three-group support and larger powers used in that source are **outside** this two-group application. Section 9 treats a restricted three-group case.

## 7. A strict separation from the reduced relation quotient

Here is why keeping the lower cutoff matters. Use $\rho=UX^5+VY^5-Z^5$ at primes $p>50$. Write $A=ux^5$, $B=vy^5$, $C=z^5$ with lower case for bottom digits, primes for next digits. In the **smaller** quotient by $F_0$ the second equation is
$$
 D=A_1+B_1-5z^{4p}z'+K_2(A,B),\quad
 A_1=u'x^{5p}+5u^p x^{4p}x',\quad
 K_2=-\sum_{i=1}^{p-1}\frac{\binom pi}{p}A^iB^{p-i},
$$
and similarly for $B_1$. The last carry at opposite arguments is zero. Put $a=4p$, $t=\lfloor p/2\rfloor$, $b=\lfloor a/5\rfloor$, $c=\lceil a/5\rceil$. There exists a nonzero binary form $H(A,B)$ of degree $t$ with
$$
           H(A,B)(A+B)^b,\quad H(A,B)K_2(A,B)\in (A^c,B^c).
$$
Indeed at the two degrees $t+b,t+p$ at most $(2c-1-t-b)_++(2c-1-t-p)_+\le0.4p+4<t+1$ middle coefficients in total must vanish. This is a linear system over the prime field.

Modulo $F_0$ we have $z^{4p}=z^{4p-5b}(A+B)^b$. Thus split $HD=x^a P+y^a Q$ modulo $F_0$, assigning the $A_1$ term to the first group and $B_1$ to the second, and the remaining terms using the two binary inclusions. The class of $x^aP$ is a common multiple modulo $(F_0,D)$ and is nonzero. The bottom ring modulo $F_0$ is a domain by primitivity and linearity in $u$, and $A,B$ are algebraically independent there by solving for $u,v$ and leaving $B,z$ free on the open chart $xy\ne0$. In the second digits the first piece has degree one, with $x'$ coefficient $5u^p x^a H$ and zero $y'$ coefficient. It cannot be a multiple of the linear polynomial $D$ over that bottom domain, by comparing $y'$ and then $x'$.

Choose weights $0.19$ for $X,Y$, $0.05$ for $U,V$ and $0.20$ for $Z$, so $W=1$. The nonzero common multiple has weight $1+t/p<1.5$ whereas $x^{4p}y^{4p}$ has weight $1.52$. Yet (9) holds, so Section 6 excludes such a saving modulo $(F_0^p,D)$. In the smaller quotient the step replacing $C$ by $A+B$ used precisely the relation digit unavailable by itself. This is a counterexample to the unrestricted product-weight test in that smaller quotient, **not** to the source recursion or to the arithmetic inequality.

The injectivity proof uses a full range of $p$ exponents in the third direction. Cutting that direction directly can remove the triangular set of rows. Section 9 gets a three-group estimate by a different argument. A proof for higher depths must retain the lower cutoff at each further digit.

## 8. Using the carry estimate on the grid ranks themselves

There is a useful variant of Section 3 for the one-relation graph. Use $n=2$ and $R=S/(F_0^p,D)$ of Section 6. Send the **relation label to its actual Witt relation tuple** in this ring. Its image is $(F_0,0)$ and $F_0$ need not be zero. Send the dummy label to zero. At an actual solution the target evaluation is compatible. The degree condition holds if the common weight $W$ of the relation is at most the assigned relation-label weight, in addition to the earlier bounds on parameters, copies and factors.

Assume $(\alpha-w_i)N\ge1$ throughout. This is feasible by increasing $N$ when $w_i<\alpha$, with $p>N^3$ chosen afterwards. After any allowed derivative the relation strip still has selected order strictly greater than $(\alpha-w_i)N$. Each surviving monomial on substitution would have to contain only the bottom relation digit there, to an exponent greater than $p$. This is zero in $R$. The grid identities hold since the relation tuple is substituted exactly, and the same induction over earlier stages applies in $R$. Thus (10) certifies (3) whenever the active bottom exponents in at most two groups are within (9) and the maximum-weight sum is at least $\gamma_i N$.

For example, for an ordinary monomial factor with powers $b_l$ the exponent tested on label $l$ is $p b_l\lceil g_{if}N\rceil$. It is essential to test it **after** this rescaling. Large cutoffs can violate (9) even for a small fixed $g_{if}$. This limits the rank application separately from the bounded null theorem, whose exponents do not grow with $N$. The direct grid bound, as opposed to the transfer from M85002, is sufficient here. The proof uses the entire common length with all true carry terms, but it does not cover the general application.

[Exact checks](../../computations/CP-101/check.py) include a two-center decomposition, the scalar ternary carry matrices, the failure of the smaller quotient, and the valuation costs. These do not replace the symbolic arguments.

## 9. CP101-T. Three active groups by gluing the pairwise corrections

We can in fact use all three groups in a quantitative range. Retain the depth-two setting of Section 6 and take one bottom monomial $X_i$ from each of the three groups, with the cap (9). Combine lists within each group by maxima as before. Write $w_1\le w_2\le w_3$ for their normalized weights after ordering the groups. Then a nonzero common multiple in $S/I$ must have weight at least
$$
      \min\left\{ w_1+w_2+w_3,\quad W+w_1,\quad
                       (1-1/p)W+(w_1+w_2)/2\right\}.               \tag{14}
$$
In particular if $w_2+w_3\le W$ it has weight at least $w_1+w_2+w_3-W/p$. If $w_2+w_3\le(1-1/p)W$ the full product bound holds. For fixed ordinary stage exponents with each combined exponent at most half the corresponding branch exponent, $w_i\le W/2$. This gives the full product weight up to a loss tending to zero.

**Proof.** Choose a homogeneous representative $F$ of weight $q$ strictly below (14). Write
$$
              F=X_i P_i+H_i D\pmod{F_0^p},\qquad i=1,2,3,
$$
with terms homogeneous of the stated weights. For each pair $i,j$, $(H_i-H_j)D$ vanishes modulo $(X_i,X_j,F_0^p)$. We show $H_i-H_j$ vanishes there too. Use the same monomial blocks as in Section 6, renaming the two relevant groups and adjusting signs. The weight of $H_i-H_j$ is $q-W$. In the notation of (11)–(13) set $u_i=pw_i/W$, $u_j=pw_j/W$. Let $r_i,r_j$ denote the corresponding group contributions of the remainder $M$ in these units. Then
$$
 c\ge u_i-r_i,\quad d\ge u_j-r_j,\quad
 t\le p(q-W)/W-r_i-r_j.
$$
The second bound of (14) gives $t<\min(c,d)$. The third gives
$$
 2t < u_i+u_j-2-2r_i-2r_j\le c+d-2.
$$
Thus the corner triangle in (13) exists again, since $\min(c+d-2,p+t)\ge2t+1$ and both capacities are at least $t$. Nothing else in that argument required (12). This gives $H_i-H_j\in(X_i,X_j,F_0^p)$.

Now $q-W<W$ by (9) and the second bound of (14). Hence the term involving $F_0^p$ can be omitted from this last ideal by homogeneity. The three polynomials $H_i$ agree coefficient by coefficient on monomials outside both corresponding principal ideals. Construct $H$ one monomial at a time, taking its coefficient from any $H_i$ whose $X_i$ does not divide the monomial, and zero when there is no such $i$. This gives $H\equiv H_i\bmod X_i$ simultaneously. Consequently $F-HD$ is a common multiple of the three monomials modulo $F_0^p$ alone. The three are pairwise regular there by the pair argument of Section 6. Their intersection is the product by successive extraction. The first bound of (14) forces zero. This proves the claim without requiring a regular triple.

**Consequence for the actual bounded recursion.** In this single homogeneous relation problem at depth two, assume each stage has ordinary monomial factors in the respective groups. Suppose (after the stage powers) the largest ordinary exponent on each variable is at most half its branch exponent, factor supports within a stage are disjoint, and the weights $\sigma\le\tau$ bound the input logs as in Section 4. Every stage with one or two groups is treated by Section 6. At three groups the arithmetic gap gives $w_1+w_2+w_3\ge\gamma_j+1/k$. For $p>kW$ the loss $W/p$ is strictly smaller than that gap. All new elements therefore vanish in $S/I$ by induction. This gives one prime for all stages, indeed every sufficiently large prime. The same test applies to Section 8 if its rescaled exponents and strict cut meet (14).

For example take $UX^2+VY^2=Z^2$ with weights $0.01$ on $U,V$, $0.20$ on $X,Y$, $0.205$ on $Z$. Here $W=0.41$. The three first powers of $X,Y,Z$ give product weight $0.605$, and (14) gives at least $0.605$ for primes $p>82$. Regular pairs in the full digit quotient fail by Section 5. This example tests the algebra, with no assertion of a large coprime solution meeting the arithmetic gap.

This leaves a specific problem even at depth two. In the actual M41697 application the powers can be much larger than the branch exponents. Truncating them to fit (9) need not retain the required weight. In addition the weights must respect substitution and homogeneity. The estimates here give neither the unrestricted vanishing theorem nor a separate abc proof.

## 10. A uniform low-weight range at arbitrary depth

The same lower cutoff gives an unconditional algebraic test on an initial segment of the recursion at **any** depth, without regularity or exact homogeneity of the relations. Give the original variables nonnegative weights $\sigma\le\tau$. Suppose every monomial in every nonzero relation has weight at least $W>0$. Suppose at each stage under consideration, starting at the first, that

1. $\gamma_j<W$,
2. the ordinary factor powers are nonzero and weighted homogeneous over the residue field, and their lcm has weight $>\gamma_j$.

Then the corresponding null spaces are actually zero in the **original** digit polynomial ring. Indeed the $i$-th digit of each relation has minimum normalized weight at least $W p^{i+1-n}$ by Witt (bi)homogeneity on products and sums. A monomial in the relation digits with normalized parameter weight at least one therefore has minimum weight at least $W$. Every bounded relation product stays above that threshold. Assume the previous null space is zero. In each factor representation of a new element drop all homogeneous pieces above $\gamma_j$. This discards the entire relation contribution and, by homogeneity of the lifted factor, leaves an actual multiple of that factor. Its weight is at most $\gamma_j$, whereas the lifted lcm has weight above $\gamma_j$. This forces zero. The same proof works after a compatible substitution if the previously admitted elements map to zero and the stated minimum weights hold on the substituted relations.

In particular for monomials with disjoint supports and unit coefficients the height gap supplies condition 2 under the log bounds of Section 4, with no restriction on the powers. For three branches of equal weight $W$, every cut below $W$ is covered in arbitrary depth under these hypotheses. At depth three the precise single-relation ideal containing the bounded span is generated by
$$
          D_2,\qquad F_0^{p(p-j)}D_1^j\quad(0\le j\le p),
$$
where $D_i$ is the $i$-th relation digit. Indeed the lower constraint is $a+pb+p^2c\ge p^2$ for the three digit exponents. Equivalently this ideal is $(D_2)+(F_0^p,D_1)^p$. Each displayed generator has relation weight one and is permitted when $k\ge1$. More generally for a single relation the ideal generated by the span satisfies $I_1=(F_0)$ and
$$
                       I_n=(D_{n-1})+I_{n-1}^p .
$$
For a monomial without the last digit, pack the lower digit weights $1,p,\ldots,p^{n-2}$ into groups of weight $p^{n-2}$ by carrying in base $p$. There are at least $p$ such groups, each representing a generator of weight exactly one in the preceding normalization. Conversely a product of $p$ such groups reaches the threshold. This identifies the ideal only. Multiplying its generators by arbitrary polynomials can enlarge the actual bounded subspace. At depth three the mixed generators in this formula must be included in any argument that uses the ideal as an upper bound.
