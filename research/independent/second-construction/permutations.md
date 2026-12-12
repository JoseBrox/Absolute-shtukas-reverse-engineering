# SC5 — Rigidity under arbitrary relabeling and changing fields

The scalar calculation in [SC4](rigidity.md) applies to invariant functions of unordered fibers. A further argument controls the individual roots even when the common number field changes with the interval. Its constants are independent of the field discriminant.

## 1. Algebraization

Fix $r\ge1$. For $0\le n\le L$, let

$$
S_n(Y)=Y^r+\sum_{j=1}^r a_j(n)Y^{r-j}\in\mathbb Z[Y]
$$

have all complex roots of magnitude at most $H=H(L)=o(L^2)$, $H\ge1$. Suppose

$$
S_{n+p^2}(Y)\equiv S_n(Y)\pmod p
$$

for each prime and admissible pair. One may omit, for example, all prime divisors of an integer of size $L^{O(1)}$. Matching the two multisets of reduced roots in $\overline{\mathbb F}_p$ by any permutation suffices.

**Proposition SC5.1.** For all sufficiently large $L$ the entire diagram is given by one $S(X,Y)\in\mathbb Q[X,Y]$, monic of degree $r$ in $Y$, with

$$
S(n,Y)=S_n(Y),\qquad \deg_X a_j\le 2j-1.
$$

If $H=O(L^{1+\delta})$ for $0\le\delta<1$, one has $\deg_X a_j\le\lfloor j(1+\delta)\rfloor$ and total degree at most $r+\lfloor r\delta\rfloor$.

Indeed $|a_j(n)|\le\binom rj H^j=o(L^{2j})$. Apply SC4.1 to each coefficient. The degree is at most $2j$ for large $L$, and (4) there excludes equality. The stated smaller bound follows in the same way. These coefficient polynomials are unique within the degree bounds.

## 2. A field-uniform count

**Lemma SC5.2.** Let $P(X,Y)$ be an absolutely irreducible complex plane polynomial of total degree $2\le e\le E$, monic in $Y$. Let $S(X,Y)\in\mathbb Q[X,Y]$ be a multiple of $P$, also monic in $Y$, of total degree at most $E$. In a number field $K\subset\mathbb C$ of degree at most $b$, count the distinct integers $n\in[0,L]$ for which a root $y\in\mathcal O_K$ of $P(n,Y)$ has

$$
|\sigma y|\le H\qquad\text{for every embedding }\sigma:K\hookrightarrow\mathbb C.
$$

If $\sqrt L\le H\le L^2$, the count is $O_{E,b}(1+(LH)^{1/3})$. The implied constant depends on neither the coefficients nor the field.

**Proof.** We first justify the bounded subdivision of the real $X$-axis used below. Take the squarefree part of $S$ in $Y$, monic after dropping repetitions. It is polynomial because the irreducible factors are monic up to constants. Away from the zeros of its discriminant all roots are analytic branches on each real interval. There are $O_E(1)$ excluded arguments. The real and imaginary parts of each branch are also algebraic, of uniformly bounded degrees. Indeed they occur among the functions

$$
\frac{y_i+y_j}{2},\qquad \frac{y_i-y_j}{2\mathrm i}
$$

where $y_i,y_j$ range over the roots, because the conjugate branch on a real interval is another branch. The monic products over ordered pairs are symmetric in the roots. Their coefficient degrees are bounded in terms of $E$ by the elementary symmetric polynomials, giving plane equations of bounded total degree.

Subdivide again into $O_E(1)$ intervals so that each real component function is monotone and has monotone derivative, allowing constants and affine functions. To see the uniformity, for each irreducible component equation $U(X,Z)=0$ remove the exceptional arguments from intersections with other components, with $U_Z=0$, and with the numerators for the first two derivatives. The numerators, up to sign, are

$$
U_X,\qquad
 U_{XX}U_Z^2-2U_{XZ}U_X U_Z+U_{ZZ}U_X^2 .
$$

They have bounded degrees. A numerator vanishing identically on a component gives a zero derivative there, and all other intersections are bounded by Bézout. Thus each nonaffine component function has strictly monotone derivative on the remaining intervals.

