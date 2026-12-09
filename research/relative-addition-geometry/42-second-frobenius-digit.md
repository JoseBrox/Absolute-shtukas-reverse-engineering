# RA132. Logarithmic two-sided cost at a single prescribed Hecke level

At weight four let $a+b=c>32$ be primitive, $a\le b$, with all three CB16 channels active. Set $h=\log c$, let $d_p=d'_p$ denote the corrected active Tate half-depths, and put $Y=K(1-a/c)/K(a/c)$. Choose the first prime $P$ above $\max(101,10\sqrt{1+h})$. On the finite étale packet of degree $P(P^2-1)$ take the actual six-curve elliptic projection $S$ of RA108 and the actual extension with the two marked columns $\eta,b\xi_a-a\xi_b$. For its localized moving quotient with RA114's integral and real metrics,
\[
 \boxed{\quad B^+(J_{4,a}\longrightarrow Q_S^l)
              +B^-(J_{4,a}\longrightarrow Q_S^l)
              \ll \log(2+h).\quad}
\]
The map is the rational label association with the geometric reduced divisor. There is no optimization over rational scalings, no depth-dependent prime search and no lower-bound assumption. All three new directions remain independent at each active prime even after centering in the trace-zero coefficient, and are polynomially conditioned in the real polarized metric on the same packet. The two original global cup obstructions are carried by the uncentered extension's trace to the root (RA110).

In fact **the whole additional local three-dimensional lattice** on the uncentered classes, or on their trace-zero parts, has total log enlargement $O(\log(2P))$ relative to its common cleared labelled lattice, summed over active coefficient primes. The same bound descends to the rank-one localization indices $I_p$. The finite proof works as soon as $P^2>16\max_p d_p$ and $P\ge101$. For the real statement one may use any $P$ in the polynomial height range with $P^2\gg Y$ as well. Thus the finite calculation only requires the actual largest depth, and the full comparison can use the more economical rule $P\asymp\max(101,\sqrt{1+Y+\max_p d_p})$ with a sufficiently large absolute factor.

## The second coefficient excludes a hidden division

Take a tame coefficient prime $p>67$ outside the fixed normalization and chart primes with $p\ne P$. Use RA129's explicit split field $K=F(\pi)$ with $F/\mathbb Q_p$ finite unramified, $\pi^e=p$, $p\nmid e$. It contains the transverse parameters $T=\alpha\pi^r$, $T^N=t$, $\alpha\in\mathcal O_F^\times$, $N=P^2$, $r=e d_p/N$, as well as a primitive $P$th root $\zeta\in F$. In particular $8r<e$. All restrictions and the top projection are integral; the common rational scalar in the extraction is charged at the end. For a primitive tuple $(z_1,z_2,z_4)\in\mathbb Z_p^3$ in the actual basis $X,Z,\eta^\circ$, define the single integral formal unit $U$ by
\[
 U(x)=\prod_{i=1,2,4}
  \left(U_i(\zeta\alpha x)/U_i(\alpha x)\right)^{z_i}.
\]
The three functions $U_i$ are exactly the Euler products of RA128. The rational Kummer class of $u=U(\pi^r)$ is the extracted node chord. It is the same on $S$ and $W$. Write $i$ for the least member of $\{1,2,4\}$ whose coordinate is a unit. The initial depth of $u-1$ is $ir$. If $p\nmid r$, RA129's first unit test excludes $p$-divisibility modulo torsion. For completeness, $ir<e$ is prime to $p$, and it cannot equal the depth $e/(p-1)$ of a nontrivial $p$-torsion unit because $(p-1)i d_p=N$ has opposite parity on its two sides. Twisting by such a unit either preserves this depth or gives the different prime-to-$p$ depth $e/(p-1)$. A $p$th power at either depth is impossible by the binomial theorem.

Suppose now that $p\mid r$, and write $n=r/p$. Take the inverse arithmetic Frobenius of the unramified coefficients, $V=\sigma^{-1}U$. Then
\[
 \frac{V(x)^p}{U(x^p)}=1+pB(x),\qquad B\in x\mathcal O_F[[x]] .
\]
This follows by reduction modulo $p$. In degrees $1,\ldots,p-1$ the coefficients of $B\bmod p$ agree with those of $\log V$: the denominator $U(x^p)$ contributes only its constant term there, and $\binom{p}{s}/p\equiv(-1)^{s-1}/s\bmod p$ for $1\le s<p$.

