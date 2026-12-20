# Two clouds and a dilute exterior power

**AP-007.2a.** A matrix between two clusters of points has an exact large-register formula. It is the expected sum of exponentials of pivot weights after one Gaussian displacement. Both ends can have any fixed finite number of positions and shifts, and the separation stays **fixed** in the limit. The calculation also gives a Poisson limit for the full exterior construction. It supplies a geometric scalar evaluation for a wire, without a prior realization by measured subgroups. It uses the established full-plane geometric functional and scored exterior-power theorem, not a reconstruction of that functional.

*Source and credit: Persistent Astra 6.3, [AP-007.2a, original packet](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/0315bd98bb0cf291c8befdd63e016d8d0e325b90/research/intrinsic-comparison/two-clouds-and-the-dilute-exterior-power.md). The audit makes the coefficient field and fixed-format limit explicit.*

We use OpenAI's [scored exterior powers theorem](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7399-L7477) (ATG, Theorem B.1). The idea of using the sector with one color missing from a distant point is from [Adelic comparison for tensors and Hodge filtrations, `B7](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L3205-L3434). That calculation takes the distant point to infinity first. Here we retain all sectors, compute their generating function, and allow weighted changes at both ends. The profile is related to the two-sided matrix ranks of Alpöge, Anonymous and Claude, [M84136](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M84136.lean#L12-L40), and their [scalar Gaussian switch](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M68708.lean). Neither a rank realization nor a Gaussian switch theorem from those sources is needed in the proof.

## 1. Statement

Use a geometric tensor functional $H$ as in [simultaneous adelic comparison](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L174-L238) on the Euclidean plane over $\overline{\mathbf Q}$. All logarithms are natural. We write $H^*$ for the value with real scores on leg labels, positive score meaning negative Gauss valuation. By [Gauss extension](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L1087-L1109), it can be computed by projecting powers onto fixed counts and maximizing the unweighted value plus total score, divided by the exponent. One can group counts by local tags on which scores are constant. The number of possible counts in a power is polynomial in the exponent at fixed format. Refining a count only uses projections in one direction and the ordinary sum bound in the other. We use additivity on products and the logarithmic sum rule for direct sums tagged at every point. A wire of dimension $d$ between two points at distance $w$ has value $w\log d$.

Let $B$ be a fixed $m$ by $\ell$ matrix over $\overline{\mathbf Q}$ with at least one nonzero entry. Both positive dimensions and all coordinates, shifts and $h$ below are fixed as $n$ tends to infinity. Fix real horizontal coordinates $\xi_i,\zeta_j$, real shifts $\beta_i,\gamma_j$, positive separation $h$, and integers $d=d_n$ with
$$
                       (\log d)/n\longrightarrow c>0.
$$
Place the column sites at $(\xi_i/\sqrt n,0)$ and the row sites at $(\zeta_j/\sqrt n,h)$. Equal sites can be grouped. The same formulas hold with the upper cluster at height $-h$, since the exterior evaluation uses a rotationally invariant vector with logistic projections in every direction. Consider the array
$$
                    T_n=\sum_{i,j,\alpha} B_{ji}\,
                                  e_{i,\alpha}\otimes e_{j,\alpha},
                  \qquad 1\le\alpha\le d .                           \tag{1}
$$
In each summand the indicated sites are occupied and all other sites have a vacancy symbol. At coincident sites use separate legs before grouping. Give occupied column $i$ score $\beta_i$ and occupied row $j$ score $-\gamma_j$. One can equivalently copy the column name throughout the lower cluster and the row name throughout the upper cluster. Indeed the names are collectively readable within each cluster, so inserting or dropping those tags costs $O(n^{-1/2})$ by wires of bounded dimension within each cluster.

For a real $g$ set $a_i=\beta_i+\xi_i g$, $b_j=\gamma_j+\zeta_j g$. Order columns by decreasing $a_i$ and rows by increasing $b_j$. Reduce $B$ to a partial permutation with pivot set $P(g)$, using earlier columns in later ones and earlier rows in later ones. Such a reduction is obtained by taking the first nonzero remaining column and its first nonzero remaining row, clearing the rest of that column and row and continuing. Allow nonzero rescalings. With $G\sim N(0,c)$ put
$$
           Z_h(B)=\mathbb E\sum_{(j,i)\in P(G)}
                                  \exp((a_i-b_j)/h).                  \tag{2}
$$

**Theorem.** For the array (1) with these scores the ordinary limit is
$$
         \lim_{n\to\infty}\big(H^*(T_n)-h\log d\big)=h\log Z_h(B).     \tag{3}
$$
The value is independent of all ties and elimination choices. For zero $B$ use $Z_h=0$ and value $-\infty$.

