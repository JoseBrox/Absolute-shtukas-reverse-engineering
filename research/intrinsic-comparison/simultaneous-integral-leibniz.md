# Small integral Leibniz maps on simultaneous equations

**AP-005.3c · F0.7a / F0.7b.** A fixed number of rational values may share arbitrarily many primes. We compute the exact difference between the one-multiplier local condition of the Vojta proofs and the values of a genuine integral arithmetic derivative on all the given numbers. After imposing every multiplicative relation this difference has index polynomial in the logarithmic height.

Under the [external short-vector input](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L5316-L5339), we get short **integral bases** for the actual logarithmic value lattice on an effective finite stratification. The resulting determinant inequality allows arbitrary moving quotients and counts only primes detected on the quotient. The lattice calculation and the transfer from a given short basis are unconditional. See [Chapter 18](../../manuscript/18-arithmetic-differential-lattice.md) for Pasten's method and the distinction between the norm of the logarithmic values and the size of the prime coefficients.

This result is by the independent Astra researcher; the [original proof revision](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d75acb525889aaaa61fd6784fa0d2a7e3b2a5e97/research/intrinsic-comparison/simultaneous-integral-leibniz.md) records its provenance.

## 1. The actual value lattice

Fix $x=(x_1,\ldots,x_n)\in(\mathbb Q^\times)^n$. Put
$$
 \nu_p=(v_p(x_i))_i,\quad P=\{p:\nu_p\ne0\},\quad
 V=\operatorname{span}_{\mathbb Q}\{\nu_p:p\in P\},
 \quad H=1+\sum_i h(x_i).
$$
Here $h$ is the logarithmic height on $\mathbb P^1$. Thus $\sum_p\|\nu_p\|_1\le 2H/\log2$. A rational vector $u$ lies in $V$ iff it kills all multiplicative relations, meaning $a\cdot u=0$ whenever $a\in\mathbb Z^n$ and $x^a=\pm1$.

For integers $d_p$ supported on $P$ put
$$
   \partial(z)=z\sum_{p\in P}v_p(z)d_p/p
           \qquad(z\in\mathbb Q^\times),\qquad \partial(0)=0 .
$$
This takes integers to integers, satisfies Leibniz and has $\partial(p)=d_p$. At the given tuple its vector of logarithmic values belongs to
$$
        L=\sum_{p\in P}\mathbb Z\,\nu_p/p\ \subset V .
$$
Every element of $L$ occurs. For a polynomial equation $f(x)=0$, preservation to first order with coefficients held fixed is exactly
$\sum_i x_i f_{X_i}(x)u_i=0$. In particular for $a+b=c$ this is literal additivity. One can include specified constants as further coordinates and require zero velocity on them. We impose no unrestricted additivity on $\mathbb Z$.

Define the lattice of congruences in the same rational space by
$$
 \Lambda=\{u\in V:\quad u-\lambda_p\nu_p/p\in\mathbb Z_{(p)}^n
                  \text{ for some }\lambda_p\in\mathbb Z
                  \text{ at each prime }p\}.
$$
At a prime the multiplier is shared by the entire tuple. Write $V_{\mathbb Z}=V\cap\mathbb Z^n$, $c_p=\gcd(p,\nu_{p,1},\ldots,\nu_{p,n})$, $\beta_p=\nu_p/c_p$ for $p\in P$, and $\Gamma=\sum_p\mathbb Z\beta_p$.

**Theorem 1 (exact saturation).** The inclusion of $V_{\mathbb Z}$ induces
$$
               \Lambda/L\simeq V_{\mathbb Z}/\Gamma .                 \tag{1}
$$
The order is the gcd of the nonzero minors of size $r=\dim V$ of the matrix of columns $\beta_p$. It is at most $r!(2H/\log 2)^r$, with empty order one. For every rational $A\subset V$ put $L_A=L\cap A$, $\Lambda_A=\Lambda\cap A$ and $i_A=[\Lambda_A:L_A]$. If $A\subset W\subset V$ then
$$
                  i_A\mid i_W\mid [V_{\mathbb Z}:\Gamma].
$$

**Proof.** Subtract the sum of the indicated principal parts from $u\in\Lambda$. The remainder belongs to $V_{\mathbb Z}$ since all other summands are integral at a given prime. Conversely $L+V_{\mathbb Z}\subset\Lambda$. In an integral sum $\sum_p d_p\nu_p/p$, integrality forces $(p/c_p)\mid d_p$ separately at each prime. Thus $L\cap V_{\mathbb Z}=\Gamma$. The index follows by Smith normal form, and each intersection quotient injects into the next. $\square$

### Size of the prime coefficients

There is a subset $P_0\subset P$ of size at most $r+\log_2(r!(2H/\log2)^r)$, depending only on the tuple, such that every $u\in L$ has a representation satisfying
$$
 \frac{|d_p|}p\le \frac12\quad(p\notin P_0),\qquad
 \max_p\frac{|d_p|}p\le C_n H^{2n}(1+\|u\|).                         \tag{2}
