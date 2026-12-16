# CP117-D. Separating the scalar cost on every ordinary test

Main/D · F0.7a / F0.7b · [Checkpoint](../../checkpoints/CP-117-harmonic-projection.md) · [Rank formula](harmonic-rank.md) · [Degree criterion](column-degree.md)

**CP-118 update.** [CP118-V](prime-balance.md) refutes CP115-B at two and three, and [CP118-R](collective-loss.md) refutes the general subspace rank formula there even with one scalar row. The implications below retain their stated hypotheses. The unconditional scalar descent and the need to compare actual ranks remain.

We give an exact scalar lattice descent for the successive-column test on **one** packet. It works before the four-cut question is answered. It separates a calculable contribution from the part requiring a rank theorem over residue fields. Under the finite variance hypothesis the latter part vanishes for all ordinary tests at once. All lattice changes in the descent have scalar rank equal to the number of rows. The tensor lattice at the beginning and the charges in the conclusion are the original ones.

## 1. Statement

Use three primitive integral flags on the same packet as in [CP117-P](harmonic-projection.md), with common normalization, and choose one arbitrary cut per starting row, allowing repetitions and unrestricted shifts. Let $V=\mathbf Q^r$, $\Lambda_0=\mathbf Z^r$. Use $S_0$ for the direct sum of those cuts, then $S_j=S_{j-1}+v_j E_{\mathbf Q}$ for nonzero integral scalar columns $v_j$, ending at full rank in the limit. Omit zero columns. Let $u_l$ be the limiting mass of row $l$, $c_l=1-u_l$ and $d_j$ the successive normalized rank gains. Use common limits and expectations as in [CP111-D §1](column-degree.md), with packet rank $b$. We use convergence in mean of the normalized one-color layer sizes, which holds in our models. All logarithms are natural.

Give $V$ three scalar flags $V_i(t)$, $0<t\le1$, spanned by the coordinate vectors in color $i$ whose masses are at least $t$. Use exact prescribed endpoints zero and full for trivial cuts. Define $d(W)$ as in [CP117-R (1)](harmonic-rank.md) using these three flags. The relevant scalar inequality is
$$
         d(W)+\sum_{j:v_j\in W}d_j\le\dim W .                    \tag{1}
$$
This involves **all** subspaces, with equality at $V$. Over $\mathbf Q$ it always holds. Indeed the starting rows already supply a subspace of limiting rank $d(W)$ in $W\otimes E_{\mathbf Q}$ by adaptation separately within each color and independence of the coordinate rows. Now add only the indicated columns. Deleting other additions can only increase the increments.

**Unconditional conclusion.** There is a finite sequence of scalar lattice changes and an exactly computed nonnegative price $C_{\rm sc}$ such that
$$
           \sum_j q_{v_j}(S_{j-1})=C_{\rm sc}+D_{\rm rem}.        \tag{2}
$$
The remainder is nonnegative, possibly infinite. It consists of the starting saturation and successive charges on the final lattice, where (1) holds after reduction at **every** prime, with the reduced primitive flags and lines. For some feasible transport of row sums $c_l$, column sums $d_j$, supported on nonzero entries,
$$
          C_{\rm sc}\le\sum_{lj}w_{lj}
              \left(\log |v_{lj}|+\tfrac12\log(d_j/w_{lj})\right).
                                                                    \tag{3}
$$
Zero terms are omitted. The construction uses the limiting real input masses and increments. Finiteness of the descent is a mathematical assertion and does not give a decision algorithm for comparisons of unspecified real numbers.

**Conditional conclusion.** If the rank formula [CP117-R (2)](harmonic-rank.md) holds on all three-color arrays over extensions of the residue fields, $D_{\rm rem}=0$. In particular the finite condition [CP115-B (1)](flag-balance.md) in each residue characteristic implies the full ordinary estimate [CP111-D (2)](column-degree.md) for all these harmonic inputs, with $\gamma=2$ and even **half** the initial entropy. Indeed
$$
   \sum_{lj} w_{lj}\log(d_j/w_{lj})
     =\sum_{lj}w_{lj}\log(c_l/w_{lj})
          +\sum_j d_j\log d_j-\sum_l c_l\log c_l,
$$
and $0\le d_j\le1$. Thus CP111-D gives a degree with exact projection cuts on the generated one-packet system under that hypothesis. This does not claim simultaneous arithmetic for all independent products of different packets, the weighted comparison on every interleaving, or arbitrary alphabet moves.

