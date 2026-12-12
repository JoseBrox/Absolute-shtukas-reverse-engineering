# IR44 — A subpower height bound over number fields

**BN-01 and BN-07.** We extend the surface method to every number field. The bound is uniform in the degree and discriminant as specified below. In particular it applies when the large contribution to a height is archimedean. We do not assume a product-of-valuations estimate over the number field.

## 1. Statement

Let $K$ be a number field of degree $D$ with ring of integers $O_K$. Take $z\in K\setminus\{0,1\}$. Write $H=h(z)$ for the absolute logarithmic Weil height and

$$
 \mathfrak d=\frac{\log|\operatorname{disc} K|}{D},
 \qquad
 W=\frac1D\sum_{\mathfrak p\in S}\log N\mathfrak p,\qquad
 \ell=\log(10+W),
$$

where $S$ is the set of finite primes at which $z$ reduces to $0,1$ or $\infty$. Each prime occurs only once. In particular $W$ can be zero. We use $\log^+ x=\log\max(1,x)$ for $x\ge0$.

**Theorem IR44.1.** With an absolute effective implied constant,

$$
 \boxed{\displaystyle
 \log^+ H\ \le\
  \frac12\log|\operatorname{disc}K|+
  \frac{2D}{3}\frac{W\log\ell}{\ell}
  +O\!\left(D\left(1+\frac W\ell+
         \sqrt{(1+\mathfrak d)\log(2+\mathfrak d)}\right)\right).}
 \tag{1}
$$

For each fixed $K$ this gives $H\le (\prod_{\mathfrak p\in S}N\mathfrak p)^{o(1)}$ as $W\to\infty$. For an $S$-unit equation $x+y=1$ the same assertion applies to both heights with the product enlarged to the allowed finite support. For example, when $S$ is empty the height is bounded in terms of the degree and discriminant alone. This is a bound on the logarithm of the height. The conjecture would bound $H$ itself by a linear expression in $W$ and the field cost.

We use [IR42](44-two-modifications.md), including the arithmetic Bogomolov–Gieseker theorem and its smooth-metric proof of the modification formula. The counting argument builds on [IR43](45-general-height.md) and Pasten's common-residue construction there. Counting directly in fractional ideals avoids a choice of generators or a regulator. Section 4 gives a finite inequality retaining the distribution of exponents.

## 2. Arithmetic surface over the integers of $K$

Write $v_{\mathfrak p}$ for the integer-valued valuation and $S_0,S_1,S_\infty$ for the three disjoint parts of $S$. Use the notation

$$
 e_{\mathfrak p}=v_{\mathfrak p}(z),\qquad
 k_{\mathfrak p}=\max(v_{\mathfrak p}(1-z),0),\qquad
 B=\frac1D\sum_\mathfrak p k_{\mathfrak p}\log N\mathfrak p .
$$

At the embeddings $\sigma:K\to\mathbb C$, with each conjugate counted, set $z_\sigma=\sigma z$. Call the embedding close if $|z_\sigma-1|\le1/2$. Put

$$
 J_\sigma=\begin{cases}-\log|z_\sigma-1|&\text{if close},\\
                      0&\text{otherwise},\end{cases}
 \quad J=\frac1D\sum_\sigma J_\sigma,\qquad A=B+J.
$$

Then $|A-H|\le\log 4$, because $A$ differs from $h(1/(1-z))$ by at most $\log 2$ and $|h(1-z)-h(z)|\le\log 2$.

Fix an integer $d\ge2$ and rational weights $0<\alpha,\beta\le1$. For clarity $D$ denotes the field degree throughout. Suppose $\theta_i$ are rational numbers with pairwise circular distances at least $(\alpha+\beta)/d$. For $\lambda_i\in K^\times$ put

$$
 m_{\mathfrak p}=
 \begin{cases}
   \min_i(v_\mathfrak p(\lambda_i)-\theta_i e_\mathfrak p),
                      &\mathfrak p\notin S_1,\\
   \min\big(v_\mathfrak p(\lambda_1)+\alpha k_{\mathfrak p},
                   \min_{i>1}v_\mathfrak p(\lambda_i-\lambda_1)\big),
                      &\mathfrak p\in S_1.
 \end{cases}
$$