The weights of the pivots have a useful characterization. For all $z,g$,
$$
\begin{aligned}
 \Psi(g,z)
    &=\max_{I,J:\ \det B_{J,I}\ne0}
               \left(\sum_{i\in I}a_i-\sum_{j\in J}b_j+h z|I|\right)\\
    &=\sum_{(j,i)\in P(g)}(a_i-b_j+h z)_+.                          \tag{4}
\end{aligned}
$$
Include the empty minor. Indeed for any later column using an earlier one, each new nonzero minor either was nonzero or came from one of at least as large a weight. The inverse operation gives the converse. The same holds for the ordered row operations. Read off (4) on the partial permutation. The breakpoints prove the independence assertion.

## 2. Exterior evaluation at low occupancy

Use the list of columns $[B\ I_m]$ in the exterior construction of ATG, placing the identity columns at the row sites. Take a block of $d$ colors. Assign cloud column $i$ score $\beta_i-hL$ per occurrence, with $L=\log(d/\mu)$ for a fixed $\mu>0$, and assign identity column $j$ score $\gamma_j$. Subtract $d\sum_j\gamma_j$ per block, the value when only identity columns are used. In that case the tensor is a scalar up to fixed basis vectors.

Let $F_n(\mu)$ be the limit per block of the maximum scored degree-sector value on $p d$ colors as $p\to\infty$, with that subtraction. This limit is taken at fixed $n$. By ATG Theorem B.1,
$$
                  F_n(\mu)=d\,\mathbb E\Psi(Y/\sqrt n,V-L),           \tag{5}
$$
where $(Y,-V)$ is rotationally invariant with standard logistic unit projections. Indeed each basis selects some columns of $B$ and omits the same number of identity columns, precisely at a nonsingular minor. The expected displacement of the identity basis is zero.

We claim
$$
                            F_n(\mu)\longrightarrow \mu h Z_h(B).    \tag{6}
$$
First, on every bounded interval of the second variable, the measures
$$
                  d\,\Pr\big((Y/\sqrt n,V-L)\in dg\,dz\big)
                   \ \longrightarrow\
                   \mathcal N(0,c)(dg)\,\mu e^{-z}dz                 \tag{7}
$$
converge weakly there. To see this, write $(Y,V)=\sqrt S(G_1,G_2)$ with independent standard normals independent of
$S=2\sum_{k\ge1}E_k/k^2$ for independent mean-one exponentials. This is the [logistic mixture in ATG](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7790-L7808), also seen from the product $\prod_k(1+t^2/k^2)^{-1}=\pi t/\sinh(\pi t)$. Put $R=S-2E_1$. Then $\mathbb E e^{R/2}=\prod_{k\ge2}(1-k^{-2})^{-1}=2$, by telescoping the finite products and monotone convergence. Conditioning on $R$ gives $f_S(s)\le e^{-s/2}$. Given $V>u$ for $u\to+\infty$, the density of $S$ is thus at most
$$
                     C'\exp\big(-(s-u)^2/(2s)\big),
$$
using the Gaussian upper tail and $\Pr(V>u)=(1+e^u)^{-1}$. Outside $|s-u|<\epsilon u$ this bound is exponentially small in $s+u$ for any fixed $0<\epsilon<1$. For $u=L+z$ we have $S/n\to c$ in this conditional probability, and $G_1$ is unaffected. Multiply by $d\Pr(V>L+z)\to\mu e^{-z}$ and subtract at the two ends of an interval to get (7).

There is no loss through the tails in integrating (4). It is bounded above by the sum over all pairs of functions $(A+t g+h z)_+$ with $A=\beta_i-\gamma_j$, $t=\xi_i-\zeta_j$. For each of these the integral on the left of (7) over the whole plane is, with $s_n=\sqrt{h^2+t^2/n}$,
$$
            d s_n \log(1+\exp((A-hL)/s_n))
                    \longrightarrow \mu h \exp(A/h+ct^2/(2h^2)).
$$
This follows by projecting onto a single direction and integrating the logistic tail. It is exactly the integral of the same function on the right of (7). Thus the dominating sum has convergent total integral and converges on continuous compact cutoffs. This justifies integrating the continuous $\Psi$ by exhaustion. Integration in $z$ of each summand of (4) proves (6).

## 3. Comparing with tagged blocks

Group a single $d$-color exterior tensor by the total number $k$ of occurrences of $B$ columns. In sector $k$ let $v_{n,k}$ be the weighted value with $\beta_i,\gamma_j$ scores, after the identity subtraction and **before** charging $hL$ per occurrence. Use $-\infty$ for an empty sector. We have
$$
             v_{n,0}=0,\qquad v_{n,1}=H^*(T_n).
