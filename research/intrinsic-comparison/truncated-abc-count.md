# CP102-D. Truncating the coefficient count in the abc argument

15 December 2026 · Main/D · [CP-102](../../checkpoints/CP-102-moments-relations-and-comparison.md) · [Exact certificate](../../computations/CP-102/check.py) · [Output](../../computations/CP-102/output.json)

## Scope and consequence

This is a proposed quantitative refinement of the Alpöge–Anonymous–Claude proof **using major results of that proof**. All source references are to the [pinned unofficial mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P). We take the specific inputs below as given. We have checked interfaces and read the indicated arguments. No complete source audit, Lean replay, historical priority or independent abc proof is claimed. The count in Sections 1–3 can be checked separately. It does not depend on the new grid theorem or on any comparison with the native category.

Let $a,b,c$ be positive integers, $\gcd(a,b)=1$, $a+b=c$, $R=\operatorname{rad}(abc)$. Write $\log$ for natural logarithm, $\log_2$ for base two, and $t=\log_2\log_2\log_2 c$. **Subject to the indicated released inputs**, for every integer $j\ge6$,
$$
 X_j=11.01j+4\log_2 j+62,\qquad
 \log c\ge 2^{\,2^{X_j}}
 \quad\Longrightarrow\quad
 \log R>(1-1/j)\log c .                                           \tag{1}
$$
In particular
$$
 \log c-\log R\ \le\ (11.01+o(1))\frac{\log c}{t}
$$
and for $t\ge160$ one can take $11.01\log c/(t-4\log_2 t-62)$. Indeed take $j=\lfloor(t-4\log_2 t-50)/11.01\rfloor$. At 160 this is at least six and the argument increases. Then $4\log_2 j\le4\log_2 t-13$ since $11.01^4>2^{13}$. Hence $X_j\le t-1\le\log_2\log_2\log c$, using $\log c=(\log 2)\log_2 c$, and $j\ge(t-4\log_2 t-62)/11.01$. This bound is strictly better than $12\log c/(t-78)$ for $t\ge300$, by direct comparison at 300 and monotonicity of $0.99t-48\log_2 t$ thereafter.

