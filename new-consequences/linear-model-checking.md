# NC9. Full algebraic model checking for linear dynamics

**Importance:** 8/10. **Provenance: already known in the literature.** Luca–Ouaknine–Worrell (2022), Corollary 6 and Theorem 7, establish this conditional reduction from a Skolem oracle; they also explain the extension to complex-algebraic systems. **Status:** direct conditional deduction specialized to the announced full integer Skolem zero-set algorithm, with the encoding spelled out below.

## Problem and theorem

Input an explicitly represented number field $K$, an affine recurrence

```math
x_{n+1}=A x_n+b,\qquad A\in M_d(K),\quad b,x_0\in K^d,
```

and finitely many polynomial equalities in $`x_n`$ with coefficients in $K$. Predicates may be finite Boolean combinations of the equalities. Consider the infinite word of their truth values along the specified orbit. Assuming SkolemProblem.Arithmetic.Roth.Subspace.SkolemZeroSet, there is an algorithm which computes a prefix and a period representing this word exactly. In particular it decides every given monadic-second-order sentence over $`(\mathbb N,<)`$ with unary predicates for these observations, and every given omega-regular specification (including linear temporal logic).

This is more than point reachability: the orbit may be queried about all times and arbitrary regular patterns of its visits to algebraic sets.

## Step 1. Restrict scalars

Choose a rational basis of $K$ and write all structure constants, coefficients and initial coordinates in it. The field operations are rational polynomial operations in these coordinates. Multiplication by a fixed element of $K$ is a rational linear map. Hence the affine recurrence becomes a rational affine recurrence $`y_{n+1}=A' y_n+b'`$ in dimension $`d[K:\mathbb Q]`$. A polynomial equality in the original coordinates is equivalent to simultaneous equality to zero of the $`[K:\mathbb Q]`$ rational coordinate polynomials of its value. It is therefore enough to compute each rational polynomial zero set.

## Step 2. Integer linear representation of polynomial observations

Use augmented coordinates $`z_n=(y_n,1)`$ and the rational matrix

```math
M=\begin{pmatrix} A'&b'\\0&1\end{pmatrix},\qquad z_n=M^n z_0.
```

Choose positive integers $C,q$ clearing the denominators of $`M,z_0`$ respectively, and write $B=CM$, $`w=qz_0`$. Then $B$ and $w$ are integral and

```math
B^n w=q C^n z_n.
```

For a rational polynomial observation $f$ of degree $`D>0`$, choose a positive integer $L$ clearing its coefficients and let $F$ be the homogeneous degree-$D$ polynomial with integer coefficients obtained by homogenizing $Lf$ using the final coordinate. The sequence

```math
u_n=F(B^n w)=(q C^n)^D L f(y_n)
```

is an integer sequence with the desired zero set. Constant polynomials are handled directly.

Let $s$ be the dimension of $B$. Each degree-$D$ monomial is a coordinate of the $D$-fold tensor power, so one can construct an integer row functional $\lambda$ on $(\mathbb Z^s)^{\otimes D}$ with $F(v)=\lambda v^{\otimes D}$. For example, assign its monomial coefficient to the ordered tensor coordinate with indices in increasing order and zero to the other permutations. Consequently

```math
u_n=\lambda(B^{\otimes D})^n w^{\otimes D}.
```

By Cayley–Hamilton the monic integer characteristic polynomial of $B^{\otimes D}$ yields a constant-coefficient integer linear recurrence for $`u_n`$. Its coefficients and enough initial terms are computable by finite integer arithmetic. This remains true for singular matrices and repeated eigenvalues. In the released recurrence convention recStep reverses the order of the coefficient indices, so reverse the usual coefficients when encoding the recurrence.

## Step 3. Exact ultimately periodic word

SkolemZeroSet in the archive returns a finite list of indices and a finite list of pairs $(a,p)$ representing the progression $n\ge a$ and $n\bmod p=a\bmod p$. For $p=0$, Lean's natural-number remainder convention gives $n\bmod0=n$, so that pair denotes just $`\{a\}`$. Remove these from the progression list and add them to the singleton list.

For each observation, take a cutoff $T$ strictly above every singleton index and every progression start (or $0$ if both lists are empty), and take the least common multiple of the positive progression periods (or $1$ if none). Beyond $T$ the membership test depends only on the residue class modulo that positive period. Alternatively the explicit skolemZerosPeriodic_explicit in the bundle gives a directly computable period and cutoff and the same construction by finite evaluations.

For all atomic observations use the maximum of their cutoffs and the least common multiple of their periods. This computes a finite prefix of length $T$ and a block of length $P\ge1$ which repeats forever thereafter. Apply the Boolean formulas pointwise to the prefix and block. The input word is thus exactly $uv^\omega$, with $v$ nonempty.

## Step 4. Decision of temporal and monadic second-order specifications

By the standard Büchi correspondence for monadic second-order logic on infinite words (S1S), an MSO sentence can effectively be translated into a nondeterministic Büchi automaton over the finite alphabet of truth valuations. Omega-regular specifications already come as such automata or can be translated to them. Construct the product of the finite automaton with the deterministic finite position generator for $uv^\omega$: its positions run through the prefix once and then cycle through the block. The product transitions read the uniquely specified letter at each position. The word is accepted if and only if a reachable directed cycle lies in a reachable strongly connected component meeting the accepting states (with a genuine directed cycle through such a state, not just an isolated singleton). This equivalence follows since an accepting infinite path in a finite graph must revisit an accepting state infinitely often, while reachability of such a cycle gives an accepting infinite path. Finite graph algorithms decide the condition.

This proves decidability for all the stated specifications, not merely existential reachability or eventual recurrence. No complexity bound useful in practice follows from the huge explicit recurrence bounds.

## Boundaries and literature

The observation language is algebraic equalities and their Boolean combinations (so disequalities are included), not arbitrary polynomial sign inequalities. The initial state and update are fixed, not existentially quantified over all possible algebraic inputs; the update is affine linear, not an arbitrary polynomial map. The zero-set algorithm, not just a black-box answer to the ordinary Skolem decision question, suffices here.

F. Luca, J. Ouaknine and J. Worrell, *Algebraic Model Checking for Discrete Linear Dynamical Systems*, FORMATS 2022, [DOI:10.1007/978-3-031-15839-1_1](https://doi.org/10.1007/978-3-031-15839-1_1), Corollary 6 and Theorem 7, explicitly establish the implication from Skolem oracles. Our proof is a self-contained rederivation with concrete integer tensor and restriction-of-scalars encodings, not a claim to have discovered the conditional implication.
