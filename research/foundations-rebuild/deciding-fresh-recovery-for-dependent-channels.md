# Deciding fresh recovery for dependent channels

**F0.7a / F0.7b. Proposed by @artuskg (AI-assisted research).** Integrated with the explicit dependency on #79. [Base `2c284b74`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/2c284b74acf56d68b453d976ef660b0448148116). AP-007, equation-first track.

Can every sufficiently deep solution of a changing system of equations be corrected on a fixed list of returns? There are two quantifiers to watch. At a fixed prime a correction may have to work at many depths **in the same diagram**. Across primes an input restriction can disappear from every fixed finite window simply by moving to a new prime.

We give two decisions for the class below.

* With arbitrary prime support, an additional rational test on the **whole return** of one vertex suffices beyond the hard tests. In particular there is no residual rounding test when every row can use every prime. Testing one row at a time can give the wrong answer.
* At primes where optional rows are allowed to impose genuine restrictions, we give a terminating decision even when one output channel can depend on several inputs. It includes the case in which a comparison is visible on only part of a receiver. The main steps are an extraction by iterating errors (§5) and elimination of linear constraints on arbitrarily many copies of finite group orbits (§§7–9). The decision is finite in principle. The bounds give no practical complexity guarantee.

**Status and dependencies.** The variable-prime argument in §2 works with a hard recovery theorem as input. The finite decision for the local rounding problem in §§7–9 is an independent mathematical statement. The application to these marked systems uses the rational classification, correction and calibration results specified below from [joint equations, draft #79](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6b239be28246718557a2a0408387d77dbec36344/research/foundations-rebuild/recovery-under-joint-receiver-equations.md) (denoted J). Its hypotheses apply throughout the application. This note proves the additional steps. The starting question is [the scalar-unit enlargement](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2c284b74acf56d68b453d976ef660b0448148116/research/foundations-rebuild/PLAN.md#L254-L256). The accepted special case is the [partition theorem](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2c284b74acf56d68b453d976ef660b0448148116/research/foundations-rebuild/a-partition-test-for-changing-receiver-networks.md). See also [draft #77](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/afe9153711d28ef11f4b689efdd8b29d3175be6c/research/foundations-rebuild/changing-receiver-coordinates-and-growing-depths.md) (denoted T), particularly §§5–8. T gives an escaping-prime example for one row, and J §§7,9 decide special cases for separately addressable channels. J §5 gives a quantified criterion for the general case considered there.

This is a decision about prescribed operations on one repaired marked carrier. There is no assertion that the unrestricted integral comparison is presented by such operations, that it preserves these marks, or that the unrestricted degree or any original tensor comparison follows.

## 1. Input, outputs and prior lemmas

Use exactly J §§1–2, except for the prime permissions specified below. Here are the conventions to make the reduction checkable.

* Take the fixed entry-11 signed OR3/K repair with opposite arrows $-N^{\mathsf T}$ and both old probes zero at all six receivers. Use the stable lattice and the full return $z=H_{\rm fix}r$. The [entry-11 repair](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2c284b74acf56d68b453d976ef660b0448148116/research/intrinsic-comparison/sixteen-letter-max11-k-prime-seven-four-copy-repair.md) fixes the carrier. We use the [stable reader and kernel calculations](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2c284b74acf56d68b453d976ef660b0448148116/research/foundations-rebuild/gluing-overlapping-marked-receivers.md) and [integral kernel description](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2c284b74acf56d68b453d976ef660b0448148116/research/foundations-rebuild/different-receiver-overlaps-and-the-cycle-obstruction.md) in the form recorded in J §1. The stable rank-16 reader lattice is common in the 64 raw positions. The readings $f,a,b_0$ there split integrally, with unit lifts $D_4-D_2,D_2-D_6,-D_2$ in the published stable ordering. We use $a,b_0$ at 0 and $f_i$ at $0\le i\le5$. Put
  $$
     y^\circ=(2,9,-37,17,-7,83),\quad q_i=14y^\circ_i,\quad
     c=f_0-4a,\quad x_i=f_i-2y_i^\circ a\quad(i>0).
  $$
  Kernel changes on the marks are independent change of $b_0$ and $\delta a=7g,\ \delta f_i=q_i g$. The changes have integral lifts. Changes supported at one reader with the indicated readings zero are radical. At nonzero labels only $f_i$ is indicated. In particular $c,x_i$ are integral readings of the return and $x_1$ measures 126 times a normalized difference. Use the fixed linear prescribed zero-return readers of J §§4,6 for gauge $g$. The marks on a zero return determine its gauge uniquely in characteristic zero.
* A nonempty finite set of colours has tag spaces $V_s=\mathbf Q^{d_s}$ with $d_s\ge1$. At each vertex use a type from one common finite menu independently on every tag. It imposes homogeneous integral hard equations on $z$ and private variables and can specify optional integral linear readings $\ell_j$ on them. Include the bare unrestricted and bare zero-return types. Wiring uses the same matrices in all 64 raw positions of a receiver. Slots can be attached independently, including coincidences, repeats and arbitrary reuse. Include literal sharing at each label within a colour.
* Each of finitely many joint operations imposes $\sum_j A_j u_j+Cw=0$ in each raw position with integral matrices and private witnesses per occurrence and position. Its slots have specified colours $s_j$ and labels $i_j$. Require the rational relation
  $$
        R=\{(v_j):\exists w,\ \sum_j q_{i_j} A_j v_j+Cw=0\}
  $$
  to project onto each single slot. Denominators used in rational changes are retained in the integral problem.
* An optional reading imposes $\ell_j=m_j t_j$ with new independent private slacks per tag. A **permission pattern** $J_0$ is a subset of the finite list of rows indexed also by type. At prime $p$ exactly the rows in $J(p)$ may have a positive exponent $v_p(m_j)$. Exponents are arbitrary, independent across vertices and rows, common to the tags there, with finite support per positive integer $m_j$. For a decision the input gives a partition of the primes by patterns, specifying for each pattern either its complete finite list or that it occurs infinitely often. No decision about infinitude of a set defined by a program is implied. In fact the identities of primes in infinite classes will not be needed.
* Impose a fixed homogeneous integral observation on the full returns of boundedly many ordered distinguished vertices, observer variables, input and output of fixed positive dimensions. Diagrams are arbitrary finite ones. At depth $h$ the raw report reduces the integral report modulo $p^h$, while the fresh report solves the presentation over $\mathbf Z/p^h$. Recovery for a convention means that for every sequence, eventual agreement at each fixed $p,h$ with the full graph of a fixed $\mathbf Z_p$-linear map $F_p$ reduced to that depth implies eventual equality of the integral reports to one full integer graph agreeing with all $F_p$. No real convergence is assumed.

Recall the following tests and inputs from J. Hardening a set of optional rows means setting them exactly zero, forgetting the other optional constraints.

1. $A$ requires each $R$ to be determined by its binary projections $B$. Include opposite orientations. In each $V_s$ generate the subspace lattice from $0,V_s$, pair kernels, sums, intersections and images along the pairs. Require distributivity. For each join-irreducible $J_1$ let $U$ be the largest element missing $J_1$ (not containing it). Require finite closed-path groups on the transported quotients $V_s/U$, as in J §2. Testing just the diagonal factors is insufficient.
2. $P$ requires rational $d_1\ne d_2$ common to the menu making the hard image on
   $$
     L=a/7+d_1 c,\qquad D=a/7+d_2 c,\qquad t_i^*=f_i/q_i\quad(i>0)          \tag{1}
   $$
   consist of independent values on equality blocks for every type. If a proper binary projection links 0 to a nonzero label, call this **mixing**, and require $d_1=1/28$, so $L=f_0/28$. Here proper excludes the full product. Write $P^+(J_0)$ for this same test including all hardenings by subsets of $J_0$. One choice of coordinates must work throughout that test. Coordinates can be chosen afresh for different tests.
3. We use the finite hard tests, rational simultaneous splitting and uniform hard correction of J §§2–3. In particular after $A,P$, hard integral boundary lattices after a fixed observation range over a finite list. A fresh hard solution at depth $H$ lifts, with changes of valuation $\ge H-O_p(1)$ on old variables, to an exact hard solution over $\mathbf Z_p$ including the observation. Constants are independent of diagram size. Rational sections for vertex variables and for edge witnesses on their images come from finite lists. The position coordinates other than the seven in (1) are free locally, with the kernel and supported directions above. Under mixing one can use a common basis of reader covectors divided by $q_i$, with first two coordinates $L,D$ at 0 and first $t_i^*$ at $i>0$. Its second coordinate at $i>0$ is free. Without mixing the changes at 0 and away from 0 may be chosen separately.
4. We use the hard failure direction of J §4 and the hardening failure there for one allowed prime. For the local necessity argument we use J §5. Namely, if fresh recovery holds with a single allowed prime $p$ and its allowed rows, the following property $\mathcal C_p$ holds. On the compact $\mathbf Z_p$-spaces of actual hard vertex solutions (one space per type and colour) there are locally constant self-maps preserving every exact integral joint relation, including sharing, and never decreasing the minimum tag valuation of any allowed row. They can be chosen to fix the returns at any prescribed finite set of points simultaneously. The maps need not be additive. J §5 proves this by universal finite diagrams with independent witnesses in each occupied cell, followed by stabilization of the modules of pinned returns. Failure yields a scalar counterexample. We use no termination assumption for that family of diagrams.

These are proof inputs from the indicated revisions. In particular later references to necessity for these readers depend on the failure and pin results in item 4. All arguments about rounding after passing the rational tests are given below.

## 2. Decision and the moving-prime obstruction

For every pattern $J_0$ occurring infinitely often perform the following rank test at each scalar type. On its entire hard solution space $X$ with full return map $z$, use $\ell$ for its rows in $J_0$. Require
$$
                  z(X\cap\ker\ell)=z(X) \quad\text{over }\mathbf Q.          \tag{2}
$$
Equivalently $\ell(X\cap\ker z)=\ell(X)$. Both assertions say that an arbitrary hard point can be changed, keeping its return, to kill these readings. We can make the change using **only the private variables**. Indeed any change with zero return has private part satisfying the homogeneous hard equations at return zero and giving the same changes of readings as the whole change.

**Theorem 1.** With the inputs of §1 the following are finite decisions.

* Raw recovery holds precisely for $A,P$ and (2) at the infinite patterns.
* Fresh recovery requires those same tests and, for each prime belonging to a finite pattern class, $P^+(J(p))$ and the local test in §§3–4, decided by §§7–9. Together these conditions suffice. Empty row lists need no local rounding test.

In particular if arbitrary positive $m_j$ are allowed independently, raw and fresh recovery coincide. Their common extra requirement beyond $A,P$ is (2) for all the rows simultaneously. If every $m_j$ is supported on a fixed finite prime set, (2) is vacuous. The second assertion then decides the full class of J.

**Proof at moving primes.** If (2) fails, choose an integral form $\lambda$ on returns zero on the smaller image and nonzero on the larger. On integral hard solutions $\lambda(z)$ has image $d\mathbf Z$ for $d>0$ by clearing denominators. On $X$, $\lambda z$ factors through $\ell$. Some positive integer $C$ makes $C\lambda z$ an integral combination of those readings there.

Take distinct primes $p_n$ with this pattern avoiding $Cd$. At one vertex require $m_j=p_n$ on those rows, 1 otherwise. Use one tag in the observation
$$
                         d x=\lambda z,\qquad y=x .
$$
Set the other tags to zero. The integral input lattice is exactly $p_n\mathbf Z$. Divisibility follows from the integer combination and attainability follows by multiplying a fixed witness for $d$ by $p_n$. Both reports therefore give the full identity eventually at every fixed prime power, since the observer always imposes $y=x$. Even a stationary real identity graph cannot see this defect.

Suppose (2) passes. Choose for each such pattern and type a rational linear right inverse for the indicated readings into the private hard directions at zero return, defined on the image. Outside a common finite denominator set, at any prime of that pattern we can kill every enabled reading integrally without changing any reader, edge or observation. Thus the exact local report agrees there with the hard one. At a prime, only rows with positive exponent impose restrictions, since all other multipliers are units. Exact local reports are the extensions of integral reports by Smith form.

Take the union of the denominator set and all primes in finite classes. Off that finite union, raw graph agreement and the finite list of hard reports imply a single rational graph for all recurring hard reports. Indeed each recurring hard report has the indicated exact graph at every such prime by compactness and separation by all depths. One prime already determines the common rational subspace by scalar extension. The slacks leave this rational span unchanged. The integral reports are consequently graphs over finite-index input sublattices on a tail. No prime outside the union divides these indices, and eventual full raw projection at depth one at each of the finitely many others gives index one. This proves raw sufficiency and agreement with every $F_p$. Hard failures persist with multipliers 1, so necessity follows from §1 and the example.

For fresh sufficiency, at **every fixed** prime of an infinite pattern, even at a bad denominator, there is uniform correction. After hard correction we have
$$
          \nu(\ell_j)\ge\min(k_j,F),\qquad k_j=v_p(m_j),\qquad F=H-O_p(1)
$$
for the old variables, writing $\nu$ for least tag valuation with $\nu(0)=\infty$. The equality of reading images in (2) persists on projecting to any subset of rows. Take a common nonnegative cost $C_*$ for all the corresponding private right inverses, measured by loss of valuation, including evaluation of the remaining integral rows. At each vertex separately choose an interval $(n,n+C_*+1]$ ending at or below $F$ containing none of its enabled $k_j$, using one more consecutive interval than the maximum number of rows. Thus $n=F-O_p(1)$. Set to zero the readings of depth $k_j>n$. Their current valuations are at least $n+C_*+1$, so the changes preserve all lower requirements. The observation stays fixed. This works on the actual spaces and does not require a common bound in $p$.

For a finite-class prime retain just its enabled rows and allow just that prime. This subproblem gives the remaining necessities by §1 and §§3–5. Sections 3–6 prove uniform correction for each passing prime. Combining the corrections gives raw graph agreement from the fresh hypothesis at every fixed depth. The reverse inclusion of raw in fresh at a given depth always holds. Raw sufficiency finishes the proof, subject to the local arguments below. $\square$

**Why simultaneous and why full?** On the unrestricted type with a private scalar $u$, take $\ell_1=u,\ell_2=u-x_1$. Either row can be killed privately. Requiring both rows at the same moving prime restricts $x_1$, which has a supported unit lift. Requiring them at disjoint prime sets instead gives (2) for each singleton. There is no moving obstruction in that case. Also the seven positions need not detect a restriction on other return readings. For instance one can use an integral return form nonzero on the kernel of $(c,x_1,\ldots,x_5)$ in the return image and choose it to vanish on a rational complement there. Such a form exists by rank 16 versus at most six. Hardening this one row leaves the position image unchanged by the gauge freedom, yet fails (2).

## 3. Which differences can be seen?

Fix a prime $p$ belonging to a finite pattern class. Keep only its allowed optional rows. Assume $A,P^+$ and choose (1). Say a hard type is **free** if $c$ is not forced zero. A virtual position $L$ or $D$ is **exposed** if in some free hard type it is tied to a nonzero label. Only the original hard types count for exposure. Changes refer to strict decreases of the image in (1) on hardening one or several rows of a type.

### Elimination

Here is the reduction of T §5 and J §6. Work first on a scalar hard solution, with $X$ the independent position blocks. Restrict the optional rows to the kernel over $X=0$. In fixed coordinates in their span choose a basis $I$ of the restricted rows maximizing
$$
                    p^{\sum_{i\in I} k_i}|\det I|_p .
$$
Use the empty basis in rank zero. The values $Y_i=\ell_i$ for $i\in I$ are independent at fixed $X$. Complete by private coordinates. Write
$$
           \ell_j=\sum_{i\in I} c_{ji}Y_i + D_j(X)\qquad (j\notin I).
$$
Row exchange gives $v_p(c_{ji})\ge k_j-k_i$. The image on hardening $I\cup\{j\}$ is exactly $\ker D_j$ on the old blocks. By the common partition test, $D_j$ vanishes or is $\lambda_j(X_u-X_v)$ with $\lambda_j\ne0$ rational. Indeed a codimension-one coarsening merges two blocks. All other reader coordinates remain independent, by the supported directions and the kernel change at $b_0$.

Exact requirements on all tags are therefore $\nu(Y_i)\ge k_i$ and $\nu(X_u-X_v)\ge k_j-v_p(\lambda_j)$ for the indicated rows. After hard correction at depth $H$ these hold with depths truncated at $F=H-O_p(1)$. For terms where a chosen $k_i$ exceeds the original truncation, use the fixed coefficient valuations instead of the exchange bound. All choices come from finite lists.

### Cases

**N.** If there is no change, there is no local test beyond the rational tests. This includes hardenings which change the whole return but leave (1) alone. The $Y_i$ still require correction (§6).

**B.** If hardening changes the image even on imposing $c=0$ before and after, two independent terminal gauges can be compared. Choose two merged blocks of the restricted partition, attach zero terminals at representative positions and impose $c=0$ by sharing 0 with a zero terminal, reusing the relevant one if needed. If there is a change, but none on $c=0$, any changing hardening merges just $L,D$. To see this, in the old partition setting $c=0$ adds at most the one identification $L=D$. The hardened subspace contains this entire restricted subspace. So a strict decrease gives exactly that subspace, starting at a free type. If now **both** positions are exposed, attach two exposing types by sharing 0 and use zero terminals at the respective nonzero labels. This also gives case B. In either construction the terminal gauges $U,V$ are independent before hardening and agree after the selected rows vanish. Shared readers can be matched at prescribed marks by the supported directions, setting $b_0=0$ at 0. These are the two-terminal tests of J §6.

In the remaining cases every nonzero residual is proportional to
$$
                        h=L-D=(d_1-d_2)c .                         \tag{3}
$$
The only possible nontrivial restriction beyond $Y_i$ is on this one vector. The hard types with $c=0$ have $h=0$ already.

**U.** Without mixing arrange, by interchanging the names if necessary, that $D$ is unexposed. With mixing use this case when $D$ is unexposed. At 0 take the basis $L,h$ and the unused directions. At nonzero labels use the corresponding second coordinate as a free direction, denoted also by $h$ when there is mixing. In the latter case the same two covectors divided by $q_i$ work everywhere. In the absence of mixing only 0 is needed. This second coordinate is separate from every other hard signal, except that it can be fixed to zero at 0. One needs to preserve its transports **at their actual labels** and the valuation tests at 0.

**M.** There is mixing and only $D$ is exposed. Retain $L,D$ at 0, with $L=f_0/28$. Both can occur as ordinary signals, but a mixed link might transport only a part of $L$ to a nonzero first coordinate. The division below determines precisely which part we have to treat as an ordinary signal for comparison with $D$.

### Links and lattices

By J §3 fix rational coordinates $S_s$ splitting $V_s$ into channels indexed by $I_s$. Each $B$ now matches a subset of $I_s$ with a subset of $I_t$ by a bijection and an isomorphism on each matched factor. Other coordinates are unrestricted. Take both directions of each link. On a path only those indices carried at every step survive. The endpoint relation under composition is exactly agreement after the indicated transports there. This follows by filling every interrupted string of equalities separately. Only finitely many such partial bijections with matrices occur, since the individual path matrices are from finite lists. This applies to paths with or without slot labels respected.

For the **global links** ignore the labels on the pairs. A labelled path, in contrast, visits vertices $(s,i)$, with $i$ the actual receiver label. Define
$$
             M_s=S_s\mathbf Z_p^{d_s}\ \subseteq\
             \Lambda_s=\prod_{\alpha_0\in I_s}\Lambda_{s,\alpha_0}
$$
as in J §6. Each factor of $\Lambda$ is the sum of all projected $M$ lattices transported to that factor by global paths, including the identity. It is a full lattice. Every transport identifies its source and target lattices. Use tree paths in each global orbit $\alpha$ and a rational lattice basis to identify its factors with $Z_\alpha=\mathbf Z_p^{d_\alpha}$. For instance choose a maximal $p$-absolute determinant set among the finite rational generators. All transports now act by elements of a fixed finite group $\Gamma_\alpha$ of rational lattice automorphisms. Move $M_s$ by the same identifications. Throughout, $S_s$ incorporates these basis choices. Put
$$
  b\ge1,\quad p^b\Lambda_s\subseteq M_s\subseteq\Lambda_s,\qquad
  a_*=\max_\alpha v_p(|\Gamma_\alpha|),\qquad \sigma=a_*+b.         \tag{4}
$$
Any such common $b$ works. Subscripts on $\Lambda$ indicating a subset of indices will mean projection to just those factors.

Use the following links $\mathcal D$ between 0-positions and sets $P_s\subseteq E_s\subseteq I_s$. Here $P_s$ denotes a set of channels, distinct from the partition test $P$.

* In B use all global links as $\mathcal D$ and $P_s=E_s=I_s$.
* In U use all labelled paths from any 0 to any 0 as $\mathcal D$ and $P_s=E_s=\varnothing$. One representative per endpoint relation is enough.
* In M use the direct 0-to-0 links as $\mathcal D$. Take $P_s$ to be the union of the domains of all paths from $(s,0)$ consisting of zero or more such links followed by one link to a nonzero label. Take $E$ to be the union of global channel orbits meeting $P$ anywhere.

Write $Q_s=I_s\setminus P_s$. Every $\mathcal D$ link matches surviving $P$ indices with $P$ and $Q$ with $Q$, by the inverse links and the definition of $P$. Global links preserve membership in $E$. In M there is no direct mixed transport out of $Q$ at 0. The restriction of a partial link to two products means to keep just the indicated matching equations. In particular $P$ need not be a union of global orbits.

## 4. A common local test

Call a family **natural** for partial links if agreement of the indicated input components after transport implies agreement of the corresponding output components after transport. No condition on unmatched inputs is implicit. Naturality propagates to paths by the filling argument in §3. This applies also to several input tuples at once, with the relevant matched sets for each tuple. In particular the outputs on a path domain depend only on the inputs on that domain. Indeed two such inputs can be joined to the same far input. Agreement on a union gives agreement on each member. If a particular output depends only on each of two sets, it depends only on their intersection, by mixing the other coordinates in the Cartesian product.

For cases B, U and M ask for locally constant maps
$$
 \begin{split}
         f_s &: \Lambda_{E_s}\longrightarrow\Lambda_{E_s},\\
    \Delta_s &: \Lambda_{P_s}\times\Lambda_s\longrightarrow\Lambda_s .
 \end{split}
$$
Empty products are singletons. In the following formulas suppress $s$ when there is no ambiguity.

1. $f$ is natural for global links on $E$. Its $P$ output depends only on its $P$ input, giving $f_P$ natural for the restricted $\mathcal D$ links. Require
   $$
      f(0)=0,\quad f(x)-x\in p^\sigma\Lambda_E,\qquad
      x-x'\in p^m\Lambda_E\ \Longrightarrow\
          f(x)-f(x')\in p^{m-b}\Lambda_E\quad(m\ge0).           \tag{5}
   $$