Take $v(0)=+\infty$. At each embedding let $v_i=(\sigma\lambda_i)\exp(-\theta_i\operatorname{Log} z_\sigma)$, using the branch zero at $1$ in the close case and any determination otherwise. Denote the arithmetic mean of these complex numbers by $v_*$ and set $\delta_\sigma=\exp(-\alpha J_\sigma)$. Define

$$
 P_\sigma^2=\sum_i|v_i-v_*|^2+d\,\delta_\sigma^2|v_*|^2,\qquad
 \mathcal H=\frac1D\left(\sum_\sigma\log P_\sigma
                       -\sum_\mathfrak p m_\mathfrak p\log N\mathfrak p\right).
 \tag{2}
$$

In the nonclose case $P_\sigma$ is simply the Euclidean norm of the $v_i$.

**Proposition IR44.2.** One has $\mathcal H\ge -K_0$, where

$$
 K_0=\frac{\alpha}{2\beta}\log d+\frac{\alpha A}{d}
        +\frac{d-1}{2d}\left(
             \frac{\alpha^2}{\beta}\log 8+
             \beta(A+\log 8)\right).
 \tag{3}
$$

Start with the $T$-line over $O_K$ completed to $\mathbb P^1$, and make the blowups of IR42 §2 at the three reductions of $z$. Denote the total transform of $[1]$ by $D_1$ and the strict section of $[z]$ by $F_z$. Near $F_z$ at $\mathfrak p$ a local equation is

$$
             U_\mathfrak p=(T-z)/\varpi_\mathfrak p^{\,|e_\mathfrak p|+
                              k_\mathfrak p-2(-e_\mathfrak p)_+}
                          =(T-z)/\varpi_\mathfrak p^{\,e_\mathfrak p+k_\mathfrak p},
 \tag{4}
$$

where $\varpi_\mathfrak p\in K$ has valuation one. For a pole use the chart in $1/T$ as in IR42. Both $T/z$ and $(T-1)/(z-1)$ are units near this section. Only finitely many of the powers in (4) are nontrivial. Thus one may adjoin the required radicals of the finitely many local equations, without needing a global generator of a number-field ideal. All the equations differ from $T-z$ by constants in $K^\times$.

Take the Galois closure of the Kummer cover as in IR42, including $t^N=T$ with $N\theta_i\in\mathbb Z$, roots giving the fractional powers of $T-1$ and (4), and the corresponding constant radicals of $z$ and $z-1$. Use finite normalization and projective surface resolution as there. Take the two modifications on the full Cartier divisors $\alpha\pi^*D_1,\beta\pi^*F_z$ in the frame $X_i=t^{N\theta_i}e_i$ with rows $1$ and $\lambda_i$ respectively. The local argument of IR42 §3 over each $O_{K,\mathfrak p}$ gives the stated exponents $m_\mathfrak p$ for the second image ideal after scalar extension, with valuations extending $v_\mathfrak p$. The proof of geometric semistability in IR42 §4 is unchanged, since it is over the algebraic closure. Normalize degrees by the generic degree of the map to $\mathbb P^1_K$ times $D$, including constant extensions.

## 3. The archimedean overlap

At an embedding which is not close, use radii $1/8,|z_\sigma|/8$ in the smooth construction of IR42 §5. The disks are disjoint since $1+|z_\sigma|\le2+|1-z_\sigma|<5|1-z_\sigma|$. At a close embedding use radii

$$
                  R_1=1,\qquad R_z=|1-z_\sigma|/2.
$$

The second disk then lies in $0<|T-1|\le3/4$, inside the region where the first log norm equals $\log|T-1|$ before weighting, for all sufficiently small smoothing parameters. Although the first disk contains $z_\sigma$, it avoids zero and on every component above it $t=\xi\exp((\operatorname{Log}T)/N)$ for a **single** $\xi\in\mu_N$. In particular the first quotient has the same constant row $(\xi^{-N\theta_i})_i$ on the thickenings over $1$ in that component. Use the orthogonal first modification as before.

