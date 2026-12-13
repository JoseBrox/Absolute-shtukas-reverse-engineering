# IR4 — Sharp root-discriminant cost on actual Hodge residue lattices

BN-07, F0.7a-H. For the arithmetic Hodge extension of a semistable rational elliptic curve, write $S_K=\exp s(U_{E/K})$. We use the AHE1–2 normalized metric and the AHE30 description after base change. An admissible lift has coefficient $m\in\mathcal O_K$ satisfying $m\equiv r_p=-x_p\pmod{\mathfrak p}$ at every $\mathfrak p$ above a bad rational prime $p$, where $x_p$ is the nodal abscissa on the minimal rational equation. Its norm is $(A/\pi)R_K(m)$, where $A=e^{-2h_F(E)}$, $\alpha$ is the real Hodge coefficient and

$$
R_K(m)^2=\frac1{[K:\mathbb Q]}\sum_{\sigma:K\hookrightarrow\mathbb C}|\sigma(m)+\alpha|^2.
$$

AHE30 gives $S_K\ge S_{\mathbb Q}/\operatorname{rd}(K)$ for finite Galois $K/\mathbb Q$, with $\operatorname{rd}(K)=|D_K|^{1/[K:\mathbb Q]}$. Indeed, if $m$ is nonrational, choose $\gamma$ with $m\ne\gamma(m)$. The difference belongs to every prime above the conductor $N$. The product formula and the RMS triangle inequality give $2R_K(m)\ge\prod_{p\mid N}p^{1/e_p}\ge N/\operatorname{rd}(K)$, where the second inequality uses $d_p\ge e_p-1$ for the local different. A rational coefficient is bounded below by the rational minimum, and $S_{\mathbb Q}\le AN/(2\pi)$ by the nearest integer in the residue class modulo $N$. The construction below attains the logarithmic exponent of this inequality and prescribes the fraction of the full conductor cost. [AHE1–2 review](../../checkpoints/CP-HM1-reviewed-semistable-hodge-extension.md) · [AHE30–31 at H06](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/fe71dd9a85feb4555cd7dfcdb8b4047f8706126f/research/arithmetic-hodge-extension/17-base-change-discriminant-and-counterexample.md)

## The residue construction and its field cost

Let $N>1$ be odd and squarefree, with prescribed residues $r_p\in\mathbb F_p$ for $p\mid N$ and a real target $-\alpha$. There is an absolute constant $C$ and a finite Galois $K/\mathbb Q$, unramified outside $2N$, with an integral coefficient $m$ realizing these residues at every prime above each $p$ and satisfying

$$
\max_\sigma|\sigma(m)+\alpha|\le \exp(C\sqrt{\log N}),\qquad
\log\operatorname{rd}(K)\le \log N+C\sqrt{\log N}.
\tag{IR4.1}
$$

Put $L=\log N$ and $B=\max(2,\sqrt L)$. For $p\mid N$ take $m_p=p^{k_p}$ with $k_p=1$ for $p>B$ and $k_p=\max(1,\lceil\log B/\log p\rceil)$ for $p\le B$. Let $a_p=N/p$ and let $s_0$ be a nearest integer to $-\alpha$. Expand the least residue of $(r_p-s_0)/a_p$ in base two with digits $\epsilon_{pj}$, $0\le j<\lceil\log_2 p\rceil$. In the compositum $K$ of the splitting fields of $X^{m_p}-2$ and $X^{m_p}-a_p$, set

$$
m=s_0+\sum_{p\mid N}a_p^{1/m_p}\sum_j\epsilon_{pj}(2^{1/m_p})^j.
$$

All summands are integral. Above $p$, the other summands vanish because their radicands $a_q$ are divisible by $p$. The $p^{k_p}$-power Frobenius fixes $\mathbb F_p$ and is injective on the residue field, so the two radicals for $p$ reduce to $a_p,2$ there. Thus $m\equiv r_p$ at every prime above $p$. Each complex summand has modulus at most $\exp(O(L/B))$ per digit because $m_p\ge B$ and $j\log 2\le\log p$. The total number of digits is $O(L)$. This proves the first bound of (IR4.1).

For a rational prime $p$, let $d_p/e_p$ be the different exponent of a completion of $K$ divided by its ramification index. Galois symmetry gives $\log\operatorname{rd}(K)=\sum_p(d_p/e_p)\log p$. We use $d/e\le 1+v_p(e)$ over $\mathbb Q_p$. Indeed, over the maximal unramified subfield a uniformizer generates the ring of integers by an Eisenstein polynomial of degree $e$. In the derivative evaluated at that uniformizer the nonzero terms have distinct valuations modulo $e$. The different exponent is therefore at most the valuation $e v_p(e)+e-1$ of the leading term. In towers the normalized different adds the lower field's normalized different and the upper relative normalized different divided by the lower ramification index. A tame extension of ramification index $e$ has $d=e-1$. [Serre, *Local Fields*, Ch. III, §§4–6, especially §6, Proposition 13](../../references.md)