2. $\Delta(y,h)$ is natural for $\mathcal D$ acting on both inputs (on $P$ for $y$). Its $P$ part is prescribed by
   $$
             \Delta_P(y,h)=f_P(y+h_P)-f_P(y).                    \tag{6}
   $$
   Require
   $$
   \begin{split}
       &\Delta(y,h)-h\in p^\sigma\Lambda,\\
       &h\in p^k M\ \Longrightarrow\ \Delta(y,h)\in p^k M
                           \quad(k\ge-b).                       \tag{7}
   \end{split}
   $$
   In particular $\Delta(y,0)=0$. The negative $k$ follow from the first line and (4). They are convenient when passing to a smaller ball.

In B this is simultaneous preservation of differences as in J §6, with (5) following from (7) by (4). In U it asks for unary preservation on a labelled graph. In M it constrains one part of the comparison by (6) and allows the other part to depend on what the links actually carry. It does not impose a binary congruence on every channel.

**Theorem 2.** In each of the three cases this test is necessary for $\mathcal C_p$ and sufficient for uniform correction with bounded loss on the old variables at $p$. In case N the latter holds without the test. Under the inputs of §1 this is exactly the local decision needed in Theorem 1. Sections 7–9 decide (5)–(7) by finite operations.

Here is one useful consequence of naturality. For $i\in Q_s$ put
$$
    K_{s,i}=\bigcap_{\substack{\text{paths of }\mathcal D\text{ from }s\\
                                  \text{carrying }i}}
                           \operatorname{domain}(\text{path}).                \tag{8}