On the second disk, a flat orthonormal frame of the modified bundle consists of a constant orthonormal basis of the kernel of this first row and a constant unit vector of its orthogonal complement multiplied by $(T-1)^\alpha$. Here any local branch can be used. This is exactly the twist by the negative of the first divisor with its assigned metric. In this frame the second quotient is constant modulo the second divisor near each point above $z_\sigma$, since the variations are divisible by $T-z_\sigma$ and $\beta\le1$. Each component over the second disk has one such center. After removing the phases of the first row, the norm squared of the second functional is the sum of the orthogonal squared norm and $\delta_\sigma^2$ times the squared norm in the mean direction. This is precisely $P_\sigma^2$ in (2). Set the norm of the section $1$ of the second image ideal to $P_\sigma^{-1}$. These metrics are compatible with complex conjugation. The two induced-metric exact sequences of IR42 §5 now apply on each disk, with unchanged cancellation of the second fundamental forms. On the complement of the second disk use the original metric on the first modified bundle in the split pair, even where that metric is varying.

We give the intersection check, with the weights and cover degree removed. The limiting first self-intersection is at least $-\log8$. The mixed intersection is $A$ because the first curvature vanishes on the support of the second Green function and the first log norm at $z_\sigma$ is $-J_\sigma$. For the second self-intersection use the rational normal frame $1/(T-z)$. At $\mathfrak p$ its valuation relative to $1/U_\mathfrak p$ is $-e_\mathfrak p-k_\mathfrak p$, and at $\sigma$ its norm is $1/R_z$. The limit is therefore

$$
  -B+\frac1D\sum_\sigma \log(R_z/|z_\sigma|)
     \ \ge\ -A-\log8,
$$

by the product formula. Indeed at close embeddings $|z_\sigma|\le3/2$. The remaining curvature integral tends to zero as in IR42 §6. Substitution of these three intersection estimates in the normalized discriminant calculation of IR42 §7 proves (3).

## 4. Counting with fractional ideals

Let $W_1=D^{-1}\sum_{\mathfrak p\in S_1}\log N\mathfrak p$ and $W'=W-W_1$. For an integer $M\ge2$ put