## 2. A nonnegative potential

For a full scalar lattice $\Lambda$ in $V$ let $\Lambda_F=\Lambda\cap F$. Use any Euclidean metric on $V_{\mathbf R}$ and write $h_\Lambda(F)=\log\operatorname{vol}\Lambda_F$ in the induced metric, zero on the zero space. Define
$$
  P(\Lambda)=\sum_i\int_0^1 h_\Lambda(V_i(t))\,dt
       +\sum_j d_j h_\Lambda(\mathbf Qv_j)-h_\Lambda(V).
$$
Then $P(\Lambda)\ge0$ for **every** scalar lattice and metric.

Here is the slope argument. Choose a nonzero rational subspace of minimum log covolume per dimension, pass to the orthogonally metrized quotient lattice and repeat. Minima exist by discreteness of the exterior power lattices. This gives a flag $0=W_0<\cdots<W_s=V$ of slopes $\alpha_k$ in nondecreasing order. A smaller slope in the next quotient would contradict the preceding minimality by taking its inverse image. The log covolume of any $F$ is at least
$$
       \sum_k\alpha_k(\dim(F\cap W_k)-\dim(F\cap W_{k-1})).
$$
Indeed at each projection the image lattice is contained in the primitive lattice of the projected space, and projection to the ambient orthogonal quotient can only decrease the quotient volume. On $V$ there is equality. Summing this bound with the weights defining $P$ gives nonnegativity by summation by parts using (1) on every $W_k$ and equality at the end. This is the elementary lattice slope method. In particular it uses no stability assertion for the large tensor lattice.