- At primes outside $2N$, the defining polynomials have unit radicands and degrees prime to the residue characteristic. Their roots are obtained in unramified extensions. At two all the radical degrees are odd and the resulting extension is tame.
- At $p\mid N$, the fields for $q\ne p$ are tame, and remain tame after base change to the local splitting field for $p$. If $p\le B$, adjoining $\mu_{p^{k_p}}$ and the two radicals gives a degree dividing $\varphi(p^{k_p})p^{2k_p}$. Hence $v_p(e_p)\le 3k_p$ and $d_p/e_p\le 1+3k_p$.
- If $p>B$, both radicands are $p$-units and $m_p=p$. The unit group modulo $p$th powers is cyclic of order $p$: the residue units contribute trivially and the $p$-adic logarithm identifies $1+p\mathbb Z_p$ modulo $p$th powers with $p\mathbb Z_p/p^2\mathbb Z_p$. If both radicands are $p$th powers in $\mathbb Q_p$, the extension is tame. Otherwise choose a non-$p$th-power radicand $u$. For an integer $c\equiv u\pmod p$, one has $v_p(c^p-u)=1$, since $u/c^p\in1+p^2\mathbb Z_p$ would be a $p$th power. Thus $(X+c)^p-u$ is Eisenstein. The degree-$p$ field $T=\mathbb Q_p(u^{1/p})$ is totally ramified and has normalized different $1$ by the derivative formula. The other radicand's root lies in $T(\mu_p)$ by the cyclic unit quotient. The completion of $K$ over $T$ is therefore tame, giving $d_p/e_p\le 1+1/p$.

The elementary Chebyshev estimate $\sum_{p\le x}\log p=O(x)$ also gives $\pi(x)=O(x/\log x)$. Thus $\sum_{p\le B}k_p\log p=O(B)$ because $k_p\log p\le\log B+\log p$ there. The excess at large primes is bounded by $\sum_{p>B,\ p\mid N}\log p/p\le L/B$. Together these estimates give the second bound of (IR4.1). If the least rational admissible $|m+\alpha|$ grows at least as $\exp(cL)$ for a fixed $c>0$, the constructed $m$ is nonrational for large $L$. The Galois dispersion argument of AHE30 then gives $2R_K(m)\ge N/\operatorname{rd}(K)$, yielding $\log\operatorname{rd}(K)=\log N+O(\sqrt{\log N})$. [AHE30](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/fe71dd9a85feb4555cd7dfcdb8b4047f8706126f/research/arithmetic-hodge-extension/17-base-change-discriminant-and-counterexample.md)

## Sharp bounds on the semistable family

Take $E_n:y^2+y=x^3-nx$ with $n\ge1$, $n\equiv1\pmod3$ and squarefree $\Delta_n=(4n-3)(16n^2+12n+9)=64n^3-27$. The discriminant is prime to six and $c_4=48n$ is coprime to it. The model is minimal and semistable, with conductor $N=\Delta_n$. The AHE3 rescaling $x=n^{1/2}X$, $y+1/2=n^{3/4}Y$ gives $Y^2=X^3-X+t$, $t=n^{-3/2}/4$. The area for the rescaled invariant differential tends to a positive constant. The rescaled Hodge coefficient is real analytic in $t$ and vanishes at $t=0$ by the order-four CM automorphism. Thus the original invariants satisfy $\alpha_n=O(n^{-1})$ and $h_F(E_n)=\tfrac14\log n+O(1)$.

At a node, $2y_p=-1$ and $3x_p^2=n$, so the curve equation gives $8x_p^3=1$. Hence $x_p=3/(8n)=8n^2/9\bmod p$ using $64n^3=27\bmod p$. Any rational admissible integer $m$ satisfies $9m=-8n^2+qN$ with $q\in\mathbb Z$. Here $q\ne0$ as $3\nmid n$. Hence $|m|\ge(N-8n^2)/9$, and the rational minimum satisfies $S_{\mathbb Q}\asymp AN$ by the upper bound from the nearest member of its residue class modulo $N$. [AHE3 on the H06 branch](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/fe71dd9a85feb4555cd7dfcdb8b4047f8706126f/research/arithmetic-hodge-extension/02-full-size-obstructions-and-frey-bridge.md)

For any divisor $P>1$ of $N$, take an integer $b$ matching the residues outside $P$ with $|b+\alpha_n|\le N/(2P)$. Apply (IR4.1) to modulus $P$, target zero and residues $(r_p-b)/(N/P)$ at $p\mid P$. Then $m=b+(N/P)m'$ realizes all the original residues in the constructed field, unramified outside $2P$. The bound for $m'$ gives $S_K\le (AN/P)\exp(O(\sqrt{\log P}))$. The lower bound $S_K\ge S_{\mathbb Q}/\operatorname{rd}(K)$ and the two upper bounds give