$$
 \begin{split}
 \mathfrak q&=\prod_{\mathfrak p\in S_1}
                     \mathfrak p^{\lfloor\alpha k_{\mathfrak p}\rfloor},
 \qquad \nu=\frac1D\log N\mathfrak q,\qquad
 \Delta=\frac{\alpha+\beta}{d},\\
 G_0&=K_0+\tfrac12\log d+\log3,\qquad
 E=G_0+\frac{W'}{M}+\frac{\mathfrak d}{2},\\
 m(u)&=\#\{\mathfrak p:|e_\mathfrak p|>e^u\},\qquad u\ge0 .
 \end{split}
$$

The ideal $\mathfrak q$ may be the unit ideal. We have $\nu+\alpha J\ge\alpha A-W_1$.

**Lemma IR44.3.** If $\nu+\alpha J>E+\log2$, then

$$
 \boxed{\displaystyle
 \log\frac1{\alpha+\beta}
 \le D(E+\log 8)+\log(4M)
            +\inf_{u\ge0}\big(u+m(u)\log M\big).}
 \tag{5}
$$

Fix $u\ge0$ and take $G>G_0$ sufficiently close to $G_0$ to retain the strict hypothesis with $G$ in its place. Take the labels $\theta_j=j\Delta$ for $0\le j\le\lfloor1/(2Me^u\Delta)\rfloor$. For each finite prime let $f_{j\mathfrak p}$ be a nearest integer to $\theta_j e_\mathfrak p$. Retain a largest box of errors $\epsilon_{j\mathfrak p}=f_{j\mathfrak p}-\theta_j e_\mathfrak p$ as in IR43 §2. There are at most $M^{m(u)}$ boxes, since for $|e_\mathfrak p|\le e^u$ the rounded exponent is zero. In the retained box each error range is at most $1/M$ and the label count is greater than

$$
                  \frac1{2Me^u\Delta M^{m(u)}} .
$$

Write

$$
 I_j=\prod_\mathfrak p\mathfrak p^{f_{j\mathfrak p}},\qquad
 \mu_j=\frac1D\sum_\mathfrak p\epsilon_{j\mathfrak p}\log N\mathfrak p,\qquad
 \mu=\frac1D\sum_\mathfrak p\min_j\epsilon_{j\mathfrak p}\log N\mathfrak p .
$$

Thus $\mu\le\mu_j\le\mu+W'/M$, and $N I_j=|N_{K/\mathbb Q}z|^{\theta_j}\exp(D\mu_j)$. Use the common scale $C=\exp(\mu+\nu-G)$. For label $j$ consider nonzero $\lambda\in I_j$ satisfying

$$
       |\sigma\lambda|\le |z_\sigma|^{\theta_j} C/\delta_\sigma
                       \quad\text{for all }\sigma.
 \tag{6}
$$

For each label the number is at least

$$
 \frac12\exp\!\left[D\left(\nu+\alpha J-G-\frac{W'}M
                                             -\frac{\mathfrak d}{2}\right)\right].
 \tag{7}
$$

Indeed embed the ideal as a real lattice with one complex copy per conjugate pair. Its covolume is $2^{-r_2}|\operatorname{disc}K|^{1/2} N I_j$ with $r_2$ complex pairs. The product body with **half** the radii of (6) has volume $(\pi/4)^{r_2}|N_{K/\mathbb Q}z|^{\theta_j} C^D e^{D\alpha J}$. The volume divided by the covolume is at least the exponential in (7) before the factor $1/2$. Averaging over a fundamental domain gives a translate containing at least this many lattice points. Subtract one of the points from all of them. The differences satisfy (6) and omitting zero costs at most half the count by the hypothesis. This proves (7) for arbitrary fractional ideals.

Group all pairs $(j,\lambda)$ by their residue modulo $\mathfrak q$, defined locally since $v_\mathfrak p(I_j)=0$ on $S_1$. At close embeddings also group by cells of diameter at most $C$ containing the complex numbers $v=(\sigma\lambda)\exp(-\theta_j\operatorname{Log} z_\sigma)$. There are at most $8^D e^{D\alpha J}$ choices of cells. To see this use intervals of length $C/2$ on the real coordinate or the two real coordinates of one representative per complex pair. The disk of radius $C/\delta_\sigma$ needs at most $8/\delta_\sigma$ intervals per real coordinate. At a real close embedding $z_\sigma>0$.

For a fixed label two distinct elements of one class would have a nonzero difference in $I_j\mathfrak q$. Its absolute norm would be at least $N I_j\,N\mathfrak q$, whereas (6) at the nonclose embeddings and the cells at the close ones bound its norm by

$$
        |N_{K/\mathbb Q}z|^{\theta_j}(2C)^D
         < N I_j\,N\mathfrak q ,
$$

since $G>\log2$ and $\mu\le\mu_j$. Hence the labels in each class are distinct.

If some class contained $d$ pairs, use their labels and coordinates in (2). For each close embedding the deviations from the mean have absolute value at most $C$ and $\delta_\sigma|v_*|\le C$. At a nonclose embedding each absolute value is at most $C$. Thus $P_\sigma\le 2\sqrt d\,C$ everywhere. The normalized finite sum of $m_\mathfrak p\log N\mathfrak p$ is at least $\mu+\nu$ by the common residue and membership in the respective $I_j$. Consequently

$$
                   \mathcal H\le \log2+\tfrac12\log d-G<-K_0,
$$

contradicting (3). There are at most $d-1$ pairs per class. Comparing (7) times the label count with $(d-1) N\mathfrak q\,8^D e^{D\alpha J}$, then substituting $\Delta=(\alpha+\beta)/d$ and letting $G$ decrease to $G_0$, proves (5). In particular the cost of the archimedean cells cancels in the count.

## 5. Proof of the general estimate

Let $U=10+W+\mathfrak d$. If $H$ is bounded by an absolute power of $U$, (1) follows immediately. It suffices to treat $H>U^4$ and $U$ sufficiently large. We may permute $0,1,\infty$ by replacing $z$ with $1-z$ or $z/(z-1)$ as needed to make $|S_1|$ largest among the three supports. Alternatively the six fractional linear transforms generated by $z\mapsto1-z$ and $z\mapsto1/z$ give all permutations. They preserve $S$ and change $H$ by at most $\log 2$. The new $H$ is still at least $U^4/2$.

Choose

$$
 d=\lceil\sqrt U\rceil,\quad M=\lceil\ell\rceil,\quad
 T=10U,\quad \alpha=T/A,\qquad \beta=\alpha\sqrt{\log d/T}.
$$

Approximate by rational weights with $\alpha$ approached from above. Then $\nu+\alpha J\ge T-W_1$ throughout the approximation. From (3),

$$
 K_0=O(\sqrt{U\log U}),\qquad
 E\le \frac{\mathfrak d}{2}+\frac{W}{\ell}+O(\sqrt{U\log U})
$$

at the limiting parameters, and the strict hypothesis of (5) holds with room to spare. Passing to the limit and using $u=0$ in (5) gives

$$
 \log H\le \tfrac12 D\mathfrak d
  +O\!\left(D(1+W/\ell+\sqrt{U\log U})\right)
  +\tfrac23|S|\log\lceil\ell\rceil .
 \tag{8}
$$

For precision in the last term, order the primes in $S$ by increasing norm. The $i$-th norm is at least $i/D$, because each rational prime has at most $D$ primes above it. Hence $W\ge s(\log s-1)$ for $s=|S|/D>0$, using $\log(|S|!)\ge |S|\log |S|-|S|$. It follows that

$$
 s\le \frac W\ell\left(1+O\!\left(\frac{\log\ell}{\ell}\right)\right)
$$

as $W$ tends to infinity, uniformly in $D$. Indeed for $s>W/\ell$ substitute $\log s\ge\log W-\log\ell$ in the preceding lower bound. For bounded $W$ one has $s=O(1)$. Now $\log\lceil\ell\rceil=\log\ell+O(1/\ell)$ and $(\log\ell)^2/\ell$ is bounded. Since $\sqrt{U\log U}=O(1+W/\ell+\sqrt{(1+\mathfrak d)\log(2+\mathfrak d)})$, (8) gives (1). All thresholds here are effective. When $U$ lies in a fixed bounded range, one may replace $U$ in the choice of parameters and the preliminary height test by a sufficiently large absolute constant, keeping $M=\lceil\ell\rceil$.

## 6. The smallest leg over the rationals

The field argument also sharpens [IR43](45-general-height.md). For $a\le b$, $a+b=c$, choose $z=c/b$ to target $a$. The only close place that can occur is the real one, and (5) still applies for $a=1$. The other two choices of IR43 also satisfy (5). In each case $A=\log c+O(1)$ and the support $S_1$ is that of the chosen modulus leg $n$. The height $h(z)$ is $\log c+O(1)$, exactly $\log c$ for $z=c/b$.

Write $P_{xy}=\sum_{p\mid xy}\log v_p(xy)$ for the two other legs. Repeat (5) with $d=M=\lceil\sqrt W\rceil$, $S_*=\sqrt{W\log W}$, $T=W_n+4S_*$, $\alpha=T/A$ and $\beta=\alpha\sqrt{\log d/T}$. We may take $H>W^4/2$ as above. The cost $E$ is at most $\sqrt{\tfrac12 W_n\log W}+O(\sqrt W)$ as in IR43 (6), and $\nu+\alpha J\ge4S_*$. The integral of $m(u)$ over $[0,\infty)$ is $P_{xy}$, so (5) gives, by the area estimate of IR43 (3),

$$
 \log\log c\ \le\ \sqrt{P_{xy}\log W}
              +\sqrt{\tfrac12 W_n\log W}+O(\sqrt W)
                         \qquad(n=a,b,c).
$$

We used $P_{xy}=O(W)$ from the published product bound in [IR43 (4)](45-general-height.md) to replace $2\log M$ by $\log W$ inside the square root. Averaging the three inequalities and applying concavity to each square root, the first mean square is controlled by $2P_{abc}/3$ and the second by $W/6$. Thus

$$
 \boxed{\displaystyle
 \log\log c\ \le\
 \left(\frac43+\frac1{\sqrt6}+o(1)\right)\sqrt{W\log W}.}
 \tag{9}
$$

This last step over $\mathbb Q$ uses Pasten's bound $P_{abc}\le(8/3+\varepsilon)W+O_\varepsilon(1)$. Sections 1–5 require no such estimate. This supplies a separate height theorem over number fields. The coefficients in the effective abc statements of the project and the original marked degree comparison remain open.

[Verification and dependency record](../../checkpoints/CP-IR44-number-fields.md)