First replace each $v_j$ by a primitive generator of its line in $\Lambda_0$, recording $d_j\log m_j$ for its original positive content $m_j$. If (1) fails in the current reduction at $p$ on a subspace $W\subset\Lambda/p\Lambda$, take $\Lambda'$ to be its inverse image in $\Lambda$. Flags reduce by primitive intersection and a line contributes when its reduced primitive generator lies in $W$. Write $\Delta>0$ for the excess in (1). Then
$$
                       P(\Lambda')=P(\Lambda)-\Delta\log p .
$$
Indeed each $h(F)$ increases by $(\dim F-\dim(\overline{\Lambda_F}\cap W))\log p$, including the lines and the final full space. The equality at $V$ in (1) gives the formula. Choose the new primitive generators. There are finitely many possible positive excesses, since all scalar dimensions and all weights in the test are fixed. Each decrease is bounded below by the least such excess times $\log 2$. Thus the procedure terminates at some $\Lambda_*$, with (1) true at all primes. It also suffices to check the prime fields. The excess is supermodular in $W$ by the dimension formula for intersections with each fixed subspace. The sum of two maximizers is again a maximizer. Over the algebraic closure the unique largest maximizer is Frobenius invariant and is defined over the prime field, for instance by uniqueness of reduced row echelon form.

Put $C_{\rm sc}=\sum_j d_j\log m_j+P(\Lambda_0)-P(\Lambda_*)$. This is independent of the metric for a fixed descent. In the initial coordinates give row $l$ orthogonal length $s_l>0$. Nonnegativity at the end gives
$$
      C_{\rm sc}\le
        \sum_j d_j\log\left(\sum_l s_l^2 v_{lj}^2\right)^{1/2}
                                -\sum_l c_l\log s_l .
$$
A feasible transport exists since the gain on any subset of columns is bounded by the remaining capacity of its neighboring rows. Minimize over $s_l$ to get (3) by the transposed version of [CP111-D §2](column-degree.md). Equivalently, maximize independently on each column of mass $d_j$ with row multipliers $2\log s_l$, then use closed convex separation to impose the row totals. This also handles boundary masses.

## 3. Exact change in the actual charges

All rational spaces $S_j$ are unchanged by this descent. On a lattice $\Lambda$ use
$$
        L_j(\Lambda)=(\Lambda\otimes E)\cap S_j .
$$
For each color take the actual starting sum over its scalar flag, using $\Lambda_{V_i(t)}$ with the corresponding packet step. More explicitly, on a packet basis vector in the adapted frame of that color use the primitive scalar space spanned by just those rows whose cut contains that vector. Use the actual named cuts in their order, even if a layer happens to be empty. This gives a lattice $A_i(\Lambda)$ in the color image. Their sum $A(\Lambda)$ is direct over the colors because the original rational scalar supports are disjoint. At $\Lambda_0$ it is already $L_0(\Lambda_0)$. At later stages include the extra charge of $L_0(\Lambda)/A(\Lambda)$.

For an inclusion $\Lambda'\subset\Lambda$ in the descent write
$$
 a_j=\log[L_j(\Lambda):L_j(\Lambda')],\qquad
 f=\log[A(\Lambda):A(\Lambda')].
$$
These are **unnormalized** finite-stage quantities. In the limit the normalized $f$ is the sum of the three integrals of scalar log-index changes, by the layer proportions. If the primitive vector of column $j$ is multiplied by $m$ in the change, then the index change in the column image **modulo the preceding rational span** has log equal to
$$
                 (\dim S_j-\dim S_{j-1})\log m.
$$
This follows by taking the quotient of the free input lattice by the primitive kernel. The underlying rational kernel is unchanged.

To verify signs, compare the two successive denominators $L_{j-1}(\Lambda)+v_j^{\rm prim}E$ and their counterparts for $\Lambda'$. The log of their index is $a_{j-1}$ plus the preceding displayed term, by projection modulo $S_{j-1}$. The numerator index has log $a_j$. For a nested numerator and denominator the old log order minus the new is the numerator log index **minus** the denominator log index. The starting difference is thus $a_0-f$. Summing old charges minus new charges therefore gives the limit, after normalization, of
$$
          a_{\rm last}-f-\sum_j(\dim S_j-\dim S_{j-1})\log m(j). \tag{4}
$$
This calculation applies to the actual charge $D$ taking the limit before the supremum over moduli. Indeed compare both quotients through the old numerator modulo the new denominator. The two index groups are killed by a fixed scalar independent of the packet length, so their full normalized logs are their $D$ costs. Additivity on short exact sequences is [CP111-D §1](column-degree.md). Read the identities with the bounded index terms on opposite sides if a charge is infinite. At the final step $a_{\rm last}/b$ tends in mean to $\log[\Lambda:\Lambda']$ since the ending span is full in limiting rank. The missed log index is at most the missing dimension times the log of a fixed annihilator, by projection to the free quotient of the ambient lattice by its primitive intersection. For initial content removal the denominator grows by a factor $m_j$ in each gained dimension with unchanged numerator, so the old charge exceeds the new by $d_j\log m_j$. Thus (4) gives exactly the decrease of $P$ at each lattice change, proving (2).

## 4. Why the variance hypothesis would erase the remainder

Fix a prime and reduce the final lattice. Call the resulting scalar space $X$, and let $W_j$ be the span of the first $j$ reduced primitive columns. The reduction of the **unsaturated** starting image plus those full columns has normalized limiting dimension at least
$$
                        \sum_l u_l+\sum_{a\le j}d_a .            \tag{5}
$$
Indeed apply CP117-R on the scalar quotient $X/W_j$ to the images of the three scalar flags. It gives the dimension of this sum, including $W_j\otimes E$, as
$$
           \min_{T\supseteq W_j}\big\{\dim T+\sum_l u_l-d(T)\big\}.
$$
For this formula the degree $d(T)$ uses the reduced primitive scalar flags **before** projecting. Image filtrations in the quotient give exactly the images of the input sums by nesting. Inequality (1) in this residue field proves (5). For $j=0$ the same proof applies with $W_0=0$.

The actual rational normalized dimension of $S_j$ tends in the common mean to (5)'s right side by definition. Every reduced raw image is contained in the reduction of the primitive lattice of that rank. Thus the missing dimension there tends to zero in mean. In particular the generator fractions at this prime vanish for the starting quotient and every successive quotient, since their denominators contain the corresponding raw images. A fixed depth costs at most the depth times this fraction in prime length. This proves $D_{\rm rem}=0$ at every fixed modulus, then in (2). The descent may be chosen without knowing which primes will be tested. No uniform bound on the sizes of the individual tensor determinants has entered the argument.

**Removal test.** Without CP115-B, §§1–3 still split off and bound the scalar part. The missing assertion in §4 is precisely enough rank on the reduced flag sums in all the indicated scalar quotients. In the four-cut test with zero rational kernel the unmodified primitive columns and marks already satisfy the scalar conditions. The [flat obstruction](flat-divergence.md) illustrates why the remainder cannot be dismissed by the scalar argument alone.