Also $c\le 2^{2^{2^{X_j+1}}}R^{1+1/(j-1)}$ by splitting at the threshold. Compare the released [M23522](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M23522.lean), [M71087](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M71087.lean) and [M26075](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M26075.lean). The released intermediate coefficient in M23522 is 12 with denominator $t-78$. The [published top-level statement](https://math.mit.edu/~drew/alpoge-anon-claude/project-11/logs/AbcInequalityRationals.lean) gives tower height three with top $12(j-2)+90$. The [external verification record](https://math.mit.edu/~drew/alpoge-anon-claude/project-11/index.html) concerns the original solution. It does not check this refinement. At finite heights retain the better applicable estimate. This improves the **asymptotic constant in this source bound**, without a claim about the best constant in the literature. All resulting cutoffs are still enormous.

## 1. The count with the total degree retained

Use [M82031](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M82031.lean), [M53904](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M53904.lean) and [M66244](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M66244.lean#L126-L173). Write $P=p^m$, $n=m+1$. For a tail exponent array $\alpha$ put
$$
       X(\alpha)=\sum_{k=1}^m p^k\alpha_k/P,\qquad
       C(\alpha)=\sum_{k=1}^m k p^k\alpha_k/P .
$$
Use two independent arrays with probability proportional to $\exp(-C/T)$, and denote their $X$ values by $X,Y$. For each integral $s$ write $d=s/P$. A column in raw weight $NP$ with first total $s$ has a unique pair of bottom exponents if $X\le d,\ Y\le N-d$. Thus after dividing by $PT$ and the squared tail partition function its total mass, summed over $s$, is
$$
 \mathcal D=\frac1{PT}\sum_{s\in\mathbb Z}\Pr(X\le d)\Pr(Y\le N-d).
$$
For each of three frames the retained row masses in this normalization are
$$
 \begin{aligned}
 \mathcal A &=\frac1{PT}\sum_{d<D+i}\Pr(X\le d)\Pr(Y\le N-d),\\
 \mathcal B &=\frac1{PT}\sum_{d\ge D+i}\Pr(Y\le N-d)
                     \sum_{e\ge2}\Pr(X>D+e(d-D)).
 \end{aligned}                                                    \tag{2}
$$
Here and below sums over $d$ have mesh $1/P$. Crucially the factor involving $Y$ remains in both rows.

To verify this adaptation, the small rows kill all first totals below $D+i$ in the frame. The subsequent transformed monomials have first bottom exponent $s$ equal to the old first total and preserve the second total. Failure of `w311122` requires
$(e-1)DP+s+PX>(e+1)s$. This is precisely the strict tail in (2). The case $e=1$ is automatic. A nonzero output with second tail $Y$ has second bottom exponent $NP-s-PY\ge0$. This last inequality removes redundant rows from the larger source count, including indices where truncated natural subtraction in the indexing formula would produce a spurious bottom exponent zero. Every actual offending monomial still has its row, by [M66244, lines 248–276](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M66244.lean#L248-L276). Apply small rows first when verifying this for a kernel vector.

By the frame and power support inputs [M48633 `w776384`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M48633.lean#L39) and [M03202 `w285464`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M03202.lean#L122), a nonzero entry goes to cost at most the column cost, hence row mass at least the individual column mass. Full column rank would match columns to distinct such rows using a nonzero minor. This is impossible if
$$
                       \mathcal D>3(\mathcal A+\mathcal B).         \tag{3}
$$
There are finitely many columns, and full rank in an infinite row list still has a finite witness. This proves the **conclusion** of `w811957` for the parameters satisfying (3), directly replacing the numerical premise. We do not infer `w111917` or use the implication `w387725` backwards.

## 2. A finite, uniform comparison with an integral

Take
$$
 b_0=1.46,\quad u=0.2,\quad v=2.5435,\quad H=2b_0+v,\quad
 D=\lceil T(\log m+b_0)\rceil,\quad i=\lceil Tu\rceil,\quad
 N=2D+\lceil Tv\rceil .
$$
Assume $m\ge2^{20}$ and $T=10^6(m+1)^2$. Define
$$
 F(x)=e^{-e^{-x}},\qquad S(d)=\sum_{e=2}^\infty(1-F(b_0+ed)).
$$
The three comparison integrals are
$$
 D_*=\int_{\mathbb R}F(x)F(H-x)\,dx,\quad
 A_*=\int_{-\infty}^{b_0+u}F(x)F(H-x)\,dx,\quad
 B_*=\int_u^\infty S(d)F(H-b_0-d)\,dd .
$$
We will use
$$
 \mathcal D\ge D_*-2/m,\qquad
 \mathcal A\le A_*+20/T,\qquad
 \mathcal B\le B_*+2/m+20/T .                                     \tag{4}
$$

Indeed $X/T$ is distributed as a sum of independent exponentials of rates $1,\ldots,m$ rounded **down separately** to meshes $p^k/(PT)$. This follows by the geometric series. The total rounding loss is $<2/T$. Without rounding the law is the maximum of $m$ independent rate-one exponentials, by exposing the minimum and using memorylessness on the remaining variables successively. Center by $\log m$. For a rate-one exponential $U$, the centered maximum is distributed as
$$
       -\log(m(1-e^{-U/m}))\in[-\log U,-\log U+U/m].
$$
The interval follows by integration, and $-\log U$ has CDF $F$. Thus the centered rounded CDF is at most $F(x+2/T)$. The column sum is at least the expectation of $(N-X-Y)_+/T$ by counting integer positions, and $D_*$ equals $\mathbb E(H-G-G')_+$ for independent variables of CDF $F$. The coupling proves the first inequality.

In $\mathcal A$ set $x=d/T-\log m$, with mesh $\Delta=1/(PT)$. The summand is bounded by $F(x+2/T)F(H-x+5/T)$ and the endpoint by $b_0+u+2/T$. The product has total variation at most two, by the two monotone factors. Comparing a left sum to the integral costs at most $2\Delta$ plus $\Delta$ at the endpoint. Translating either CDF by $h>0$ costs at most $h$ in the integral by integration of its derivative. This gives (4) for small rows.

In $\mathcal B$ use $d'=(d-D)/T\ge u$. The second CDF is bounded by $F(H-b_0-d'+4/T)$. The first tail at $x=b_0+ed'$ is at most $1-F(x)+e^{-2x}/m$, since for $z=e^{-x}<1$ we have $(1-z/m)^m\ge\exp(-z-z^2/m)$. Both majorants decrease with $d'$. The sum $S(u)\le e^{-b_0-2u}/(1-e^{-u})<1$. The sum of the $e^{-2x}$ errors has initial value below one and integral below one by the same geometric series. Hence the left sums cost at most $(1+1/m)\Delta$, and the CDF shift costs at most $4/T$. This proves (4).

## 3. Rational certificate for (3)

The [checker](../../computations/CP-102/check.py) with the error bounds below proves
$$
                 D_*-3(A_*+B_*)>0.00029
$$
with a certified lower endpoint between $0.0002993878$ and $0.0002993879$. The errors in (4) cost at most $8/m+120/T$. The following details specify all numerical error budgets.

* For the lower bound on $D_*$ integrate on $[-3,H+3]$. For $A_*$ start at $-3$, adding $10^{-8}$ since the left tail is bounded by $e^{-e^3}/e^3$. For $B_*$ stop at $7.4$, adding $10^{-7}$ by integrating $e^{-b_0-2d}/(1-e^{-7.4})$.
* Use composite trapezoids of mesh $1/2000$. For a second derivative bounded by $M$ on length $l$ the error is at most $lM/(12\cdot2000^2)$ by integrating the linear interpolation error. For the first two use $M=6$, as $|F'|\le1,\ |F''|\le2$. For the third use $M=200$. Indeed on this half-line $|S^{(j)}|\le e^{-b_0}\sum_{e\ge2}e^j e^{-eu}$ for $j=0,1,2$ (here the index $e$ is an integer). Using $e^{-u}<0.82$ and $e^{-b_0}<0.24$ gives bounds $2,8,150$ respectively. Apply the trapezoid bound to the true integrand. At the nodes upper-bound $S$ by summing the exponential series for $1-\exp(-z)$ through degree seven and summing each geometric progression. This is an upper bound by Taylor's remainder.
* Integer fixed-point scale is $10^{32}$. Taylor evaluation at $-x/128$ through degree 21 with seven squarings on $-3.4\le x\le32$ has absolute error below $10^{-21}$. The Taylor remainder is at most $2(1/4)^{22}/22!$, and nested evaluation adds $<2\cdot10^{-32}$ before squaring. In the first six squarings and the last input, the exact sizes are at most $\exp(1.7)<6$. Thus each error grows by at most 13 plus one rounding unit. Composition on the nonnegative inner result costs at most the sum of errors. For the geometric terms each power through seven costs $<10^{-19}$ by the product rule for errors on $[0,1]$, each denominator before the factorial is $>0.17$, and each resulting quotient has error $<10^{-16}$. The additional allowance $10^{-10}$ per integral exceeds all node arithmetic errors after summing with their weights. The elementary decimal exponential bounds above can also be checked by the same routine. The checker uses rational partial sums for $\log 2$.

**Independent numerical check.** The function `rectangles` uses no quadrature derivative estimate. At mesh $1/40000$ it takes each monotone factor at the unfavorable endpoint of each interval. For the upper tail it truncates the alternating series after five terms. All operations use rational lower and upper bounds, including the geometric sums. Step ratios for $\exp(-1/40000)$ are enclosed by Taylor through degrees three and four, and the outer exponential is enclosed for $z\ge0$ in the range by
$$
     (1-z/2^{42})^{2^{42}}\le e^{-z}\le(1+z/2^{42})^{-2^{42}}
$$
with directed integer rounding at every squaring. This method checks the omitted tails as well and certifies $\mathcal D-3(\mathcal A+\mathcal B)>0.00030938$ uniformly after (4). Both methods certify a strict positive margin. The finite row test counts positions with the second total restriction by interval lengths and independently by enumeration, retaining the strict pole inequality. They share the mathematical reduction (2)–(4).

## 4. Passing through the released argument

We spell out the dependence because (3) is a replacement count, not a proof of the old sufficient numerical condition.

1. For the three matrices used in [M42692 `w250288`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M42692.lean#L76), take the polynomial obtained above. That proof uses the auxiliary numerical premise only to obtain this polynomial. The identity and transposition give both degree bounds $N-D-i$. Use its local divisibility and derivative inputs [M84377](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M84377.lean#L289) and [M68349](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M68349.lean#L137) exactly as there. This yields the output of `w506519` in [M53904](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M53904.lean#L56-L59).
2. In [M58921 `w473868`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M58921.lean#L41), replace just the first invocation of the auxiliary existence theorem by that output. Take as given the released homogeneous elimination theorem [M85002](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M85002.lean) for two variables. Its derivative cost $4m+3$ and the membership argument there give `w838412` for $r$ and $\kappa=(2n+2)N(2m)!(N+1)^{2m}$, for all primes $p>r,\kappa$. No bound on a number of grid parameters replaces $\kappa$.
3. For $j\ge6$ take
$$
 h=\lceil 3.67j\rceil-2,\quad m=2^h,\quad n=m+1,\quad r=600j^2,
 \quad k=(r+2)^3(N+1)+4\kappa+2.
$$
   In particular $h\ge20$. The exact gap test `w551207` of [M41697](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M41697.lean#L94-L108) reads
$$
        j(N-2D+12n^2+1)\le D(1-6j/r).
$$
   Its left side divided by $T$ is at most $j(v+0.000014)$. The right side divided by $T$ is at least $(3.67j\log 2+1.46-2\log 2)(1-0.01/j)$, which is larger by $0.693147<\log 2<0.693148$. Also $2D\le N$, $3r+5,n,2\le k$.
4. Use the full released bounded vanishing result [M51623 `w794403`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M51623.lean#L31-L33) on the index sets of [M38351](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M38351.lean#L13-L28) with our $r,n,k$ and two stages. The sizes are $3r+5,3,3r+2$. Set
$$
               B=\mathrm{w761092}(\mathrm{w257939})(3r+5,2,n,k)+2.
$$
   Increase the thresholds by two as in M38351. This gives the `v285448` input of `w466079`. Take as given the latter implication, assembled in [M51623](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M51623.lean#L24-L30) from [M03901](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M03901.lean#L85) and its inputs. It gives $\log R>(1-1/j)\log c$ for $\log c\ge B$. This step uses the full arithmetic comparison inside the vanishing input.

## 5. Bounding the new $B$

All logarithms in this paragraph are base two. We provide loose bounds so the calculation can be reproduced without forming the tower. Expand [M09223](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M09223.lean#L19-L31), [M67108](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M67108.lean#L5-L13), [M12451](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M12451.lean#L5-L6) and use [M74499 `w819447`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M74499.lean#L6-L8) for the exponent.

* Since $3.67j$ is a multiple of $0.01$, $h\le 3.67j-1.01$ and $\log_2(1+2^{-h})<0.01$. Thus $n\le2^{3.67j-1}$. The definitions give $N\le7jT$, $\log_2 N\le13j$. The factorial bound $(2m)!\le(2m)^{2m}$ gives $\log_2\kappa\le40jn$, hence $\log_2 k\le48jn$.
* Put $a'=10(3r+5)$, $c'=7a'\le2^{17}j^2$, $Z=2000k^8+2$, $E=Z^{20}$, $R_0=Z^{22c'n+40}$. Then $\log_2 Z\le385jn$, $\log_2 E\le7700jn$, $\log_2 R_0\le 2^{28}j^4 n^2$ since $22c'n+40\le23c'n$.
* Let $H_0=2\lfloor\sqrt{\lfloor\log_2(6c'n)\rfloor+1}\rfloor+3$. Squaring gives $H_0^2\le8\log_2(6c'n)+26\le100j$. For $D_0=\mathrm{w885786}(c',n,E)$ the logarithm is at most
$$
 2+c'(5j)n^2(100j)+c'n(30804jn)\le 2^{30}j^4 n^2 .
$$
   Here $7+3\log_2 n+\log_2 H_0^2+4\log_2(c'n)\le4jn$. Thus $M_0=(R_0+1)D_0^2$ has logarithm at most $2^{32}j^4n^2$.
* The logarithm of $L=\mathrm{w257939}(n,M_0)$ is at most
$$
      2^{21}n\big(200(7+3\log_2 M_0)+200n^2\big)
           \le 2^{63}j^4n^3 .
$$
   Finally $B=(10^4 k^8((L+1)R_0+1))^2+2$ has $\log_2 B\le2^{65}j^4 n^3$. Therefore $\log_2\log_2 B\le65+4\log_2 j+3\log_2 n\le X_j$, proving (1).

The exponent 11.01 comes from three times the chosen depth slope. Improving an interpolation side alone has no such implication. The next verification priority is independent checking of the retained row indexing, the transition to the homogeneous certificate, and the fixed-point enclosure.
