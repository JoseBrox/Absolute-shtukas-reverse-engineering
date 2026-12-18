# A certified dyadic orbit grid for independent prime radicals

**Scope.** This rederives one arithmetic step of Glazer's *Primitive Recursive Schanuel*, not its finite or exact Schanuel theorem. Read the primary [v1.0.0 manuscript, Kummer image](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L2000-L2072) and [orbit row interpolation](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L2074-L2117). The tagged TeX has SHA-256 `7c1efc131171eb39159f5b874516e597a1581bb73b8d4954b64fa7f533b403d7`. Here the endpoints are distinct odd rational primes rather than general algebraic or function-field endpoints, and the rows themselves are specified by a simplex. All finite arithmetic operations are on actual Galois rows and their integer evaluation matrices.

## Genuine finite arithmetic orbit

Let $K$ have degree $D$, let $\ell_1,\ldots,\ell_s$ be distinct odd rational primes, and let $d\ge1$ be the total polynomial degree. Use
$$
 Q=\binom{d+s+1}{s+1},\quad b=\lfloor\log_2D\rfloor,\quad
 l=1+\lceil\log_2((d+1)D)\rceil,\quad B=Qd\max(l-1,b+1).
$$
Choose a dyadic level $n\ge\max(l,b+\lceil\log_2(d+1)\rceil,B+1)$. Put $F=K(\zeta_{2^n})$ and $L=F(\ell_i^{1/2^n}:1\le i\le s)$, with chosen roots. This is Galois over $K$. For a Galois automorphism write $(v,u)$ for the action $\zeta\mapsto\zeta^u$, $\ell_i^{1/2^n}\mapsto\zeta^{v_i}\ell_i^{1/2^n}$. Composition of rows is $(v,u)(v',u')=(v+uv',uu')$.

A character $m$ of $(\mathbf Z/2^n)^s$ annihilates the translation subgroup $\operatorname{Gal}(L/F)$ exactly when the corresponding product of chosen radicals is fixed, or equivalently when $\prod_i\ell_i^{m_i}$ is a $2^n$-th power in $F$. At a place over $\ell_i$ this product has normalized integer valuation $e_i m_i$ with $e_i\le D$, since the dyadic cyclotomic field is unramified at odd primes. Thus $2^{n-b}$ divides every $m_i$ in the annihilator. Finite character duality gives that all translations $2^b(\mathbf Z/2^n)^s$ occur.

The cyclotomic image modulo $2^l$ has size at least $2^{l-1}/D\ge d+1$, by the degree of the cyclotomic intersection with $K$. Choose distinct characters $\chi_j$ modulo $2^l$, for $0\le j\le d$, and a row with translation coordinates $a_j$ above each. Left composition by pure translations yields every row $(a_j+2^b\nu,\chi_j)$ with $\nu\in\mathbf N^s$ and $|\nu|\le d-j$. These $Q$ rows are distinct at the chosen dyadic level.

## Square evaluation and exact determinant

Evaluate the $Q$ monomials $U^jV^\beta$ of total degree at most $d$ on these lifted integer rows. Use the Newton polynomials
$$
 N_{j,\beta}=\prod_{m<j}(U-\chi_m)\prod_i\prod_{0\le r<\beta_i}(V_i-a_{j,i}-2^b r).
$$
They are a unimodular basis change by total degree since the leading term is $U^jV^\beta$ and every other term has smaller total degree. Order rows and columns by $j$ and then by multiindex size with the same tie rule. At an earlier fibre the first product vanishes. At an earlier distinct multiindex $\nu$ in the same fibre, $|\nu|\le|\beta|$ implies $\nu_i<\beta_i$ for some $i$, so the second product vanishes. The diagonal is
$$
 \prod_{m<j}(\chi_j-\chi_m)\;2^{b|\beta|}\prod_i\beta_i! .
$$
Consequently the determinant valuation is exactly the sum of those diagonal valuations and at most $B$, as $v_2(\chi_j-\chi_m)\le l-1$ and $\sum_i v_2(\beta_i!)\le|\beta|$. Modulo any $2^h$, the kernel has cardinality at most $2^B$ by Smith form. Since $n>B$, the level-$n$ data determine all positive Smith layers and the full rank, including for any compatible higher lift.

Take initial row representatives in $[0,2^n)$. The natural integer lifts used in the Newton matrix have entries less than $2^{n+1}$ before taking monomials, and the evaluated monomials have at most $(n+1)d+1$ bits. The absolute determinant is bounded by $Q!\,2^{(n+1)dQ}$. The field degree is at most $D\,2^{n-1+ns}$. All these numerical bounds are primitive recursive in the indicated parameters, with the defining radical polynomial bit sizes additionally depending on the supplied $\ell_i$. This is not a complexity claim for finding the rows from arbitrary encodings of number fields.

[The exact checker](../../computations/check_dyadic_kummer_grid.py) compares ordinary integer matrix determinants with the Newton product in two four-fibre examples. It checks the finite interpolation calculation, not the analytic result.

**Remaining gap.** This replaces a rectangular interpolation and basis selection by a specified square diagram on actual finite Galois data. It does not supply the full translation index over varying endpoints or the simultaneous finite Hodge/Betti measurement and uniform determinant/jet comparison needed in Proposition 3.1 U of the cited paper. It proves neither the general correction or algebraic germ theorem nor complex or $p$-adic Schanuel.
