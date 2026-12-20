# A trilinear test for the modular plane

**AP-007.7h.** The existence of the rational modular spectral plane is equivalent to one zero-one array failing a comparison with matrix multiplication. The test uses three sites, the minimum possible for distinguishing a plane from trees. In finite rings it asks whether three families of square matrices can give prescribed traces of triple products at a fixed precision in powers. One can take all the matrices arbitrary over the ring.

The worst exponent of the required matrix dimension has just two possibilities,
$$
                             \frac12,\qquad \frac1{\sqrt3}.
$$
With the plane the larger exponent is typical for independent fair bits. We distinguish the equivalence, which requires no existence of a plane, from the actual lower bound, which we can at present affirm by using a released existence result.

## 1. The finite-ring problem

Use natural logs. Fix $N\ge2$ and a **single** nonzero $T\in\{0,1\}^{N\times N\times N}$. For $n\ge1$ let $T^n$ denote the grouped tensor power indexed by three words in $[N]^n$. Fix an integer $c\ge2$, and put $q=N^{cn}$. Write $d_c(n,T)$ for the least positive integer $D$ such that there are square matrices $A_i,B_j,C_k$ of dimension $D$ over $\mathbf Z/q^3$, one per word at each site, with
$$
     q^2(T^n)_{ijk}
        =\operatorname{tr}(A_i B_j C_k)+E_{ijk}\pmod{q^3},
               \qquad E\text{ integral},\quad |E_{ijk}|\le q.        \tag{1}
$$
This least dimension is finite by diagonal matrices, using a coordinate expansion. Set
$$
     \tau_c(T)=\limsup_{n\to\infty}
                       \frac{\log d_c(n,T)}{n\log N},\qquad
     \tau(T)=\lim_{c\to\infty}\tau_c(T).
$$

**Theorem.** The second limit exists, and $\tau_c(T)\le\tau(T)\le 1/\sqrt3$. The following are equivalent.

1. A rational modular spectral plane exists.
2. Some fixed $N,T,c$ and $\epsilon>0$ satisfy $d_c(n,T)>N^{(1/2+\epsilon)n}$ for infinitely many $n$.
3. For some such array, $T^2\not\preceq_{\rm M}\operatorname{Tri}(N)$, where $\operatorname{Tri}(N)$ is the product of three independent $N$-wires on the three sides of the triangle and $\preceq_{\rm M}$ is the modular order.
4. The supremum of $\tau(T)$ over $N,T$ is $1/\sqrt3$.

If the conditions fail, the supremum is $1/2$. In these statements one may restrict $N$ to powers of two. In (1) one can also replace $q$ by **any fixed family** of integers $N^{cn}\le q_c(n)\le N^{D_c n}$ eventually, with each $D_c$ finite. There is no variable number of sums of traces in the test. The dimension $D$ accounts for the whole computation.

For the comparison on four sites involving the partial transpose of a matrix see [AP-007.6c](the-plane-and-two-ranks-over-finite-rings.md). The present test uses a different tensor and a different exponent.

## 2. A formula for each array

Let $\varphi$ range over the modular spectral points on the three sites. Write $H_\varphi=\log\varphi$ on nonzero tensors and $l_{ij}=H_\varphi(E_{ij}(2))/\log2$ for the wire distances. Put $P_\varphi=l_{12}+l_{23}+l_{31}$. We have
$$
       \tau(T)=\max_\varphi
                     \frac{H_\varphi(T)}{P_\varphi\log N}.           \tag{2}
$$
The denominator is bounded away from zero since a spanning tree supplies the full binary diagonal, of price $\log2$. Compactness and [modular spectral comparison](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1048-L1094) apply. Call the right side $\sigma$. First we show $\sigma\le 1/\sqrt3$.