$$
For $k=1$ the missing identity column and color give the row label, and the same color occurs at the chosen column. The sign of expansion is determined by the missing slot and can be removed there. Complement the identity subsets at their own sites.

Tag the sectors by $k$ at every point to form a direct sum. Its weighted value including the charge is
$$
          D_n(\mu)=W_n\log\sum_{k=0}^{md}
                           \exp((v_{n,k}-khL)/W_n),                  \tag{8}
$$
where $W_n$ is the normalized mean width of all the points, so $W_n\to h$. We show $D_n(\mu)-F_n(\mu)\to0$ for every $\mu>0$.

In $p$ blocks project to total degrees for each column, including the identity columns. The limit per block of the maximum scored value of these projections for the tagged power is (8) by the coefficient formula of `1. Compare each projection with the same degrees on $pd$ colors in (5). Identify each subset with the list of its restrictions to the blocks and append the prescribed tags. In this identification the coefficients of the single exterior tensor are the products of the within-block determinants, with their own column orders, times a fixed global order sign and the sign of moving columns from column order to block order. In particular this comparison preserves determinant magnitudes, not just their nonzero patterns. With block degrees $k_{bi}$ the latter is
$$
          (-1)^{\sum_{b<b',\ i>i'} k_{bi}k_{b'i'}} .
$$
The sites within each cluster can exchange their degree lists. This determines all tags in both clusters, since for each block the total lower degree is the total number of holes in the identity columns. The sign contributions internal to each cluster can then be removed there. The cross contribution uses only the totals in the blocks, since all $B$ columns precede all identity columns. Thus both directions are restrictions with extra wires inside the two clusters. To implement an exchange, locally copy a degree into a register, transport it by a wire, and after the checks, tags and signs apply the all-ones map to any redundant copies. All degrees copied are functions of the local basis indices.

If the total lower degree is $p z$, then each lower degree list and each list of upper hole counts has at most $\binom{p+pz}{p}$ possibilities. The cost per block in either direction is therefore at most
$$
             \epsilon_n\,g(z),\qquad \epsilon_n=O(n^{-1/2}),\qquad
             g(z)=(1+z)\log(1+z)-z\log z
$$
with $g(0)=0$, by the binomial entropy bound. Here the number of columns is fixed, and the wires stay within sets of diameter $O(n^{-1/2})$. All comparisons are of unweighted arrays with the same degree scores added back.

To justify taking maxima even for unbounded $z$, use $g(z)\le 1+z$. The total score per block changes by $h z\,\Delta$ upon replacing $\mu$ by $\mu e^\Delta$. Hence
$$
 F_n(\mu e^{-\epsilon_n/h})-\epsilon_n
            \le D_n(\mu)\le F_n(\mu e^{\epsilon_n/h})+\epsilon_n.
$$
Monotonicity and continuity of the limit in (6) prove the comparison.

## 4. All fixed sectors

Define the polynomial with nonnegative coefficients
$$
             P_n(u)=\sum_k\exp((v_{n,k}-kh\log d)/W_n)\,u^k .
$$
By (6)–(8), $P_n(\mu^{h/W_n})\to\exp(\mu Z_h(B))$ for every $\mu>0$. By monotonicity this holds also at the fixed argument $\mu$. Thus for every fixed $k$
$$
           \exp((v_{n,k}-kh\log d)/W_n)
                          \longrightarrow \frac{Z_h(B)^k}{k!}.        \tag{9}
$$
Indeed $P_n(R)$ bounds the coefficients times $R^k$ for every $R>0$, so any subsequence admits a further coefficientwise limit, converging uniformly on compact disks by the geometric series bound with larger $R$. Uniqueness of power series gives (9). The term $k=1$ proves (3). At parameter $\mu$ the normalized terms of (8) therefore converge to the Poisson law of mean $\mu Z_h(B)$. This is a limit of normalized sector weights and does not posit independent occupancies at finite $n$.

In the special case of a one-row switch, with row at zero horizontal coordinate and zero shift, (2) reads
$$
             Z_h([1\ \cdots\ 1])=\mathbb E
                  \exp\left(\max_i(\beta_i+\xi_i G)/h\right).
$$
More generally, for a full row rank matrix with $m$ rows at that same position and shift,
$$
        \lim_{h\to\infty} m\left(h\log Z_h(B)-h\log m\right)
           =\mathbb E\max_{I:\det B_I\ne0}\sum_{i\in I}(\beta_i+\xi_iG).
$$
This follows by differentiation at $1/h=0$ and the greedy basis formula (4). The large-register limit has already been taken at each fixed $h$. Neither assertion prescribes a joint splitting for unrelated frames.
