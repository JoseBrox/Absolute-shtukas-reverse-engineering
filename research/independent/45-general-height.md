# IR43 — A general bound for abc triples

**BN-01 and BN-07.** All logarithms are natural. For positive coprime integers $a\le b$ with $a+b=c$ put

$$
 H=\log c,\qquad L=\log H,\qquad
 W=\log\operatorname{rad}(abc),\qquad W_n=\log\operatorname{rad}(n).
$$

**Theorem IR43.1.** As $W\to\infty$, uniformly in the triple,

$$
 \boxed{\displaystyle
 L\ \le\ \left(\sqrt{\frac83}+\frac12+o(1)\right)
                   \sqrt{W\log W}.}
 \tag{1}
$$

In particular $\log\log c\ll 1+\sqrt{W\log(2+W)}$. Equivalently this gives a lower bound of order $L^2/\log L$ for $W$ at large height. It is still far from the conjectural linear comparison between $H$ and $W$.

The proof combines the independent surface inequality [IR42](44-two-modifications.md) with two inputs from Héctor Pasten. The common-residue construction comes from [*A bound related to the abc conjecture*, §§3–5](https://arxiv.org/html/2612.02284v1). The published product-of-valuations estimate comes from [*Shimura curves and the abc conjecture*, Theorems 1.10 and 16.7](https://arxiv.org/html/1705.09251v4). The former preprint gives $L\ll W/\log W$ in Theorem 1.1. The proof here uses the common-residue idea, with the entire estimate for its cost supplied by IR42. The arc selection, primality of a parameter and the evaluation determinant in the earlier argument are unnecessary. We give all counting details.

## 1. Two choices of the modulus leg

Take $n=c$ or $n=b$. In these two cases use respectively

$$
 (x,y,z)=(a,b,-a/b),\qquad (x,y,z)=(c,a,c/a).
$$

Then $|1-z|=n/y$ and $z$ is either negative or at least two. Write $H_n=\log n$, so that $H-\log 2\le H_n\le H$. Let $d\ge2$ and let $0<\alpha,\beta\le1$ be rational. Define

$$
 \begin{split}
 \Delta&=\frac{\alpha+\beta}{d},\qquad
 Q=\prod_{p\mid n} p^{\lfloor\alpha v_p(n)\rfloor},\\
 K&=\frac{\alpha}{2\beta}\log d+
    \frac{\alpha H_n}{d}+\frac{d-1}{2d}\,\beta H_n+
    \frac{d-1}{2d}\left(\frac{\alpha^2}{\beta}\log 2+\beta\log 4\right).
 \end{split}
 \tag{2}
$$

Then IR42 applies with $ab,c$ replaced in the finite-place formulas by $xy,n$, the absolute value of $z$ in the archimedean formula, and lower bound $-K$. For the first choice this only weakens (3) of IR42.

For the second choice the finite charts in IR42 §2 use $(T-z)/(xn/y)$ as local equation of the strict transform. At $p\mid y$ use $T^{-1}$ as before. The ideals and generic semistability proof are unchanged. For the smooth cutoff take radii $1/2$ and $|z|/4$. The disks have disjoint interiors since $z-1\ge1/2+z/4$ at $z\ge2$. The limiting norms of the two normal frames are $2$ and $4n$. The mixed intersection is $\log n$ since the primitive coordinates $[c:a]$ have difference $b$. Thus the unscaled intersection limits are $-\log2,\log n,-\log n-\log4$ in that order. Substitution in IR42 §7 gives exactly (2).

## 2. A finite inequality for the exponents on the other legs

Put $e_p=v_p(z)$ for $p\mid xy$, and for real $u\ge0$ write

$$
       m(u)=\#\{p\mid xy:|e_p|>\exp u\},\qquad
       P_{xy}=\sum_{p\mid xy}\log|e_p|.
$$

Choose an integer $M\ge2$. Define

$$
                   B_0=\frac{\log d}{2}+\frac{W_x+W_y}{M}+K .
$$

**Lemma IR43.2.** Whenever $\log Q>B_0$,

$$
 \log\frac1{\alpha+\beta}
 \ \le\ B_0+\log(4M)+
           \inf_{u\ge0}\left(u+m(u)\log M\right)
 \ \le\ B_0+\log(4M)+\sqrt{2P_{xy}\log M}.
 \tag{3}
$$

Take $B_0<G<\log Q$. For each $u\ge0$ take the labels

$$
        \theta_j=j\Delta,\qquad
        0\le j\le\left\lfloor\frac{1}{2M e^u\Delta}\right\rfloor .
$$

They lie in $[0,1/(2M)]$. Any $d$ distinct labels satisfy the circular separation of IR42. For each label take a nearest integer $f_{jp}$ to $\theta_j e_p$, choosing a fixed convention in a tie, and set $w_j=\prod_{p\mid xy}p^{f_{jp}}$. For $|e_p|\le e^u$ the nearest integer is zero. For the other $m(u)$ primes group the errors $f_{jp}-\theta_j e_p$ into $M$ intervals of length $1/M$ in $[-1/2,1/2]$. There are at most $M^{m(u)}$ boxes. Within one box all the error ranges, including those at the smaller exponents, are at most $1/M$.

Group all pairs $(j,\rho)$, $1\le\rho\le\lfloor Q e^{-G}\rfloor$, by the box of $j$ and the residue of $\rho w_j$ modulo $Q$. For fixed $j$ the residues are distinct since $w_j$ is a $Q$-unit. If one class contained $d$ pairs, their distinct labels and the corresponding $\lambda_i=\rho_i w_{j_i}$ would give $m_p\ge v_p(Q)$ at all $p\nmid xy$ in IR42 (2). In detail the differences are divisible by $Q$, $\alpha v_p(n)\ge v_p(Q)$ and each $\lambda_i$ is integral at these places. This also handles a common residue that is a nonunit.

The error ranges and $\rho_i\le Qe^{-G}$ now give

$$
 \mathcal H\ \le\ \tfrac12\log d-G+(W_x+W_y)/M
$$

as in the proof of IR42.2. The lower bound $-K$ contradicts $G>B_0$. Thus every class has at most $d-1$ elements. The number of labels exceeds $1/(2M e^u\Delta)$ and the number of corrections per label is at least $Q e^{-G}/2$. Consequently

$$
 \frac{Q e^{-G}}{4M e^u\Delta}\ \le\ (d-1)QM^{m(u)}.
$$

Substitute $\Delta=(\alpha+\beta)/d$ and let $G$ decrease to $B_0$. This gives the first inequality of (3). For the second let $J$ be the infimum. For $0\le u\le J$ we have $m(u)\log M\ge J-u$. Integration gives

$$
     \frac{J^2}{2}\ \le\ \log M\int_0^\infty m(u)\,du
                         = P_{xy}\log M .
$$

This proves the lemma, including $P_{xy}=0$.

## 3. Optimization and the uniform bound

For every fixed $\varepsilon>0$ the product estimate cited above gives

$$
  P_{abc}:=\sum_{p\mid abc}\log v_p(abc)
          \le (8/3+\varepsilon)W+O_\varepsilon(1).
 \tag{4}
$$

In particular $P_{xy}=O(W)$ for large $W$. If $W$ stays bounded then $H\le W\exp(P_{abc})$ stays bounded too.

Suppose $W$ is large and $H>W^4$, since otherwise the assertion is immediate. Write $S=\sqrt{W\log W}$ and choose

$$
 d=M=\lceil\sqrt W\rceil,\qquad T=W_n+4S,\qquad
 \alpha=\frac{T}{H_n},\qquad
 r=\sqrt{\frac{T}{\log d}},\qquad \beta=\alpha/r .
 \tag{5}
$$

Both weights $\alpha,\beta$ lie in $(0,1)$ for large $W$. For use in (3) approximate $\alpha$ from above by rationals and $\beta$ by positive rationals. Since $\log Q\ge\alpha H_n-W_n$ for each such approximation, the strict hypothesis will follow by a uniform margin, and the inequality after dropping $Q$ passes to the limit by continuity.

Indeed $r\ge1$, and the two terms $\frac12 r\log d+\frac12 T/r$ sum to $\sqrt{T\log d}$. The finite error cost is at most $\sqrt W$, the mixed term $T/d=O(\sqrt W)$, and the final term of (2) is $O(\alpha r+\beta)=o(1)$. Thus

$$
 B_0\ \le\ \sqrt{T\log d}+O(\sqrt W)
          \ \le\ \sqrt{\tfrac12 W_n\log W}+O(\sqrt W).
 \tag{6}
$$

For the second step, replacing $W_n+4S$ by $W_n$ costs at most $2\sqrt{S\log d}=o(\sqrt W)$ and $\log d=\tfrac12\log W+O(W^{-1/2})$. In particular $B_0<4S$ for large $W$ and $\log Q\ge4S$ for the approximating parameters. Also $\log(1/(\alpha+\beta))=L-O(\log W)$. Inserting (6) in (3) proves the stronger, distribution-sensitive estimate

$$
     L\ \le\
       \sqrt{P_{xy}\log W}+\sqrt{\tfrac12 W_n\log W}
                          +O(\sqrt W)\qquad(n=b,c).
 \tag{7}
$$

The implied constant in (7) can be taken absolute by using (4) with one fixed tolerance. In fact (3) gives a finite version independent of (4).

Take the smaller of $W_b,W_c$, which is at most $W/2$. Apply (4) to bound $P_{xy}\le P_{abc}$. Divide (7) by $S$, take the upper limit and then let $\varepsilon$ decrease to zero. This proves (1).

## 4. Scope

For the radical $R=\operatorname{rad}(abc)$ the result bounds $\log c$ by $\exp(O(\sqrt{\log R\log\log R}))$ at large $R$. In particular it replaces the cost $W/\log W$ of the cited preprint's general estimate for $\log\log c$ by a smaller order. The proof uses a qualitative geometric semistability theorem with its exact numerical inequality. The only external size constant in the final passage is that of (4). We give no numerical value for its threshold.

The proof does not identify a cup, a Hodge lift or a marked comparison in the original theory. The losses in (3) and (6) remain substantial. Even deleting the rounding term in (7) leaves a square-root cost for a leg of large radical. A proof of the conjectural $H\le(1+\varepsilon)W+O_\varepsilon(1)$ would require much more.

[Checkpoint and source audit](../../checkpoints/CP-IR43-general-height.md)
