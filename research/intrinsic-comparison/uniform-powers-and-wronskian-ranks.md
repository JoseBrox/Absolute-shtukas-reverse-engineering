# CP107-R. Uniform powers and the ranks of three osculating flags

[Checkpoint](../../checkpoints/CP-107-six-cuts-and-uniform-powers.md) · [Harmonic model](four-letter-filtrations.md) · [Arithmetic construction](six-cuts-by-integral-paths.md)

## Result and domain

On **one** four-letter block we give another rational rank limit. It works for all the chains and all fixed rational matrix tests of CP105 on that block. Independent replication of the block, with the same moves across the tested columns, preserves the limiting joint ranks. This includes every fixed number of copies and extra jointly split independent Gaussian contexts. The proof uses binary forms and a Wronskian. It gives an explicit maximum over subspaces of the small space of row variables. In particular three flags on each limiting constituent have the large-dimension **generic** ranks even for tests involving many cuts.

This changes the approximating sequence. We do not identify it with the harmonic limit or assert its power law when a test involves several independently powered, overlapping nonsplit blocks. CP105 remains the stronger result on that last question. The link to the arithmetic note is the generic-rank conclusion, not an integral change of basis on the tensor power.

## 1. A uniform estimate for linear systems

Let $V$ be a rational space of dimension $s$, $d=m+1$, and take three different finite rational points $z_i$ of the affine line. At each point let
$$
       D_{i,0}\supseteq D_{i,1}\supseteq\cdots\supseteq D_{i,m}
                    \quad\text{in } V^* .
$$
We require the coefficient of order $j$ in the Taylor expansion of a $V$-valued polynomial $f$ of degree at most $m$ at $z_i$ to be killed by $D_{i,j}$. Let $N$ be the solution dimension. For $W\subseteq V$ put
$$
 c(W)=\sum_{i,j}\dim(D_{i,j}|_W),\qquad
 b(W)=d\dim W-c(W),\qquad B=\max_{W\subseteq V} b(W).
$$
Then
$$
                   B\le N\le B+3s^2 .                              \tag{1}
$$
This bound is uniform even in the number and positions of the jumps.

The lower bound just counts equations on $W$. Write $\mu=\max_{W\ne0} b(W)/\dim W$ when $s>0$. A useful preliminary estimate is
$$
                         N\le s\max(0,\mu+3s).
$$
Indeed, a nonzero solution vanishing to additional order $h$ at a fourth point takes values in a smallest constant space $W$ of some dimension $u$. Its $u$ components there are linearly independent. At any $z_i$ choose dual coordinates adapted to the decreasing restrictions to $W$. Their required orders sum to the corresponding part of $c(W)$. The Wronskian of the components changes by a constant under these basis changes. It is nonzero in characteristic zero (row reduce to distinct degrees and use the Vandermonde leading coefficient). With $e=u(u-1)/2$, its degree is at most $um-e$. Its three orders sum to at least $c(W)-3e$, and the fourth order is at least $uh-e$. Therefore
$$
                 h\le b(W)/u-1+3(u-1)/2.
$$
Order $h=\max(0,\lfloor\mu+3s\rfloor)$ excludes any such solution and costs at most $sh$ linear conditions. This proves the preliminary estimate.

If $\mu\le0$ we are done. Otherwise take a maximizing nonzero $U$ for the slope. For the restricted problem on $U$ the same maximal slope holds, so its dimension is at most $b(U)+3(\dim U)^2$. Project to $V/U$, imposing there the necessary conditions $D_{i,j}\cap U^\perp$. For each $W\supseteq U$ their cost on $W/U$ equals $c(W)-c(U)$ by restriction of linear forms. Its maximum surplus is at most $B-b(U)$. Induction on dimension gives (1), including zero-dimensional quotients. No surjectivity of the projected solution map is used.

**Application to diagrams.** For $E$ of dimension $d$, consider unknowns in $V\otimes E$ subject to conditions $\ell(f)\in U$ for specified row forms and specified steps from three flags. Constant row equations can first be solved on $V$. If $U$ has codimension $a$ on flag $i$, insert $\ell$ in the span $D_{i,j}$ exactly for $0\le j<a$. For arbitrary flags, a basis adapted separately to each one gives the same lower bound $B$. For $E$ the binary forms of degree $m$, take the steps divisible by the corresponding linear factor to order $a$. By a projective change of variables all three points can be made finite. These are precisely the polynomial conditions above. Consequently even the minimum dimension over all flag triples lies between $B$ and $B+3s^2$. A generic triple achieves the minimum by nonvanishing of a maximal minor. This argument works with repeated steps and zero or full spaces.

Any fixed row diagram using sums, meets, images, inverse images and rational row maps can be computed by such systems. Introduce a variable for each witness to membership in a sum or an image and impose the equality of the two descriptions at a meet. The dimension of a projected solution is the dimension before projection less that with the output set to zero. This also handles distances by adjoining the appropriate joins and meets. Apply (1) separately before subtraction. After division by $d$, the answer is piecewise linear and continuous up to $O_s(1/d)$ in the normalized cut dimensions. Indeed only finitely many integer vectors of restricted dimensions occur for the fixed list of row forms on its finitely many levels. The maximum uses the same feasible vectors at nearby normalized cutoffs, allowing intervals of length zero. Equivalently, moving a cut by one position changes a system dimension by at most the number of its occurrences.