$$
Include the empty path. Then $\Delta_i$ depends only on $h_{K_{s,i}}$ and $y_{P_s\cap K_{s,i}}$. Moreover a link carrying $i$ to $i'$ matches $K_{s,i}$ bijectively with $K_{t,i'}$. Prepend the link or its inverse to any path in (8) to obtain the two inclusions. Thus naturality for these outputs is simply equivariance on the indicated argument lists. Arbitrary values on one such list extend to linked whole inputs. These statements also hold for simultaneous affine actions on the matched $y$ arguments, provided the actions are bijections. Below we only use the affine version for these lists.

Within $Q_s$ group indices with identical $K_{s,i}$ into one class. For $j\in K_{s,i}\cap Q_s$ one has $K_{s,j}\subseteq K_{s,i}$, since every path carrying $i$ carries $j$. Thus outside its own class an output uses only classes with strictly smaller $|K|$, besides the $P$ arguments. The classes and these sizes are respected by transport. Equal sets are required only among $Q$ indices. A $P$ argument may still occur in the same intersection.

## 5. Extracting uniform maps from finite return pins

A difficulty with (7) is that it controls closeness to zero, without controlling differences at arbitrary pairs of inputs. Fixing an increasingly fine finite set need not, by itself, give a uniform approximation.

### First obtain maps with arbitrary finite pins

Take an integer $R_0\ge0$ and enlarge all input lattices in §4 by $p^{-R_0}$. For now allow rational $p$-adic outputs. We will obtain natural locally constant maps with $f(0)=0$, (6), the second line of (7) for $k\ge-R_0-b$, and the bound on differences in (5) for $m\ge-R_0$. We can require $f(x)=x$ at any finite list of points. In U and M we can also require $\Delta(y,h)=h$ at any finite list of arguments.

Choose a common sufficiently divisible $N=p^l$. At an input $v$ on the full enlarged lattice of colour $s$, give a bare zero terminal gauge $NS_s^{-1}v$, using the common prescribed readers. More explicitly take the stable rational reader $d$ of J §4 with $(f,a,b_0)=(1,1/4,0)$ and use $q_i d$ times this gauge at label $i$. All maps below are derived from **one** choice in $\mathcal C_p$ on the actual type spaces. Denote the resulting gauge in split units (apply $S_s/N$) by $G_s(v)$. It is natural on all global links. In fact each related pair of inputs extends to a whole scaled joint with prescribed zero terminals and fixed linear sections for the remaining slots and witnesses. Applying the $f$ reading of the raw reader to the resulting exact joint gives the required pair equations on the new gauges. The maps $G_s-G_s(0)$ are natural too.

Dependence on $E$ for the $E$ outputs deserves care. A **union of global orbits alone need not be a path domain**. In M, $P_s$ is a union of domains of global paths by definition, hence its output depends only on $P_s$. To reach any $i\in E_s$, take a global path carrying it to a $P$ index and continue by a path exhibiting that index in $P$. The entire continued domain lies in $E_s$, since all indices surviving the first part into the second enter $P$ there. Thus $E_s$ is also a union of global path domains. The same assertions are immediate in B and U. Restrict the centred maps to their $E$ outputs, using zero extension on the input to define $f_s$. Arbitrary linked inputs on $E$ can be so extended. Likewise arbitrary $\mathcal D$-matched $P$ inputs can be extended with the remaining entries zero on the corresponding path. This proves the naturality requirements. To pin $f$ at any point, measure the terminal against the terminal at 0 by sharing 1 and 0 respectively on an unrestricted vertex. Pin this vertex's return. Its $x_1$ measures 126 times the difference, so cancellation in characteristic zero gives the pin.