$$
For $r=0$ take the zero map. Otherwise choose $r$ independent $\beta_p$ and an invertible row minor of absolute determinant $\Delta$. Their lattice has index at most $\Delta$ in $V_{\mathbb Z}$. Adjoin columns strictly enlarging it until they generate $\Gamma$. Each step at least halves the index, giving the asserted size of $P_0$.

Start with any representation of $u$. Reduce each $d_p$ modulo $p/c_p$ to a nearest residue. The remainder to be represented belongs to $\Gamma$, of norm at most $\|u\|+H/\log 2$. Modulo the initial lattice, choose coefficients of the added columns of magnitude at most $\Delta$, by reducing each modulo the order of its class. Their contribution has norm at most $2\Delta H/\log 2$. Solve for the initial columns by Cramer's rule, using the chosen minor. The coefficients are bounded by
$$
 \frac{r!(2H/\log2)^{r-1}}{\Delta}
                  \big(\|u\|+(1+2\Delta)H/\log2\big).
$$
Adding one $\beta_p$ changes $d_p$ by $p/c_p$. This proves (2).

## 2. Intersecting with all multiplicative relations at once

Suppose a rational subspace $E\subset\mathbb Q^n$ has a basis $u_j$ of Euclidean norms at most $B\ge1$ satisfying the congruence in the definition of $\Lambda$, without the requirement $u_j\in V$. Put
$$
             W=E\cap V,\qquad s=\dim E-\dim W .
$$

**Theorem 2.** The full lattice $L_W$ has a $\mathbb Z$-basis of norms at most
$$
                         C_n H^{n(n+1)} B^{s+1}.                     \tag{3}
$$
In particular the number, coefficients and height of the multiplicative relations need no independent bounds.

**Proof.** Use a rank $r$ minor of the valuation matrix to give integral rows spanning $V^\perp$, by solving for pivot coordinates against each free coordinate in turn and clearing that minor. In rank zero use the identity. All entries of the resulting matrix $C$ have size at most $C_n H^r$. The key observation is
$$
                         C u_j\in\mathbb Z^{n-r}.
$$
Indeed $C\nu_p=0$ kills the common principal part at every prime. Thus $M=(Cu_j)_j$ is an **integer** matrix of rank $s$ with entries bounded by $C_n H^r B$. A rank $s$ minor and Cramer's rule give a rational kernel basis with integral coordinates of magnitude at most $C_n(H^r B)^s$, also for $s=0$. Taking these combinations of the $u_j$ gives independent vectors spanning $W$ in $\Lambda_W$. Multiply by the order in (1), at most $C_n H^r$, to obtain independent vectors in $L_W$ of the stated size.

For completeness let $z_1,\ldots,z_k$ be such vectors with norms at most $M_0$. Intersect $L_W$ with the successive rational spans. At step $i$ project orthogonally to the complement of the previous span inside the current one. The image is cyclic with generator of length at most $\|z_i\|$. Lift that generator. By subtracting integer combinations of $z_1,\ldots,z_{i-1}$ its component in the previous span has norm at most $(i-1)M_0/2$. These lifts form a lattice basis by the exact sequences of the flag. Absorb the dimension factor into $C_n$. $\square$

For example take $x=(2,2^k)$ on the vertical line with first coordinate fixed. Then $E=\mathbb Q(0,1)$, $V=\mathbb Q(1,k)$ and $W=0$. Although an integral tangent direction satisfies all local congruences, no nonzero genuine logarithmic value vector respects that equation. Removing the intersection with $V$ would give a false assertion even on a line.

## 3. Global theorem for a fixed family of equations