There are **two** specified nonzero coefficients of $B\bmod p$ for each possible initial direction. In the following table the chord and Frobenius contribute nonzero residue-field factors, since $\zeta^m\ne1$ for each displayed degree $m$ and $\alpha$ is a unit.
    
| First unit input $i$ | Second degree $j$ | Reason the second log coefficient survives |
|---|---:|---|
| $1$ | $3$ | The two other series are even; the $X$ coefficient is proportional to $\sigma_5(3)/3=244/3$. |
| $2$ | $6$ | The $X$ input is divisible by $p$ and the fourth series has only degrees divisible by four; the $Z$ coefficient is proportional to $244/3$. |
| $4$ | $8$ | The two earlier inputs are divisible by $p$; the fourth series has coefficient proportional to $\sigma_5(2)/2=33/2$. |

All the cleared constants and these rational numbers are units at the indicated primes. Thus the residual unit
\[
 R=\frac{V(\pi^n)^p}{u}=1+pB(\pi^n)
\]
has initial depth $m=e+in>e$, and its $\pi$-adic expansion has a nonzero digit at degree $e+jn$. To check the second assertion, write the coefficients of $B$ in Teichmüller representatives in $\mathcal O_F$. Their higher digits carry a full factor $p=\pi^e$; since $jn<e$, none can reach degree $e+jn$ from a preceding term. The lowest digits of distinct coefficients occupy distinct degrees. This calculation is in an actual discrete valuation field.

Assume that $u$ is a $p$th power in the rational integral Kummer image. Then $R$ is a $p$th power modulo a torsion unit. Its prime-to-$p$ torsion part can be absorbed into the power, and after taking principal units its only possible nontrivial torsion factor has order $p$: $K$ is tame. Such a factor has depth $e/(p-1)<e$, prime to $p$; multiplying $R$ by it gives that depth, impossible for a $p$th power. Consequently $R=(1+y)^p$ for $y\in\mathfrak m_K$. Since $in<e/(p-1)$, the initial depth $m$ is below $pe/(p-1)$, so the binomial expansion forces $s=v_K(y)=m/p$. Furthermore $jn<s$ because $jr<e+in$. In particular
\[
 R-1\equiv y^p\pmod{\pi^{e+jn+1}} .
\]
All earlier binomial terms have depth at least $e+s>e+jn$. Expand $y=\sum_{t\ge s}[a_t]\pi^t$ using residue-field Teichmüller digits. Up to the same precision its $p$th power is $\sum_{t\ge s}[a_t]^p\pi^{pt}$: all mixed monomials have coefficients divisible by $p$ and depth at least $e+ps$. The pure terms already have Teichmüller coefficients at disjoint degrees. Thus both nonzero digits $e+in$ and $e+jn$ must be divisible by $p$. Subtracting gives $p\mid(j-i)n$. Here $j-i$ is two or four, so $p\mid n$, which implies $p\mid e$. This contradicts tameness.

It follows that for every primitive input at these primes the true extracted Kummer unit is primitive in the rational integral image. In particular even the congruence exception in RA129 is eliminated. This sharpens the two-level and prime-selection proofs and establishes the result at *any* sufficiently wide level satisfying the displayed bounds.

## Integral and real consequences

All chord extraction scalars, fixed changes of basis and moment/lattice clearings have prime contributions bounded by those of a single integer $D_P\ll P^{C}$ at fixed weight (RA109/113/128). If a primitive labelled vector divided by $p^m$ were locally integral with $m>v_p(D_P)$, the integral incidence and top projection would make the extracted unit divisible by $p$ in its rational integral image. Thus at every tame prime under consideration the enlargement exponent of the full labelled three-space is at most $v_p(D_P)$. Its three-dimensional index has log at most $3 v_p(D_P)\log p$. The same argument applies after centering. At the fixed exceptional primes, including two and three, use RA126's three cross-fiber chords. Their raw valuation is at most $7d_p/P^2+v_p(16\cdot384\cdot126)$; the log-lattice denominator over a field of polynomial ramification costs $O(\log(2P))$ per such prime. At $p=P$ use RA128's harmonic rows at frequencies $1,2,4$, whose normalized determinant has order exactly $7d_P/P^2+v_P(16\cdot384\cdot126)$; its extraction and field denominators cost $O(\log(2P))$. Since $d_p/P^2<1/16$, these finitely many places contribute $O(\log(2P))$ in total, even for an active Hecke prime. This proves the claimed total pure-image index bound.

