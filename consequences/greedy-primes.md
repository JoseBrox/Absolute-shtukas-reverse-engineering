# Grimm and the greatest-available-prime algorithm from the right

**Status:** elementary reductions and conditional consequences of abc/Vojta. Neither conjecture is established here. Track A3; the foundational project does not depend on these results.

## Definitions

For a block $`I=\{n+1,\ldots,n+k\}`$ of composite integers, Grimm's conjecture asks for distinct primes assigned to its members, each dividing its assigned member. The right-to-left greatest-available-prime algorithm (GAPr) visits positions $k,k-1,\ldots,1$ and assigns the largest prime divisor not already used, failing if none exists. The GAPr conjecture asks for success on all such blocks. Greedy success implies Grimm, not conversely by general matching theory.

A prime greater than $k$ divides at most one block member. Therefore a member with such a prime always chooses a prime greater than $k$, and never blocks another member. The greedy obstruction lies entirely among the $k$-smooth members. In particular failure requires at least two $k$-smooth members.

## Conditional result A3.1: explicit logarithmic range

Assume rational abc with $`\epsilon>0`$ and constant $`C_\epsilon`$, so for coprime positive $A+B=C$,

```math
C\le C_\epsilon\mathop{\mathrm{rad}}(ABC)^{1+\epsilon}.
```

For distinct $k$-smooth block members $`a<b`$, set $d=\gcd(a,b)$ and $s=b-a$. Since $d\mid s$ and $1\le s\le k-1$, the triple $(a/d,s/d,b/d)$ is coprime and has all its prime factors at most $k$. Thus, with $`k^\#=\prod_{p\le k}p`$,

```math
b\le(k-1)C_\epsilon(k^\#)^{1+\epsilon}.
```

For $k\ge2$ this proves the sufficient condition

```math
n\ge(k-1)C_\epsilon(k^\#)^{1+\epsilon}\quad\Longrightarrow\quad\text{GAPr succeeds}.
```

The case $k=1$ is immediate. The rational abc statement in the release supplies $\epsilon=1/(j+1)$ and $`C_\epsilon=\mathop{\mathrm{tower}}(3,12j+90)`$, with $\mathop{\mathrm{tower}}(0,x)=x$ and $\mathop{\mathrm{tower}}(h+1,x)=2^{\mathop{\mathrm{tower}}(h,x)}$.

By the prime number theorem, for every fixed $`0<\delta<1`$ and large $n$, GAPr succeeds for $k\le(1-\delta)\log n$: choose $\epsilon$ with $`(1+\epsilon)(1-\delta)<1`$ and use $`\log k^\#\sim k`$. An effective threshold can use effective prime estimates. This is not a full solution or a competitive bound for Grimm alone. Fixed-$k$ smooth-pair finiteness is also known from effective S-unit theory.

## A3.2: ordered blocking certificate

Suppose the first failure in a reverse scan is at position $i$. Make it the root of a directed graph. For every prime factor of $n+i$, draw an edge to the previously processed vertex assigned that prime. For every reached non-root vertex $j$ assigned $`p_j`$, draw edges for each prime factor $`q>p_j`$ to the previously processed vertex assigned $q$. Such a vertex exists because otherwise the algorithm would have chosen $q$. Close under this rule.

Every edge moves to a strictly larger position; after leaving the root the assigned prime increases strictly along each path. The graph is acyclic. All reached vertices are $k$-smooth: each incoming edge uses a shared prime at most $k$, and a vertex with a larger private prime would have selected it instead. The root is smooth for the same private-prime reason.

Let $V$ be the set of reached vertices, $r=|V|$, $T$ the $r-1$ distinct assigned primes at non-root vertices, and $U$ the union of prime supports of the reached members minus $T$. A prime in $U$ cannot divide the root, and is smaller than the selected prime at each reached vertex it divides. If $U$ is empty, the union of supports has size $r-1$, a Hall obstruction and therefore a failure of Grimm. For nonempty $U$, the greedy obstruction need not be a Hall obstruction.

The natural new invariant is the size and logarithmic weight of this escaping set $U$. A partial graph without a compatible actual greedy trace is not itself a sufficient failure certificate.

## Conditional Vojta route and missing uniformity

For fixed distinct shifts $`i_1,\ldots,i_r`$, apply the intended bounded-degree Vojta inequality to $`(\mathbb P^1,\{\infty,-i_1,\ldots,-i_r\})`$. For rational positive $n$, standard logarithmic heights yield

```math
(r-1-\epsilon)\log n\le
\log\mathop{\mathrm{rad}}\prod_j(n+i_j)+C(i_1,\ldots,i_r,\epsilon).
```

The finitely many exceptional rational points can be absorbed into the constant (excluding poles). For a minimal Hall-deficient subset, there is no member with a private prime greater than $k$: deleting that member would preserve deficiency, contrary to minimality. Hence such a subset has radical at most $k^{r-1}$. In the blocking graph case the analogous logarithmic bound is

```math
(r-1)\log k+\sum_{p\in U}\log p.
```

The central gap is the dependence of the Vojta constant on growing shifts and number of vertices. The supplied explicit bounds do not automatically provide the sharp uniformity needed for full Grimm or GAPr. ERH by itself likewise supplies no greedy-success theorem.

## Next steps (A3)

- Compute minimal ordered certificates, leakage and actual prime supports using exact factorizations; independently check greedy traces and bipartite matching.
- Seek a uniform moving-divisor inequality retaining shift heights and controlling the exceptional locus, rather than inserting a tower-sized constant depending on arbitrary presentation.
- Seek structural restrictions on escaping primes, with counterexamples to overly strong combinatorial surrogates.
- Use effective S-unit methods for fixed moderate $k$ rather than a scan up to the huge abc cutoff.

See the public conference reference in [references](../references.md#applications). This note is a mathematical research reduction, not a report of personal or unpublished correspondence.
