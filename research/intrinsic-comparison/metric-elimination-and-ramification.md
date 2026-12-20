# Eliminating the metric in filtered jet heights

**AP-005.2 · F0.7a / F0.7b.** We give an exact optimization theorem for the weighted-frame inequality used in *Peano Proofs*. It removes all the archimedean metrics, including off-diagonal choices between blocks. Two specializations recover the determinant functional of the ordered comparison, one with an explicit distribution of flag incidences. As an application we obtain a height inequality for **every** coprime $A+B=C$. A prime that divides its own multiplicity has weight zero in the resulting radical. The other prime contributions decay with multiplicity.

We distinguish the two proofs under review. In *Fermat's Last Theorem with $\Sigma_1$ induction* the [bounded case](https://github.com/elliotglazer/peano-proofs/blob/e945f985cb5703a533e0c36dc94038e7cdee061b/releases/flt-isigma1-v1.0.0/flt.tex#L2431-L2485) uses Wiles's theorem externally, after reducing the exponent and all bases to one fixed box. The authors [record that the full expansion has not been generated](https://github.com/elliotglazer/peano-proofs/blob/e945f985cb5703a533e0c36dc94038e7cdee061b/verification/public/gaps.md#L11-L15). In *Fermat's Last Theorem in Peano arithmetic*, the [direct proof](https://github.com/elliotglazer/peano-proofs/blob/e945f985cb5703a533e0c36dc94038e7cdee061b/releases/v1.26.0/flt.tex#L99-L133) uses descents at $3,4,5$ and a volume comparison for exponents at least seven. The sixth exponent reduces to three. We use the latter comparison as an **external hypothesis**, following [the proof of the one-mark lemma](https://github.com/elliotglazer/peano-proofs/blob/e945f985cb5703a533e0c36dc94038e7cdee061b/releases/v1.26.0/flt.tex#L625-L834) back to its weighted-frame input. The source is Elliot Glazer's *Peano Proofs*, [public-v1.43.0](https://github.com/elliotglazer/peano-proofs/blob/e945f985cb5703a533e0c36dc94038e7cdee061b/README.md#L5-L9), a proposed informal derivation. All deductions here are paper mathematics. We do not claim a formalization or an independent proof of the volume comparison.

This result is by the independent Astra researcher; the [original proof revision](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a372efe641b209d09deadf98336102d250a3d40e/research/intrinsic-comparison/metric-elimination-and-ramification.md) records its provenance.

## 1. Removing the metrics on all blocks

Use the notation of [*Filtered jets and tensor heights in Peano arithmetic*, Volume comparison and Weighted frames](https://github.com/elliotglazer/peano-proofs/blob/e945f985cb5703a533e0c36dc94038e7cdee061b/releases/v1.26.0/height.tex#L12370-L12491). There are rows $L_i$ in ordered blocks of sizes $r_h=1,2$ over a number field of degree $e$. Work at one embedding, so all rows below are complex. Divide the source inequality by $e$. Set $\rho_i=R_i/e$ for each positive packet, where $R_i$ is the integral of its order against reciprocal frequency length, summed over embeddings. Use the source $\Delta_h$, the block mass per coordinate. At each two-dimensional block put $f_{vh}=\alpha_v$ for the first row of the unimodular flag, and $a_{vh}=n_v w_{vh}$ for the place-weighted difference between its two weights. Drop zero weights. Use no flags on scalar blocks. Put
$$
     W_h=\sum_v a_{vh},\qquad \sigma_h=\Delta_h+W_h/2 .
$$
Let $G$ be the Gram matrix on rows and $G_h$ the quotient Gram matrix on the $h$th prefix modulo the preceding prefix. In particular $G_h$ is generally different from the $h$th diagonal block of $G$. Set $x_i=t_i^2$ for the frame scales. The full metric-dependent expression at this embedding is
$$
  \mathcal M=\tfrac12\left[
      -\sum_h\sigma_h\log\det G_h
        +\sum_{v,h} a_{vh}\log(f_{vh}G_h f_{vh}^*)
        -\sum_i\rho_i\log x_i\right],\qquad
       G^{-1}\ \succeq\ B(x):=\sum_i x_i L_i^*L_i.                    \tag{1}
$$
For a flag with determinant one the product of successive flag lengths is $\sqrt{\det G_h}$. For a unimodular number-field flag with determinant $d$, the product at an embedding is $|d|\sqrt{\det G_h}$. The extra logarithmic term is independent of the metric and cancels in the normalized sum over embeddings by the product formula. The frame condition is on the dual metric. All terms independent of these variables remain as in the source.

For a positive semidefinite matrix $B$ let $B_{[h]}$ be the Schur complement of the **later** blocks in the principal tail starting at $h$. Its quadratic form is the minimum over the later coordinates with the block-$h$ coordinate fixed and all earlier ones zero. This also defines it in the singular case. Put $C_h(y)=\sum_v y_{vh} f_{vh}^* f_{vh}$.

**Theorem 1.** The infimum of (1) is
$$
 \frac12\inf_{x,y>0}\left\{
     \sum_h\Psi_{\sigma_h}\big(B(x)_{[h]},C_h(y)\big)
      -\sum_i\rho_i\log x_i
      +\sum_{v,h}a_{vh}\left(\log\frac{a_{vh}}{y_{vh}}-1\right)
                    \right\}.                                     \tag{2}
$$
Here $\Psi_0=0$ in the case $\sigma=0,C=0$ that occurs. For $\sigma>0,B>0$, write $d_j$ for the eigenvalues of $B^{-1/2}CB^{-1/2}$. Then
$$
 \Psi_\sigma(B,C)=\sigma\log\det B+\sum_j
 \begin{cases}
     d_j,&d_j\le \sigma,\\
     \sigma(1+\log(d_j/\sigma)),&d_j\ge\sigma .
 \end{cases}                                                       \tag{3}
$$
For singular $B$ take the decreasing limit from $B+\epsilon I$. Only scalar and two-dimensional spectral calculations enter here. Optimize separately at one member of each conjugate pair and conjugate the choices at the other. At a real embedding the data and the block reconstruction are real, so the spectral minimizers and limiting choices can be taken real symmetric.

**Proof.** Write $P=G^{-1}$. Block elimination gives $G_h^{-1}=P_{[h]}$. Every $P\succeq B$ has $P_{[h]}\succeq B_{[h]}$ by the minimum description. Conversely, **all** positive definite choices $P_h\succeq B_{[h]}$ occur simultaneously. Indeed by elimination from the end,
$$
 B=U\,\operatorname{diag}(B_{[h]})\,U^*
$$
for a unit block upper triangular $U$. For a singular last diagonal block the cross block vanishes on its kernel by positivity, so the same step works by inversion on its range. Replace the diagonal pivots by $P_h$ with this same $U$. The result dominates $B$ and has the prescribed pivots.

Next use $a\log u=\inf_{y>0}\{yu+a\log(a/y)-a\}$ in (1). Thus the remaining block infimum is
$$
    \inf_{P_h>0,\ P_h\succeq B_{[h]}}
       \big(\sigma_h\log\det P_h+\operatorname{tr}(C_h P_h^{-1})\big).
$$
For a positive lower bound $B$ put $T=B^{1/2}P_h^{-1}B^{1/2}$. Then $0<T\preceq I$. In an eigenbasis of the matrix defining $d_j$, dropping the off-diagonal entries of $T$ leaves the trace term unchanged and can only increase the determinant. The minimum in each eigenline of $-\sigma\log t+d_j t$ is at $t=\min(1,\sigma/d_j)$, taking $t=1$ for $d_j=0$. This gives (3). For a singular bound every feasible $P_h$ can be replaced by $P_h+\epsilon I$, proving the asserted limit. This proves (2). The proof is finite-dimensional, with no stationarity or attainment assumption on the outer infimum.

## 2. Determinants at the common interface

For a list of columns $V$ of full row rank, use
$$
  K_V(b)=\tfrac12\inf_{z>0}\left(\log\det(V\operatorname{diag}(z)V^*)-b\cdot\log z\right).
$$
This is exactly the functional of [AP-003.1](ordered-determinant-and-filtered-columns.md), now at one archimedean embedding. By Cauchy–Binet it is the maximum of mean log absolute basis minor plus half the basis entropy with marginals $b$. We use the extended value $-\infty$ when the constraints are infeasible. To recall the finite duality, the log of a sum of exponentials is the maximum of the mean exponent plus entropy over probability vectors. As a function of the prescribed mean incidence, the constrained maximum is concave and upper semicontinuous by compactness, so taking the infimum of affine majorants recovers it even on the boundary. All entropy formulas below use this same argument.

* **One unflagged block.** Put $R=\sum_i\rho_i>0$ and $V=(L_i^*)_i$. The block has $\Delta=R/r$. If the rows span, (2) is simply $\Delta K_V(\rho/\Delta)$. The same identity for an unflagged single block of any size follows from (1), as a matrix assertion. In the source the block size is at most two.
* **One marked row in a two-dimensional block.** Let the list of rows $u_j$ be the mark and all the flags, with masses $m_j$ respectively $R$ and $a_v$. Put $\sigma=\tfrac12\sum m_j$ and $V=(u_j^*)_j$. Then the optimal metric cost is
$$
             \sigma K_V(m/\sigma)
                  +\tfrac12\sum_j m_j\log(m_j/\sigma).                \tag{4}
$$
Indeed the frame bound is sharp at $x=1/(LGL^*)$, and by homogeneity we may take $\det G=1$. The cost is then $\sum_j m_j\log\|u_j\|_G$. Linearize all the logarithms as above. The infimum of $\operatorname{tr}(G V\operatorname{diag}(z)V^*)$ at determinant one is $2\sqrt{\det(V\operatorname{diag}(z)V^*)}$. Optimizing the common scale of $z$ gives (4). Here the stability requirement is precisely feasibility of the basis marginals. Necessity follows since a basis contains at most one row on any line. For sufficiency, arrange the line masses as consecutive arcs on a circle of circumference $2\sigma$, subdividing into their individual rows. Pair a uniform point with its antipode. Each line has length at most $\sigma$ and the marginal inclusion probability of row $j$ is $m_j/\sigma$.
* **Several packets with total flag weight $W\le R$ in the same plane.** For spanning $L_i$, the optimal cost is half the infimum over $x_i>0$ of
$$
 \frac{R-W}{2}\log\sum_{i<j}x_ix_j\,|\det(L_i,L_j)|^2
  +\sum_v a_v\log\sum_i x_i\,|\det(f_v,L_i)|^2
  -\sum_i\rho_i\log x_i .                                           \tag{5}
$$
Indeed in this dimension $fP^{-1}f^*=(f\operatorname{adj}(P)f^*)/\det P$, with the numerator a positive linear function of $P$. The residual coefficient of $\log\det P$ is $(R-W)/2$. Therefore $P=B(x)$ minimizes at each $x$. Expanding both determinants gives (5). In the dual, allocate mass $(R-W)/2$ on unordered packet pairs and $a_v$ on partners of flag $v$, using only nonsingular pairs. Require total incidence $\rho_i$ at each packet. Add the weighted log minors and half the mass times the entropy of each normalized list. The maximum is the desired cost, with zero-mass lists omitted. A single spanning pair or a rank-one limit may also be read from (2) without dividing by a zero determinant.

These identities give a common source of determinant bounds in the measured submodule comparison and the filtered jet volume argument. They identify a shared operation. They do not identify their underlying categories or imply either volume theorem from the other.

## 3. A one-mark inequality with the full interaction

Let $\lambda$ be a primitive integral row of length two. At finitely many primes choose a unimodular integer row basis $(\alpha_p,\beta_p)$, writing $\lambda=a_p\alpha_p+b_p\beta_p$ with $p\nmid a_p$ and $b_p\ne0$. Let
$$
 m_p=v_p(b_p),\quad c_p=m_p\log p,\qquad
 d_p=(m_p-1+v_p(m_p))\log p \quad(m_p>0)
$$
and take $d_p=+\infty$ at $m_p=0$. Fix $1<L\le2$, set $z=1-1/L$ and $r=2z$. Give $\lambda$ mass $r$ and the flags masses $w_p\ge0$. Require each line to carry at most half the total, and call (4) for this list $\mathcal M_*$. Assuming the source comparison, we have
$$
 \sum_p\int_1^L\min\{u w_p,d_p,2c_p-u w_p\}\,\frac{du}{u^2}
                      \ \le\ \mathcal M_*+r C(L),                    \tag{6}
$$
where $g(x)=x\log x$ with $g(0)=0$, $\gamma$ is Euler's constant, and
$$
 C(L)=\log L-\gamma-\log(2\pi)
 +\frac{-g(1-z)-g(z)}z
 -\frac{g(2)+g(2-2z)-2g(2-z)}{2z}.
$$
In particular
$$
                      C(2)=\log(27/(8\pi))-\gamma .
$$

**Local calculation.** At most one frequency is active on each prime orbit in $[1,L)$, apart from endpoints. In [the two pivots](https://github.com/elliotglazer/peano-proofs/blob/e945f985cb5703a533e0c36dc94038e7cdee061b/releases/v1.26.0/flt.tex#L654-L716) write $p=P+\xi$ in the evaluation ring with $P=[p^\flat]$ and $b_p/a_p=p^{m_p}u_0$ for a rational $p$-unit $u_0$. The coefficient of $\xi$ in $u_0((P+\xi)^{m_p}-P^{m_p})$ modulo $\xi^2$ has evaluated valuation exactly $d_p$. At frequency $u$ the first pivot has value $l=\min(u w_p/2,c_p-u w_p/2)$. Eliminate using that column, multiply it on the kernel by $\xi$, then divide the outputs by $\xi$ for the next reading. The options on evaluation have values $l$ and $d_p-l$. For the second choice of first pivot the extra multiplier has valuation $u w_p-c_p$, giving the same expression. Thus the sum is $\min(2l,d_p)$. The critical distinction from the uniform FLT lower bound is the retained $v_p(m_p)$ term. The relative different term in [the change of coefficients](https://github.com/elliotglazer/peano-proofs/blob/e945f985cb5703a533e0c36dc94038e7cdee061b/releases/v1.26.0/height.tex#L9140-L9150) is independent of the flag weights.

**Global calculation.** Use the two identical indicator leaves of the [Gaussian-field argument](https://github.com/elliotglazer/peano-proofs/blob/e945f985cb5703a533e0c36dc94038e7cdee061b/releases/v1.26.0/flt.tex#L718-L804) on $[1,L)$, with the same rational mark at both embeddings. Then $R(q)/e=r$, $B(q)/e=2\log L$ and $\Delta=r/2$, so the block term after division by $e$ is $r\log L$. The finite contacts cancel by identical leaves. The local different contributes $2zD_E$ on both sides. The packet cost remaining apart from the row norm is $4A_\Gamma(\mathbf1_{[1,L)})/e$. The two reciprocal intervals are both $[1-z,1]$. The [conjugate interaction](https://github.com/elliotglazer/peano-proofs/blob/e945f985cb5703a533e0c36dc94038e7cdee061b/releases/v1.26.0/height.tex#L5550-L5585) has integral
$$
 \iint_{[1-z,1]^2}\frac{ds\,dt}{s+t}=g(2)+g(2-2z)-2g(2-z).
$$
It occurs once for the two embeddings. Combining it with the endpoint terms and [the gamma normalization](https://github.com/elliotglazer/peano-proofs/blob/e945f985cb5703a533e0c36dc94038e7cdee061b/releases/v1.26.0/height.tex#L12350-L12367) gives $rC(L)$ including the block term. This keeps the interaction dropped in [the direct FLT proof](https://github.com/elliotglazer/peano-proofs/blob/e945f985cb5703a533e0c36dc94038e7cdee061b/releases/v1.26.0/flt.tex#L806-L834). Apply (4) to eliminate the metric. Equivalently, one can bound the right side of (6) from above using any determinant-one row Gram matrix and replacing $\mathcal M_*$ by $r\log\|\lambda\|+\sum_p w_p\log\|\alpha_p\|$.

## 4. A weighted radical for every rational triple

Let $A,B$ be coprime positive integers, $C=A+B$, $H=\log C$. For $m\ge1$ put
$$
 S=\tfrac14\log(4/3),\quad q=e^{-S},\quad
 \eta_{p,m}=\begin{cases}0&p\mid m,\\1&p\nmid m,\end{cases}
 \quad u_{p,m}=1-\eta_{p,m}/m .
$$
Define
$$
 F(u)=\begin{cases}
        u(q-\tfrac12),&0\le u\le 2/(1+2q),\\
        \sqrt{2q u(2-u)}-1,&2/(1+2q)\le u\le1,
       \end{cases}\qquad
 c_*=\gamma-\log(27/(8\pi))-S .
$$
Here $c_*=0.4336297\ldots$ and $F(1)=0.3642616\ldots$.

**Theorem 2.** Under the same comparison hypothesis,
$$
 \boxed{\quad
   \sum_{p^m\parallel ABC} m F(u_{p,m})\log p
            \le \tfrac12\log(A^2+AB+B^2)-c_* .
      \quad}                                                         \tag{7}
$$
There is no lower bound on $H$ and no stability hypothesis on the triple.

**Proof.** Take $L=2$, $\lambda=(A,B)$ and the three flags $(0,1),(1,0),(1,-1)$ at primes dividing $A,B,C$ respectively, with [the unimodular completions](https://github.com/elliotglazer/peano-proofs/blob/e945f985cb5703a533e0c36dc94038e7cdee061b/releases/v1.26.0/flt.tex#L887-L899). Take Gram matrix
$$
   \frac{2}{\sqrt3}\begin{pmatrix}1&1/2\\1/2&1\end{pmatrix}.
$$
The three flag log lengths are $S$ and the marked log length is $S+\tfrac12\log(A^2+AB+B^2)$. Dividing each local summand including the flag charge by $c_p$, set $a=w_p/c_p$. Its exact maximum is
$$
 \max_{a\ge0}\left\{\int_1^2\min(ta,u,2-ta)\,\frac{dt}{t^2}-aS\right\}
          =F(u),\qquad u=u_{p,m}.
$$
Indeed cap $d_p/c_p$ at one, as the minimum of the other entries never exceeds one. The objective is concave. If only the first break $u/a$ is inside $[1,2]$, the derivative is $\log(u/a)-S$. The solution $a=qu$ is in that regime exactly for $0<u\le2/(1+2q)$. With both breaks inside, the derivative is $\log(u(2-u)/(2a^2))-S$, giving $a=\sqrt{qu(2-u)/2}$. These include the meeting case and at $u=0$ take $a=0$. Integration at the two optima gives the formula. Thus if stable we can apply (6) with precisely these weights.

To check the other cases put $W=\sum_p w_p$. Each chosen $a$ is at most $1/\sqrt2$. Each flag line has mass at most $H/\sqrt2$, and the mark is a distinct line of mass one. The left side of (7) is at most $(\log2-S)W$ by the first entry in the minimum. The right side is at least $H-S-c_*$ by $AB\le C^2/4$.
If $W<1$, for $C\ge4$ this gives the result since $\log2>c_*$. For $C=2,3$ all multiplicities are one and the left side vanishes. If a flag line violates stability then $W<\sqrt2 H-1$, giving (7) as well, since $\sqrt2(\log2-S)<1$ and $\log2-S>S+c_*$. These strict checks follow already from $0.69<\log2<0.70$, $0.07<S<0.08$ and $0.43<c_*<0.44$. For example one can bound $\gamma$ between $H_{1000}-\log1000-1/1000$ and $H_{1000}-\log1000$ by integral comparison of the harmonic sum. This proves the theorem.

**Interpretation.** Define
$$
 \nu_p(m)=m\left(1-\frac{F(u_{p,m})}{F(1)}\right),\qquad
          \mathcal R(N)=\prod_{p^m\parallel N}p^{\nu_p(m)} .
$$
Then
$$
 \log\mathcal R(ABC)\ge
 \log(ABC)-\frac{\log(A^2+AB+B^2)}{2F(1)}+\frac{c_*}{F(1)} .           \tag{8}
$$
The weight is zero for $p\mid m$, one at $m=1$, and $0.81787\ldots,0.63574\ldots$ at $m=2,3$ when $p\nmid m$. For $m\ge4$ with $p\nmid m$ it is exactly
$$
 \frac{\sqrt{2q}}{F(1)\,m(1+\sqrt{1-1/m^2})}.
$$
In particular $1\le\mathcal R(N)\le\operatorname{rad}(N)$. This arithmetic weight uses the same local derivative mechanism as the [good-prime pivot calculation for the Beal covers](openai-beal-good-prime-pivot-optima-and-marked-ramification.md). It is defined on all primitive triples and uses no covering curve. The height term in (8) can dominate $\log(ABC)$ for an unbalanced triple. This is not a uniform abc exponent.

## 5. A gap between powers

For coprime integers $1\le Y<Z$, let $n\ge4$ and $Y^n\ge Z^n/2$. Write $A=Z^n-Y^n$, $H=n\log Z$ and $F_j=F(1-1/j)$. Then (7) gives the explicit estimate
$$
 \log\mathcal R(A)\ge
   \left(1-\frac1n+\frac{2F_n-1}{F(1)}\right)H+
        \log(n/2)+\frac{c_*-F_n\log 2}{F(1)} .                       \tag{9}
$$
Indeed the two powers each have rate at least $F_n$. Their log heights sum to at least $2H-\log2$, and $A\ge n(Z-1)^{n-1}\ge(n/2)Z^{n-1}$. These facts substituted into (7) prove (9). The coefficient of $H$ tends to $3-1/F(1)=0.25472\ldots$.

More particularly, $A$ cannot be $j$-full (all positive prime multiplicities at least $j$) as soon as
$$
                       2F_n+(1-1/n)F_j\ge1.
$$
The same substitution in (7) would give a left side at least $H-F_n\log2+F_j\log(n/2)>H-c_*$. This holds for $(j,n)=(3,23),(4,10),(5,8),(7,7)$ and larger entries, by monotonicity. For the tightest two examples one may use $F_3>0.28706$, $F_{23}>0.36296$ and $F_7>0.35026$, which follow by squaring positive rational bounds for the radicals. The last case contains the large-exponent range of the direct FLT argument even with a $7$-full difference. The weighted statement (9) also applies when the difference has many primes of small order.

These deductions use the actual filtered comparison in the stated one-mark setting. They do not prove Beal's conjecture, the small-exponent descents, or a primitive recursive modulus for a limiting construction.