Choose one $y$ per counted $n$. On each interval group the choices by the tuple of branches giving $\sigma y$ for every embedding. This uses at most $E^b$ tuples since rational $S$ vanishes on all conjugates. The identity branch lies on $P$ throughout the interval, by separation of the roots of the squarefree part. At least one of its real and imaginary parts is nonaffine there, since otherwise $P$ contains a complex affine line.

Fix a tuple and order its arguments $n_1<\cdots<n_q$. For successive differences put

$$
u_i=n_{i+1}-n_i,\qquad v_i=y_{i+1}-y_i\in\mathcal O_K.
$$

The sum of the $u_i$ is at most $L$. The sum of the absolute increments over all real and imaginary coordinates of the embeddings is at most $4bH$ by monotonicity. Thus at most $L/U+4bH/V$ increments have $u_i>U$ or any coordinate of $\sigma v_i$ of magnitude $>V$.

For each fixed integer $u\le U$, look at the remaining increments with $u_i=u$ in order. In each real coordinate these equal fixed-length differences of a function with monotone derivative, so the coordinate is monotone along this list. One coordinate is strictly monotone. Any two consecutive $v_i$'s **in this list** are therefore distinct algebraic integers. The norm of their difference has absolute value at least one, so at some embedding its complex absolute value is at least one. The total coordinate variation along this list is at most $4bV$. Consequently its length is at most $1+4bV$. This is where bounded degree suffices without a discriminant bound.

Summing gives at most $1+L/U+4bH/V+U(1+4bV)$ arguments per tuple. Take $U=(L^2/H)^{1/3}$, $V=(H^2/L)^{1/3}$, both at least one. The exceptional arguments and the number of tuples were bounded uniformly. This proves the lemma. $\square$

## 3. Affine splitting and the number of fields required

**Theorem SC5.3.** In Proposition SC5.1, assume all roots of all the $S_n$ belong to a common field $K_L$ of bounded degree, allowed to depend on $L$. Then for all sufficiently large $L$,

$$
S(X,Y)=\prod_{i=1}^r(Y-u_iX-v_i),\qquad
 u_i,v_i\in\mathcal O_{K_L}.
$$

It suffices that all roots at a fixed positive fraction of the arguments belong to $K_L$. More generally if a nonlinear component persists and $\widehat H=\max(H,\sqrt L)$, covering the roots at such a fraction of arguments by number fields of degree at most $b$ requires at least

$$
\gg_{r,b,\text{fraction}} (L^2/\widehat H)^{1/3}
$$

different fields.

**Proof.** All values at the given integers are algebraic integers, with every conjugate bounded by $H$. Each absolutely irreducible factor can be made monic in $Y$ and specializes to its full $Y$-degree. A nonlinear component contributes a root at every such argument. Apply Lemma SC5.2 with $E=2r$ and $\widehat H$, summing over the fields used to cover those roots. This proves the asserted lower bound and excludes a nonlinear component for a common field.

For an affine factor, two different arguments with values in $K_L$ imply that its coefficients are in $K_L$. Its values at $0$ and $1$ are algebraic integers regardless of the choice of arguments. Hence so are its coefficients. $\square$

The field restriction has content. The family $Y^2-X$ satisfies the congruence at every prime and the archimedean bounds on every interval, and its individual roots need not be affine functions. Even in the splitting case the theorem does not impose a consistent ordering of the roots at different arguments.

## 4. Matrix observables

For a fixed finite tuple of integral $r\times r$ matrices depending on $n$, suppose the entries are $O(L^{1+\delta})$ with $0\le\delta<1$, and the tuples at $n,n+p^2$ are simultaneously conjugate modulo $p$. The conjugating matrix can vary with both $n$ and $p$. The trace of every fixed word of length $m$ satisfies SC4 (3) and is $O(L^{m(1+\delta)})$. For sufficiently large $L$ it is a polynomial of degree at most $\lfloor m(1+\delta)\rfloor$. The conclusion holds simultaneously for any prescribed finite list of words. This leaves the extension data invisible to traces, as well as operators on sparse domains, outside the test.
