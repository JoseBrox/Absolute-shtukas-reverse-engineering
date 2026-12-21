# Moving subgroup products on a ray

**AP-007.25a.** A list of integral group products in different subgroup
chains admits a simultaneous change of presentation. One can use the
whole subgroups, with their original multiplication, and move all their
inputs from a horizontal interval onto a ray below it. The estimate
costs the width of the small region in which the inputs move. There is
no factor of the logarithm of the group order in this cost.

The point for arbitrary recodings is that [11k](arbitrary-recodings-by-permutations-of-positions.md)
uses different stabilizers of a word in different columns. A change of
basis depending on that column is unavailable at the common output.
We use decomposition into representations only in a geometric estimate
for a single pair of presentations. The resulting comparison works
on the same sample at every prime.

## 1. Statement

Use the setting and normalization of
[11j §1](reversing-coset-flags-by-group-multiplication.md#1-the-comparison).
The hub is $H=(0,h)$, the origin is $O$, and a finite cloud $S$ contains
$O$ and all the other sites apart from $H$. Write $W$ for half perimeter,
with the length convention on segments, and $w=W(S)$. Let $\Pi$ be
geometric price or any of the local samples with integral domination.
For an $m$ by $l$ full row rank rational matrix $B$, the tensor uses
the column $B_i$ at the hub together with a label of hub size $D$. It
has the column tag $i$ throughout $S$, and an arbitrary shift $\beta_i$
in addition to the score specified below. Write
$$
 F=m\lim_{h\longrightarrow\infty}
             \big(\Pi^*(T;h)-h\log(mD)\big).
$$
Allow unchanged independent factors in each column on separate
registers as in 11j, with zero individual normalized excess for the
prices in use. The column tag controls all their readings.

Let $G$ be any finite group, $L=\log|G|$. Independently for each
column choose
$$
 G=K_0\supseteq K_1\supseteq\cdots\supseteq K_d=1,\qquad
 l_j=\log[K_{j-1}:K_j],\qquad 0\le x_1\le\cdots\le x_d.
$$
Write
$$
 P_j(c)=(x_j,-c x_j),\qquad
 \kappa(x,y)=\frac{\sqrt{x^2+y^2}-y}{2}.
$$
We compare the following labels, each with a common, unchanged output
alphabet $G$ at $H$.

* At $O$ record $a\in G$. At $P_j(c)$ record $k_j\in K_{j-1}$.
  At $H$ record $v=a k_1\cdots k_d$. Sum over all the independent
  inputs with coefficient one.
* Alternatively restrict each $k_j$ to a fixed set of representatives
  of the left cosets of $K_j$ in $K_{j-1}$.

Use in both cases the score
$$
                      -\sum_j \kappa(P_j(c))\,l_j.                  \tag{1}
$$
In particular the weights in (1) use the **successive indices** even
when the inputs range over the whole subgroups. Include all input
sites of both lists in $S$. We can reflect the horizontal coordinate
or take either sign of the slope parameter $c$.

**Theorem.** For two lists using the whole subgroups, with the same
$x_j$ and arbitrary parameters $c,c'$ in each column,
$$
                |F_{c'}-F_c|\le (m+2)l w\log 2.                   \tag{2}
$$
Either list may instead use representatives, at an additional cost
of at most $(m+2)l w\log 2$ for each such list. Adding missing
column tags to get to the common cloud costs at most $mw\log l$
on either side. Each individual scored group label has limiting
excess zero. All these estimates hold for the same shifts, at every
sample, with the hub limit taken at fixed finite format.

## 2. Individual value

Apply the projection estimate [11j (2)](reversing-coset-flags-by-group-multiplication.md#2-two-estimates-with-no-factor-of-the-alphabet-size)
to the restriction to representatives. Write $u=(u_x,u_y)$ for a unit
direction. Below the horizontal use $a$ and all the representatives.
Above it use $v$ and either all the representatives if
$u_x-cu_y\ge0$, or $a$ otherwise. Each choice recovers the assignment
without redundancy, since $a^{-1}v$ determines the entire tuple of
representatives. The unscored lower bound is
$$
 hL+\sum_j l_j\left(
       \frac12\int_{u_y<0}u\cdot P_j(c)\,du+
       \frac12\int_{u_y>0}(u\cdot P_j(c))_+\,du\right)
             = hL+\sum_j l_j\kappa(P_j(c)),                         \tag{3}
$$
using arc length. For $P=(x,y)$ the two integrals with the factor
$1/2$ are $-y$ and $(|P|+y)/2$. The full label dominates this
restriction by integral coordinate projections.

For the upper bound it suffices to treat the full label
geometrically. Use convexity in the ordered vector of $x_j$ with
$x_d\le r$. The score is linear there, and the vertices are zero
and the suffixes of height $r$. At a suffix starting at $j$, absorb
the prefix into $a$ at $O$. Replace the suffix at $P=(r,-cr)$ by
its product $k\in K=K_{j-1}$. This is an invertible reindexing after
retaining all suffix variables except the first one as independent
local vectors of ones. They can be removed or inserted for free. The
same applies to the spare prefix. Split $a,v$ by their shared left
coset of $K$. This leaves a wire of size $[G:K]$ between $O,H$ and
the multiplication tensor of $K$ on $O,P,H$. By
[11j §3](reversing-coset-flags-by-group-multiplication.md#3-the-value-of-the-product-label)
the geometric value is exactly
$$
       h\log[G:K]+W(O,P,H)\log|K|,\qquad
       W(O,P,H)=h+\kappa(P)+o_h(1).
$$
Here and below $o_h(1)$ is at fixed group and sites. At zero the
price is just $hL$. This proves the matching upper bound in the
limit. Integral domination gives the conclusion at the local prices
as well. The usual square pivot and hub transport of 11j give finite
limits for the lists.

## 3. Comparing two positions of one multiplication

Consider the one-row list consisting of the two presentations in
one column, with a binary tag throughout $S$. We first bound its
geometric value. By joint convexity in the $x_j$ and scores we
can again use just the suffix vertices. In doing so we include
the tag at the moving sites of both presentations, and keep the
tag at all fixed original sites. The moving sites stay on the
segments to $O$ inside the original hull. For a suffix vertex
the two reductions in §2 use **the same subgroup and the same
coset splitting at the hub**. The coset wire factors out. The
zero vertex requires just the wire and the binary tag.

It remains to compare multiplication in $K$ with its variable leg
at $X=(r,-cr)$ or $Y=(r,-c'r)$, with $c'\ge c$ by interchange.
Put
$$
 W_X=W(O,X,H),\qquad
 D_0=W(O,X,Y)-|X|=\kappa(Y)-\kappa(X)\ge0.                         \tag{4}
$$
The identity uses $|X-Y|=X_y-Y_y$, since the
horizontal coordinates agree. We prove that the unnormalized
geometric value including the two scores
$-\kappa(X)\log|K|,-\kappa(Y)\log|K|$ is at most
$$
                    (W_X-\kappa(X))\log|K|+w\log 2.                 \tag{5}
$$
The binary choice is absent at $H$.

Over the algebraic closure, decompose the group algebra as a sum of
matrix algebras of sizes $d_\lambda$, with $\sum_\lambda d_\lambda^2=|K|$.
In suitable bases the three legs at $O,H,E$, where $E$ denotes
the chosen site, have indices
$$
                 (\lambda,i,k),\quad(\lambda,i,j),\quad
                 (\lambda,j,k),\qquad 1\le i,j,k\le d_\lambda .
$$
The output change is identical for the two choices.

Use the power $N$ and the Gauss count formula
[22c §3](simultaneous-comparison-at-fixed-polynomial-multiplicities.md#3-fixed-multiplicities).
Within a fixed number $n$ of choices of $Y$, refine the sum by the
joint counts of $(E,\lambda)$, at most polynomially many at fixed
$K$. They can be read at $O$. The ordinary sum bound costs $o(N)$
at fixed $h$. In one part let $M$ be the number of sequences of
$\lambda$ with the given **total** counts, and $M_Y$ the number
with the specified counts for the $Y$ subword of length $n$.
Set
$$
               D=\prod_{\rm slots}d_\lambda,\qquad
               D_Y=\prod_{E=Y}d_\lambda,\qquad D_X=D/D_Y .
$$
Here $D$ denotes a wire size only within this calculation. All
three sizes are constant within the part. Use the following
construction.

1. Supply the choices on $S$ at cost at most $Nw\log2$. Supply the
   entire sequence of $\lambda$ on $O,X,H$ at cost $W_X\log M$.
   Restrict to the joint counts at $O$.
2. The $Y$ subword in slot order is now readable at both $O,X$.
   Supply it at $Y$ by an ordinary tap at cost $D_0\log M_Y$.
   One may send unused values to a fixed subword on entries killed
   by the count projection.
3. Use wires of size $D$ on $O,H$ and $H,X$ for the indices $i,j$.
   At $X$ split $j$ in slot order and send the $Y$ subword on a wire
   of size $D_Y$ to $Y$. Send the $k$ indices directly from $O$ on
   wires of sizes $D_X,D_Y$ to $X,Y$, respectively. Each receiving
   site knows all dimensions needed to decode its subwords. Remove
   redundant indices. At $H$ one uses just the entire $\lambda$
   sequence and the two entire wires.

All local checks have multiplicity one on the required entries. In
particular the $j$ indices at $H$ were never ordered using the
choice of sites. The cost of the wires in step 3 is
$$
 (h+|H-X|)\log D+|X-Y|\log D_Y+|X|\log D_X+|Y|\log D_Y
                 =2W_X\log D+2D_0\log D_Y .
$$
Thus the total cost, apart from the binary tag, is at most
$$
    W_X\log(MD^2)+D_0\log(M_Y D_Y^2)
                  \le (N W_X+nD_0)\log|K|.                          \tag{6}
$$
The last two inequalities are individual multinomial terms of
$(\sum_\lambda d_\lambda^2)^N$ and $(\sum_\lambda d_\lambda^2)^n$.
The two scores cancel the $nD_0$ term exactly. Taking the power
limit proves (5).

## 4. Returning to the joint matrix

The bound (5) plus the coset wire gives
$hL+w\log2+o_h(1)$ for the scored one-row pair. This is a
geometric upper bound for an integral array in its original group
basis. Integral domination supplies the very same upper bound for
each local sample, including when its residue characteristic divides
$|G|$. An unchanged factor can be included by multiplication.

The one-column replacement argument of
[11j §2](reversing-coset-flags-by-group-multiplication.md#2-two-estimates-with-no-factor-of-the-alphabet-size)
now costs at most $(m+2)w\log2$ in either direction. Indeed the
one-row pair has excess at most $w\log2$, each individual excess is
zero and the hub alphabets agree. For this argument the width of
the full set is between $h$ and $h+w$, since the cloud contains
$O$. Clear common denominators of $B$ before the integral row
operation and restore the same scalar term on both sides. A switch
to representatives is an integral cloud restriction on each column,
so the same argument applies to it directly. Summing and sending
any missing tags gives (2).

In particular, take the label of [11k (1)](arbitrary-recodings-by-permutations-of-positions.md#1-formula)
on the reversed word, with $G=S_n$ and its actual subgroups for
the letter class $\tau$. Write $F_{n,\tau}^{\rm ray}$ for the
result of replacing the representatives by the full subgroups
and using (1) at $c=b/r$, where $r>0$ bounds all the small
horizontal coordinates and $r=O(n^{-1/2})$. Keep the other word
fixed. For the original separate word list of 11k one gets
$$
 \left| F_n^+-\sum_\tau \rho_\tau F_{n,\tau}^{\rm ray}\right|
        \le O\left(\frac{\log(n+1)}{\sqrt n}+b\right).               \tag{7}
$$
This follows by applying (2) within each class, since the width is
$O(r+b)$. The estimate is uniform in the shifts and samples. One
can also raise the other word by
[22g (4)](raising-the-endpoints-of-arbitrary-word-frames.md#2-a-vertical-change-of-presentation-in-any-rank)
with the same order of error. The group label here has its original
joint output $a k_1\cdots k_d$, even for two chains with no common
proper terms.

## 5. What can be charged by copying on this ray

Here is a further reason for keeping the whole subgroups. The
subgroup at the last input in 11k is the common word stabilizer
$J=H_\tau$. We can retain its contribution even though the other
subgroups depend on the column. This matters because
$\log(n!)$ is larger in order than the logarithm of a word class.

Take a power with $N$ slots and prescribed column and row counts,
as in [22d §4](directional-symmetries-and-the-full-cost-of-group-products.md#4-in-a-projected-matrix-test).
Use the full products with a common finite group $G$ and parameter
$c\ge0$. Assume the last input subgroup is the same $J$ in each
column and $0<x_1<\cdots<x_d=r$ in each, with common $r$. Define
$$
     L_j(i)=\log|K_{j-1}(i)|,\qquad
     M=L+\sum_i \rho_i\sum_j L_j(i),\qquad \rho_i=N_i/N ,
$$
where $N_i$ counts the uses of column $i$. Thus $NM$ is exactly
the log number of assignments in this register given any one
column sequence. Use a compact convex body $C$ containing zero,
of diameter at most one. Set
$$
 \Omega_c=\{u_y<0,\ u_x-cu_y<0\},\qquad
 E_c(C)=\tfrac12\int_{\Omega_c}h_C(u)\,du .
$$

After making the tag copies at scale $tC$, completing the copies of
this register contributes at least the following to the price
increase divided by $Nt$, in the lower limit as $t\downarrow0$,
at either price:
$$
              M W(C)-\log[G:J]\,E_c(C)-O(Lr/h).                    \tag{8}
$$
This charge adds to the charges for other independent registers,
since none of their symbols move under the actions below. The tag
at each original cloud site and its translates must be available.
In particular the statement concerns the copy of the actual
shared array, including its row coefficient.

To prove (8), refine to a common list of levels in the union of the columns, using
trivial symbols at unused sites. Supply the value of the column
tag wherever a permutation depends on it. Use the directional
copying proof [22d §2](directional-symmetries-and-the-full-cost-of-group-products.md#2-proof)
with the minimum orbit version of
[24s §3](a-cut-formula-for-finite-group-relations.md#3-proof-of-the-direction-bound).
One can select the actions separately for each active column at
the cloud, acting trivially on the other columns. For a fixed
sequence the orbit sizes multiply in the slots. Since the counts
are fixed, the resulting rates for each level are the same for
all sequences. The only actions affecting the hub will use the
same group element in every column of a given slot.

The left action of $G$ on $a,v$ pays $L$ for $v$ above the
horizontal, and $L$ for $a$ below it. A right multiplication of
one input and the inverse left multiplication of the next preserve
the product. For the first pair take $a,k_1$. For a later pair
$k_j,k_{j+1}$ use elements of $K_j$.

* If $u_x-cu_y>0$, each $k_j$ projects above its predecessor.
  These pair actions pay the whole $\sum_j L_j(i)$.
* If $u_x-cu_y<0$, the same actions now pay $L$ for $a$ and
  $\sum_{j=2}^d L_j(i)$ for the first $d-1$ inputs. Above the
  horizontal this suffices together with the output. Below the
  horizontal count $a$ only once. There is also the right action
  of $J$ on $k_d,v$, paying $\log|J|$ whenever $k_d$ projects
  above the hub. Each $k_d$ is at height at most zero, so this
  holds simultaneously off an arc of length $O(r/h)$.

This proves (8). When adding (8) to the tag bound
$W(C)\min(I,R)$ of 22d (6), with $I,R$ the log numbers per
slot of active column and row sequences, the resulting **total** derivative
bound extends to ties and zeros, retaining a common last position.
Indeed perturb the finitely many occurrences preserving the order
and that common position, including copies of the tag there. Pass
first in each positive secant by continuity of the prices, then
take the derivative by convexity. Repeated tags at the same site
are free both before and after the copies. This also applies with
other register charges proved on the perturbed arrays and uniform
in this perturbation.

In (7) we can take $a$ in 11k large enough for the final
position to have horizontal coordinate $r$ in every column.
Then $\log[G:J]=\log|\tau|\le n\log|\Omega|$ with $\Omega$
the original letter alphabet. If zero is the **lowest leftmost**
point of $C$, then $E_c(C)=o_C(c^{-2})$ as $c\to\infty$.
Indeed $\max_{(x,y)\in C}(-x-\lambda y)=o(\lambda)$ as
$\lambda\downarrow0$, by compactness and the choice of the
contact. Integrate with $\lambda=|u_y/u_x|\le1/c$. Thus the
two error terms in (8) vanish in order $h,n$ at fixed $b>0$
and $c=b/r$, even for the full symmetric group.

**Boundary.** The ordinary readings on the upward right ray in
22g use the lowest **rightmost** point for their corresponding
estimate. Equations (7) and (8) do not identify these two points
or remove the cost of translating the two registers separately
when the column carries a vector at the hub. This is a paper
argument.