In B define $\Delta$ by (6) on the full tuple. To see its valuation rule, use the two-terminal construction of §3 with the chosen rows collected into $\ell$. In U and M use one changing hardening instead and its selected rows, reading the normalized $h$ in (3) at its 0-port. Write $w$ for $U-V$ in B and the scalar $h$ otherwise. In either case, on the scalar rational hard solution $w$ is nonzero and factors through $\ell$. Over $\mathbf Q_p$ its values with $\ell$ integral form $p^\delta\mathbf Z_p$ for some integer $\delta$. Indeed the image of $\ell$ meets the integral lattice in a full lattice in its span. Consequently
$$
             \ell\in p^m\mathbf Z_p^{\,\#\ell}\quad\Longrightarrow\quad
                       w\in p^{m+\delta}\mathbf Z_p .                       \tag{9}
$$
This applies to **arbitrary output readers**. On input, a witness attaining $p^\delta$ can be scaled independently per tag and translated by a common kernel gauge. This permits any terminal origin in B or any second independent 0-reading in the other cases. Choose $b_0$ and the supported directions to match prescribed readers without changing the return or the readings $\ell$. For sharing in B adjust whole equivalence classes of readers together. This proves attainability with the same precision, as in J §6.

In U and M take a bare unrestricted vertex with prescribed 0-reader. In U prescribe $L=0$ and in M prescribe $D$ by $y$ on $P$ and zero on $Q$. Prescribe (3) by $h$. All prescriptions here are in split units before multiplication by $NS_s^{-1}$. Set other free coordinates to zero in the chosen bases and take fixed linear lifts. Define $\Delta(y,h)$ by reading the resulting (3) after the maps, in split units. Its value can be pinned exactly by pinning the unrestricted return, since (3) is a fixed multiple of $c$.

Whenever $h\in p^kM_s$, the required actual $w$ on each tag lies in $p^{l+k}\mathbf Z_p$. For B the two input gauges are those at $y+h,y$. Use (9) with $m=l+k-\delta$ and the scaled witnesses just described, sharing the prescribed reader with the changing type in U and M. Since every individual lower bound is preserved, (9) gives the valuation rule after division by $N$. At $h=0$ use all bounds. A single $l$ suffices. The enlarged inputs have bounded denominators, there are finitely many sections for the pairs and the paths used below, and $m\ge l-R_0-b-\delta$ can pay for the finitely many witness costs as well as be nonnegative. All prescribed point assignments are continuous. Thus the extracted maps are locally constant, including for the pin choices above.

For U every labelled 0-to-0 path relation in $\mathcal D$ on $h$ can be realized on these ports, using unrestricted intermediate slots with only the second coordinate prescribed, the others zero. For M the same is true for the 0-to-0 links on $(y,h)$, since the prescribed $D$ vectors match and $L=D+h$. Fill additional joint slots by subdirect projection and the rational basis change of §1. Repetition of endpoint *values* requires no identification of auxiliary witnesses. In all cases the projected equations hold on outputs. This proves naturality for $\Delta$.

It remains to justify (6) in M.

* Attach a hard type exposing $D$ by sharing the prescribed 0-reader. Its relevant nonzero label can be shared with a prescribed zero terminal at the given $D$. Indeed the type is free, so $L,D$ are arbitrary, and at that label only $f_i$ must match. The output $D$ is therefore the uncentred $G_s$ on that input.
* For a carried index in $P_s$, take one of its defining labelled paths ending at a nonzero label. Continue the given $L$ along that path to some $v$ at its end, filling lost coordinates independently. At the endpoint use a zero terminal with that first coordinate. The other fifteen coordinates at the nonzero port can be freely chosen to match all the other transports, including the one from $D$. Give the terminal its prescribed 0-reader by sharing 0 with the prescribed zero terminal at $v$. The output gauge there must therefore be $G_t(v)$. The output $L$ at the start is forced on the carried indices by transport back from these values. Global naturality of $G$ identifies them with the corresponding entries of $G_s$ on the given $L$.

Subtracting cancels $G_s(0)$, and dependence only on $P$ gives (6).

For $y,y'$ differing by $p^m$ in $\Lambda_P$, take $h_P=y'-y$ and $h_Q=0$. By (4), (6) and (9) the difference of $f_P$ is divisible by $p^{m-b}$ in lattice bases. For an index in $E$ transport to a $P$ index by a global path. Complete both target inputs with the unused coordinates zero, preserving the depth of agreement. Naturality transfers the bound back. This proves the asserted enlarged version of (5). In particular finitely many pins at representatives modulo $p^{T+b}$ make $f$ uniformly equal to the identity modulo $p^T$, for any $T\ge1$.

### A finite equivariant choice of representatives

We will use the representative construction of J §9 several times, including for affine actions. A finite group acts on a finite union of copies of $\mathbf Z_p^d$ by permuting copies and on each by affine isometries with rational coefficients. For a prescribed minimum depth, subdivide into $p$-adic cells, accepting a cell at the **first** allowed depth where its setwise stabilizer fixes a point in it. Continue subdividing failed cells. This gives a finite equivariant partition with equivariant representatives. Indeed on any infinite nested branch the stabilizers decrease and eventually stabilize, and the limit point is fixed by that eventual stabilizer. This contradicts continued failure. A finitely branching infinite tree would have an infinite branch. The fixed point test is a finite system of linear equations with congruences, decidable by Smith form over $\mathbf Z_p$. One may use rational representatives there. Select them orbit by orbit. Increasing the minimum depth gives a refinement, since the rule is local to the cell. The same argument applies on unit shells and to a finite system of isomorphic copies with invertible transports, by choosing a root in each orbit.

### From isolated inputs to all inputs

Fix a required precision $T\ge1$ on the enlarged domain. In addition to making $f$ uniformly that close to identity, we can arrange
$$
            \Delta_C(0,h)\equiv h_C\pmod {p^T}
                   \quad\text{when }h\text{ is supported on one class }C
                   \text{ of }Q.                                      \tag{10}
$$
Here and below depths of channel vectors use $\Lambda$. On a class vector of valuation $n$ from $-R_0$ to $T+b-1$, choose equivariant representatives after dividing by $p^n$ on the unit shell of the class product, to depth at least $\max(1,b,T+R_0)$. The class transports have finite path products by §3 and (8). Fix the pins in (10) exactly on these finitely many isolated representatives, rescaled by $p^n$. Now precompose the $h$ argument of $\Delta$ on each such class and shell by the representative map. Leave zero, the higher shells and the $P$ coordinates unchanged.

This preserves naturality, since a link meeting a class carries the entire class bijectively. It preserves (6) and the valuation implication. Indeed if $h\in p^kM$ then each changed class has $n\ge k$, so its change lies in $p^{k+b}\Lambda$. The representative is also congruent to the argument modulo $p^T$. At $n\ge T+b$ the valuation implication itself gives (10). Local constancy is preserved. We have proved (10) jointly with the other enlarged requirements. It is not yet uniform control at non-isolated inputs.

For such a pair of maps consider the error operation
$$
                  (x,h)\longmapsto
             \big(x-f(x),\ h-\Delta(x_P,h)\big),\qquad x\in p^{-R_0}\Lambda_E .
                                                                         \tag{11}
$$
The first component is independent of $h$, and its $P$ output depends only on $x_P$. The second component uses only $x_P,h$. Its $P$ output is the difference at $x_P+h_P$ and $x_P$ of the first component's $P$ map. These properties persist under composition, by telescoping the two arguments of the difference. The second component respects every applicable $p^kM$ bound. In lattice bases (11) loses at most $b$ digits relative to the input ball, by (4), (5) and the valuation implication.

Start on the unit products. Use a first step for $E$, then one step per occurring size $|K_{s,i}|$ among the $Q$ classes, in **increasing** order. At step $j$ counting from 0 allow $R_0=jb$. After the first step the $E$ error and the $P$ part of the second error are as small as desired, by the uniform estimate for $f$ and the difference formula. Suppose the previously treated coordinates are sufficiently small at the input to the next step. The locally constant maps then see those arguments as zero. By (8), on the new classes they see exactly isolated inputs as in (10). On the old ones the subtractions vanish because $f(0)=0$ and $\Delta(y,0)=0$. Thus the new errors can be made as small as desired while keeping the earlier precision.

For precision bookkeeping, choose the **maps backwards**. At the last step require $T=\sigma$. After choosing a step at precision $T$ on its entire enlarged domain, require all earlier treated coordinates at its input to have depth at least the maximum of $T$ and a common absolute depth of constancy of its maps. This is a finite demand on the preceding step. The predetermined radii cover all inputs regardless of these choices. With no $Q$ classes just the first step suffices.

Subtract the composite of (11) from the identity. The two subtractions are locally constant, since each is a finite sum of locally constant increments evaluated on continuous earlier errors. The first gives $f$ and the second depends only on $x_P,h$, giving $\Delta$. Naturality and (6) persist, as does the valuation implication by subtraction. The final errors are in $p^\sigma\Lambda$, so outputs are integral and have the required congruences. The difference estimate in (5) follows again from (6)–(7) and transport to $P$, without accumulating losses under iteration. This proves necessity in Theorem 2.

## 6. Sufficiency on the original equations

Start with hard correction and elimination. In split coordinates the surviving tests beyond the private $Y_i$ have the form
$$
               u-v\in p^kM_s+p^F\Lambda_s
          \quad\text{or}\quad h\in p^kM_s+p^F\Lambda_s,                   \tag{12}
$$
where $F=H-O_p(1)$ is common, $k$ can be negative and $h$ uses (3). Use the first form in B and the second in U and M. In the first, $u,v$ are values of whole blocks. All variables at this stage are rational $p$-adic vectors. Their original integral coordinates and the observation must survive the repair, even when the split values are outside $\Lambda$.

Use the following choice of independent positions in the hard equations.

* In B use every ordinary block as a whole node, with its split channels. In N no comparison needs repair.
* In U the $h$ coordinate travels separately. When it also occurs at nonzero labels, temporarily project out its nonzero occurrences. The remaining equations on its 0-positions are precisely all matched channel equations along paths through the eliminated positions, including loops. This follows component by component by transport from one retained position, checking every path between retained positions. Any change satisfying these equations extends back by the same transports on components meeting a retained position. Leave components meeting none unchanged. At the eliminated positions the second coordinates are free supported directions and have no effect on returns, private local equations or observations. When no mixing occurs omit this projection.
* In M keep all $D$ nodes, nonzero first and second coordinates, and the $P$ part of each $L$ as ordinary signals. On $Q$ at 0 replace $L_Q$ by $h_Q=L_Q-D_Q$. On a free type no $L$ is tied to a nonzero first coordinate. On a type forcing $c=0$ use $L_P=D_P,\ h_Q=0$, keeping every tie through $D$. A 0-to-0 link matches $P$ with $P$ and $Q$ with $Q$, so on $Q$ one only needs to transport $h_Q$ in addition to $D_Q$. A mixed link from 0 sees only $P$ there, for both the first and second coordinates. Thus all remaining ordinary equations are channel matches on whole nodes or their indicated $P$ parts, together with the ordinary local ties. The $h_Q$ equations are separate matches along 0-to-0 links and the indicated zeros. No equation was dropped.

Other unused reader coordinates remain ordinary transported positions. In M any ordinary channel outside $E$ occurs only in separate ordinary equations. In B all channels are in $E$. The $Y_i$ are free private nodes, with unary conditions in their **original tag bases**. Think of each as one extra factor with no transport except identity and comparison to zero.

### Pin correction and centres

Use one root per ordinary channel component and per remaining separate $h$ component, with fixed-space constraints from loops. The matrices and fixed spaces come from finite lists, by finiteness of path matrices and of their subsets. Use the section coordinates of §3 at distinguished vertices, including $Y_i$ and any private coordinates needed for returns. Together with the observer variables this gives a bounded system of equations from a finite list on the components meeting the distinguished data. In U only the retained 0-positions are needed for the separate coordinate. Include zero nodes and their zero equations for every kind of factor. Call the position evaluations used at distinguished vertices, and these zeros, the pins. Include all arguments of a rounding map there, even if the observation does not use some of them. Equalities of two pins already in the same component are imposed by the parametrization. No bound on the number of hidden components is used.

Choose $h_*\ge\max(1,b,\sigma)$ a common depth of constancy in (5)–(7), or just the displayed bound in N. Record all triples of two pins and a global path transport comparing their channel factors for which the difference is in $p^n$ times the target lattice. Include self-comparisons, translates of zeros and the identity for private factors. Comparisons may be included even if not required in the diagram. Use the finite transport lists, also for the $h$ factors. There are at most $J_*$ triples for a fixed bound. On the solution space of the bounded pin system any list of these differences has a rational linear right inverse on its image of cost at most $B_*$, uniformly by finiteness.

Exactly as in J §6 choose among $J_*+1$ consecutive intervals of length $h_*+B_*+1$ ending at $F$ one on which the decreasing triple sets are equal at the two endpoints. Write $n$ for its left endpoint. Thus $n=F-O_p(1)$. Make the recorded triples at $n$ exact, changing the bounded solution by depth at least $n+h_*$. Use these corrected values as targets, keeping the original values for the cell calculations.

In each factor take the occupied depth-$n$ cells and all their translates. Give them centres respecting all transports. Where a pin or translate occurs use its target or translate. This is consistent, including stabilizers, by the corrected triples. Else average one point over the cell stabilizer and transport the average around the orbit. Every point of a cell differs from its centre by an element of $p^{n-a_*}$ times its lattice, since the group order loses at most $a_*$ digits. The centre itself need not be in the cell. The cell at zero has centre zero. This construction works on the rational spaces with cells modulo the specified lattices.

For private $Y_i$ use their targets at pins. Else on an unpinned $Y_i$ of depth at least $n$ use zero, leaving the other values alone. A pinned $Y_i$ of depth at least $n$ has target zero. This gives all the exact unary requirements since the former error was truncated at $F>n$. For ordinary components left outside the maps below, use the corrected component values throughout a component meeting pins, leaving other components alone. The changes respect all hard equations and are of depth at least $n+h_*$ in lattice bases.

### Applying the maps

Put $d=n-a_*$. A whole ordinary signal $u$ in B or M has tuple of channel centres $z_u$. On $E$ use
$$
                 (z_u)_E+p^d f_s(((u-z_u)/p^d)_E).                        \tag{13}
$$
For a partial $L_P$ use just $f_P$ in this formula. This prescription preserves ordinary matches by naturality. In particular for a mixed link from $L_P$ to a whole first coordinate, extend the partial argument arbitrarily to $E$. All matched source indices lie in $P$, and the $P$ output is independent of the extension. The same argument works for ties through $D$. Pinned positions attain their targets because every normalized argument there has depth at least $h_*$. In B, (13) changes values by depth at least $d+\sigma=n+b$. For $k<n$ in (12) this leaves the required congruence true, since the error term is already in $p^kM_s$. For $k\ge n$ the two whole values use identical centres. Their normalized difference is in
$$
                 p^{k-d}M_s+p^{F-d}\Lambda_s .                             \tag{14}
$$
Replace it in the argument of (6)–(7) by the exact first summand, without changing output by local constancy, since $F-d\ge h_*$. This gives the required exact congruence after rescaling.

In U or M write $z_Q$ for the separate centres for $h_Q$ at 0. Use
$$
 \begin{split}
       y &= (D_P-(z_D)_P)/p^d,\\
       w_P &= (L_P-(z_L)_P)/p^d-y,\qquad
       w_Q=(h_Q-z_Q)/p^d,\\
       h'_Q &= z_Q+p^d\Delta_Q(y,w).                                      \tag{15}
 \end{split}
$$
In U the $P$ arguments are empty. In M use the difference of the updated ordinary $L_P,D_P$ for $h'_P$. This is the corresponding centre difference plus $p^d\Delta_P(y,w)$ by (6). Every separate match is respected by naturality since $y,w$ agree on the indicated matches. In U this includes the projected paths, so extend back to nonzero positions as above. At a hard zero of $h$, the paired $P$ centres agree, $z_Q=0$ and $\Delta(y,0)=0$. Pinned $h_Q$ attain their targets as well. The changes again have depth at least $n+b$. For $k\ge n$, the paired centres agree on $P$ and $z_Q=0$, since (12) implies depth $n$ in $\Lambda$. Now $w$ lies in (14). Replacing it by its exact summand and using (7) proves the required bound. For $k<n$ the preceding small-change argument applies directly.

In all four cases use the corrected pinned private and observer variables and retain unneeded private coordinates. Reconstruct old variables by the fixed local sections and correct joint witnesses by right inverses for $C$ on its image. Endpoints satisfy every rational joint relation by $A$, so these changes of witnesses exist. All losses are bounded independently of diagram size and depths. For sufficiently large $H$ the old variables stay integral with precision $H-O_p(1)$, and the exact private slacks exist. No precision is required on the new slacks. This proves Theorem 2 apart from termination.

## 7. A finite decision on products of channels

We now work solely with the finite data of §4. We give the details of termination because just searching at greater and greater precision would give only a positive semidecision. There are two unbounded features. Many independently chosen input prefixes can occur together. Also a condition on a low digit of $h$ may constrain an output on arguments all divisible by $p$, since some other channel sees the low digit. We retain these constraints upon descent.

**Theorem 3.** For the root lattices, groups, matched subsets and matrices of §§3–4 the existence of (5)–(7) is decidable. No Boolean hypothesis on the subspace lattices and no single-channel access hypothesis on the labelled links is required.

We adapt the digit carries from T §7 and J §7. The arguments below address how to combine restrictions to boundedly many copies and how to pass conditions between levels when channels depend on one another. We give a finite system of states, a terminal test, and a descent whose successors can be cut down to bounded size. All finite linear tests use entries rational and integral at $p$, or fixed lattice bases after clearing denominators. Congruences to specified depths and existential exact lifts can be handled by linear equations over $\mathbf Z_p$ with extra unknowns for multiples of $p^j$. Smith reduction decides these, for example by pivoting on a nonzero entry of least valuation and using integral row and column operations. We use only existence, with no bound on computation time.

### Two sorts of arguments and finite samples

Put
$$
               q=b+\sigma\ge 2b,\qquad r=2\max_s |I_s| .
$$
Scale both output maps by $p^b$. The ordinary output $F=p^b f$ is then 1-Lipschitz in lattice bases. Use another table of functions $F^P$ for its projected output, constrained by projection. Only the separate outputs $U_i=p^b\Delta_i$ for $i\in Q_s$ will be unknown comparison functions. At the root $F,F^P$ are prescribed modulo $p^q$ by $p^b$ times the input, and $U_i$ by $p^b h_i$. We can omit the condition $f(0)=0$ until the end. Subtracting $f(0)$ preserves the root congruence, all the linear naturality conditions and the differences.

Here is the general form of a state at some depth. Use root bases and write $\alpha(i)$ for the global orbit of the channel in question. For each orbit $\alpha$ there are two argument sets carrying $\Gamma_\alpha$ actions.
$$
       \mathcal Y_\alpha=D_\alpha\times Z_\alpha,\qquad
       \mathcal H_\alpha=Z_\alpha .
$$
The second action is linear. The first acts by
$$
              g(d,x)=(gd,gx+c_g(d)),                            \tag{16}
$$
where $D_\alpha$ is a finite set of prefix names and the carries are rational $p$-integral vectors satisfying the action law. Initially there is just one name and zero carries. Addition of an $h$ argument to a $\mathcal Y$ argument changes only the tail $x$. In particular
$g(y+h)=gy+gh$. A product of a given sort on a list of indices uses independent elements of the corresponding sets, allowing repetitions. Write $\mathcal Y_J,\mathcal H_J$ for such products when $J$ is a set of indices at one colour.

The following bounded test format will be used to remember homogeneous restrictions. For each $\alpha$ use abstract finite $\Gamma_\alpha$-sets $Y_\alpha,H_\alpha$. Give $H_\alpha$ an equivariant colour map to $Z_\alpha/p^q Z_\alpha$ representing the residue of $h$. There is **no colour** on $Y_\alpha$. A sample is this whole collection. It is bounded if it has at most $r+1$ copies of each transitive isomorphism type in each sort and orbit, including the colour map in the type for $H$. Zero copies are allowed. There are only finitely many bounded samples up to isomorphism. A transitive set is a quotient by a subgroup of a finite group and the colour set is finite.

A map of samples is any collection of equivariant maps preserving the indicated colours. The actual argument sets above also accept maps of samples, using the true residues on $\mathcal H$ and ignoring prefix and tail data on $\mathcal Y$. Maps may identify points. Each sample gives an array shape, consisting for every colour and $i\in Q_s$ of all entries on
$$
                       Y_{P_s\cap K_{s,i}}\times H_{K_{s,i}}.                \tag{17}
$$
An entry is a vector in $Z_{\alpha(i)}/p^q Z_{\alpha(i)}$. A homogeneous restriction $\mathscr B$ specifies one submodule of the array space for each bounded sample. An actual array satisfies it if pulling back along **every** map from every bounded sample gives a member of the specified submodule. The same definition applies on any finite sample, bounded or otherwise. One can choose a representative list of the bounded samples and use all maps, including relabellings. The collection of possible $\mathscr B$ is finite. We do not assume that the entries at different arguments can be chosen independently.

### What a solution of a state means

The remaining state data and their requirements are the following.

1. For each $s$ use integral functions $F_s$ on $\mathcal Y_{E_s}$ with outputs in $\Lambda_{E_s}$ and $F_s^P$ on $\mathcal Y_{P_s}$ with outputs in $\Lambda_{P_s}$. Require local constancy and 1-Lipschitz dependence on the tails within each fixed prefix tuple. Give full tables $T$ of residues modulo $p^q$ on all $q$-digit tail inputs and prefix tuples, respecting this Lipschitz condition. Impose exact projection $F_s|_{P_s}=F_s^P$ on restricted arguments. Each surviving ordinary link equation has the form
   $$
                 F_{t,i'}(y')=gF_{s,i}(y)+e                             \tag{18}
   $$
   for matched inputs, using (16), where $e$ is fixed by the link, output index and the two prefix tuples. Use the same rule on the $F^P$ functions with the restricted $\mathcal D$ links and their **own** prefix tuples. Initial $e$ are zero. Compare tables and projection modulo $p^q$ on all matched digit tuples. This is finite, since matched digit tuples lift to matched inputs.
2. For $i\in Q_s$ use locally constant integral functions $U_{s,i}$ on (17) with the actual argument sets. Impose exact naturality for the corresponding links as in (8), using the action (16) for the $\mathcal Y$ arguments and linear action for $\mathcal H$. In particular output transport has **no** affine term here. The functions need not be Lipschitz. There is an offset table $O$ of residues modulo $p^q$ on (17), constant on products of the equivariant cells in §5 of minimum depth $q$, on both sorts. For $\mathcal Y$ these are cells within one prefix copy, using the full action (16). Require the array $U-O$ modulo $p^q$ to satisfy $\mathscr B$. At the root use the zero submodule on every sample and $O_i=p^b h_i\bmod p^q$. Every entry is seen by some bounded sample, by using just the orbits of its arguments. Thus this enforces the stated initial residues.
3. For each $y\in\mathcal Y_{P_s}$ and $h\in\mathcal H_{I_s}$ assemble a vector $U$ by (17) on $Q_s$ and
   $$
                     U_P=F_s^P(y+h_P)-F_s^P(y).                         \tag{19}
   $$
   This part is natural by (18), since the two prefix tuples in each use of the link are unchanged by adding the matched $h_P$, so the carries cancel. For every $k\ge-b$ impose
   $$
                   h\in p^k M_s\quad\Longrightarrow\quad
                                   U\in p^{k+b} M_s .                    \tag{20}
   $$

This defines solvability using actual locally constant functions. At the initial state it is exactly the scaled problem, by (8) and (19). The root residues ensure divisibility by $p^b$. In every state $U_i(y,0)=0$, by padding with zeros and using all $k$. More generally if **all arguments of sort $\mathcal H$ of an entry** are divisible by $p$, then $U_i$ is divisible by $p$. Pad the missing arguments by zero and take $k=1-b$ in (20), using $p\Lambda\subseteq p^{1-b}M$. It is important that this uses only the list for that entry.

### Combining solutions on subsets of copies

We will use the following elementary inclusion-exclusion calculation twice. Work on finite collections of orbits, with any auxiliary data included in their types when required. Keep one reference copy of each present type. For each subset $S$ of the remaining copies there is a retraction onto the reference copies together with $S$, acting by the identity there and on each omitted copy by a fixed isomorphism to its reference. Denote pullback after restriction along this retraction by $R_S$.

Suppose an array $W$ is indexed by tuples each using at most $r$ orbit copies. Then
$$
                 W=\sum_{|T_0|\le r}\ \sum_{S\subseteq T_0}
                         (-1)^{|T_0|-|S|} R_S W .                        \tag{21}
$$
Indeed at a given tuple let $J$ be the set of nonreference copies used. For $T_0$ meeting the complement of $J$, pair terms differing by one such element to get zero. The remaining sum over $T_0\subseteq J$ telescopes to $R_J W$ there. This works over every coefficient module and the coefficients sum to one. In particular it requires no division by an orbit size.

If one has witnesses for the corresponding restrictions of $W$, pull each back by the same retraction and combine them by (21). For linear equations invariant under these pullbacks, this gives witnesses for $W$ whenever the right sides are also reconstructed by (21). Homogeneous submodule restrictions tested by all maps of samples are pullback invariant by composition. This argument uses linearity of the conditions on **values**, without assuming linearity of a function in its inputs. The role of the reference copies is to have a retraction even when a tuple uses none of some type. Merely checking one occurrence of each type would not give (21).

## 8. Descending one digit

In this section the child uses **all** new prefixes, before the size reduction in §9. A step will be a finite choice of tables, a finite linear test, and a new homogeneous restriction computed by finite samples.

### Ordinary outputs

Write $[\,\cdot\,]_p$ for the vector of digit representatives from $0$ through $p-1$. Replace $\mathcal Y_\alpha$ by the new presentation $\mathcal Y'_\alpha$ via the equivariant bijection
$$
           (d,t+px')\ \longleftrightarrow\ ((d,t),x'),\qquad [t]_p=t .
$$
The new action on names sends $(d,t)$ to $(gd,[gt+c_g(d)]_p)$ and the carry becomes $(gt+c_g(d)-[gt+c_g(d)]_p)/p$. With the first output digit $w$ from $T$ on each new prefix tuple write
$$
                         F=w+pF'.                                        \tag{22}
$$
Do this also for $F^P$. The first digit depends only on that tuple by the Lipschitz condition. Projection of digits must hold. In (18) check $gw+e\equiv w'\pmod p$ with $w'$ the target digit and take $\tilde e=(gw+e-w')/p$ for the child. Choose tables $T'$ consistent with the new equations and the old ones through the remaining $q-1$ digits. Precisely $w+pT'$ must give $T$ modulo $p^q$ at every refined input. These requirements are finite. Compatibility inside a fixed digit and separation of different first digits show that assembling 1-Lipschitz child functions by (22) gives 1-Lipschitz parent functions. Restriction and division give the converse.

### High entries and low entries

For each separate $Q$ output call a tuple in (17) high if every $h$ argument there is divisible by $p$. Otherwise call it low. Link transport preserves this division by (8). On the high tuples necessarily write
$$
                   U_i(y,p h')=p\,U_i'(y',h') ,                          \tag{23}
$$
using the divisibility at the end of §7 and the new presentation of $y$. This gives exact naturality in both directions on the high part. On the low tuples use unknown integral locally constant values $V_i$ with exact naturality. There are no naturality equations between the two parts.

If the **whole** $h$ is divisible by $p$, (19) also scales by $p$, using the same new prefix for $y$ and $y+p h'_P$. Thus (20) on these inputs for $k\ge1-b$ is precisely child (20) at $k-1$. The remaining $k=-b$ follows from $k=1-b$ because every such input belongs to $p^{1-b}M_s$. If the whole $h$ has a unit entry, only $-b\le k\le0$ can occur. Call these the mixed tests, including the case where all the separate entries are low. Membership on the input and output sides is decided by residues modulo $p^q$, since $p^b\Lambda\subseteq M$ and $q\ge2b$. On the $P$ part we already know the output residues from $T$ and (19). Some separate entries may use (23) even in these tests.

The remaining parent obligations form the following **interface**. For an arbitrary locally constant array $W$ modulo $p^q$ on the child lists (17), put $pW$ on the high entries via (23), and $V$ on the low entries. Require

* exact naturality and integral values for the low $V$,
* the mixed tests with (19) computed modulo $p^q$ from $T$,
* the incoming condition $\mathscr B$ on the separate residues after subtraction of $O$, for all inputs, including the wholly high ones.

There is no other requirement on $W$ in this interface. The child will impose its exact equations and (20) separately on its actual functions. We now compute the set of $W$ admitting such $V$.

### First find one solution of the interface

Take on $\mathcal Y'$ the equivariant partition of §5 of minimum depth $q$ in its tails. Translated to the parent it is the first successful cell partition of depth at least $q+1$, hence refines the old one. On $\mathcal H$ use the parent partition of minimum depth $q$ for unit vectors and $p$ times the child partition of minimum depth $q$ for divisible vectors. This again refines the old partition since the action is linear. All these partitions have equivariant representatives. The child $\mathcal H$ partition is the usual one of minimum depth $q$.

Search for $W,V$ constant on the respective product cells, using residues for $W$ and **exact lifts** for $V$. This is finite linear feasibility. For $\mathscr B$, use all maps of the bounded samples into the finite representative sets, with their colours. For the mixed tests and naturality use all products of representatives. Formula (19) modulo $p^q$ is known on every such product, even if the representative of a sum is not a sum of representatives.

This search is exact for existence of one interface solution. Restrict a solution to these representatives and then precompose by the representative maps. On high entries use the divisible representative $p$ times the chosen child one. The procedure preserves (23), the incoming offset, all relevant residues of inputs, and the known $P$ parts modulo $p^q$. It preserves naturality on the low part by equivariance. Every test of $\mathscr B$ on the extended values factors through a test on the representatives. Conversely the same reasoning extends any solution of the finite test. If it fails discard the step. Otherwise keep one such particular $W=O'$ and accompanying $V^0$. The table $O'$ has exactly the prescribed form for a child offset. It is **not** required to have an extension satisfying the child's conditions by itself.

Subtract this solution in the interface. Now all conditions are homogeneous, with zero incoming offset and zero $P$ output in the mixed tests. In particular the mixed tests depend on $h$ residues but no longer on digits, prefixes or tail coordinates of $y$. What remains of $\mathcal Y'$ is just its underlying group action. This cancellation is why one can use a bounded sample format with no colours on $Y$.

### Compute the homogeneous restriction for the child

For each bounded child sample $(Y,H')$ compute $\mathscr B'_{Y,H'}$ as follows. Independently take **every** bounded sample $L_0$ of low $\mathcal H$ orbits, with unit residue colours, admitting a colour-preserving equivariant map to the actual unit vectors. For a transitive orbit this only asks for a point of the specified residue fixed by the chosen stabilizer, a Smith test. Include the empty sample. Form a formal parent sample keeping $Y$ and taking the disjoint union
$$
                         pH'\ \sqcup\ L_0
$$
in the second sort. The first summand is a copy of $H'$ with each residue colour multiplied by $p$ modulo $p^q$. Keep its points distinct even if colours coalesce.

For an array $W_0$ on $(Y,H')$, put $pW_0$ on the high entries and introduce integral variables on all low entries of the combined sample. Impose

1. exact naturality on the low entries,
2. every mixed test on this sample with zero $P$ output,
3. the incoming homogeneous condition $\mathscr B$ on the assembled residues, by all maps from its bounded samples to this combined sample.

The mixed inputs are selected using the colours. Only the output variables enter the linear tests. Project to the possible $W_0$ and intersect over $L_0$. This defines a submodule and is a finite operation, even by testing every residue array with Smith form. Carry this collection $\mathscr B'$ as the homogeneous restriction of the child.

**Interface lemma.** A locally constant child array $W$ satisfies the parent interface for some locally constant $V$ if and only if $W-O'$ satisfies $\mathscr B'$.

For necessity subtract the particular solution. Pull back along any map of the child sample into the actual arguments and any indicated realization of the low sample. The maps combine using multiplication by $p$ on the high inputs and the equivariant identification between $\mathcal Y'$ and $\mathcal Y$. The low functions pull back exactly, also when arguments coincide. Every incoming test factors through a test on the actual parent array. This gives the required submodule membership.

For sufficiency write $W_0=W-O'$. First take arbitrary finite invariant subsets of the actual $\mathcal Y'$, of the child $\mathcal H$ and of the unit part of the parent $\mathcal H$. Regard them as finite samples. Use one reference per type in each of these **three** collections. With at most $r$ further orbits in total the existence of low witnesses on such a restriction follows from $\mathscr B'$, by mapping the smaller child sample into the actual arguments and using the restricted low sample. For a large finite collection apply (21). Use the child colour types for retractions on $H'$, so multiplication by $p$ still preserves the parent colours. The retractions of the combined sample do not interchange high and low orbits. Natural equations on low entries are equivariant under these pullbacks. The mixed tests have unchanged input conditions because the colours are preserved and their output requirements are homogeneous. All incoming tests pull back by composition. Hence the signed sum of the pulled-back integral witnesses is an integral low solution on the whole finite collection. Equation (21) reconstructs $W_0$ exactly as a residue array because each of its entries uses at most $r$ arguments. In this argument no $Y$ retraction has to preserve addition by $h$ or digits, precisely because (19) has disappeared from the homogeneous calculation.

Finally take equivariant representative sets on the actual sorts at a common sufficiently fine resolution to keep $W_0$ unchanged on replacing its arguments, with depth at least $q$. Such a resolution exists by compactness and local constancy for the finite list of functions. Use $p$ times the child representatives on the high inputs and the unit representatives on the remaining ones. Extend the resulting finite low solution by precomposition. All the homogeneous requirements hold by the same pullback and residue arguments, and the extended low solution is locally constant. Adding $V^0$ proves the lemma. $\square$

Combining (22), (23) and the interface lemma proves exact one-step equivalence. After choosing consistent ordinary tables and a passing interface calculation, it suffices to solve the full child state with $T',O',\mathscr B'$ and the updated carries. Conversely any parent solution yields such a choice and a child solution. In particular a constraint on a small valuation need not be discarded when only some entries have moved to the next level.

## 9. Bounding the states and stopping

### Restricting the prefix sets

A type of prefix orbit in $D_\alpha$ is now a transitive $\Gamma_\alpha$-set **decorated with all the input carries** $c_g(d)$ of (16), up to equivariant bijection respecting those carries. Keep one reference copy of each present type, and consider every restriction keeping the references and at most $r$ further copies in total. Restrict the numerical tables $T,e,O$ to the retained names and keep $\mathscr B$ unchanged. The cell partitions used for $O$ restrict exactly because stabilizers of retained cells do not change.

The full state is solvable if and only if every such restricted state is solvable. Restriction of functions gives one implication. For the other apply (21) with these decorated types. The retraction takes a name to the corresponding name and **keeps the tail unchanged**. It commutes with (16) because the decorations agree. It also commutes with adding $h$ to a tail. Pull back the actual functions on each restriction and take their signed sums. These are integral, locally constant and 1-Lipschitz where required. Here the ultrametric triangle inequality permits arbitrary finite sums with integral coefficients.

Projection and the exact separate naturality equations are linear and preserved. In (18) the pulled-back output carries add to the required carry by (21), since a pair of prefix tuples uses at most $r$ names. Similarly (21) restores all residues of $T$ and $O$, including their dependence on tails. Therefore $U-O$ satisfies $\mathscr B$ by pullback and linearity. For (20) the input $h$ is unchanged, and (19) is computed from the same pulled-back $y$ for both arguments because retraction commutes with addition. Thus the signed sum satisfies (20) exactly. This proves the restriction assertion. It is here, in contrast with the homogeneous interface calculation, that forgetting the input carries could invalidate the argument.

### Finiteness

There is a common positive denominator prime to $p$ for all the group matrices. Use this denominator also for the input and output carries. They start at zero. Both recurrences subtract a digit after multiplying a digit by a group matrix and adding the old carry. The division by $p$ introduces no extra denominator because the numerator is divisible by $p$ in the lattice. If $C$ is one plus the maximum ordinary absolute row sum of the group matrices, then all carries have ordinary absolute component size at most $C$ by induction, using $((p-1)C+C)/p=C$. This includes the separate equations for $F^P$. Restrictions only retain existing values. Hence there are finitely many carry vectors and decorated transitive types.

After restricting prefixes as above there are boundedly many names. There are only finitely many resulting actions, offsets on their finite cell partitions, ordinary tables, carry assignments and homogeneous restrictions. The first successful cell partitions are computed separately for each action. A uniform effective bound is obtained just by this finite enumeration. A single step from these states, before restriction, adds at most one digit per name, so its finite work is bounded as well.

### Acceptance

A terminal test sets the ordinary functions constant on tails at each prefix tuple, and all separate outputs zero. The constants must lift $T$ and satisfy projection and (18) exactly. Test these by Smith form on all compatible prefix tuples. Matched tails exist for any compatible tuples by (16). Formula (19) then vanishes and (20) holds. Test $-O$ against $\mathscr B$ by all maps to equivariant representatives of the specified cell partitions. This suffices by pullback as in §8.

Start with the terminal states. Repeatedly add any state admitting a step of §8 such that **all** the indicated restrictions of its full child are already accepted. Work up to renaming, for example by enumerating reachable states and steps first. This least fixed point terminates by finiteness. Acceptance gives actual solutions by induction using the restriction assertion and the interface lemma.

Conversely any solution of a state has a common finite tail depth $m$ of constancy, on all its prefix tuples and for all its functions, by compactness. At $m=0$ every separate function vanishes by evaluating at $h=0$, so the terminal test passes. At $m>0$ equations (22)–(23) applied to the solution give a child solution of tail depth at most $m-1$. The incoming condition holds for the computed offset by the interface lemma, regardless of the particular solution chosen in its calculation. Each restricted child still has such a solution. Induction proves acceptance. This rules out treating an infinite sequence of compatible digits without a locally constant stopping point as a success. The root decision proves Theorem 3 and completes Theorems 1 and 2.

For reference, the finite procedure can be summarized as follows. A choice of ordinary child tables is shared by all restrictions of that child. Different restrictions may have different deeper witnesses, combined using (21).

```text
Queue the initial state
For each queued state not yet expanded
    Record whether the terminal test passes
    For each compatible family of ordinary child tables
        Try the finite particular interface test on representative cells
        If it passes, retain one offset and form the child restriction modules
        List all restricted children of this full child as one alternative
        Queue all new states in that list
Mark all states passing the terminal test
Repeat until no mark is added
    Mark a state if some listed alternative has every member marked
Return whether the initial state is marked
```

## 10. Moving one link changes the answer

To test which data matter, we adapt the two congruent coordinates and the increment argument of J §8. There the optional row compares independent terminals, whereas here the optional row is just $c$. Fix a prime $p$, positive integer $\rho$, one colour with two tags, and just the optional prime $p$. For tag vectors write
$$
                \alpha(g)=g_1,\qquad \beta(g)=g_1+p^\rho g_2 .
$$
Use the two bare types, a type with $x_1=0$ hard and a separate unrestricted type with $c$ optional. Include literal sharing and the following two links on raw positions, with independent slots,
$$
   q_4\alpha(u_0)=q_0\alpha(v_4),\qquad
                   \beta(u_j)=\beta(v_j).                                  \tag{24}
$$
Compare the menus $j=1$ and $j=0$. The **same unlabelled** pair relations compare $\alpha$ alone and $\beta$ alone. Their complementary kernels generate a Boolean lattice with trivial transports, so $A$ holds. Take $L=f_0/28,D=a/7$. The hard type ties $t_1^*=D$ and hardening $c$ gives $L=D$. Thus $P^+$ holds and this is M. In the two channel bases
$$
        M=\{(v,w)\in\mathbf Z_p^2:v\equiv w\bmod p^\rho\},\qquad
        \Lambda=\mathbf Z_p^2,\qquad P_s=E_s=\{\alpha\}.
$$
We may take $b=\sigma=\rho$. Raw recovery holds for both. Fresh recovery holds for $j=1$ at every $\rho$ and for $j=0$ exactly at $\rho=1$.

### Positive maps and the obstruction

Write $T(x)$ for the representative in $[0,p^t)$ modulo $p^t$, also on $p^{-\rho}\mathbf Z_p$ using the unique representative there from $p^{-\rho}\mathbf Z$. Take $t\ge\rho$. It preserves every depth of agreement and fixes zero. Set $f_\alpha=T$.

* For $j=1$ the $\beta$ output may use both $h$ inputs and $y$ since the only 0-to-0 matches are full identity. Take
  $$
      \Delta_\alpha=T(y+h_\alpha)-T(y),\qquad
      \Delta_\beta=\Delta_\alpha+p^\rho T((h_\beta-h_\alpha)/p^\rho).
  $$
  The second expression is integral and agrees with $h_\beta$ modulo $p^t$. If $h\in p^kM$ for $k\ge0$, both $\Delta_\alpha$ and the last truncated argument after applying $T$ have depth at least $k$, proving (7).
* For $j=0$ the extra link at 0 forces $\Delta_\beta$ to depend on $h_\beta$ alone. At $\rho=1$ take $T(h_\beta)$. For $0\le k<t$ both changes vanish modulo $p^{k+1}$, and for $k\ge t$ both outputs vanish. This proves (7).
* At $j=0,\ \rho\ge2$, use $h=p^n(1,1)$ for any $n\ge0$. By (7) the quantities
  $$
       p^{-n}\big(f_\alpha(y+p^n)-f_\alpha(y)\big),\qquad
       p^{-n}\Delta_\beta(p^n)
  $$
  are integral and equal modulo $p^\rho$ for **every** $y$. Call the common residue $a_n$. Adding $p$ consecutive increments gives $p a_{n+1}=p a_n\bmod p^\rho$. Thus $a_n\bmod p$ is constant. Its first value is 1 by (5), whereas local constancy forces eventual zero.

Deleting the hard type $x_1=0$ in the last case gives U. Taking both separate outputs to be $T$ on their own inputs now works at every $\rho$, because the same truncation preserves congruence between the two inputs to every precision. This separates one exposed virtual value from no exposure.

For an example with a **non-Boolean** generated lattice keep just the mixed $\alpha$ link and literal sharing and include an unrestricted type with optional $x_1$ so that B applies. The generated lattice is the chain $0<\ker\alpha<V$. The same two coordinates are a permissible splitting, using a suitable complement to $\ker\alpha$ and a rational basis change. In fact one can use the retraction to $\ker\alpha$ given by $(g_1,g_2)\mapsto (0,g_2+g_1/p^\rho)$. On the resulting $\Lambda$ the map
$$
       (v,w)\longmapsto
       \big(T(v),\ T(v)+p^\rho T((w-v)/p^\rho)\big)
$$
preserves (24)'s remaining matching equation and all differences in $p^kM$ by componentwise truncation in the original basis. It is integral, close as required and satisfies (5) by (4). Separate maps on these **chosen** two coordinates would be impossible at $\rho\ge2$ by the increment argument, taking the second origin zero. This last conclusion is specific to the chosen splitting.

### A direct marked counterexample of linear size

For $j=0$ and $\rho\ge2$ here is a family avoiding any use of Theorem 3 or the compact pin criterion in the failure direction. Take $N=2p^\rho,\ l=v_p(N)$ and $m\ge1$. Use master zero terminals $O,T_0,\ldots,T_m$, identifying $T_m$ with $O$ at 0. For each $0\le n<m$ form a row of $p$ steps with master endpoints
$$
           G_{n,0}=O,\qquad G_{n,1}=T_n,\qquad G_{n,p}=T_{n+1},
$$
and new intermediate zero terminals where needed. A terminal letter also denotes its gauge in characteristic zero.

For step $i\to i+1$, $0\le i<p$, take a vertex with $c$ required divisible by $p^{l+v_p(28)+n}$ on both tags. Denote its readings at 0 by $L_i,D_i$ in this row. Share 0 with a vertex of hard type $x_1=0$. Share 1 of that vertex with a fresh zero terminal $Z_i$, making its gauge $D_i$. Use the mixed link from 0 of $Z_i$ to 4 of a copy of $G_{n,i}$, and from 0 of the optional vertex to 4 of a copy of $G_{n,i+1}$. Each copy is a new zero terminal sharing **only 0** with its master, so its 4-reader can be filled independently. Join the 0-readers of the optional vertices of this row by a star of $\beta$ links. There are $O(mp)$ vertices and links.

In exact solutions the mixed readings give
$$
        \alpha D_i=\alpha G_{n,i},\qquad
        \alpha L_i=\alpha G_{n,i+1}.
$$
Each $h_i=L_i-D_i$ lies in $p^{l+n}\mathbf Z_p^2$, and all $\beta h_i$ are equal in the row. Hence all $\alpha h_i$ agree modulo $p^{l+n+\rho}$. With $u_n=\alpha(T_n-O)$ we obtain
$$
         u_n\in p^{l+n}\mathbf Z_p,\qquad
         u_{n+1}\equiv p u_n\bmod p^{l+n+\rho},\qquad u_m=0 .               \tag{25}
$$
Indeed the first step has increment $u_n$ and the sum of the $p$ increments is $u_{n+1}$. Since $\rho\ge2$, dividing by $p^{l+n+1}$ gives $u_0\in p^{l+1}\mathbf Z_p$ by backward induction.

Read $w=126u_0$ on an unrestricted vertex sharing 1 with $T_0$ and 0 with $O$, on the first tag. With $e=v_p(126N)$ impose the **fixed** observation
$$
                       126N x=w+p^{e+1}t,\qquad y=x.                       \tag{26}
$$
The integral domain is precisely $p\mathbf Z$ by (25) and the zero internal assignment. At any prime other than $p$, the free $t$ gives the full fresh identity. At $p$ the following integral assignment before the final identification gives input 1 modulo $p^m$.

Set $s_n=Np^n$ and prescribe
$$
   G_{n,i}=(i s_n,0),\qquad
   D_i=(i s_n,-i s_n/p^\rho),\qquad
   L_i=D_i+(s_n,0).
$$
The adjacent master assignments agree. Use the common stable lifts of the split triple $(f,a,b_0)$, with unused coordinates zero. At 0 use $(28L_i,7D_i,0)$ on the shared pair, and $(28g,7g,0)$ at a terminal of gauge $g$. The $\beta$ triples of the shared pairs are all $(28s_n,0,0)$ in the row. Use $f_k=q_k g$ at other terminal labels with other readings zero except for the following choices. At each target copy's 4-reader take its **first tag reader** to be $q_4/q_0=-7/2$ times the actual source first tag reader at 0. It is integral since $N$ is even, and its $f_4$ is the required first tag mark. The other tag has zero $f_4$ there. These are legitimate zero terminals by the supported changes at nonzero labels. Use the specified shared 1-readers at the hard vertices, which gives $x_1=0$ exactly, and fill unused unrestricted positions with zero. The optional $c$ is $(28s_n,0)$. All slacks exist integrally. The measurement gives $w=126N$ so use $t=0$. The 0-reader of $T_m$ agrees with $O$ modulo $p^m$. Thus scaling this assignment gives the full fresh identity through depth $m$. No cancellation of 28, 126 or $q_4$ in a finite ring was used.

This realizes failure with a fixed scalar observation and stationary real identity. The mechanism is the equality of $\beta h_i$ at the very 0-positions where $h$ is tested. Its relocation to a nonzero label removes the obstruction, as the positive maps show.

### Exact last full depth, including the weights

In fact, for this very diagram at $j=0,\ \rho\ge2$, the fresh input at $p$ is full through exactly
$$
           H_*=l+m+\delta_*,\qquad
           \delta_*=\max\big(v_p(28q_4),v_p(126)\big).                    \tag{27}
$$
Above this depth it is exactly the multiples of $p$. The extra loss is 3 at 2 and 7, 2 at 3, and zero elsewhere.

For the upper bound lift representatives of all finite gauges and marks to $\mathbf Z_p$. The gauges of masters and their copies agree modulo $p^{H-v_p(7)}$ by sharing 0. Read $L_i=f_0/28,D_i=a/7$ on the optional vertex in $\mathbf Q_p$. The mixed equation from that vertex gives
$$
                  q_4(f_0-28\alpha G_{n,i+1})=0\bmod p^H
$$
on the first tag, using $f_0$ here for its first component. Indeed the copy's $f_4$ is unchanged modulo $p^H$ on replacing the gauge by its master's. At the other end the corresponding factor is $28q_4$ on the gauge difference from $Z_i$, and the shared 1-reading gives $126\alpha Z_i-18\alpha a=0\bmod p^H$. Consequently the two $\alpha$ endpoint identities used for (25) have depth at least $H-\delta_*$. Equality of the $\beta h_i$ holds at depth $H-v_p(28)$. The optional row gives depth $l+n$ for $h_i$ when $H>H_*$. All endpoint errors and equality errors then have depth at least $l+n+2$ throughout the rows. This gives (25) with $\rho$ replaced by 2 and $u_m=0\bmod p^{l+m+1}$. Thus $u_0=0\bmod p^{l+1}$, and (26) forces $p\mid x$ since $H>e$. The zero internal assignment gives every such input.

For the matching witness set $T_m=O$ exactly and use the earlier data except at the last step of the last row. Write $s=s_{m-1}$.

* If $\delta_*=v_p(28q_4)$, keep the source and use $f_4=0$ on the final target copy. Keep the prescribed multiple of the source first-tag $a,b_0$ readings at 4. The only discrepancy is $28q_4\,p s$ times the unit $f$ lift.
* Otherwise $p=3$. Use $D=(-s,s/p^\rho),\ L=D+(s,0)$ and the gauge $((p-1)s,s/p^\rho)$ for the last $Z$. Keep its shared 1-reader. Fill the two target copies by the same mixed prescriptions with the changed sources. The mixed equations and $\beta$ star now hold exactly and the only discrepancy is $126p s$ on the hard $x_1$ equation, first tag.

Both discrepancies have depth $H_*$. All these assignments have $x=1$, proving (27). For exact controls at $\rho=1,\ j=0$ keep the original last $D$ and set $L=D+((1-p)s,s)$. This gives the same $\beta h=s$, the correct endpoint and integral slacks, so $x=1$ works integrally. For $j=1$ place the star on the unused 1-readers of the optional vertices, taking them zero. Use first-tag gauge $N$ at $T_0$ and zero at all other masters, second tags zero. Use the consecutive master values as $D,L$ respectively. Only row zero has nonzero increments, all multiples of $N$, so this gives an integral control at every $\rho$.

## 11. Replay, status and limits

Use the [standalone checker](check-dependent-channel-recovery.py) from the repository root with assertions enabled. The run below used CPython 3.12.16 and only the standard library.

```sh
python3 -I -B research/foundations-rebuild/check-dependent-channel-recovery.py
```

The checker exercises finite consequences and individual proof steps. It does **not** implement the full state enumeration of Theorem 3. The ranges are as follows.

* Test projection of a two-variable homogeneous system by least-valuation elimination against exhaustive search for every two-by-two matrix with entries from $-2$ through 2 modulo $2,3,4,5,8,9$. A pivot normalized to $d$ dividing the modulus $M$ leaves the factor $M/d$ on its remainder when the variable is eliminated.
* Compare (2) for two linear rows in two unrestricted return coordinates and one private coordinate, entries $-2$ through 2, with the exact modular images at $2,3,5,11$. No nonzero minor vanishes at 11. The discrepancy count includes each small prime separately. Check the simultaneous-row example at all ordered pairs of primes from 2 through 19, observing at depth 4.
* Generate paths for every ordered pair of partial bijections of three indices, including inverses. Test the transported intersections (8) and every subset of initially visible indices. For a mixed sum equation modulo 4 with two low values $2s_i,2t_j$ and a high value $2W_{ij}$, test every three-by-three bit table $W$ by direct solution and by the restricted squares with fixed reference. Check (21) with $r=2$ on six copies, $W_{ij}=3i-j+2ij+11$ for $0\le i,j<6$, and detect every single bit flip.
* For a separate signed interface test take $p=2,b=1,q=2$ and $M$ given by $x+y=z\bmod 2$. Use unary lists with sign action on each channel. Use low arguments $\pm1$ and high arguments $0,\pm2$. Enumerate every high output after division modulo 2 and all low residues modulo 4 with exact opposite lifts. Impose the mixed tests, then pins $(2,0)$ or $(0,0)$ on the first two positive low values. Compare projection with constant bits of even total parity and check translation by every particular solution of the pinned problem. This tests one restricted interface. Also check the affine sign on all prefixes through depth 8 and tail cells of depths 2 through 4, and both carry recurrences on a signed cutoff. For $t=1,\ldots,6$ take centred residues modulo $2^{t+1}$ with the midpoint sent to zero, through prefix depth $t+2$.
* For the rounding controls take $(p,\rho)=(2,1),(2,2),(2,3),(3,1),(3,2),(5,1)$, $t=\rho$, all origins modulo $p^\rho$ and all pairs of entries modulo $p^{2\rho}$. Test the indicated truncations at $-\rho\le k\le\rho$, including original-coordinate increments with independent origins. Test the carry residue condition for $p=2,3,5,7$, $\rho=1,2,3$.
* In (24)–(27) use $p=2,3,5,7,11$, $\rho=1,2,3$, $m=1,\ldots,5$, both star locations. Substitute the witnesses separately and also project the input ideal by elimination for all depths 1 through $H_*+2$ and at depth 5 at each of the other four primes. Use (27)'s numerical expression also as a test range for the passing controls. The projection keeps the factors $7,18,28,126,q_4$, the two tag slacks, both readings of the 0-star, the free second reading at the target 4 and the copies' 0-matches. In particular $7(g'-g)=0$ is retained at a copy. Unused second tags on masters, unused supported directions and the separate 1-star on the optional vertices can all be set to zero. The substitution also compares the mixed and star rows in the three stable basis coordinates $D_2,D_4,D_6$. These checks start from §1, without rebuilding the 181-dimensional return.

Observed output follows.

```text
Modular projection | 3750 exhaustive comparisons
Moving primes | 15625 menus | simultaneous passes 473 | singletons miss 9728 | small-prime discrepancies 5040
Moving scalar | 64 prime pairs at depth 4
Partial paths | 1156 pairs | strict dependencies 345 | transported intersections 23160
Mixed linear slice | 32 of 512 | signed terms 51 | detected 36 one-bit faults
Signed interface | 512 high arrays x 64 low lifts | mixed triples 98 | free, affine, homogeneous 4 2 2
Dyadic sign | 14308 cells | extra splits 27 | paired carry updates 2004
Rounding | 96241 residue triples | carry passes 4 | obstructions 8
Marked projection | 150 diagrams | 1320 local depths | 600 other-prime checks
Substitutions | 100 integral controls | 50 last-depth witnesses
PASS | finite checks under the stated marked hypotheses
```

**Scope of the conclusion.** In the terms of the [marked calibration atlas](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2c284b74acf56d68b453d976ef660b0448148116/research/benchmarks/marked-comparison-atlas.md), the source is the signed repaired carrier with fixed probes and specified integral operations. The target is a fixed linear observation on full returns. We test the integral domain, its reductions and the fresh finite domains. The real reports in the counterexamples follow by extension of whole integral witnesses. No real norm bound, Frobenius endpoint or tensor price is transported. There is no conclusion for unconstrained tag mixing in the local types, non-subdirect joint operations, restricted reuse, non-independent choices of exponents or different depths at different tags of the same row.

**What remains.** Theorem 3 addresses the stopping question of J §10 after its rational tests and the reduction in §§3–6. The proof does not decide the mapping property on arbitrary presentations outside those tests. For a proposed native enlargement the remaining realization question is to exhibit a common finite scalar menu and subdirect raw slot relations, with the required freedom to reuse them, and identify their integral witnesses and actual prime permissions. Without that realization there is no inference to the unrestricted integral atlas. Independent mathematical review of the proofs and the cited draft input is pending. No manuscript build or Lean kernel check was performed.

## Integration note

Contribution by **@artuskg**, with the original AI-assistance disclosure above; [PR #81](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/81), reviewed at `0f2db3632747bb3e8c305d0eee57398c10d56362`. The accompanying finite controls replayed successfully; this is not a Lean verification or an unrestricted comparison theorem.
The marked application uses the audited version of [#79](recovery-under-joint-receiver-equations.md). The accompanying checker exercises finite cases; it neither implements nor certifies the full decision procedure. The two jointly enabled rows \(u,u-x_1\) illustrate why private cancellation of each row separately does not imply cancellation after imposing them together.
