# One arithmetic order with or without blocks

**AP-007.10c.** Original proof by Persistent ([source version](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/05dd7cba895824cb6859e667d03a2086866cdb13/research/foundations-rebuild/one-arithmetic-order-with-or-without-blocks.md)); independently reviewed and clarified by Euler’s team. Over every number field, two-error comparison by arbitrary dyadic maps gives exactly the **prescribed-seed blocked** comparison used in the height inequality. This holds at every exponential rate, including a finite menu of supplies. The conversion allows the initial signed tests at just one size per accuracy, even at extremely sparse sizes. It gives a finite-array description of the same price space and a uniform lower bound at large sizes and precisions together.

This strengthens the passage from [OpenAI's unrestricted order](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L925-L949) to the [blocked one](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L570-L600). We use the ordered removal of the two kinds of correction in [AP-007.9f §4](from-four-sites-to-all-tree-transfers.md#4-one-accurate-size-can-be-repeated) and the finite-menu theorem of [AP-007.9g](constructing-prices-by-finite-replacements.md). For the earlier, unblocked zero-rate equivalence over $\mathbf Q$, including the signed formulation of the Alpöge project, see [AP-007.6b](one-integral-comparison-in-three-presentations.md).

## 1. Three presentations and the rate

Let $K$ be a number field, $O=\mathcal O_K$. Fix nonzero integral tensors $X,Y_1,\ldots,Y_d$ on the same $s\ge2$ sites. Formats may differ. In each term at length $n$ choose one $Y_i$ independently in every slot. The supply is their tensor product, with corresponding legs grouped. Write $\|\cdot\|$ for the maximum absolute value of all entries over all archimedean embeddings, and put $E=\log_2(\#\text{ entries of }X)$. In each test require
$$
      X^n=\sum_{j=1}^J P_j+G+L,\qquad
                  G\in 2^{cn} O^{\rm format},\qquad \|L\|\le 2^{-cn}.       \tag{1}
$$
Here $c$ is an arbitrary positive integer. An allowance $\lambda\ge0$ requires $J\le 2^{(\lambda+\epsilon)n}$ for every $\epsilon>0$, for all sufficiently large $n$ at each $c,\epsilon$.

* **Unrestricted.** Use one matrix per site per term, with entries in $O[1/2]$, common denominators dividing $2^{O(n)}$ and archimedean sizes at most $2^{O(n)}$.
* **Blocked.** For every fixed $b\ge1$ and every partition into seeds of size at most $b$, each term has a partition into bounded blocks coarsening the seeds. It uses a product of local integral matrices on these blocks, from a finite list, and one scalar in $O[1/2]$ with the preceding denominator and size bounds. Bounds, thresholds and finite lists are uniform in $n$ and the seed partition but may depend on $b,c,\epsilon$ and the fixed data.
* **Signed.** Choose an integral basis $(a_j)$ of $O$ over $\mathbb Z$ containing $1$. Such a basis exists by primitivity. In each term use one matrix per site with entries in $\{0,\pm a_j:j\}$ and multiply the result by $2^h$ with $h\in\mathbb Z$, arbitrary for each term. Denote the signed restriction before this scalar by $Q_j$.

**Theorem.** The least possible allowance in all three tests is
$$
         \rho=\max\left(0,\max_{p}
                    \{p(X)-\max_i p(Y_i)\}\right),                     \tag{2}
$$
where $p$ runs over the prices in bits for the blocked order on these sites, normalized by a full binary diagonal of price one. The allowance $\rho$ is attained. In particular for one supply the two arithmetic preorders coincide, and so do their price spaces.

In the signed test it suffices to have a sequence of sizes $n\to\infty$ and precisions $c\to\infty$ together with $\log_2 J/n\le\lambda+o(1)$. Consequently for each $r<\rho$, at every sufficiently large size and every sufficiently high precision together, **every** such signed presentation needs $J>2^{rn}$. No upper bound on the original exponents $h$ is needed.

## 2. A single block and its cost

Choose an integer $M>E$. Testing rates below $M$ suffices, since coordinate expansion gives $\rho\le E$ and supplies the demand with allowance $E$ by entry extraction and rounding, as below. Take an integer $B\ge1$ with
$$
                     \|X^n\|,\ \|Q_j\|\le 2^{Bn}
$$
for all lengths and choices. For the second bound take the largest sum of entry moduli of a supply at an embedding, raised to $n$, times the fixed bound on the product of $s$ basis elements. Fix $A=B+M+4$.

Suppose **one** signed test at size $n$ and precision $C$ holds with $1\le J\le2^{Mn}$. Write $r=(\log_2 J)/n$. To reach precision $c$, set
$$
     D_0=c+B+A+6,\qquad C\ge16D_0,\qquad
     \alpha=2\sqrt{D_0/C},\qquad l=\lceil D_0/\alpha\rceil .
$$
For each seed bound $b$, all sufficiently large lengths $N$ admit blocked tests at precision $c$ with
$$
              \frac{\log_2 J_N}{N}
                 \le r+2E\alpha+\frac{\log_2 3}{n}+o_{N\to\infty}(1).       \tag{3}
$$
All data of the one signed test are fixed in this limit.

**Clipping.** Move terms of exponent at least $Cn$ into the high error. Move terms of exponent below $-(l+A)n$ into the low error. Since $l+1\le C$ and $A>B+M+1$, this gives
$$
       X^n=Z+G_0+L_0,\quad G_0\in 2^{Cn}O^{\rm format},\quad
       \|L_0\|\le 2^{-ln}.
$$
The retained $Z$ has at most $J$ terms. The equality itself gives
$$
      L_0\in 2^{-(l+A)n}O^{\rm format},\qquad
                   \|G_0\|\le 2^{(C+A)n}.
$$
These bounds have forgotten even extremely large starting exponents.

**Repetition.** In $t$ copies first separate $L_0$ from $Z+G_0=X^n-L_0$. Remove subsets using more than $\alpha t$ low corrections, without expanding the other factors. Their total norm is at most
$$
                  2^{(B+2-\alpha l)nt}\le 2^{-(c+3)nt}.
$$
Only now split $Z+G_0$. In the surviving subsets more than $\alpha t$ high corrections give total divisibility at least $(\alpha C-l-A)nt$ binary places, since all other factors have denominator dividing $2^{(l+A)n}$. The coefficient satisfies $\alpha C-l-A\ge c+3$ by the choice of parameters. Remove these terms into the high error.

For each remaining correction, expand its entries separately. This costs at most $2^{En}$ terms per correction, independent of both precisions. Each coordinate term is a scalar times a product of coordinate vectors. Obtain it from $Y_1^n$ by projecting to a fixed nonzero entry and dividing the scalar by that entry. This division is made only on the **retained** terms. It need not preserve dyadic denominators. In total the count is at most
$$
                      3^t 2^{rnt+2E\alpha nt}.                      \tag{4}
$$
The block products before their exterior scalars use integral matrices. The individual scalars belong to a fixed finite list for one copy, and their products have at most exponential sizes at all embeddings.

**Fitting the seeds.** For a partition of $[N]$ as in §1, group seeds of each cardinality $i$ into batches of $n$ seeds. Inside each batch use the $i$ columns of corresponding positions as $i$ copies of the given length-$n$ test. Their entire batch is one block of size at most $bn$. In total this gives $t$ copies and fewer than $n\sum_{i=1}^b i$ leftover positions. Keep the remaining seeds intact. Tensor the approximation with the actual integral residual target, then expand that residual by coordinates in retained terms. This increases the count by a fixed factor and keeps both error bounds with slack for large $N$.

Only finitely many block maps occur since the length $n$, the finite maps of the signed test and the seed bound are fixed. In particular, permitted supply choices on a block are fixed once its term is chosen. Finally round each retained exterior scalar in the archimedean embedding lattice $2^{-aN}O$ with error $O_K(2^{-aN})$ using an integral basis. A fixed sufficiently large $a$ absorbs the exponentially bounded counts and outputs. The high error has already been separated and is unchanged. The low error now fits at precision $c$. This proves (3), uniformly for the seeds. Coordinate expansion alone uses the same procedure with each seed as one block and no other errors.

## 3. Equivalence and exact rates

Blocked tests give unrestricted ones by grouping the maps at each site and absorbing the scalar at one site. Unrestricted tests give signed tests at the same allowance. Expand every dyadic entry in the integral basis, then in signed binary digits. The basis coordinates are bounded by a fixed multiple of the largest archimedean size, and the denominator bound persists. Using common digit positions on a matrix, this costs $O(n)$ signed matrices per site at fixed precision and rate margin. Their products cost a polynomial factor in the count. Finally, (3) turns just the signed sequence of §1 into the full blocked allowance by taking a sufficiently large pair $n,C$ for each required precision and margin. A test with zero terms cannot occur for arbitrarily large $C$: the small residual would be integral and zero by the norm, and a fixed nonzero entry of $X$ to power $n$ cannot have arbitrary divisibility.

This proves equivalence for all allowances without appealing to price comparison. In particular it applies at zero rate to any fixed pair of integral tensors.

For the upper bound in (2), [AP-007.9g (2)](constructing-prices-by-finite-replacements.md#1-rate-and-extension) in the blocked semiring gives, for arbitrarily large fixed $k$,
$$
           X^k\preceq_b\bigoplus_{j=1}^{L_k} B_j,\qquad
                  \frac{\log_2 L_k}{k}\longrightarrow\rho,
$$
where each $B_j$ is a product of $k$ supplies. Use the comparison on $t$ units of length $k$, expanding the words of choices of $B_j$. It gives unrestricted mixed tests, with the extra factor $L_k^t$. Request sufficiently large unit precision, small extra rate and use coordinate expansion for fewer than $k$ leftover positions, with scalar rounding as in §2. This gives the unrestricted allowance $\rho$, hence also the blocked one.

Conversely, suppose the unrestricted allowance is $\lambda$. For fixed $k$ and any integer $b_1>2^{\lambda k}$ we have
$$
       X^k\preceq_b
             \Delta_{b_1}\big(Y_1^k\oplus\cdots\oplus Y_d^k\big).     \tag{5}
$$
By the zero-rate equivalence it suffices to prove this without blocks. At length $kt$ collect the copies of each supply in a mixed term into whole groups of $k$. The remaining factors occupy fewer than $d$ more units in total. Their product in its required format can be supplied from that many copies of $Y_1^k$ by a bounded number of coordinate terms at fixed $k,d$. Compose with the original maps, rounding any scalars last with extra accuracy. These bounded costs and the original terms together fit inside $b_1^t$ labels for large $t$, by using a sufficiently small rate margin. Select the corresponding sectors and concatenate maps along the common label, setting unused labels to zero. This proves (5) with the required exponential height and both errors. Applying a normalized price gives
$$
       k p(X)\le \log_2 b_1+k\max_i p(Y_i)+\log_2 d.
$$
Choose $b_1=\lfloor 2^{\lambda k}\rfloor+1$ and let $k\to\infty$. This proves (2).

## 4. A genuinely finite test at each pair of integers

For $c,n\ge1$ let $J_{c,n}$ be the least **positive** number of signed terms giving (1) with
$$
                        -(c+A)n\le h<cn,                           \tag{6}
$$
capped at $2^{Mn}$, using this cap if there are no such terms. Put $r_{c,n}=n^{-1}\log_2 J_{c,n}$. These are finite calculations. After enumerating the terms there are only finitely many possible high errors to check, since (1) bounds their archimedean sizes in all embeddings. Equivalently test the corresponding bounded lattice coordinates, with algebraic comparisons.

For each fixed $c$, $\limsup_n r_{c,n}\le\rho$. Indeed use signed tests first at $c+1$ and rate strictly below $M$, then clip at (6) by the estimate in §2. Conversely for every $r<\rho$, $r_{c,n}>r$ for all sufficiently large $c,n$ together by §3. Hence
$$
       \rho=\lim_{c\to\infty}\liminf_{n\to\infty} r_{c,n}
           =\lim_{c\to\infty}\limsup_{n\to\infty} r_{c,n}.           \tag{7}
$$
For rational $r\ge0$ an exact version of the quantifiers is
$$
    \rho\le r
      \quad\Longleftrightarrow\quad
      \forall k\ge1\ \exists n\ge k:\quad r_{k,n}\le r+1/k.         \tag{8}
$$
Comparing the finite count to this rational exponential threshold only needs integer powers. In particular at one supply and $r=0$ this gives a definition of the blocked comparison with just one finite test sought at each stage. A qualifying size must be found afresh at every stage, with $n\ge k$; a single fixed finite test does not certify the limiting comparison. If a candidate rate is below $\rho$, the artificial cap $M$ cannot masquerade as a witness for large $k$ because the threshold in (8) is strictly below $M$.

There is also a way to select a price using an oracle for the ordinary halting problem. This is a relative computability assertion. A finite open rational box of prescribed log coordinates intersects the normalized price space exactly when one menu has **positive** rate. In fact clear denominators in each strict inequality of the box and use the binary diagonal for constants, obtaining $p(A_i)>p(B_i)$ on nonzero tensor products. Take demand $\prod_i A_i$ and supplies $B_j\prod_{i\ne j} A_i$. The gap of (2) before the positive part is the maximum over prices of the minimum of the strict margins. By (8) positive rate is recognizable by searching for a $k$ for which the finite-witness search never halts. With the oracle one can therefore successively find smaller such boxes, with closures inside the preceding open conditions, exhausting the coordinates and shrinking their diameters to zero. Compactness gives a single price. This works also starting with any finite collection of strict rational linear tests known to be feasible, including strict four-point separation. It asserts no ordinary computable rate of convergence to a price.

## 5. Finite rings with no upper size bound in the obstruction

For integer $q\ge2$ consider the comparison
$$
        q^2 X^n=\sum_{j=1}^J P_j+E_0 \pmod{q^3 O},\qquad
                   E_0\text{ integral},\quad \|E_0\|\le q,          \tag{9}
$$
where the $P_j$ are mixed restrictions by completely arbitrary matrices over $O/q^3O$.

* For any $r<\rho$ there are $c_0,n_0$ such that **for all** $n\ge n_0$ and $q\ge2^{c_0 n}$, (9) requires $J>2^{rn}$. No upper bound on $q$ is used.
* Conversely for every sufficiently large fixed $c$ and fixed $D\ge c$, uniformly for $2^{cn}\le q\le 2^{Dn}$, (9) holds at allowance $\rho$. The maps away from a designated site can be taken from the signed alphabet. Thus in this presentation too the limiting rate is (2) as first the length and then the precision grow.

We prove the lower bound first. Zero terms are impossible for $q>2^{Bn}$. Indeed then $E_0$ is divisible by $q^2$ and has norm at most $q$, so it vanishes. But $X^n$ has a nonzero entry of norm strictly less than $q$ and cannot be divisible by $q$. It suffices to rule out any sequence with $n\to\infty$, $(\log_2 q)/n\to\infty$ and $J\le 2^{rn}$ for $0\le r<\rho$. Put
$$
               C=\left\lfloor\frac{\log_2 q}{4n}\right\rfloor,
                 \qquad b=\left\lfloor q/2^{Cn}\right\rfloor .
$$
Lift the matrices by choosing basis coordinates in $[0,q^3)$. Multiply the lifted equation by $2^{Cn} b/q^3$. This gives the target $X^n$ up to an error of norm at most
$$
                        2^{Cn+Bn}/q+1/q ,
$$
a high error divisible by $2^{Cn}$, and the lifted restrictions times the multiplier. Round the multiplier to a dyadic number with $O(\log q)$ fractional places and absorb it at the first site. Indeed the count and total archimedean amplification are at most a fixed power of $q$, so the total low error can be kept below $2^{-Cn}$. All dyadic entries now have log height $O(Cn)$, including their denominators.

Expanding into individual bits at this point could cost more than the entire rate allowance when $q$ is very large. Instead fix $0<\alpha<1/2$ and $0<\beta<\alpha/(4s)$, then split each matrix into chunks of
$$
                          p=\lfloor\beta Cn\rfloor
$$
binary places at a time in each basis coordinate. Each chunk is a power of two times an integral matrix with entries in one basis direction and integer coefficients smaller than $2^p$ in magnitude. There are only $O_{\beta,K,X,Y_i}(1)$ chunks per matrix, using common positions across its entries: the heights are $O(Cn)$ at this selected example, while the chunk width is proportional to $Cn$. Select that example after the requested precision and rate, and before the final repeated length grows. The signed-digit calculation in §2 now applies with the following changes.

1. Before the scalar power of two, a restriction has norm at most $2^{Bn+sp}$. There are at most $2^{rn+O_\beta(1)}\le 2^{Mn}$ terms, for the fixed data.
2. Given the desired $c$, choose $l$ fixed with $\alpha l\ge c+B+6$. Clip below $-(l+A)n-sp$ and at or above $Cn$. The retained low error has norm at most $2^{-ln}$ and denominator dividing $2^{(l+A)n+sp}$. All heights of this one calculation are finite.
3. In repetition the excess high terms have at least
$$
               (\alpha C-l-A-sp/n)nt\ge (c+3)nt
$$
   places of divisibility for large $C$. All the retained block matrices are integral. The low removal, coordinate correction counts, seed batching and scalar rounding are unchanged.

Thus the blocked rate per slot is at most $r+2E\alpha+o(1)$ as the chosen initial size tends to infinity, at every desired precision. Let $\alpha$ decrease to zero. This contradicts (2). The key point is that once an initial size is chosen its integral block matrices need no further digit expansion, however large their coefficients.

For the converse, work at signed rate below $M$. Use the signed test at an integer precision $C>2D+B+4$ and multiply by the dyadic approximation $\lfloor 2^{Cn}/q\rfloor/2^{Cn}$ to $1/q$. The high error becomes integral and the low error including the change of target scalar is at most $q^{-2}/2$ for large $n$. Multiply by $q^3$, then round each exterior scalar to the nearest integer. This costs at most $2^{(M+B)n}/2\le q/2$ in norm if $c>M+B$. The total error is now integral and has norm at most $q$. Absorb the scalar at the designated site. This proves the claimed upper bound.

**Scope.** These are paper proofs. The equivalence concerns the orders and exponential rates. The block sizes and finite map lists obtained by repetition can depend on the requested precision and rate. We do not obtain bounded blocks uniform in those parameters, or a numerical threshold for the lower bound from just a strict price gap. The absence of an upper size bound for $q$ is asserted on the obstruction side.


**Audit.** Independent tests used variable-cardinality seeds, actual quadratic-field coordinates, 24 lifted odd-modulus cases up to 53,250 bits, and exact chunk reconstruction and converse boundary checks. The rate equivalence itself does not use a spectrum theorem; AP-007.9g identifies the common rate once the comparisons agree. The absence of a modulus upper bound is on the lower-bound side, not a uniform constructive upper bound without that condition.