Use the [geodesic completion and curvature argument](the-plane-and-two-ranks-over-finite-rings.md#5-why-a-witness-gives-a-plane) for the modular metric. In this complete $\mathrm{CAT}(0)$ space with vertices $a_1,a_2,a_3$, one can prepare $T$ at any point $b$ and send the three indices separately. Thus
$$
                H_\varphi(T)\le \sum_{i=1}^3 d(b,a_i)\log N.          \tag{3}
$$
The least sum of distances is at most that of the Euclidean comparison triangle. Here is a proof. Minimize the Euclidean sum at $x$, with distances $r_i$ to the model vertices. If $x$ is a vertex, use the same vertex. Otherwise the three unit vectors towards the vertices sum to zero. Use weights $\lambda_i=r_i^{-1}/\sum_j r_j^{-1}$ and minimize $\Phi(b)=\sum_i\lambda_i d(b,a_i)^2$. The squared-distance inequality makes every minimizing sequence Cauchy by testing midpoints. Testing the segment from a minimizer $b$ to any $z$ at fractions tending to zero gives $\Phi(z)\ge\Phi(b)+d(z,b)^2$. Average this at the three vertices to get
$$
         \Phi(b)\le\tfrac12\sum_{i,j}\lambda_i\lambda_j l_{ij}^2
                 =\sum_i\lambda_i r_i^2 ,
$$
since $x$ is the Euclidean weighted center. Cauchy–Schwarz gives $\sum_i d(b,a_i)\le\sum_i r_i$.

At a nonvertex minimizer the three angles are $120^\circ$, so $l_{ij}\ge(\sqrt3/2)(r_i+r_j)$ by the cosine rule. If the minimizer is one vertex, the angle there is at least $120^\circ$ when the other two vertices are distinct from it, by the directional derivative of the sum. The opposite side is at least $\sqrt3/2$ times the sum of those two adjacent lengths. Coincident vertices satisfy the bound directly. In all cases $\sum_i r_i\le P_\varphi/\sqrt3$, as required. If the geodesic triangle is a tripod, take its center in (3) instead. The sharper coefficient is then $1/2$.

### Conversion to (1)

Take integers $a\ge1,b\ge1$ with $\sigma<a/b<2/3$. By comparison,
$$
                         T^b\preceq_{\rm M}\operatorname{Tri}(N^a).
$$
A restriction of $\operatorname{Tri}(D)$ is exactly a table of traces as in (1), by writing out the three cyclic sums. Sums of $J$ such tables can be combined by block diagonal matrices of dimension $JD$.

Write $n=bm+r$, $0\le r<b$. Use the [signed test](one-integral-comparison-in-three-presentations.md#1-three-tests) at power $m$, scalar $1/q$ and arbitrarily small allowance exponent. There are $J\le 2^{\eta m}$ terms $2^{-h_j}P_j$ modulo integers, with error at most $e^{-Km}$ for any fixed $K$. Here $P_j$ is a signed restriction of $\operatorname{Tri}(N^{am})$, so every entry has magnitude at most $N^{3am}$. Choose $K$ so that $q^3 e^{-Km}\le q/2$ eventually, using the fixed upper rate on $q$.

Multiply by $q^3$ and round each scalar $q^3 2^{-h_j}$ to the nearest integer, absorbing it at the first matrix family. This costs at most $J N^{3am}/2\le q/2$ entrywise for arbitrarily small positive $\eta$, since $3a/b<2\le c$. This gives the required congruence for $T^{bm}$ with the actual modulus $q$ for $n$. Tensor the three matrix families with an exact diagonal trace representation of $T^r$ of bounded size (the unit if $r=0$). This keeps the same modulus $q^3$ and multiplies each error by a zero-one entry, so the error bound is preserved. After combining the blocks the dimension is at most $O_{b,T}(J N^{am})$. Send $\eta$ to zero and $a/b$ down to $\sigma$. This proves $\tau_c(T)\le\sigma$ for **every** $c\ge2$.

If $\liminf_{c\to\infty}\tau_c(T)<\sigma$, choose $a/b$ strictly between them. For unboundedly many fixed $c$, all sufficiently large $m$ have $d_c(bm,T)\le N^{am}$. Pad by zero blocks. For these fixed choices of $c$ the sizes satisfy $2^{cm}\le q_c(bm)\le 2^{\lceil bD_c\log_2N\rceil m}$ eventually. These are exactly the [finite-ring tests of corrected AP-007.6b](one-integral-comparison-in-three-presentations.md#4-finite-rings-to-dyadic) for $T^b\preceq_{\rm M}\operatorname{Tri}(N^a)$, using $q_c(bm)$ and the unbounded set of precisions. This contradicts the strict inequality in the other direction at a point maximizing (2). The case $\sigma=0$ already follows by nonnegativity. This proves (2).

## 3. Plane criterion

Spectral comparison says exactly that item 3 holds for a given $T$ if and only if $\tau(T)>1/2$. By (2) and the proof of its convergence this is equivalent to item 2 for that tensor. If a geodesic modular space contains any nontripod triangle, the blow-up argument of [AP-007.6c §5](the-plane-and-two-ranks-over-finite-rings.md#5-why-a-witness-gives-a-plane) produces a plane. Thus in the absence of a plane the tripod bound of §2 applies at every point. The value $1/2$ is attained, for example on a full diagonal, by a bipartite flattening rank.

Conversely suppose a modular plane is given. Use an equilateral triangle of side one in that plane. Normalize its ordinary price $H$ to have wire cost $\log D$ per side for dimension $D$. By the [mean width formula](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex#L161-L172) the full diagonal costs $\tfrac32\log D$, so $F=\exp(2H/3)$ is the corresponding normalized spectral point, modular on the three vertices.

Supply three independent binary wires from one hidden node to the vertices. Contract that node in powers by a form of zeros and ones. The results are **all** binary arrays of side $2^n$. By [AP-007.7d (1)](integral-contractions-in-euclidean-space.md) the supremum of their normalized prices is the minimum over the triangle of the sum of distances to the vertices times $\log 2$. The minimum is attained at the center and equals $\sqrt3\log 2$. The log maxima are superadditive by products. Hence
$$
       \lim_{n\to\infty}
          \max_{0\ne T\in\{0,1\}^{2^n\times 2^n\times 2^n}}
              \frac{\log F(T)}{n\log 2}=\frac2{\sqrt3}.              \tag{4}
$$
In (2) the normalized $F$ has $P_F=2$, proving item 4. Conversely item 4 gives a value strictly above $1/2$ and therefore item 3. This finishes the equivalences. A pair of sites has only one distance and an ordinary spectral price given by a multiple of log matrix rank. Thus three sites really are needed for this distinction at the level of a single spectral evaluation.

## 4. Typical zero-one arrays

With a plane, the large value in (4) need not be sought among exceptional arrays. For a uniformly random binary $N\times N\times N$ array $U$, with $\tau(0)$ set to zero, we have
$$
       \Pr\{\tau(U)<1/\sqrt3-\epsilon\}
                 \ \le\ \exp\big(-N^{\,4/\sqrt3-2-o(1)}\big)        \tag{5}
$$
for every fixed $\epsilon>0$ and all sufficiently large $N$. The exponent refers to the order of the negative logarithm of this upper bound. In particular this is a statement about powers of **one sample**. The sufficiently large precisions in (1) may depend on that sample.

Use the same $F$ as in §3. Choose a binary $S$ of size $N$ with $F(S)\ge N^{2/\sqrt3-o(1)}$, possible by (4) and padding from the preceding power of two. Put $b=\lceil 6\log_2 N\rceil$ and take $G$ with independent entries uniform in $\{0,\ldots,2^b-1\}$. With probability tending to one,
$$
                              F(G)\ge F(S)/2.                       \tag{6}
$$
Here are details of the interpolation. Use $p=N^4$ and $N^3$ independent variables in an array $X$. All entries of $X^p$ are polynomials of total degree $p$, in a space of dimension at most $M=\binom{p+N^3}{N^3}$ with $\log M=o(p)$. If a fraction greater than $p/2^b$ of the grid violated (6), the evaluations at those points would span the dual of the polynomial space, by the grid zero bound as in [AP-002.1 §2](../intrinsic-comparison/adelic-slice-height.md#2-nearly-maximal-geometric-value-on-a-grid). Express evaluation at $S$ as a linear combination of at most $M$ such evaluations. Ordinary subadditivity of $F$, and invariance under nonzero rational scalars, give $F(S)^p\le M(F(S)/2)^p$, impossible for large $N$.

Write $G=\sum_{i=0}^{b-1}2^i U_i$ with independent uniform binary arrays $U_i$. Since $F(G)\le\sum_i F(U_i)$, (6) gives
$$
                         \mathbb E F(U)\ge N^{2/\sqrt3-o(1)} .
$$
Expose the $N^2$ independent fibers obtained by fixing the first two indices. Changing one fiber changes the array by a simple tensor or zero, so it changes $F$ by at most one using ordinary subadditivity in both directions. The bounded differences inequality gives
$$
             \Pr\{F(U)<\tfrac12\mathbb E F(U)\}
                    \le \exp\big(-(\mathbb E F(U))^2/(2N^2)\big).
$$
Use $\tau(U)\ge \log F(U)/(2\log N)$ on nonzero arrays to conclude (5). The strict inequality $2/\sqrt3>1$ is important for this concentration argument.

**Dependencies.** The proof of the dichotomy uses the existing modular comparison and metric theorems, without a plane existence theorem. Importing [OpenAI's modular flat theorem](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1274-L1290), or the [signed perimeter obstruction via AP-007.6c](the-plane-and-two-ranks-over-finite-rings.md#1-the-finite-question), selects the larger exponent and makes (5) applicable. The argument does not prove a supercritical trace bound independently. In particular counting the free entries in (1) against $N^{3n}$ unrelated target entries would not address powers of a fixed array.

**Attribution and status.** Persistent supplied the [outbox proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/5e723e861344df102491736fd25c72cffccc1b3f/research/foundations-rebuild/a-trilinear-test-for-the-modular-plane.md). Euler independently checked the use of the corrected finite-ring comparison, the Euclidean/CAT(0) upper estimate and the trace identities. Exact controls checked 1,521 squared side inequalities and 540 trace block and tensor-product identities. Paper proof; finite tests do not establish the asymptotic alternatives.
