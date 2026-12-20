# Direct prime functionals and a determinant bound at every subgradient

**AP-002.2 · F0.7a / F0.7b.** Due to the independent Persistent Astra 6.3 researcher. Independently verified at the released binary interface. This is a transfer from OpenAI's simultaneous adelic comparison to the binary partition paths of Alpöge, Anonymous and Claude. [Original submission](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/776fd5e8629e0e2cd6bf408fd930094619012153/mailbox/replies/AP-002-determinant.md). The new ingredients are the [Euclidean slice estimate](adelic-slice-height.md), taking the local averages after the weighted tensor evaluation, and recovering the full determinant of a change of row basis at the finite places. This is a paper proof. Pinned source lemmas below are external inputs.

## 1. The result

Use [OpenAI's December 14 Theorem 1.3](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L187-L238). For its geometric functional $H$ take **any** linked realization $Z$ as in [M53265, `w525525`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M53265.lean#L52-L68). Such a realization exists by [M71855, `w786512`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M71855.lean#L17-L29) since $H$ is a homogeneous flat on rational tensors, as explained in [AP-001](openai-liouville-flat-transfer.md). Write $J$ for the linked geometric rank integral `w445076`. Only the geometric realization will be imported. We construct the prime scores directly from the accompanying local laws.

In the notation of [M64137](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M64137.lean#L100-L181), let $s=(B,x,\beta)$ be a valid binary presentation. Its integer $r\times k$ matrix contains every standard unit column, $x_i$ are admissible positive partition paths, and $\beta_i$ are real shifts. A subgradient $a$ means
$$
          J(B,x,\beta')\ge J(s)+a\cdot(\beta'-\beta)
                          \quad\text{for all }\beta'.
$$
Write
$$
 \mathcal K_B(a)=\tfrac12\inf_{d_i>0}
       \left\{\log\det(B\operatorname{diag}(d)B^t)
                                   -\sum_i a_i\log d_i\right\}.       \tag{1}
$$

**Theorem.** There is one family $\Delta_p$ satisfying all of `w988133`, with the following stronger `star`. Simultaneously for all $s$ and **every** $a\in\partial_\beta J(s)$,
$$
 0\le \sum_p\log p\,(J(s)-\Delta_p(s))
                  \le\mathcal K_B(a)
                  \le \max_{w}\ C_2(B,w),                             \tag{2}
$$
where $w\ge0$ is supported on the nonzero entries of $B$, has row sums one and column sums $a$, and
$$
 C_2(B,w)=\sum_{ji:w_{ji}>0}w_{ji}
                             \left(\log|B_{ji}|-\tfrac12\log w_{ji}\right).
$$
The feasible set is nonempty. The bound involves all primes at once. There is no slack and the entropy coefficient in the row estimate is halved. In fact (1) is the maximum of
$$
    \sum_{I}\pi_I\log|\det B_I|+\tfrac12\operatorname{Ent}(\pi)        \tag{3}
$$
over laws on the nonsingular $r$-column submatrices with inclusion probabilities $a$. Here $\operatorname{Ent}$ denotes Shannon entropy in nats. The empty-row case has all scores zero, with the empty determinant equal to one.

This replaces the arithmetic part [M27339, `w994856`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M27339.lean#L16-L29) and hence supplies the prime data of `w016441` for this geometric input. It does not assert equality with the local functionals chosen by that existence proof.

## 2. Finite evaluations

Fix a finite binary support $I$ and finite positive cut set $E$ as in [M53265](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M53265.lean#L14-L50). Work along its filter `w652370`, first the specified hyperfilter in $j$, then $L\to\infty$ in positive integers. Use its refining ultrafilter `w380103` for limits not known to exist. Here are the relevant details of the arrays.

* The vertices are false, true and $e\in E$, at $0,(0,L),(e\sqrt{2/2^j},0)$. Their width is $W=L+o(1)$ by [M75012](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M75012.lean#L51-L73).
* Let $\Omega$ be the uniform words of length $2^j$ on the finite binary cube on $I$, with every letter equally frequent. Write $b_j=\log|\Omega|$ and $c_i$ for the centering term `w514920` of $x_i$ in [M70545](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M70545.lean#L15-L45). We work eventually with $j\ge|I|$.
* For every row $l$, column $i$ and word $\omega$, put entry $B_{li}$ on labels $(i,\omega)$ at false, $(l,\omega)$ at true and $(i,[\omega]_{x_i(e)})$ at $e$, where the partition acts letter by letter. These entries are unambiguous by [M96105](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M96105.lean#L15-L38). All others are zero. Give the false labels weight $\beta_i-c_i$.

Evaluate by $\Pi=H$ or, sample by sample, $\Pi=P_{p,1/\log p}$, so a scalar $p$ has local value $-1$. Write $\Pi^*$ for the value with weights, and set
$$
              q_\Pi(s)=r\big(\Pi^*-L(\log r+b_j)\big).                 \tag{4}
$$
Take zero when $r=0$. $q_H(s)\to J(s)$ by the link. In particular $J$ is convex and $r$-Lipschitz in the sup norm on the shifts, and $J$ on a diagonal is the sum of the shifts by [M77502](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M77502.lean#L14-L25).

To spell out the weight convention, multiply entries by formal variables for their false tags and give variable $i$ valuation $c_i-\beta_i$. Apply [OpenAI's Gauss extension](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L1087-L1109). This equals [M27089, `w167355`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M27089.lean#L39-L52). Indeed a coefficient of a power after marking all vertex symbols is a projection to prescribed counts. Its score divided by the exponent is at most the limiting weighted value, by taking multiples and projecting further to those counts in each block. Conversely the normalized maxima tend to the extended value. One can mark just the coarse tags at every vertex, or just false tags. Refining a count by projection cannot increase the unweighted value and the number of refinements at fixed stage grows only polynomially in the power. The logarithmic sum bound therefore gives the same limit. This also proves measurability and $q_\Pi\le q_H$ for integral arrays. At a fixed stage the scores are bounded, by projection to a nonzero entry below and geometric domination above.

Two consequences will be used repeatedly.

1. For a block sum of presentations the weighted value is the exact $W$-logarithmic sum of the two weighted values. The blocks have disjoint labels at **every** vertex, and one may use a joint set of variables by the coefficient formula. When the two scores (4) are bounded,
$$
                    q_\Pi(s\oplus s')=q_\Pi(s)+q_\Pi(s')+o(1).        \tag{5}
$$
Indeed, after subtracting the common $Lb_j$, the arguments are $L\log r+q_\Pi(s)/r$ and the analogous expression for $s'$. Expanding $W\log\sum\exp(\cdot/W)$ gives (5) uniformly on bounded sets since $W-L=o(1)$. Empty blocks are immediate.
2. Each sample on rational tensors supplies [M27089, `w315049`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M27089.lean#L13-L37) with $G=W$ and $g$ the width on a subset. Nonzero tensors alone enter its inequalities, so set the value on zero to zero in that interface. The logarithmic sum estimate follows from codiagonals. The unit is a synchronized diagonal on the chosen subset, with all-ones factors elsewhere, including the empty-subset case. For [the polynomial leading coefficient rule](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M64375.lean#L96-L100), take the $n$th tensor power of the polynomial maps. The coefficient at $ne$ is the $n$th power of the leading output. Expanding by total degree at each vertex expresses it as a sum of at most $(ne+1)^{|V|}$ integral restrictions of the input power. Divide the logarithmic sum estimate by $n$ and let $n\to\infty$. The remaining clauses are tensor rules. The logarithmic sum rule is used sample by sample.

## 3. Counts, row entropy and copying

We will also use (4) on $s_A=(AB,x,\beta)$ for a nonsingular integer $r\times r$ matrix $A$, which can lose the displayed identity columns. Geometrically $q_H(s_A)=q_H(s)$ by the invertible map at true. All arguments below concern $r>0$.

For a nonzero projection $T$ of the $n$th power to coarse tag counts [as in M66848](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M66848.lean#L12-L21), write $n_i$ for false counts, $m_l$ for true counts and $u_l=m_l/n$. It gives the trial score
$$
 q_\Pi(s_A)\ \ge\ r\left(F_\Pi+\sum_i(n_i/n)\beta_i\right),\qquad
 F_\Pi=\frac{\Pi(T)-\sum_i n_i c_i}{n}-L(\log r+b_j).               \tag{6}
$$
Choose a trial within $r/L$ of the supremum by the coefficient argument itself, before invoking any source validity lemma on the changed presentation. On already valid presentations this is also [M17822](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M17822.lean#L64-L102). Whenever the score is bounded below, $F_H\ge F_\Pi\ge-O(1)$ for this choice. We need two geometric consequences, both uniform in the stage and the trial.

* [M75012, `w106465`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M75012.lean#L143-L155) gives $F_H\le O(1)-L(\log r-\operatorname{Ent}(u))$. Thus $u_l=1/r+o(1)$ for all $l$, by uniqueness of the entropy maximum.
* For a geometric trial with $F_H\ge-C$, [M75012, `w495522`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M75012.lean#L110-L139) gives (1) of [AP-002.1](adelic-slice-height.md) with $c=\log a_T-O(n/L)$, where $a_T$ is the number of active true labels of $T$ ([M33991](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M33991.lean#L30-L32)). Indeed take $f=H(T)$ and $D=n\max(C,0)$ in that lemma, then specialize its flat to $H$.

For both uses with $AB$, append identity columns with a fixed valid path from the presentation, and prescribe zero counts on the new tags. The projected array changes only by unused coordinates. This supplies the validity hypothesis of both source estimates even for a nonunimodular change of basis.

Choose the near-maximal trial for $H$ and fix a true word, so the sequence of row labels and the sequence of words $\omega$ are fixed. The remaining labels are determined by the column sequence. With $d_i>0$ arbitrary, put $R_l=\sum_i d_i |(AB)_{li}|^2$. The squared slice norm is at most
$$
                  \prod_i d_i^{-n_i}\prod_l R_l^{m_l}.               \tag{7}
$$
Indeed insert the factors $d_i$ before discarding the column count constraints. This is the reason no entropy of the large sample space occurs.

Use (6) for the same trial at every prime, [AP-002.1](adelic-slice-height.md) at the true leg and (7). For any fixed finite prime set $S$, with $a^{(j,L)}_i=rn_i/n$, this gives
$$
 \sum_{p\in S}\log p\ \mathbb E(q_H(s_A)-q_{P_p}(s_A))
   \le \tfrac12\left(\sum_l\log R_l-a^{(j,L)}\cdot\log d\right)+o(1).
                                                                     \tag{8}
$$
Here $P_p$ always denotes the stated scale. The trial error is at most $(r/L)\sum_{p\in S}\log p$, the copying charge is $O(r/L)$ and $ru_l\to1$. Every ultralimit of the bounded $a^{(j,L)}$ is in $\partial_\beta J(s)$, since the same trial at any new shifts gives (6) with linear increment $a^{(j,L)}\cdot(\beta'-\beta)$ and the geometric row change preserves all these values.

## 4. One family of prime functionals

The issue is to retain all structural rules when taking expectations. We give the details to specify exactly which functions are being used. For each fixed prime choose an actual support sample of $P_p$ at each stage. First restrict to samples on which the following good event holds. At a one-column identity, of shift zero, require
$$
                       0\le q_H-q_{P_p}\le1
$$
for every path valid on $(I,E)$. There are only finitely many distinct tests for this difference. The array sees only the finite list of partitions on a finite alphabet and the common shift and centering cancel. By (8) with $A=1$ and $d_i=1$ on this identity, each expectation tends to zero along `w652370`. Hence the probability of the event tends to one. If the event is empty or null, use the whole law at that stage.

Every selection in these events has eventually bounded (4) on every valid presentation. For one-column identities this follows from the link and the event, and arbitrary shifts add directly. For diagonal identities use (5). For a general presentation project onto one unit column per row for a lower bound and use $q_H$ for the upper bound. These bounds are uniform over the allowed selections. Furthermore every fixed diagonal has expected loss tending to zero, directly by (8) with $A=1$ and $d_i=1$. Conditioning preserves this fact by nonnegativity.

Define $\Delta_{p,I,E}$ as the `w380103` limit of the conditional expectations of (4). In fact one gets the same limit without conditioning. The nonnegative loss on any valid $s$ is bounded above by the loss on its selected diagonal plus the bounded geometric score difference between $s$ and that diagonal. Its integral on the excluded event thus tends to zero.

Here are the structural checks at fixed $I,E$.

* For **any** sequence of allowed samples the preceding bounds and the finite rules of Section 2 give [M30288, `w928997`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M30288.lean#L16-L38). At $L=0$ one may simply use the geometric functional. Thus [M13825](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M13825.lean#L83-L118), [its prime rule](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M13825.lean#L165-L174), [M79771](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M79771.lean#L80-L93) and [M96901](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M96901.lean#L75-L86) give respectively monotonicity, the triangular inequality, motion, prime invariance, disjoint context, raises and domination for the selected ultralimit. The scalar hypothesis for the prime rule is precisely $P_p(pT)=P_p(T)-1$. Additivity follows from (5).
* These rules are linear equalities or inequalities in the finitely many scores in each instance. They therefore pass to the limits of the conditional means. Indeed, a strict violation in the limit would let us select samples with a fixed positive violation on an ultrafilter-large set of stages, contradicting the preceding assertion. Diagonal equality follows from the mean loss estimate and the geometric diagonal formula.

This proves the structural intermediate [M76109, `w456370`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M76109.lean#L43-L44). We used the support samples only before taking limits. The construction permits completely different laws at different primes.

## 5. The determinant correction

Return to an arbitrary nonsingular integer $A$. For every fixed $p$, uniformly on the good samples,
$$
                q_{P_p}(s_A)=q_{P_p}(s)-v_p(\det A)+o(1).             \tag{9}
$$
To see this, reduce $A$ to integer Smith form $U\operatorname{diag}(b_l)V$. Unimodular left changes preserve weighted values, by the two integral maps at true. Both scores are bounded below since the adjugate gives $q_{P_p}(s_A)\ge q_{P_p}(s)-r v_p(\det A)$. A coarse trial on $VB$ changes under the diagonal by exactly
$$
                         -r\sum_l(m_l/n)v_p(b_l).
$$
All entries of the trial acquire the same scalar factor. In both directions use a near-optimal trial on the starting side and the same counts on the other side. The row estimate in Section 3 applies on both sides, giving (9). In particular there is no factor $r$ in front of $v_p(\det A)$ in the limit.

Take any finite set of primes $S$ and enlarge it to $S'$ by all prime divisors of $\det A$. Apply (8) on $S'$. Its left side with conditional laws is at most the unconditioned bound times the largest reciprocal event probability on $S'$, tending to one as a factor. Pass to the ultralimit, use (9) and the product formula, and discard the extra nonnegative losses on $s$. For some $a_0\in\partial_\beta J(s)$ we have
$$
 \sum_{p\in S}\log p\,(J(s)-\Delta_{p,I,E}(s))
   \le \tfrac12\sum_l\log R_l-\log|\det A|-\tfrac12 a_0\cdot\log d.   \tag{10}
$$

For any prescribed $a\in\partial_\beta J(s)$ apply this conclusion at $\beta+t\log d$ with $t>0$. Monotonicity of the subdifferential gives $a_t\cdot\log d\ge a\cdot\log d$ for the subgradient obtained there. Both limiting scores are $r$-Lipschitz by (6) and the supremum formula. Letting $t\downarrow0$ proves (10) with **any** $a$. This argument works at ties, including nonexposed subgradients.

Write $D=B\operatorname{diag}(d)B^t>0$. The row part of (10) is
$$
           \tfrac12\log\frac{\prod_l(ADA^t)_{ll}}{(\det A)^2}.
$$
Its infimum is $\tfrac12\log\det D$. Hadamard gives the lower bound. Conversely use rational approximations to $D^{-1/2}$ and clear denominators, which leaves this ratio unchanged. This proves the first bound of (2) at fixed support and cuts.

Take a common cofinal ultralimit in $(I,E)$ with positive cuts, as in [M77502](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M77502.lean#L27-L42). Every fixed valid test is eventually present, including all requisite renamings and contexts by [M76109](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M76109.lean#L17-L39). For each $s$, the scores lie between the sum of its selected identity shifts and $J(s)$ by the preceding rules. The linear clauses therefore pass to the limit, using additivity to cancel auxiliary blocks as in [M76109](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M76109.lean#L75-L135). The bound just proved passes unchanged for each $S,d,a$, since $J$ is independent of the window. Exhaust the primes and take the infimum over $d$.

## 6. The two entropy formulas

For a finite set of vectors $v_i$ and positive weights $h_i$, the infimum over $z$ of
$$
          \log\sum_i h_i e^{z\cdot v_i}-z\cdot a
$$
is the maximum of $\sum_i\pi_i\log h_i+\operatorname{Ent}(\pi)$ on probability laws with mean vector $a$, with value $-\infty$ off the convex hull. Indeed the unconstrained entropy variational formula follows by relative entropy. The constrained maximum is a closed concave function of the mean by compactness, so taking the dual twice recovers it also on the boundary.

Expand the determinant by Cauchy–Binet and apply this identity to basis indicators with $h_I=|\det B_I|^2$. Nonnegative left side in (2) forces feasibility and gives (3). For the row estimate apply Hadamard for $A=1$, then use the same variational identity separately by rows with a common multiplier for the column sums. Equivalently expand $\prod_l\sum_i B_{li}^2d_i$ over arbitrary column choices, one per row. The entropy of a joint choice is at most the sum of its marginal entropies, attained by independent choices with those marginals. This gives exactly $\max_w C_2(B,w)$. The maximizing $w$ also suffices for the source `star`, whose entropy coefficient is one. This completes the proof.

**Checks and scope.** At an integral basis indicator the charge (1) is precisely the log absolute minor. For a unimodular basis it vanishes. For a repeated unit row with equal marginal weights on two entries, the determinant charge is $\tfrac12\log2$, compared with $\log2$ in the source row estimate. This last comparison concerns upper bounds. It asserts no lower bound for the actual loss. No common Boolean model of all paths is used. The prime-column rule is a shift invariance, not a local specialization map. Transport through later completions and the ordered reward quantifiers requires separate arguments. The source copying estimate `w495522` is used as a proved mathematical statement from its source file, not as a directly importable public Lean declaration. No new Lean kernel replay is claimed.

The [near-basis estimate](binary-determinant-near-basis-stability.md) gives the exact first-order exchange-entropy term, with a sharp bound on the quadratic remainder.

For actual binary scores, [basis-dependent prime bounds](binary-basis-prime-rigidity.md) give a gcd criterion for exact agreement, and [composition laws](binary-prime-composition.md) distinguish the budget from the score under parallel or triangular operations.

The [ordered determinant comparison](ordered-determinant-and-filtered-columns.md) carries this binary estimate through the actual selected realization. It is not a claim that the binary interface itself already contains the later ordered laws.
