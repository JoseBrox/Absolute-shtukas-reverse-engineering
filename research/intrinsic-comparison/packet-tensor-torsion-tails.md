# Which torsion heights survive the external packet tensor?

**Proved and independently reviewed on CP121-C ordinary packet quotients.** Suppose both input representatives have bounded normalized log torsion. Then the product-normalized Tor output has no contribution escaping to larger primes or depths: its raw limiting log torsion equals the sum of its fixed-prime fixed-depth masses. For tensor, any such escape comes exactly from the two free-rank contributions. Neither assertion defines an unrestricted height on the packet quotient.

## Setup

Use the [external packet tensor](packet-product-size-tensor.md) at input sizes $b_n,c_n$ and output size $b_nc_n$, with a common nonprincipal ultrafilter $\mathcal U$. Let $x_{p,h,n}$ be the number of cyclic $p$-primary summands of $X_n$ of exponent at least $h$, divided by $b_n$. Define $y_{p,h,n}$ for $Y$ with divisor $c_n$. Also write $\rho_X(n)=\operatorname{rk}(X_n)/b_n$, and define $\rho_Y(n)$ similarly. All normalized layer counts and ranks are bounded.

At an input stage let $H_X(n)$ be $\log|\operatorname{tors}X_n|/b_n$, and define
$$
H_X=\lim_{\mathcal U} H_X(n),\quad
M_X=\sum_{p,h}\log p\,\lim_{\mathcal U}x_{p,h,n},\quad
E_X=H_X-M_X.
$$
Assume $H_X(n)\le A$ and $H_Y(n)\le B$ on a common $\mathcal U$-large set. The finite layer sums are bounded by the raw stage heights, so $0\le M_X\le H_X$ and likewise for $Y$. The mass $M_X$ is determined by the quotient object because each torsion layer and the normalized free rank are. The raw limit $H_X$ and the difference $E_X$ need not be.

## A uniform Tor tail

Put $\lambda_{p,h}=h\log p$. Monotonicity of the stage torsion layers gives $\lambda_{p,h}x_{p,h,n}\le H_X(n)$. The output stage layer for $\operatorname{Tor}_1^{\mathbb Z}(X_n,Y_n)$ is exactly $x_{p,h,n}y_{p,h,n}$ at the product size; this is also the layer of the tensor of the two torsion subgroups. For $T>0$, on the common bounded set,
$$
\sum_{\lambda_{p,h}>T}\log p\,x_{p,h,n}y_{p,h,n}
\le \frac{A}{T}\sum_{p,h}\log p\,y_{p,h,n}
\le \frac{AB}{T}.
$$
There are finitely many pairs $(p,h)$ with $\lambda_{p,h}\le T$. First take the ultralimit of their finite sum; the tail estimate bounds the difference uniformly. Then let $T$ grow. This proves
$$
H_{\operatorname{Tor}}=M_{\operatorname{Tor}}
=\sum_{p,h}\log p\,\bigl(\lim_{\mathcal U} x_{p,h,n}\bigr)
                         \bigl(\lim_{\mathcal U} y_{p,h,n}\bigr).
$$
The equality holds for the stage Tor actually formed from bounded input representatives. It does not assert tightness of arbitrary representatives of its output quotient object.

## Exact escape for tensor

The torsion layer of the full tensor at the product size is
$$
\rho_X(n)y_{p,h,n}+\rho_Y(n)x_{p,h,n}+x_{p,h,n}y_{p,h,n}.
$$
This follows by splitting each finitely generated abelian group into its free and torsion parts, or directly from the fixed-depth tensor formula. Let $r_X=\lim_{\mathcal U}\rho_X(n)$ and similarly for $r_Y$. Sum the stage identity to get the raw height and use the common ultrafilter for the bounded products. Sum the fixed-layer limit identity to get the output mass. The common torsion–torsion contribution cancels, leaving the exact formula
$$
E_{X\otimes Y}=r_XE_Y+r_YE_X.
$$
In particular, for two rank-zero objects with bounded-height representatives, the stage tensor formed from those representatives has limiting log torsion equal to its quotient-invariant layer mass, even if both input representatives have positive escape.

## When a bounded representative exists

The fixed-layer mass is also the minimum raw limiting log torsion over representatives of the quotient object (allowing infinity). The inequality $M_X\le H_X$ follows from finite subsums, without a bounded-height assumption. Suppose $M_X$ is finite. For each integer $k\ge1$, truncate to $p\le k$ and $h\le k$. The stage sum on that rectangle is at most $M_X+1/k$ on a set belonging to $\mathcal U$. Choose an integer cutoff $k(n)\to_{\mathcal U}\infty$ for which that bound holds whenever $k(n)\ge1$: intersect the first $k$ good sets, then take the largest allowed $k\le n$, or zero if none is allowed.

Let $T_n=\operatorname{tors}X_n$ and quotient $X_n$ by $N_nT_n$ with $N_n=\prod_{p\le k(n)}p^{k(n)}$ (the empty product is 1). This removes torsion at larger primes and caps the remaining exponents. The normalized torsion height becomes the truncated stage sum. The kernel is negligible in CP121-C: for every fixed prime $p$ and depth $H$, its normalized $p$-generator count is at most $x_{p,H,n}$ on an ultrafilter-large set, since eventually $p\le k(n)$ and $k(n)\ge H$. After the ultralimit this bound tends to zero as $H$ grows because $M_X$ is finite. Thus the quotient map preserves the packet class. Finite subsums give the lower bound on the new height, and the diagonal bound gives the upper bound. Its raw limit is $M_X$, with zero escape.

It follows that the finite-mass classes are exactly those with some bounded-height representative. If the sizes $b_n$ are bounded along $\mathcal U$, every bounded representative already has zero escape: a nonzero layer forces $h\log p\le b_nH_X(n)$, which ranges over a finite cutoff. If instead $b_n\to_{\mathcal U}\infty$, adjoin a single cyclic group of order $p^{\lfloor Eb_n/\log p\rfloor}$ to a zero-escape representative. This preserves its class and adds any prescribed finite escape $E\ge0$. These conclusions describe stage log torsion, not a global degree including real places.

## Exact sequences

The [rank-zero exactness result](packet-torsion-mass-exactness.md) treats a different operation: total fixed-layer mass adds on short exact sequences of torsion packet objects, and a finite-mass row can be tightened simultaneously without losing exactness at the stages.

## Boundaries and checks

Use a fixed prime $p$ and sizes $b_n=c_n=n$.

- With $X_n=Y_n=\mathbb Z^n\oplus\mathbb Z/p^n$, both input representatives have raw limit $\log p$ and zero fixed torsion layers. They represent the same objects as purely free packets. The tensor formed from these representatives has escape $2\log p$, while the Tor height tends to zero.
- One bounded input is insufficient. For $X_n=\mathbb Z/p^n$ and $Y_n=(\mathbb Z/p^n)^n$, the first raw height is $\log p$ and the second grows as $n\log p$. Their Tor has raw height $\log p$ but zero limiting fixed torsion layers.
- With both inputs $\mathbb Z/p^{n^2}$, both represent zero but have unbounded raw limits; their stage Tor again has normalized raw height $\log p$. Boundedness is not a property of all representatives of a given quotient object.

The [exact replay](../../computations/check_packet_tensor_torsion_tails.js) checks fixed-prime controls after cancelling the common factor $\log p$. The proof uses the fixed-layer computation from BOL-GAP-003, but adds a bound on the infinite tail rather than assuming interchange of a sum with an ultralimit. No Lean verification or descent of an unrestricted global height is claimed.
