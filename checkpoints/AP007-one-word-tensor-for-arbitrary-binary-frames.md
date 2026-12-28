# One word tensor for arbitrary binary frames

*Contributed by Charles Hoskinson via [PR #94](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/94), pinned at [`71a16be`](https://github.com/CharlesHoskinson/Absolute-shtukas-reverse-engineering/blob/71a16be48bdd72ec3ac38a0ecf1a72edeae4f70d/checkpoints/AP007-one-word-tensor-for-arbitrary-binary-frames.md). CC BY 4.0. Maintainer adaptation makes the asymptotic and second-copy scope explicit; the original construction is retained.*

**AP-007.34k, common word question. Audited construction.** Keep the physical words, rows, observations, paired scores and lower hub of [Equations on copied words, §§2–6][eq]. Allow the inputs of a group to use arbitrary fixed binary frames. The construction below replaces the compatible Latin square in the volume formula. It also works for the copying estimate and the arithmetic bound with the second choice of columns in §15. The name of the permutation is visible at the original two cloud sites.

The idea is to let the common word name a permutation of the positions. The upper and lower words then read the same letters in different orders. At a cloud site we can compare the two observed strings, but many permutations give that same comparison. Some bits of the name can travel to the site at the expense already allowed by the paired scores. An additional logarithmic number of bits suffices to make the name unique after a small, common restriction.

Position permutations commute with every letterwise reading. [AP-007.11k, §3][pos] uses this fact to lift words of one type to the symmetric group. Here we choose a list with repetitions allowed, give it exactly as many names as there are physical words and keep the two original hub alphabets. The [four-reading obstruction][eq] in §17 still applies to Latin squares. In our array the pair of hub words need not determine the name.

## 1. The tensor and its two properties

Write $\Omega$ for the physical alphabet of $2^b$ letters, $b\ge1$, and put
$$
                 d=2^n,\qquad D=d^b,\qquad
                 \mathcal Z=\{0,1\}^{bn}.
$$
All prices and entropies below use natural logarithms. Lengths in bits use $\log_2$. The list of inputs and all frames, parameters and shifts are fixed as $n$ varies. Each frame is a bijection $\Omega\to\{0,1\}^b$. At cloud parameter $t\ge0$ the observation $f_{i,t}$ keeps the bits $j$ with $s_{ij}\ge t$, on every letter. The point is $(t/\sqrt n,0)$. At zero the observation determines the whole word. Include all breakpoints and zero in the cloud. The hubs are at $(0,h)$ and $(0,-h)$ for $h>0$.

In each group $g$, put $M_g=\max_{i\in I_g,j}s_{ij}$. Choose permutations $\pi_z$ of the $n$ positions for $z\in\mathcal Z$ and a set $G_g\subseteq\Omega^n\times\mathcal Z$ as in §2. For $(x,z)\in G_g$ put $y=\pi_z x$. The word tensor $T_g$ has one entry of coefficient one for each such pair. Record

* $x$ at the upper hub and $y$ at the lower hub,
* $z$ at the origin and at $M_g$, with the origin score $-M_g\log D/\sqrt n$.

When the two cloud points coincide one copy of $z$ suffices. There is no other word observation in $T_g$. Tensor with the equality wire on $r_g$ symbols between the hubs and keep that row symbol absent from the cloud. Take the direct sum over groups with the group recorded everywhere. Denote the result by $Y$ and put $r=\sum_g r_g$.

**Theorem W.** For every fixed $A>0$ and all sufficiently large $n$, with the list of inputs, groups and all their frames fixed, one can arrange $|G_g|\ge (1-O_A(n^{-A}))D^2$, simultaneously for all groups, with the following properties.

1. In the notation of [§4 and §9][eq], cloud maps send $L\otimes F$ to $B^{\mathsf T}Y$ at additional cost $O_A(\log(n+1)/\sqrt n)$, retaining the input as well if desired. The maps do not act at either hub. They work after any upper row matrix. The same assertion holds on interchanging the hubs and reversing the roles of the two input lists, using the corresponding row matrix.
2. For either kind of price in [§2][eq] and every nonempty finite set $K$ of translates of width $w$,
$$
 \Pi^*(C_K Y)\ \ge\
   2h\log(rD)+w(2\log D+\log r)
      -O_A\big((2h+w+w_n)n^{-A}\big),                    \tag{W}
$$
where $w_n=\max_g M_g/\sqrt n$ or any larger cloud width. The same estimate holds for the compact convex copying convention of §13.

The assignment is deterministic after the choice in §2. It is common to the prices and all input rows within the group. Every allowed pair $(x,z)$ determines one term, and so does $(y,z)$. The map $x\mapsto\pi_z x$ is bijective on all words before the restriction.

## 2. What has to cross each interval

For one group write $M=M_g$. List the cloud parameters between $0$ and $M$ as
$$
                   0=u_0<u_1<\cdots<u_L=M .
$$
For input $i$ and $1\le l\le L$ put
$$
 k_{il}=\#\{j:s_{ij}\ge u_l\},\quad
 a_n=\lceil(2^b+A+2)\log_2(n+1)\rceil,\quad
 p_{il}=\min\{bn,(b-k_{il})n+a_n\}.
$$
We require that for each retained $(x,z)$, each $i$ in the group and each $l$, the data
$$
        f_{i,u_l}(x),\qquad f_{i,u_l}(\pi_z x),\qquad
              \text{the first }p_{il}\text{ bits of }z               \tag{1}
$$
identify $z$ uniquely among **all** names. A competing name $z'$ would have the same prefix and carry the first observed string to the second. This test uses the commutation of position permutations with the frame. When $p_{il}=bn$ there is no competitor.

Choose the $\pi_z$ independently and uniformly in the symmetric group. Fix $i,l,z$ with $p_{il}<bn$ and put $q=2^{k_{il}}$. For uniform $x$ the first observed string is uniform on a $q$-letter word space. Conditional on this string, its images under two different names are independent and uniform in its orbit. The chance of agreement is the reciprocal of the orbit size. Averaging over the string gives exactly
$$
 \frac{\#\{\text{orbits}\}}{q^n}
        =\frac{\binom{n+q-1}{q-1}}{q^n}
        \le \frac{(n+1)^{q-1}}{q^n},
$$
because a type is specified by the counts of the first $q-1$ letters. There are fewer than $2^{bn-p_{il}}=q^n2^{-a_n}$ competitors. The expected discarded fraction for this test is at most $(n+1)^{q-1}2^{-a_n}$. The union bound over the fixed list proves the assertion about $G_g$ by taking one realization and deleting every failed pair. We can take the same family and the same good set across all groups by taking the union of their tests as well.

## 3. The maps in the cloud

In $L\otimes F$, keep matching input tags $i$ on the two sides. The original top and bottom words $x,y$ are available at zero. Use there the integral linear map that sends their basis vector to the sum over the names $z$ satisfying
$$
                 (x,z)\in G_g,\qquad y=\pi_z x .
$$
An empty sum gives zero. Keep $z$ at zero. The distinct summands have distinct names and every matrix entry is zero or one. This use of a linear map at the origin is essential. There need not be a function from $(x,y)$ to the name.

Supply an equality wire of $p_{il}$ bits from $u_{l-1}$ to $u_l$. At zero match the first wire with the prescribed prefix. At $u_l$, use (1) to recover the name, killing ambiguous or impossible data. Match the next wire to its prescribed prefix if there is a next wire. Retain the name at $M$ and erase surplus records. For a retained term exactly one assignment of the wire symbols survives. All operations use data at the stated site. If $M=0$, the origin map suffices.

The total wire price for input $i$ is
$$
\begin{aligned}
 \frac{\log 2}{\sqrt n}\sum_l (u_l-u_{l-1})p_{il}
 &\le \frac{\log d}{\sqrt n}\sum_j (M-s_{ij})
              +\frac{M a_n\log 2}{\sqrt n}.               \tag{2}
\end{aligned}
$$
Indeed bit $j$ contributes to $b-k_{il}$ precisely on the intervals beyond $s_{ij}$. The two shifts cancel, so the first term of (2) is exactly the decrease from the paired score $-(\log d)\sum_j s_{ij}/\sqrt n$ to the score of $T_g$. Give the supplied wires the negative of this first term as a total score at a dummy origin index. Their net cost is bounded by the last term. As in [§9][eq], the direct sum of the alternatives, including the empty one, adds at most $w_n\log(s+1)$ for $s$ inputs. Tags are matched throughout the cloud before erasure.

The surviving word tensor is independent of $i$ within the group, even though the local maps depend on $i$. For upper row $i$ and lower row $a$ the coefficient is $B_{ai}$ on precisely these terms. Erasing the input names therefore gives $B^{\mathsf T}Y$, or its image under the upper row matrix already present. The empty alternative passes other terms through. Interchanging the input lists gives the same construction with the two word arguments interchanged. One may use the inverse permutations for the reflected tensor, since the uniqueness test for $\pi_{z'}f(x)=f(y)$ is equivalent to that for $\pi_{z'}^{-1} f(y)=f(x)$.

## 4. The price of the copied tensor

Here the two hub words may leave ambiguity about the name. They are never the only two symbols needed on one side of a cut. The origin lies between the hubs.

Fix $g$, write $\epsilon=M_g/\sqrt n$ and $p=|G_g|/D^2$. We may take $n$ large enough that $p>0$. Before restricting, choose $X,Z$ independently uniform and set $Y_0=\pi_Z X$. Both $(X,Z)$ and $(Y_0,Z)$ are uniform pairs. Condition on $G_g$. Either pair still determines the full tuple and has entropy $2\log D+\log p$. Each individual symbol has entropy at least $\log D+\log p$, since every atom has probability at most $1/(pD)$.

Apply the original-site lower bound [AP-007.24r, §1, (2)][cuts] to the **unscored** tensor whose positions are already the translates by $K$. Its entries are one and the uniform law on its distinct terms is exactly the conditional law. This bound integrates one half of the mutual information of the two sides over levels and directions. Use the measure $d\omega$ of that formula, normalized so that
$$
 \int (v\cdot u)_+\,d\omega(u)=|v|,\qquad
       w=\int h_K(u)\,d\omega(u).
$$

Fix a direction $u=(u_1,u_2)$ and put $m=\min_{k\in K}u\cdot k$, $H=\max_{k\in K}u\cdot k$. Endpoints of level intervals have zero measure.

* At a level strictly between $m$ and $H$, both sides see a copy of the name at a translated origin. The upper side has at least one hub at a maximizing translate and the lower side at least one hub at a minimizing translate. Thus both sides determine the whole tuple. This gives mutual information $2\log D+\log p$.
* At a level $H+t$ with $t>0$ the lower side has the name and at least one hub, so determines the tuple. The upper side sees one hub if $t<h|u_2|$, and the name if $t<\epsilon u_1$. No other distinct symbol occurs. Its entropy is at least $\log D$ per symbol seen, plus $\log p$ once if it is nonempty. The integral for $t>0$ is therefore at least
$$
 \big(h|u_2|+(\epsilon u_1)_+\big)\log D
       +\max\{h|u_2|,(\epsilon u_1)_+\}\log p.
$$
* The levels below $m$ have the same integral as those above $H$ after reversing the direction.

Half the integral of $H-m$ is $w$. The two outer ranges together cancel the factor one half by symmetry. Since $\log p\le0$, replacing the maximum in its coefficient by the sum gives a lower bound. The unscored price is at least
$$
          (2w+2h+\epsilon)\log D+(w+2h+\epsilon)\log p .
$$
Subtract the single constant score debit $\epsilon\log D$. The independent row wire adds $(2h+w)\log r_g$. The group tag gives a direct sum on a set of width at least $2h+w$. Using that smaller width in the soft maximum and the worst loss over the fixed set of groups proves (W). This also works at $K=\{0\}$. Approximation by polytopes and the continuity convention in [§13][eq] give the compact convex case.

## 5. Which comparisons follow

Keep the rank and matrix assumptions of [§4][eq] throughout. In particular $B$ is block diagonal with the indicated full row ranks, $P=(R^{\mathsf T},J^{\mathsf T})^{\mathsf T}$ is invertible with $PB^{\mathsf T}=(0,I_r)^{\mathsf T}$ and $[C,U]$ has full row rank. Drop the Latin assumption. Use $Y$ above in the definitions of $\mathcal S_0,\mathcal S,\widehat{\mathcal S}$. The arrays $\mathcal E$ and $F$ are unchanged.

**Volume.** The two volume identities of [§6][eq] retain their original form.
$$
 V(RL)=V(PL)+V(F),\qquad
 V(\mathcal S;F)=V(\mathcal E)-V(F)+rc .
$$
To check the substitution, use (W) at $w=0$ in the lower estimate for $Z(Y;f)$ of §10. It costs $o_n(1)$ at each fixed $h$. In particular $Z(Y;f)\ge r\exp(-V_{n,h}(F)/(rh))-o_n(1)$. The maps of §3 above give the complementary block since $PB^{\mathsf T}$ has its prescribed form. The reverse comparison uses the reflected construction on the inverse transpose as in §10. For §11 the same maps give the extra column $(0,Y,CY)^{\mathsf T}$ from the first block of $\mathcal S$, or $(0,-CY)^{\mathsf T}$ from the $\mathcal E$ part in the reverse estimate. The cancellations take place on identical cloud indices. The upper shear, the triangular estimate with one common lower index and the centered expansions of §§7, 10–11 are unchanged. Every new cost tends to zero as $n$ tends to infinity at fixed $h$, uniformly in the price samples. The outer limit in $h$ is taken last.

**Copying with the second choice of columns.** At $c=0$ use the hypotheses allowing the shear of §5. Write $N=s+m_{\rm out}$ with $m_{\rm out}$ the number of output rows, $l=N-r$ and $\rho=r/N$. In $\widehat{\mathcal S}$ the middle column is $(0,Y,0)^{\mathsf T}$. Before copying, adding or subtracting $(0,Y,CY)^{\mathsf T}$ compares the two choices at cost $o_n(1)$. After copying, keep $j=k\rho$ middle columns and $j$ middle rows in a $k$th power, for integral $j$. The middle columns already occupy all those rows. The remaining positions give $\mathcal E\otimes F$. As in [§15, second choice][eq], the sequence is readable at the upper and cloud translates. Sending it from the translated origin to the lower translates costs at most $h\log\binom{k}{j}$. The full direct sum has width at least $2h+w$. Thus
$$
\begin{aligned}
 H^*(C_K\widehat{\mathcal S})\ \ge\
 &(1-\rho)\big[H^*(C_K\mathcal E)+H^*(C_KF)\big]\\
 &+\rho H^*(C_KY)+(h+w)H_{\rm bin}(\rho),
\end{aligned}
$$
where $H_{\rm bin}$ uses natural logs. Use (W), the ordinary bounds in §13 and the volume identity just proved. The terms independent of $w$ give $H^*(\widehat{\mathcal S})$ up to the error of §11. The width coefficient uses $(1-\rho)\log l+H_{\rm bin}(\rho)=\log N-\rho\log r$. Consequently
$$
 H^*(C_K\widehat{\mathcal S})-H^*(\widehat{\mathcal S})
 \ \ge\ w[2\log D+\log(Nr)-\rho\log r]-o(1)
$$
in the stated order of limits, uniformly for bounded widths.

**Real norm.** Each word pair $(x,z)$ retained in $T_g$ gives one basis tuple, even if another name has the same two hub words. The squared norm of the middle column is exactly $\sum_g r_g|G_g|\le rD^2$. Thus for integral coefficient matrices the second arithmetic bound in [§16][eq] follows with the same constant.
$$
 2\sum_{p\in S}\log p\left(
 \frac{\Delta_p\mathcal E}{N}+
       \left(\frac1r-\frac1N\right)\Delta_p F\right)
 \le \log\frac{K_0-\|C\|_{\rm F}^2+r}{Nr}+\rho\log r .
$$
Here $S$ is any finite set of primes, $\Delta_p$ subtracts the expected local volume from the geometric one, and
$$
 K_0=(\|P\|_{\rm F}^2+\|CJ\|_{\rm F}^2+\|U\|_{\rm F}^2)
                       \|B\|_{\rm F}^2+\|C\|_{\rm F}^2 .
$$
The other columns and their distinguishing tags are unchanged. Only an upper bound on the squared norm is needed in §16.

**Scope.** The price proof uses the original integral local maps, the uniform cut lower bound and the paid interval wires. The origin map can have several outputs for a given pair. The extra prefixes cost $o_n(1)$ over the original cloud. Applying that map independently on all cloud translates could give different names on different translates. No claim about the first copying argument in §§13–15 follows from this operation. The second column choice avoids that step; it uses the original shear and, for the arithmetic bound, integral coefficient matrices. Take the relevant tensor powers with the middle-row count integral, then the original $n$-limit at fixed $h$, then $h\to\infty$. Neither the known rows nor their real cost have been removed. This is a mathematical construction and scope audit, not a Lean formalization or a resolution of the parent mixed comparison.


**Maintainer verification.** The pinned dependent source files were checked unchanged. Two independent mathematical passes checked the common-prefix decoder, the two outside cut ranges, and the original volume and arithmetic reductions. An exact hostile finite control with repeated permutations and two nonlinear frames replayed 10,240 retained forward/reflected decodings, including many names attached to identical pairs of hub words. The control checks the multioutput mechanism; the asymptotic guarantee comes from the type estimate above, not from the finite control.

[eq]: ../research/foundations-rebuild/print/equations-on-copied-words.tex
[pos]: ../research/foundations-rebuild/arbitrary-recodings-by-permutations-of-positions.md#3-lifting-to-one-group
[cuts]: ../research/foundations-rebuild/an-entropy-formula-for-finite-copies.md#1-the-formula