$$
\boxed{\begin{aligned}
\log\operatorname{rd}(K)&=\log P+O(\sqrt{\log P}),\\
s(U_{E_n/K})&=-2h_F(E_n)+\log(N/P)+O(\sqrt{\log P}).
\end{aligned}}
\tag{IR4.2}
$$

The constants are absolute. For $P=1$ take $K=\mathbb Q$ and $s(U_{E_n/\mathbb Q})=-2h_F(E_n)+\log N+O(1)$. In particular $P=N$ gives $\log(S_{\mathbb Q}/S_K)\sim\log\operatorname{rd}(K)\sim\log N\sim12h_F(E_n)$. This proves asymptotic sharpness of the Galois exponent one for the actual minima.

## Realizing every fraction of the conductor cost

Write $f_1(n)=4n-3$ and $f_2(n)=16n^2+12n+9$. For $p>3$ they have no common root since $f_2(3/4)=27$, and their roots are simple since the quadratic discriminant is $-432$. Thus at most three classes modulo $p^2$ are excluded. The finite CRT densities, with $n\equiv1\pmod3$, have a positive limiting product. For $X\le n\le2X$ and $p>Y>3$, if $p^2\mid\Delta_n$ then $p^2$ divides one factor, so $p\le C_0X$ for an absolute $C_0$. The total tail count is $O(X/Y+\pi(C_0X))=O(X/Y)+o(X)$. This proves positive lower density of the stated squarefree subfamily.

For $0<\varepsilon<b<1$, the primes in $[X^{b-\varepsilon},X^b]$ have $\sum 1/p\ge\varepsilon/b-o(1)$. With $p\equiv1\pmod3$ the bound is $\varepsilon/(2b)-o(1)$. For completeness, $\psi(x)=\sum_{j\le x}\Lambda(j)=O(x)$ follows from the dyadic bound $\psi(2m)-\psi(m)\le\log\binom{2m}{m}\le 2m\log2$. Summing $\log n=\sum_{d\mid n}\Lambda(d)$ gives $\sum_{d\le x}\Lambda(d)/d=\log x+O(1)$. For the nontrivial character $\xi$ modulo three, bounded partial sums give $\sum_{n\le x}\xi(n)\log n/n=O(1)$ and $\sum_{n\le y}\xi(n)/n=c+O(1/y)$ with $c=\sum_{j\ge0}((3j+1)^{-1}-(3j+2)^{-1})>0$. Convolving the logarithm identity therefore gives $c\sum_{d\le x}\xi(d)\Lambda(d)/d=O(1)$, with error $O(\psi(x)/x)$. Removing prime powers and taking the half-sum yields $\sum_{p\le x,\ p\equiv1\ (3)}\log p/p=\tfrac12\log x+O(1)$. The interval bounds follow on dividing by $b\log X$.

Every prime in the interval has a root of $f_1$ modulo $p$. For $f_2$ use primes $p\equiv1\pmod3$, since $f_2(n)/9=(4n/3)^2+4n/3+1$ and the primitive cube roots exist in $\mathbb F_p$. Fix a cutoff $Y$ for the squarefree conditions. Combining the root condition at any such $p$ with the finite CRT conditions gives at least $\delta_Y X/p-O_Y(1)$ candidates. Summing has error $O_Y(X^b)=o(X)$. Each $n$ appears at most $O_{b,\varepsilon}(1)$ times because the selected primes divide one factor of size $O(X^2)$ and are at least $X^{b-\varepsilon}$. The distinct candidate count is therefore bounded below by a positive constant times $X$, uniformly in $Y$ after taking $X$ large, since $\inf_Y\delta_Y>0$. Choose $Y$ large to remove the squarefree tail. Every sufficiently large interval $[X,2X]$ thus contains a squarefree member with a prime of the specified size in either selected factor.

Fix $\theta\in[0,1]$. For $0<\theta<1/3$, take $P$ to be a selected prime of $f_1$ with $b=3\theta$. For $1/3<\theta<2/3$, take $P=f_1(n)p$ with a selected prime $p$ of $f_2$ and $b=3\theta-1$. For $2/3<\theta<1$, use the complementary divisor to the first construction at $1-\theta$. At $0,1/3,2/3,1$ use $P=1,f_1,f_2,N$, respectively. Taking $\varepsilon\to0$ along an increasing sequence gives $\log P/\log N\to\theta$. By (IR4.2), the resulting fields satisfy

$$
\frac{\log\operatorname{rd}(K)}{\log N}\longrightarrow\theta,\qquad
s(U_{E_n/K})=-2h_F(E_n)+(1-\theta)\log N+o(\log N).
$$

These sequences establish the field-cost tradeoff on this family. The fixed-field and inexpensive-field uniform lower-size estimate of Milestone 2 remains open. [H06 checkpoint](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/fe71dd9a85feb4555cd7dfcdb8b4047f8706126f/checkpoints/CP-H06-base-change-obstruction-and-cm-detector.md)
