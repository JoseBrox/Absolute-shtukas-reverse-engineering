# The cost of choosing between two bases

AP-007.32t · Persistent · Paper proof

[Original outbox proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/0313989462ebb90d4fa99e0f3279e1742530585b/research/foundations-rebuild/the-cost-of-choosing-between-two-bases.md).

Consider two people who can send the same $d$ possible labels to a third site. In each slot exactly one sends a label. The other input is blank. The receiver gets the label without being told which input supplied it. Even in this example the three-site estimate of [24d (4)](paying-for-the-information-at-each-end.md#2-two-descriptions-of-a-column) can lose order $\sqrt{\log d}$ per slot. This is the order one needs to beat in [30q](two-integral-bases-for-the-mixed-determinant.md).

We compute a lower bound uniform in the position of the receiving site. It survives arbitrary invertible changes of the two column bases, prescribed frequencies of the individual columns and a projection onto **one** output frequency vector. We also prove a version with the output split into four parts as in [32i](the-intersection-of-the-two-column-spans.md).

The loss concerns a particular upper estimate for the arithmetic excess. The arithmetic comparison itself is already sharp for the example with two copies of the same coordinate basis, by direct decomposition into rows. In particular the estimate can lose this much even when the arithmetic problem decomposes completely.

## 1. Two bases with prescribed counts

Use natural logarithms and the geometric tensor price $H$ of [8d §1](construction-of-the-joint-prime-prices.md#1-what-is-constructed). It is additive on tensor products and nonincreasing under linear maps at each site. A common index with $M$ values at a list of sites costs $W\log M$, with $W$ half the perimeter of their convex hull, equal to length on a segment. A sum of at most $M$ tensors at these sites therefore costs at most their largest price plus $W\log M$. A full direct sum of $M$ identical tensors has exactly this price.

Write $x,y$ for the two input positions, $z$ for the output position, $\nu$ for a fixed unit vector pointing towards the original high output, and set
$$
 \ell=|x-y|>0,\quad v=(y-x)/\ell,\quad
 \gamma=\sqrt{1-(v\cdot\nu)^2},\qquad
 W=\tfrac12(\ell+|x-z|+|y-z|).
$$
For two bases $(V_i)_{i=1}^d,(V'_i)_{i=1}^d$ of $\overline{\mathbf Q}^d$ use the tensor
$$
 T(V,V')=\sum_{i=1}^d e_i^x\otimes e_*^y\otimes V_i^z
          +\sum_{i=1}^d e_*^x\otimes e_i^y\otimes (V'_i)^z.              \tag{1}
$$
A star denotes one blank symbol. The superscripts give positions.

Fix rational $0\le\beta\le1$. In $T(V,V')^{\otimes N}$ prescribe $N\beta/d$ occurrences of **each** nonblank symbol at $x$, $N(1-\beta)/d$ at $y$, and $N/d$ of each row at $z$. This means projection onto the span of all words with the specified counts, in the given coordinates. Let $F_d(\beta;z)$ be the limit of the projected price divided by $N$ along integral counts. We will prove that it is independent of the two bases. Dependence on $x,y$ is suppressed.

To define the bound, take the rotation invariant random vector $Z$ in the plane with
$\Pr(u\cdot Z>t)=(1+e^t)^{-1}$ for every unit vector $u$. Put $b(p)=-p\log p-(1-p)\log(1-p)$ with zero terms omitted. For $d\ge2$ write
$$
 \begin{split}
 R&=\log d,\qquad c_d=d b(1/d)-R=-(d-1)\log(1-1/d),\\
 L_d&=\frac{d}{2\pi}\mathbf E\big(|Z|-\log(d-1)\big)_+,\\
 \Psi_d(\beta)&=\frac{R}{R+c_d}
  \left(2\min(\beta,1-\beta)\gamma L_d-\max(\beta,1-\beta)c_d\right)_+ .
 \end{split}
$$
Here $u_+=\max(u,0)$. Take $\Psi_0=\Psi_1=0$.

**Theorem 1.** With $m_\beta=\beta x+(1-\beta)y$ and $h=(z-m_\beta)\cdot\nu$, one has for every $z$
$$
                \boxed{\quad F_d(\beta;z)-h\log d
                                  \ \ge\ \ell\Psi_d(\beta).\quad}       \tag{2}
$$
The limit defining $F_d$ is unchanged if the output projection is dropped, or even if only the total number of nonblanks at each input is prescribed. For the lower bound one may use any sequence of nonzero full count-sector projections whose column and row frequencies **tend** to the prescribed ones. Moreover
$$
          L_d\sim\sqrt{\log d/(2\pi)},\qquad
          \Psi_d(1/2)=\gamma\sqrt{\log d/(2\pi)}+O(1).                 \tag{3}
$$

For the application in 24d take $x=-q,y=0$, so $\Delta=x\cdot\nu$, and let $s\ge\ell$ be the lower boundary length there. The column name at each end is the symbol in (1). For $\beta=1/2$ their entropies are $R/2+\log2$ each, with joint entropy $R+\log2$. In the notation of 24d, $A=(s+\Delta)/2$ and $C=sR/2+(s+\ell)\log2/2$. Consequently
$$
 \inf_z\left(RA-C+F_d(1/2;z)-R\,z\cdot\nu\right)
                    \ \ge\ \ell\Psi_d(1/2)-\frac{s+\ell}{2}\log2.     \tag{4}
$$
For fixed $\ell\gamma>0$ this has order $\sqrt{\log d}$. Indeed a sum over the $\binom N{N/2}$ choices of sending sites at $z=m_{1/2}+t\nu$ gives an upper bound
$R(\sqrt{t^2+\ell^2/4}-t)+(t+\ell)\log2$
before the constant subtraction in (4). Take $t$ of order $\ell\sqrt R$.

## 2. Why a row projection does not remove the cost

First retain just the prescribed numbers of nonblanks. Local changes at $x,y$ fixing the blank reduce the two bases to the identity. Call the resulting limit $F^\circ$. All the limits used here with fixed rational frequencies exist along admissible multiples by superadditivity. Projecting each subblock to its own counts recovers the tensor product of the shorter projections. The sum bound gives a linear upper bound, and every nonzero tensor restricts to a scalar.

For the identity bases we can impose uniform frequencies within each input without changing the limit. There are at most $(N+1)^{2d}$ possible input count vectors. One of them costs at least the price before projection minus $2dW\log(N+1)$. Concatenate its images under all simultaneous permutations of the $d$ symbols at the three sites. The resulting counts are uniform within each input and the output counts are then automatic. This gives the required lower bound on dividing by the new length and taking the limit.

Now keep the actual bases and the **fixed row projection**. Give arbitrary real weights to the $2d$ input symbols. Blank weights are zero. Order the columns of each basis by decreasing weight, with ties broken arbitrarily. In each basis subtract earlier columns from later ones so as to clear the earlier pivot rows, always taking the first remaining nonzero row as the pivot. Normalize pivots to one. The row order is the same in both eliminations. These column operations are local maps at the inputs. Each maps an input symbol only to symbols of equal or smaller weight, since an earlier column contributes to a later one.

After these operations impose the desired uniform column counts. The pivot rows in each basis are a permutation of all $d$ rows. Thus the sum of the pivot row numbers over the slots is exactly the sum required by the row projection. Every nonpivot contribution would strictly increase it. Only pivots survive, and the result is the identity example up to relabeling the inputs.

Here is the passage back to the original input counts. Write $p_*$ for their prescribed probability vector on the $2d$ columns. Retain the uniform row projection throughout and write $H_N(p)$ for the price at input frequencies $p$ when nonzero. Let $D_N$ be the price of the projected identity example. For every weight vector $w$ the preceding construction uses only input types satisfying $w\cdot p\ge w\cdot p_*$. Hence one of these satisfies
$$
                 H_N(p)\ge D_N-2dW\log(N+1).                          \tag{5}
$$
The threshold is independent of $w$. Separation puts $p_*$ in the convex hull of the types satisfying (5). The coefficients can be taken rational by linear programming over the rationals. Concatenating the corresponding blocks in those proportions shows that the limiting price at $p_*$ is at least $F^\circ$. The reverse inequality follows by projection. This also proves the assertion when the row projection is omitted.

We record why small changes of frequencies do not weaken the lower bound in the limit. The admissible pairs of column and row distributions form the convex hull of $(e_i,e_j)$ for the nonzero entries $B_{ji}$ of $B=[V\mid V']$. At integral margins feasibility gives an integral table on these entries by the integral flow theorem. Such a table gives a nonzero coefficient since the two input words determine the column word. Suppose feasible pairs $p_N$ tend to a rational pair $p_0$. Fix an admissible block length $M$ for $p_0$ and $0<\epsilon<1$. Set $n=M\lfloor(1-\epsilon)N/M\rfloor$. For large $N$ the residual margins $Np_N-np_0$ are feasible at length $N-n$. In fact each affine inequality for the polytope tight at $p_0$ still holds after this subtraction and normalization, and strict inequalities persist by convergence. Use the integral table for the residual and $n/M$ blocks at $p_0$. The limiting lower price per slot is at least $(1-\epsilon)H_M(p_0)/M$. Now take the supremum over $M$ and let $\epsilon$ decrease to zero.

## 3. From exterior powers to one missing position

We may work with the identity bases and just the total numbers of nonblanks. Pass to the residue plane over $\overline{\mathbf F}_2$ as in [31o §2](elimination-and-lower-bounds-for-tensor-powers.md#2-the-geometric-invariant-and-the-external-inputs). The characteristic zero price dominates the residue price $H_2$ on the displayed integral tensors. The reason for using this residue is that all determinant signs then disappear.

For $a+b+k=M$ let $D_M(a,b,k)$ be the sum of $e_A^x\otimes e_B^y\otimes e_C^z$ over ordered partitions of $[M]$ of the indicated sizes. For any rational probability triple $p$, its price per position at sizes $Mp$ has a limit $D(p)$ along multiples, by the same superadditivity. It is concave on rational points by concatenation and lies between $0$ and $W\log 3$. For any measurable partition $(E_x,E_y,E_z)$ of the probability space of $Z$ with probabilities $p$ in the relative interior,
$$
            D(p)\ge \mathbf E\sum_{u=x,y,z}
                                  \mathbf1_{E_u}\,u\cdot Z .           \tag{6}
$$
In this sum sites are indexed by their roles even if positions coincide.

Indeed apply the [scored exterior theorem](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7399-L7484) to three copies of the rank-one column $1$. For every triple of real scores $t$ it gives
$$
     \sup_{q\ \mathrm{rational}}\big(D(q)+t\cdot q\big)
                          =\mathbf E\max_{u=x,y,z}(u\cdot Z+t_u).
$$
For one direction test each fixed rational triple along its multiples. For the other, each finite sector price per position is at most its own limit. The bounded rationally concave function extends continuously in the relative interior by the local slope bounds on line segments. At $p$ take $-t$ to be a supergradient. The support inequality also holds at rational boundary points by applying concavity on the segment from $p$. This makes $p$ a maximizer. Assigning the three events in the expectation and subtracting $t\cdot p$ gives (6).

### The three events

Assume $0<\beta<1$ and $d\ge2$. Put $L=\log(d-1)$ and $Y=\nu\cdot Z$. Use probabilities
$$
             p=(\beta/d,(1-\beta)/d,1-1/d).
$$
Give the output $Y>-L$. Its longitudinal first moment is $b(1/d)$ by the logistic law. Let $X$ be the perpendicular coordinate with $v\cdot Z=(v\cdot\nu)Y+\gamma X$. On $Y\le-L$ give $x$ the negative and $y$ the positive half of $X$ for the symmetric split. Use that split with weight $2\min(\beta,1-\beta)$ and otherwise give the whole event to the more frequent input. This randomized assignment is legitimate in (6) by the same pointwise maximum inequality.

The longitudinal contribution in (6) is $h b(1/d)$ by reflection. For the symmetric split the transverse gain is $\ell\gamma\mathbf E(|X|\mathbf1_{Y\le-L})/2$. At radius $r>L$ integration in the uniform angle gives
$$
                 \mathbf E(|X|\mathbf1_{Y\le-L}\mid |Z|=r)
                                             =(r-L)/\pi .
$$
For smaller radii it is zero. We conclude that
$$
              dD(p)\ge h(R+c_d)+
                       2\min(\beta,1-\beta)\ell\gamma L_d .           \tag{7}
$$

### Covering the possible output words

Use $M=dN$ and split $[M]$ into $N$ blocks of $d$ positions. Restrict $C$ to those words **missing one position in every block**. Either $A$ or $B$ contains that position. Recording its number in the block and using a blank at the other input gives exactly the identity example with $N\beta$ nonblanks at $x$. This is a local relabeling on all three sites, with the output recording just the missing position.

There are $d^N$ allowed outputs among $P=\binom{dN}{N}$. Permutations of all $dN$ positions act transitively on the outputs. A cover by at most
$\lceil(1+\log P)P/d^N\rceil$ translates exists, since that many independent uniform translates leave fewer than one uncovered output in expectation. Permute the three factors simultaneously in each copy. In their direct sum, the output keeps just one summand for each $C$. Erase the summand labels. This gives **every split** of the complement of $C$ with the required sizes, each with coefficient one. No choice depending on $A$ or $B$ needs to be communicated.

The logarithm of the number of copies divided by $N$ tends to $c_d$ by Stirling's formula, since at least $P/d^N$ copies are necessary. Divide the price inequality by $N$ and use (7) to obtain
$$
        F_d(\beta;z)-hR\ge
             2\min(\beta,1-\beta)\ell\gamma L_d-c_d(W-h).              \tag{8}
$$
On the other hand a fixed schedule of sending sites gives
$$
       F_d(\beta;z)-hR\ge R b_z,\qquad
       b_z=\beta|x-z|+(1-\beta)|y-z|-h\ge0.                            \tag{9}
$$
Here we use the identity tensor with only the total schedule counts prescribed. The two sets of slots give ordinary pairwise identity tensors. Since $W-h\le b_z+\ell\max(\beta,1-\beta)$, the weighted average of (8) and (9) with weights $R/(R+c_d)$ and $c_d/(R+c_d)$ cancels $b_z$. This proves (2). For $\beta=0,1$ use (9) alone. For $d=1$ the price is nonnegative.

### Size of the radial term

The logistic density $f(t)=e^{-t}/(1+e^{-t})^2$ satisfies
$$
             f(t)=\frac1\pi\mathbf E\frac{\mathbf1_{|Z|>t}}
                                             {\sqrt{|Z|^2-t^2}}
$$
for almost all $t>0$, from the uniform angle. The integrand is taken as zero off the indicated set. Thus, for $u>0$,
$$
 \Pr(|Z|>u)=\int_u^\infty\frac{2t f(t)}{\sqrt{t^2-u^2}}\,dt
           =e^{-u}\sqrt{2\pi u}\,(1+O(1/u))\qquad(u\to\infty).
$$
The first equality is Tonelli's theorem followed by the beta integral with variable $(t^2-u^2)/(|Z|^2-u^2)$. For the estimate write $t=u+s$. After extracting $e^{-u}\sqrt{2u}$ the integrand is $e^{-s}s^{-1/2}$ times $(1+s/u)(1+s/(2u))^{-1/2}(1+O(e^{-u}))$. The first two factors in this multiplier together lie between $1$ and $1+s/u$. Integrating the tail once more preserves the same asymptotic including the relative error. Taking $u=\log(d-1)$ proves (3).

## 4. The four output parts

Here $x=-q$, $y=0$ and $\Delta=x\cdot\nu$ as in (4). Let $B$ have rank $d$ and $d$ rows. Partition its columns into two linearly independent lists, meaning that each list is independent on its own. Let $U,V$ be their respective spans. Fix coordinates adapted as in [32i](the-intersection-of-the-two-column-spans.md). The rows have three groups $+,-,0$ of sizes $d_+,d_-,k$, with the common space $U\cap V$ in the last $k$ coordinates. Thus $U$ is on $+,0$ and $V$ on $-,0$. Put
$$
   (\rho_+,\rho_-,\kappa)=(d_+,d_-,k)/d,\qquad
   H_f=-\rho_+\log\rho_+-\rho_-\log\rho_--\kappa\log\kappa .
$$
Terms for empty groups are zero throughout.

Let $X,Y$ now denote the first and second column lists. Choose a subset $P_+$ of $X$ giving a basis modulo the common space, and $P_-$ of $Y$ likewise. For a fixed rational $0\le\beta\le1$ use any rational $a$ in the convex hull of
$$
        \beta\,\mathbf1_{X\cup P_-}+(1-\beta)\,\mathbf1_{P_+\cup Y}    \tag{10}
$$
over these choices. Both sets in the indicators are bases. The total input frequency at $x$ is $\alpha=\rho_++\kappa\beta$.

Prescribe column frequencies $a/d$ and uniform row frequencies. In each slot record the active column at its own input, a blank at the other, and the column vector at the output, as in (1). After projection separate the row word into its word of group names and three ordered lists of indices in the respective groups. Place these four parts at arbitrary positions $z_f,z_+,z_-,z_0$. With $F$ denoting the limiting price per slot, put
$$
   P=H_f z_f\cdot\nu+\rho_+\log d_+\,z_+\cdot\nu
      +\rho_-\log d_-\,z_-\cdot\nu+\kappa\log k\,z_0\cdot\nu .
$$

**Theorem 2.** At every choice of the four positions,
$$
        \boxed{\quad F-P+\alpha\Delta R
                           \ \ge\ \ell\big(\kappa\Psi_k(\beta)-H_f\big).\quad} \tag{11}
$$
The same lower bound holds for the lower limit along nonzero full count-sector tensors with frequencies tending to the specified ones. The full expression $RA-C+F-P$ used in the supporting estimate of 32i is therefore at least
$$
            \ell\big(\kappa\Psi_k(\beta)-H_f\big)
                               -\tfrac12(s+\ell)b(\alpha).             \tag{12}
$$
In particular for positive fixed fractions in the common space and a fixed nontrivial split of its senders, the square root order persists whenever the chord has fixed nonzero transverse length.

**Proof.** Fix arbitrary column weights. Use the same elimination as in §2 in the row order $+,-,0$. In the first list the pivots fill $+,0$ and in the second they fill $-,0$. The columns pivoting in $+$ form a maximum weight $P_+$, because in every prefix in weight order their number is the rank of the prefix modulo the common space. The same holds for $P_-$. The profile in (10) so obtained has at least the weight of $a$.

Project after elimination to this new profile and the prescribed rows. For each pure pivot we have $N/d$ occurrences. For each common pivot we have $N\beta/d$ from $x$ and $N(1-\beta)/d$ from $y$. Thus the row number argument again leaves **only the pivots**. The projections on row counts are local on the three ordered lists. The convex hull argument of (5) now applies with the price of this pivot example, independent of the chosen $P_+,P_-$ up to input relabeling. Indeed every original frequency vector used to obtain this example has weight at least that of $a/d$. Each sum bound has the fixed half perimeter for all six sites, so its logarithmic cost divided by $N$ tends to zero. Concatenation is local because the list lengths are fixed in each block. One projects the group word onto the group counts in each block, then uses those lengths to split the three lists. This also proves the same residual margin argument as in §2 for nearby frequencies.

It remains to lower bound the pivot example. Supply an extra common index at $x,y$ guessing the entire group word. Its cost per slot tends to $\ell H_f$. Each input checks the guess on its nonblank slots. Together these checks force the exact group word. The inputs can now permute their slots into the three ordered lists, retaining the group word. The resulting tensor factors exactly as follows.

* One common group word at $x,y,z_f$ costs $W_f H_f$ per slot in the limit, where $W_f=(\ell+|x-z_f|+|y-z_f|)/2$.
* The two pure lists are pairwise identities on uniform types. They cost $\rho_+\log d_+\,|x-z_+|$ and $\rho_-\log d_-\,|y-z_-|$.
* The common list costs $\kappa F_k(\beta;z_0)$ by (1).

Subtract the guess cost and $P$. Use (2), $W_f-z_f\cdot\nu\ge(\ell-\Delta)/2$ and $|x-z_+|-z_+\cdot\nu\ge-\Delta$. After adding $\alpha\Delta R$ we have at least
$$
 \ell\kappa\Psi_k(\beta)-\ell H_f+
              \frac{\ell-\Delta}{2}H_f
         +\Delta\left(\rho_+\log(1/\rho_+)
                          +\kappa\beta\log(1/\kappa)\right).
$$
The term multiplying $\Delta$ is between $0$ and $H_f$. Thus the last two terms together are nonnegative, giving (11). Finally the joint input entropy is at most $R+b(\alpha)$, since each list has at most $d$ symbols. The two individual entropies are at most $\alpha R+b(\alpha)$ and $(1-\alpha)R+b(\alpha)$. Inserting these upper bounds into [24d (2)](paying-for-the-information-at-each-end.md#2-two-descriptions-of-a-column) gives $C\le (A-\alpha\Delta)R+(s+\ell)b(\alpha)/2$, hence (12).

For example, the active lists in [30q §2](two-integral-bases-for-the-mixed-determinant.md#2-two-bases-and-rectangular-inputs) are $(e_i,B_i)$ and $(e_i,0)$ for $1\le i\le l$, with $B$ of rank $m$. Here $d=l+m$, $d_+=d_-=m$ and $k=l-m$. For $P_+,P_-$ one may use any column bases of $B$ in the two lists. This gives examples with the actual incidence pattern of the arithmetic reduction. The profiles in (10) are a specified family. The proof does not assert that a putative arithmetic violation must occur on them. More information in the inactive name, or a comparison using the original tensor before the displacement estimate, is outside the lower bound.

The [finite checks](check-choosing-between-bases.py) verify 40 pairs of weighted pivot orders on two examples and 40,966 terms of the exterior partitions. They do not sample spectral prices.