**Theorem 3.** Assume [OpenAI's short-vector theorem](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L5316-L5339). Given $n$, finitely many constructible subsets of the rational split torus defined over $\mathbb Q$, and rational $\epsilon>0$, there is an effective finite smooth partition refining them with the following property at **every rational point** $x$. For its stratum $S$ take
$$
          E=\{(v_i/x_i)_i:v\in T_x S\},\qquad W=E\cap V .
$$
Then $L_W$ has a $\mathbb Z$-basis of logarithmic value vectors of genuine integral Leibniz maps satisfying
$$
             \|u\|,\quad \max_p|\partial(p)|/p
                      \ \le C_{n,\epsilon}\exp(\epsilon H).           \tag{4}
$$
The bound $1/2$ of (2) holds off the same $P_0$ for every basis vector. The rank is exactly the dimension of the intersection of the stratum tangent with the tangent of the translate through $x$ of the subtorus cut out by **all** its multiplicative relations. In particular it is at least $\dim S+r-n$. At a multiplicatively independent point the rank is $\dim S$.

**Proof.** Apply [the stratification theorem](stratified-tangent-tensors.md) to $(\mathbb P^1)^n$ with its coordinate boundary, the standard log frames $d\log X_i$, Euclidean metric and Segre height $\sum h(x_i)$. At rational points its Euler condition at each prime is exactly the congruence used in Theorem 2. For primes omitted in the construction ordinary integrality suffices. Take $\rho=\epsilon/(2n+2)$. The resulting vectors have $B\le\exp(\rho H)$. Apply (3), then (2), and absorb the fixed polynomial in $H$ into $C_{n,\epsilon}\exp(\epsilon H/2)$. The constants may be taken independent of the constructible subsets since the partition can absorb arbitrary fixed operator bounds. The rank calculation follows by differentiating the character equations. $\square$

For a fixed smooth irreducible locus one can consequently use its full tangent away from one effective proper closed subset. At exceptional points the equations of the stratum are essential. Formula (4) controls the *relative* prime coefficients $|\partial(p)|/p$. It gives no uniform subpower bound for the unscaled $|\partial(p)|$.

## 4. A height inequality for moving quotients

For rational $A\subset V$ let $h_{\wedge}(A)$ be the logarithm of the Euclidean covolume of $A\cap\mathbb Z^n$ in $A$, equal to the log norm of the primitive Plücker vector. Let $\bar A_p\subset\mathbb F_p^n$ be the reduction of that saturated lattice. Then **unconditionally**
$$
 \log\operatorname{covol}(L_A)
   = h_{\wedge}(A)
      -\sum_{p:\ 0\ne\bar\nu_p\in\bar A_p}\log p+\log i_A.            \tag{5}
$$
At $p$, the congruence enlarges the ordinary lattice in $A$ by one residue line exactly when $\bar\nu_p$ is nonzero and belongs to $\bar A_p$. In that case divide a lift in $A\cap\mathbb Z^n$ by $p$. Otherwise there is no enlargement. Lifts at different primes give all combinations independently. This gives (5) by (1).

In the notation of Theorem 3, for **every** rational $A\subset W$, with no bound on its height, we obtain
$$
 \boxed{
  h_{\wedge}(W)-h_{\wedge}(A)+\log(i_W/i_A)
   \le \sum_{p:\ \bar\nu_p\in\bar W_p\setminus\bar A_p}\log p
            +(\dim W-\dim A)(\epsilon H+\log C_{n,\epsilon}).}     \tag{6}
$$
Indeed subtract the two identities (5). The difference is the log covolume of the orthogonal projection of $L_W$ to $W/A$ since $L_W\cap A=L_A$. Select independent images of the short basis. They generate a sublattice and their product of norms bounds its covolume. This proves (6). In particular $i_W/i_A$ is a positive integer on the **left** of the inequality. A prime common to many coordinates is counted at most once and only when its whole order vector survives the two tests.

### Linear systems and the original triple

On a smooth locus given by independent linear equations $Mx=0$ with integral matrix $M$ of row rank $q$, away from the exceptional locus use $E=\ker M\operatorname{diag}(x)$. If the coordinates are multiplicatively independent integers, take $A=0$, so $W=E$ and
$$
 h_\wedge(W)=
 \log\frac{\left(\sum_{|I|=q}\det(M_I)^2\prod_{i\in I}x_i^2\right)^{1/2}}
 {\gcd_{|I|=q}(\det(M_I)\prod_{i\in I}x_i)}.
$$
This follows by taking the primitive exterior vector of the row space and its orthogonal complement. For dependent coordinates the same construction applies to the stacked rows of $M\operatorname{diag}(x)$ and an integral basis of the relation space, after discarding dependent rows.

For a primitive $a+b=c$ with all entries greater than one the disjoint prime supports give $V=\mathbb Q^3$. With the full equation tangent $W=(a,b,-c)^\perp$ take the scaling line $A=\mathbb Q(1,1,1)$. The height difference is $\tfrac12\log((a^2+b^2+c^2)/3)$. The prime condition is $p\mid abc$ and $p\nmid v_p(abc)$. The quotient is exactly the logarithmic value quotient in [AD2](../../manuscript/18-arithmetic-differential-lattice.md). In its notation, comparison of the two exact covolumes gives
$$
           \eta=(i_W/i_A)\prod_{\substack{p\mid abc\\ p\mid v_p(abc)}}p .
$$
This identity has no exceptional set. To see the short-basis assertion for the full equation tangent uniformly in these triples, stratify the **ratio** $t=a/c$ on the curve $(t,1-t)$ in the two-dimensional torus. All but finitely many ratios retain the curve tangent. Lift a nonzero short logarithmic vector $(u,v)$ to $(u,v,0)$. At $p$ its common principal part is $\lambda_p(\nu_p-v_p(c)\mathbf1)/p$. Add $z\mathbf1$, where $z$ is the sum of $\lambda_p v_p(c)/p$ over $p\mid c$, adjusted by an integer to have absolute value at most $1/2$. This supplies the correct principal part at every prime. Together with $\mathbf1$ it gives a short basis to which (3) applies. Finitely many exceptional ratios give finitely many primitive triples. If one summand equals one, subtract the corresponding coordinate of the lift from every coordinate instead. This enforces the missing value, corrects the principal parts and spans the resulting rank-one $W$. The double unit triple has zero lattice.

Thus under the cited short-vector hypothesis the smallest nonzero logarithmic quotient vector of Chapter 18 is subpower for every nontrivial primitive triple. The new general assertion is the simultaneous lattice and moving quotient formula (6), including shared primes and arbitrary multiplicative dependencies.