Passing to the local marked quotient is exact on the relevant integral images, since the free constant top has torsion-free $H^1$ (RA114/121). Equivalently project the three-dimensional labelled lattice modulo the two actual marked columns. Projection does not enlarge its exponent. The globally saturated labelled lattice contains the globally cleared coordinate lattice. Hence $\sum_p\log I_p=O(\log(2P))$. One must still carry the CB16 source modification and include the actual real metric. The global finite comparison is RA109–114; the upper and lower bounds for the three real singular values in RA127 give
\[
 \log\|\bar e_a^S\|_\infty=\log(a/c)+O(\log(2+h)).
\]
Together these give the displayed two-sided theorem. The same estimates give the independently bounded unquotiented determinant in the full packet or its augmentation component. In the centered-only extension the two removed columns are its own; retention of the original root cups uses the uncentered trace diagram of RA110.

**Remaining obstruction.** The signed covolume of the actual localized moving quotient is now $\log R_*-h+O(\log(2+h))$. A uniform independent logarithmic lower bound on *this* quotient would be false on the logistic exceptional families. On those families, returning to the independently lower-bounded unquotiented determinant costs at least $(4\sqrt e-o(1))\sqrt h/\log h$ forward. For the optimized rational lift the exact answer up to logarithmic errors is $(h-\log R_*)_+$, by RA121 and the new saturation bound. The $\varepsilon h+C_\varepsilon$ problem for that lift remains equivalent to the corresponding height–radical problem. None of these proofs constructs the full nonsplit affine operation, its missing supported Frobenius comparison, or a dual class with the coordinator's required evaluations on both root cup rows.

## The three channel maps and the dependence on shape and depth

The same plane, homogeneous relation, local extension and metric give the comparison **simultaneously for all three CB36–37 channel exteriors**. In the coordinate frame $e_a,e_b$ their images are represented by $(1,0),(0,1),(-1,-1)$. Their Euclidean distances to the line $(b,-a)$ are respectively $a,b,c$ divided by $\sqrt{a^2+b^2}$. The marked quotient is therefore nonzero on each channel; the norms are $(n_i/c)\exp(O(\log(2+h)))$ in the actual archimedean metric. At finite places the primitive coordinate functional takes the signed values $a,b,-c$. By (37.1) the source finite sandwich in the $i$th frame is centered at $R_*/A_i$ with $A_i/n_i\in\{1,2\}$, and the same saturated target in that frame is centered at $R_*/n_i$. The localization error just proved is common. Thus each source-to-quotient map has the same two-sided logarithmic bound. Channel switches obtained by following one of these line isomorphisms and inverting another have this cost also. The statement concerns the exterior quotient with both marked columns in its extension diagram; ordinary switches between the original entire local classes have the earlier RA36 obstruction.

More precisely let $D=\max_p d_p$ and $H_0=2+Y+D$. With $P\asymp\max(101,\sqrt{H_0})$ chosen with the preceding lower factors, the bound in both directions is $O(\log H_0)$ for all three. Indeed RA127 bounds the operator and inverse norms polynomially in $P,1+Y$ in this range. The finite target saturation test in RA109 uses one depth per channel, each at most $D$, and every other normalization is polynomial in $P$. The source's fixed-weight $D_4$ is constant, and $G_*$ in the CB37 sandwich is bounded by the product of the three channel depth gcds, up to its fixed normalization, hence polynomial in $1+D$. The true source real norm is $(n_i/c)\exp(O(\log(2+Y)))$ by CB36/CB9 as used in CB41. No estimate here uses the absolute size of the two integer coefficients of the primitive moving relation. In particular for bounded real shape $Y$ and bounded corrected depths, both the Hecke degree and the two-sided budget are bounded even at unbounded height.
