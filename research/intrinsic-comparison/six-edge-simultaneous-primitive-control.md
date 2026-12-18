# A simultaneous six-edge price test with a charged primitive output

**Result.** One explicit six-active-edge binary parity lattice supports both a primitive spectator cancellation with zero charge and a two-output primitive map retaining the entire unbounded vacancy charge of the original triangle. The latter uses one fixed coordinate-word control. The full bordered raw Smith profiles can be **identical**, at every finite stage and every prime, for a family of primitive constraints whose actual output charges range from zero to the entire cyclic group (and whose dyadic depth can differ by one). Thus equality of bordered raw data alone cannot substitute for knowing the primitive projection. At the same time the actual alias extension is arithmetic-safe **for this declared joint control**, uniformly over scalar statuses, not merely on one occupancy profile.

These statements are about the finite binary residual sheet and its fixed-core Gaussian scalar mixtures. The coordinate test is a specified literal **residual-word** subspace, not a new supposedly calibrated physical split.

## Literal coefficient decomposition for prototype aliases

Let $K_0$ be the coefficient root lattice of a connected triangle tuple encoder and $E$ the common 16-word parity lattice. Write $G$ for its finite vacancy group, and $P_h$ for the partitions by tag in slot $h$; triangle edges $01,02,12$ use $P_2,P_1,P_0$. Choose a prototype record $r_*=(x,y,z)$ (the baseline is allowed). For each of three spectator edges $i3$, append a fresh pair of records
$$
                      r_i=(x,y,z_i'),\qquad r_i'=(x_i',y,z_i')
$$
with new tags $x_i',z_i'$ unique as indicated. In tuple equations these introduce the unit aliases $z_i'=z$ and $x_i'=x$, preserving $G$. On the actual scalar root lattice $K$ take
$$
              h_i=e_{r_i}-e_{r_*},\qquad a_i=e_{r_i'}-e_{r_i}.
$$
Together with the old root basis these form a unimodular basis: in the two fresh record coordinates their matrix is triangular unit. In this **single** common basis:
* the $01$ scalar lattice is its old space plus the three $\mathbb Z a_i$ (the new slot-2 blocks are the isolated pairs $r_i,r_i'$);
* the $12$ lattice is its old space plus the three $\mathbb Z h_i$ (each $r_i$ lies in the old slot-0 block of $x$, and each $r_i'$ is a fresh singleton there);
* the $02$ lattice is its old space plus both groups of new roots (the two records both lie in the same old slot-1 block);
* on spectator edge $i3$ use the root $a_i$.

All scalar columns are genuine graphical root columns in the original coefficient lattice. One may use the displayed differences themselves plus the chosen old spanning trees as bases; every such difference is an allowed root. Consequently every actual marked input splits over the exact coefficient direct sum **old triangle, three channels $a_i$, three channels $h_i$**. An $a_i$ channel has precisely the edges $01,02,i3$, a physical tree, and an $h_i$ channel precisely $02,12$, a path with spectator. This is stronger than the all-high occupancy calculation for more general aliases: choosing a prototype with the two successive one-slot changes gives a simultaneous integral splitting of the entire control diagram. The scalar cut on an edge can be independently high, full, or empty and this splitting is unchanged.

## One actual bordered control family

On $V=K\otimes E$, let $I:D_I\to V$ be the original three triangle-edge columns **with** their alias coordinates, and $J:D_J\to V$ the three spectator-edge columns, using the same actual edge-cut sublattices throughout. Also write $I,J$ for their images when no confusion results. Take $T=K\otimes e_S$ for the single word
$$
                                  S=\{1,2,3\},
$$
choosing the triangle vacancy slot zero together with the occupied spectator. Use the fixed source $D_I\oplus D_J\oplus T$. For an integer $c$ consider the declared primitive output
$$
 \begin{split}
      A_c(u,v,t)&=Iu+Jv-ct,\\
      P(u,v,t)&=(Jv,t)\in V\oplus T,\qquad
      M_c=P\ker_{\mathbb Z} A_c .
 \end{split}
$$
This is an actual kernel followed by an output, not merely a reading of an occupancy raw determinant. It includes all six columns in the first constraint and two genuinely distinct outputs. Its complete raw bordered matrix is integrally equivalent to $I\oplus J\oplus T$, by subtracting the first output and adding $c$ times the second output from the constraint row. In particular every raw Smith factor of $(A_c,P)$ is independent of $c$, at the finite stage. In the effective scalar target the normalized maximal minors are unit for this stacked presentation: after the same row operations the coefficient blocks are graphical triangle columns, three independent spectator roots, and the identity on the word control. No global total-unimodularity assertion is necessary about presentations after arbitrary row operations.

The resulting primitive sublattice is the fiber product
$$
                  M_c=\{(j,t)\in J\oplus T:ct-j\in I\}.
$$
The individual spectator roots are an independent primitive lattice with each edge cut primitive, so $J\oplus T$ itself is primitive in $V\oplus T$. On each $a_i$ or $h_i$ channel the triangle image $I$ uses at most two parity edges, whose positive cuts admit one same-lattice integral pair splitting (or directly have primitive sums for forests). Full or empty statuses preserve primitivity. Thus $V/I$ is free in every added channel and the displayed kernel is primitive there for **every** $c$ and every scalar state. The spectator-free old channel contributes exactly the sublattice of $T_0=K_0\otimes e_S$ on which $ct\in I_0$. In particular the full primitive charge is exactly
$$
             \operatorname{Tor}\operatorname{im}
                   \bigl(cT_0\longrightarrow V_0/I_0\bigr),           \tag{1}
$$
where $V_0=K_0\otimes E$. This is an integral isomorphism: the quotient of the primitive domain $J\oplus T$ by $M_c$ is the image of the indicated difference map into $V/I$, and its torsion is the output-saturation quotient. It does not confuse reduction of a rational primitive step with a kernel formed modulo a prime. The raw summed cost itself is unchanged by the alias extension for all states; the $a_i$ three-edge trees and $h_i$ two-edge trees have primitive parity sums (use the signed token-graph tree formula, including full and empty cuts). In the bordered raw test only their two-edge $I$ and individual $J$ are needed.

As a simpler companion on the exact same marked inputs, omit $T$ and use $A=I+J$, $P=J$. Its primitive image is $I\cap J$, primitive at every state by the same tree-channel splitting. At the all-high state the rank is 18: each $a_i$ channel has a rank-12 two-edge triangle sum, a rank-8 single-edge attachment, and rank-14 three-edge tree sum, so its overlap rank is six. No old-triangle or $h_i$ channel contributes to this overlap.

## Surviving charge and an identical-raw comparison with different primitive outputs

At the all-high state of the six cuts, $T_0$ lies in the triangle vacancy sector (its spectator is occupied). Its map to the raw cokernel is the tag insertion in slot zero into $G$. In the doubling and repeated-depth block encoders this is surjective, since the free initial tag from which all variables are determined is in slot zero. Thus in these families (1) is exactly $cG$, as a finite group. All $M_c$ have the same all-high rational output rank $r+18$, where $r=\operatorname{rank}K$: the old word output has full rank there; each $a_i$ channel gains one word parameter on top of its rank-six spectator overlap (the word lies in the all-high tree sum); and each $h_i$ channel contributes its one word parameter (the word contains edge $12$). This rank calculation also holds at $c=0$.

For $c=0$ the charge **always vanishes**. For $c=1$ the indicated all-high charge is $G$. For the fixed dyadic depth blocks with $G=\mathbb Z/2^D$, $c=2$ gives exactly $\mathbb Z/2^{D-1}$, with the trivial group interpreted when $D=1$. The upper, original and delayed charges therefore occur on the **same actual** six-edge lattice, and the full bordered raw profiles are literally equal for the three choices. This is a counterexample to inferring primitive cancellation solely from the raw bordered Smith data or from the cancellation of the spectator-sum output. It does not assert primitive equality for a genuinely different constraint map $A_c$, and the necessary separate $A_c$-projection information is visible in the proof. In particular it is not a counterexample to control theorems that declare the raw constraints and their true saturation indices in addition to the bordered profile.

### Pure-prime transfer through one word in the cyclic Mahler family

For completeness the same slot-zero insertion is eventually surjective in every fixed-lag cyclic Mahler prime-escape family. Use its notation $F=t^2+t+1$, $P_d=(1+t^{d-1}+t^d)/F$ with $d\equiv2\pmod3$, $N=3m$ and $Q_N=(t^N-1)/F$. The finite group is $G=\mathbb Z[t]/(P_d,Q_N)$. Under the multiplication-by-$F$ identification, the slot-zero generator $x_{3k}$ corresponds to
$$
           \frac{t^{3k}-1}{F}=(t-1)(1+t^3+\cdots+t^{3k-3}).
$$
Successive differences and $Q_N=0$ give $(t-1)t^{3k}$ for all $k$ modulo $m$, and $t^{3m}=1$. The element $t-1$ is a unit already modulo $P_d$, since $P_d(1)=1$.

The order $\mathbb Z[t^3]$ has image of finite index in $\mathbb Z[t]/P_d$. Indeed $P_d$ has simple roots: the only nonzero candidate repeated root of $R_d$ would be $-(d-1)/d$, where $R_d$ cannot vanish. Two distinct roots of $P_d$ cannot have the same cube. Otherwise take $\alpha,\zeta\alpha$ with $\zeta$ primitive cubic; putting $A=\alpha^d,B=\alpha^{d-1}$ gives $A+B=-1$, $\zeta^2 A+\zeta B=-1$, hence $A=\zeta^2,B=\zeta$ and $\alpha=\zeta$, a removed root of $F$. A Vandermonde on the distinct cubes proves that $1,t^3,\ldots,t^{3(d-3)}$ span the rational algebra. Their lattice index is some fixed finite integer depending on $d$. In the pure-prime family $G$ is eventually prime to this index, by its established prime exclusion at each fixed prime. Therefore the image of $\mathbb Z[t^3]$ on $G$ eventually equals all of $G$. The one actual word probe thus retains the entire vacancy group also in this family (not merely one visible $p$-primary direction).

## Summed control on the Gaussian sheet

Keep the shared binary core and these finite coefficient outputs fixed within a stage sequence, refining only the diagonal score grids. Conditional on the grid values each input is high/full/empty. All maps discussed above, including the actual kernel-output and its saturation, are direct sums over those cells. Thus their complete Smith arrays are finite mixtures of the fixed conditional-state matrices, simultaneously for the raw bordered and both primitive tests. The finite-state Gaussian convergence gives weighted $\ell^1$ convergence of their all-prime/all-depth costs, uniformly over thresholds for each fixed test. The cancellation in the added channels and the equal raw profiles for the various $c$ hold in **each cell**, not just in this limit.

For any cell the charge of this primitive output is bounded by the old triangle vacancy charge on that sector: (1) is a torsion subgroup of the old raw quotient. If some old edges are in the whole state, first quotient their common graphic coefficient space on all words; this is a graphical contraction, and its contribution is primitive. In the remaining active graphical triangle at vacancy sectors the three-tag Laplace bound gives $\log|\operatorname{Tor}|\le r\log3/3$, using an effective rank no larger than $r$. Inactive scalar components can add only free factors. Thus normalization by the original target $16r$ gives the coarse uniform per-test primitive price cap $\log3/48$, including all primes and depths at once. This is a bound for the declared output, not for unbounded nested operations. The Mahler one-word lower rate is $m(1+x+y)/16$ before the fixed positive all-high-only cell mass. For a finite Gaussian sheet other cells are nonnegative contributions, and one should not infer that the full averaged primitive profile is supported only at the primes visible in the all-high cell.

**Checks.** The [exact checker](../../computations/six_edge_primitive_price.py) uses actual integral kernels from Smith transformation matrices, full bordered Smith forms, and the explicit residual-word lattice, not a proxy from rational covariance. It checks all-high $c=0,1,2$ comparisons on odd, dyadic and fixed-odd-prime transfer examples, exact alias-channel primitivity through all local half/full/empty patterns, and the eventual Mahler slot-surjectivity modular test. The all-threshold and unbounded-row scoped conclusions above are proved analytically.