## 2. Equal replicas on a four-letter block

Use the scalar vectors $u_x$, amplitudes $b_x\ge0$ and three marked directions of [CP105, Sections 1–2](four-letter-filtrations.md). Retain the Gaussian scalar center $G(u_x)$. On $(\mathbb Q^2)^{\otimes n}$ use deterministic weights $\pm1/\sqrt n$ in each position multiplied by $b_x$, with positive sign on the marked direction. Equivalently average $n$ iid Gaussian centers with factor $1/\sqrt n$ and use one binary coefficient per center. The scalar reading has exactly the required law. The binary reading now tends to normal by the central limit theorem. Any two flags split with identical or opposite signs as appropriate. Thus the same pair covariances, including degeneracies, and the same compatible-chain laws hold in the limit. The discrete information flag is scalar. Scaling, shifts and simultaneous relabelings act exactly as in CP105. A zero amplitude simply selects zero or full according to the scalar reading, including ties.

The rational Boolean strings in [CP106-B, Section 3](six-row-boolean-certificate.md) give the simultaneous decomposition
$$
 \bigoplus_{j=0}^{\lfloor n/2\rfloor}
 (\operatorname{Sym}^{n-2j}\mathbb Q^2\otimes\det^j)^{\oplus h_j},
 \qquad h_j=\binom nj-\binom n{j-1}.
$$
Indeed the two triangular one-parameter subgroups act by exponentials of the up and down operators there, and diagonal matrices act by the weights of the levels. These generate the group, so the same strings work for all three orientations. On the string of degree $m=n-2j$ the binary scores before scaling by $b_x$ are $(m-2a)/\sqrt n$ for $0\le a\le m$. The first $k$ terms span binary forms divisible by the marked linear factor to order $m+1-k$. The determinant twist is common and immaterial to subspaces.

Sample a string with probability $(m+1)h_j/2^n$. Then $m/\sqrt n$ converges in law to $R$ with density
$$
                       \sqrt{2/\pi}\,r^2e^{-r^2/2},\qquad r>0 .
$$
For example $h_j=\binom nj(m+1)/(n-j+1)$. Stirling's formula on compact positive $r$ intervals gives the displayed density times the mesh $2/\sqrt n$ for the probabilities. The density integrates to one, so no mass remains at the endpoints. The total normalized error from (1) is bounded by $3s^2\sum h_j/2^n=O_s(n^{-1/2})$ per system.

Independently draw $G$ and $R$. At threshold $t$ the conditional dimension fraction is
$$
              u_x(t)=\left[\frac12+
                    \frac{G(u_x)-t}{2b_xR}\right]_{[0,1]}           \tag{2}
$$
for $b_x>0$, with brackets denoting clipping. Here $u_x$ inside $G$ denotes the scalar vector, and $u_x(t)$ the fraction. For zero amplitude use the scalar rule above. Roundoff of a string endpoint disappears in the limit. Formula (1) divided by $d$ with these fractions, followed by expectation, therefore gives all the ranks in the stated language. One can equivalently take the rank completion of the sequence as in CP105 Section 6. The limit on fixed generated diagrams is independent of the chosen ultrafilter.

**Power.** On $q$ independent copies undo each prescribed relabeling simultaneously across columns. Their scaled convolution is exactly the same model with $qn$ positions and a Gaussian center of the original joint law. This is a joint identity, even with repeated or different cuts of all three orientations. Taking the just-proved limit proves the matrix power identity for this packet. Independent contexts already split on the common list can be treated by conditioning on their split word. Their Gaussian limiting shifts are unchanged by disjoint replication, and scalar ties use the same deterministic rule. In particular one may take exactly Gaussian split contexts. This argument gives no freedom to set independently different scale ratios on several nonsplit blocks in an interacting diagram.

## 3. A numerical invariant of genuine noncommutation

For the three balanced zero cuts choose units in which $G$ in (2) is a single standard normal and $b=1$. At equal fraction $u$ a generic triple of subspaces has pair intersections of fraction $(2u-1)_+$ and sum of fraction $\min(3u,1)$. Thus by the three-subspace decomposition of CP106-D its mass of plane summands is $2(3\min(u,1-u)-1)_+$. The same ranks hold by (1). Here this mass is $(1-3|G|/R)_+$. The ratio $G/R$ has density $2/(\pi(1+x^2)^2)$ by direct integration. Hence the total plane mass is
$$
       \frac4\pi\int_0^{1/3}\frac{1-3x}{(1+x^2)^2}\,dx
                           =\frac2\pi\arctan(1/3).
$$
This is approximately $0.20483$. It is a calculation in this replacement model. CP106's $1/6$ was a lower bound in another model. The two numbers do not separate the models.

For background on the classical Wronskian criterion see Bostan and Dumas, [*Wronskians and linear independence*](https://arxiv.org/abs/1301.6598). The quantitative estimate and its application above are proved here. No abstract existence theorem for a rank system or arithmetic degree enters.
