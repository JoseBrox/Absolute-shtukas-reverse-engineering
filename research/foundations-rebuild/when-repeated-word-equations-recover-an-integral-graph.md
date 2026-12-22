# When repeated word equations recover an integral graph

**F0.7a / F0.7b.** [@artuskg](https://github.com/artuskg) (AI-assisted research). Adapted from [pull request #74](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/74) at [`89e254eb`](https://github.com/artuskg/Absolute-shtukas-reverse-engineering/blob/89e254ebb38a77a4c882ed4770546db416ba31e2/research/foundations-rebuild/when-repeated-word-equations-recover-an-integral-graph.md). These are independently reviewed paper arguments; the contributed numerical checker is separate and was not replayed for this edition.

A family of scalar equations may have incompatible real and local limits. What changes when all stages use the **same repeated operation**, including its reversal? On the ordinary marked ports there are two distinct answers.

* Reduce actual integral witnesses. If the readings eventually give a compatible full graph at each fixed prime power, the integral output itself is eventually the full graph of **one integer matrix**.
* Solve the equations anew modulo each prime power. The rational output still stabilizes. The integer conclusion holds for **every fixed choice of endpoint equations** exactly when the regular part of the repeated operation preserves a full lattice in both directions. The characteristic polynomial gives a finite test.

Even a rational rotation preserving the word metric can fail the test. In §2 every power is a primitive self-dual relation. A fixed operation on its endpoints reads $-1$ over the reals and $+1$ at 5. Both readings are isometries. In §7 even unimodular letters fail if their order can vary without a recurrence condition.

The [scalar-unit question](PLAN.md) and the [weak-completion diagnostic](zero-isolation-for-marked-scalar-graphs.md) concern escape from a common arithmetic comparison. [Rational flags, §5](rational-flags-from-finite-equation-windows.md#5-a-test-on-consecutive-raw-input-ports) gives sufficient conditions on successive raw indices and visible depths. Here those bounds are conclusions in two classes, with examples separating their failures. We use no ordered determinant inequality.

## 1. Operations and claims

### The observed system

Use [AP-007.12a §§1,3](integral-relations-and-their-determinant-lines.md). The group completion of word spans gives integer matrices. Reversal on these arrows is transpose. Impose fixed homogeneous integral equations with shared variables and report specified coordinates. Keep all actual images without saturation. In particular one step on $d\ge1$ rows is the following relation over a ring $L$.

$$
 R_L=\{(u,v)\in L^d\oplus L^d:\ \exists w,\quad Au+Bv+Cw=0\}.
 \tag{1}
$$

At stage $n$ concatenate $n$ equal steps, sharing successive states and giving each step its own witness. Write $R_L^0$ for the identity. A **fixed observation** uses a fixed finite number of copies of $R_L^n$ with fixed linear equations on their endpoints, auxiliary rows and external coordinates $(x,y)$ of dimensions $a,b\ge1$. It may interchange the two ends or use the dual equations described below. Every auxiliary variable and equation outside the chains belongs to the fixed observation. Only $n$ changes. Feedback between endpoints is allowed. Any fixed number of parallel layers with the same repetition count may be combined by a direct sum. A state that has to persist through the chain can be put in (1) with an identity equation.

For each $n$ write $L_n\subset\mathbf Z^a\oplus\mathbf Z^b$ for the actual integral report and $V_n=L_n\otimes\mathbf Q$ for its rational span. Clearing denominators in a full finite witness proves that $V_n$ is the rational report. Its scalar extension gives the real report. No independent real label is allowed.

Use $E_h=\mathbf Z/p^h$ at a specified prime $p$. The **raw** reading is the image of $L_n$ modulo $p^h$. The **fresh** reading is the report from the same equations over $E_h$. The first is contained in the second. In either convention the hypothesis is

$$
 \forall p\ \exists F_p\in M_{b,a}(\mathbf Z_p)\ \forall h\ge1\
 \exists n_0(p,h)\ \forall n\ge n_0(p,h):
 \quad\text{reading at }(p,h)=\operatorname{graph}(F_p\bmod p^h).
 \tag{2}
$$

In particular (2) uses every sufficiently large stage. It allows menus $N_n$ eventually divisible by every fixed prime power with the indicated full graphs at their displayed depths. Indeed raw graphs reduce. For fresh graphs, if $H\ge h$, lift any solution modulo $p^h$ to arbitrary representatives and multiply them by $p^{H-h}$. This gives a solution modulo $p^H$, forcing the graph equation at $h$. Full domain follows by reducing witnesses for every input at $H$. Mere unbounded depths on a subsequence do not imply (2).

### Marks and reversal

These are scalar equations between labelled copies. Apply each coefficient times the identity on the same K block of [AP-007.12f §2](recovering-the-word-metric-from-the-marks.md#2-the-graph-packets). The augmentation lattice has basis $e_i-e_0$ for $i=1,2,4,8$. Each coefficient acts on every labelled edge line by that scalar into the corresponding target line. The equations run independently on the four coordinates. Use the fixed $e_1-e_0$ on both ports, with vertex-1 read one. Setting the other coordinates to zero lifts every scalar witness. Projection gives the converse. Transposed coefficients act on the dual copies with their actual evaluation. This does not identify the augmentation lattice with its dual by inverting a Gram matrix modulo a prime. Use the orthogonal sum of the same real word metric on these copies.

We use matrices **between** tagged copies, with their component arrows retained. We do not require that an operation mixing copies fix each copy pointwise. No change of the two port labels, Frobenius comparison, tensor lift, or gluing of the three bit frames is asserted.

Write $R^{\rm op}$ for exchanging endpoints. The signed dual $R^\#$ uses the equations

$$
 u'=A^\top z,\qquad v'=-B^\top z,\qquad C^\top z=0.
 \tag{3}
$$

Over a field and over $E_h$ these express $u'\cdot u=v'\cdot v$ on $R$. Indeed the annihilator of a matrix kernel is its transpose image by diagonal reduction. For an entry $p^j$ the annihilator of its kernel over $E_h$ is $p^j E_h$, including zero entries by truncation. Thus a chain dualizes by cancelling the signed middle covectors, giving $(R^n)^\#=(R^\#)^n$. Equivalently apply the transpose equations to the whole chain. For a single reported scalar $u$ the dual report is its annihilator. Over $\mathbf Z$ we always use the **equations** (3). Replacing the resulting image by an abstract annihilator there can erase an index.

### Statements

Over $\mathbf Q$ set $D=\operatorname{dom}R^d$, $K=\ker R^d$ where a kernel consists of states that can reach zero. The step induces an automorphism $T$ on $D/K$ (§3). Let

$$
 S=\{p:\ v_p(\lambda)\ne0\text{ for some eigenvalue of }T
                       \text{ over }\overline{\mathbf Q}_p\}.
$$

Use $v_p(p)=1$. The zero-dimensional automorphism has polynomial 1 and $S=\varnothing$. In general $S$ consists exactly of primes where the monic characteristic polynomial fails to have integral coefficients and unit constant term **together**. Indeed these two conditions force every root integral with unit product, and the converse follows by elementary symmetric functions. In particular $S$ is finite. It is empty exactly when $T$ preserves some full integral lattice bijectively. For sufficiency take the sum of the first $\dim(D/K)$ iterates, starting at exponent zero, of any full lattice. Cayley–Hamilton and the unit constant term give both inclusions. Necessity follows in a lattice basis.

**Theorem A (fresh).** Under fresh (2) all $V_n$ for $n\ge d$ are one rational graph $F$. At every $p\notin S$ we have $F=F_p$ over $\mathbf Q_p$. If $S$ is empty, eventually $L_n=\operatorname{graph}(F:\mathbf Z^a\to\mathbf Z^b)$ with $F$ integral and all local readings equal to its reductions. If $S$ is nonempty, there is a fixed observation of this very step and its reversals with rational graph $-1$ satisfying fresh (2) with $F_p=+1$ at **every** prime in $S$ and $F_p=-1$ at the others. The necessity is for a guarantee over all observations. One observation may ignore a bad direction.

**Theorem B (raw).** Under raw (2) the same integral conclusion holds for every step, including those with $S$ nonempty. This statement has no uniform starting index depending just on the state dimension.

**Theorem C (depth).** Let $t_p(h)$ be the least nonnegative index from which the sequence of whole relations $R_{E_h}^n$ is periodic. Put $\kappa_p=0$ for $p\notin S$, and otherwise

$$
 \kappa_p=\frac{1}{\min\{|v_p(\lambda)|:v_p(\lambda)\ne0\}}.
$$

Then
$$
 t_p(h)\le dh,\qquad
 t_p(h)=\kappa_p h+e_p(h),\qquad e_p(h)\ \text{eventually periodic in }h.
 \tag{4}
$$

For all but finitely many primes $t_p(h)\le d$ at **every** depth. The bounded-error form of (4) suffices for Theorem A. The proof of periodic error can be skipped on a first reading.

**Theorem D (integral cost, §4).** For the actual integral chain, the index of each next input domain in the previous one eventually equals the leading coefficient of the primitive characteristic polynomial of $T$. For the output images the corresponding integer is the absolute constant term. Each loss divides its predecessor after rational stabilization. Thus one can certify the eventual values by finite integer calculations.

When the integral conclusion holds on scalar ports, the raw input index $c_n$ of [the consecutive-port test](rational-flags-from-finite-equation-windows.md#5-a-test-on-consecutive-raw-input-ports) is eventually one. Thus both bounds in its (9) hold on that tail for menus eventually divisible by every prime power. No prior bound on the index or convergence assumption on the real slopes is needed.

## 2. A metric-preserving step with incompatible signs

Take the word matrix
$$
 P=\begin{pmatrix}2&-1\\1&2\end{pmatrix},\qquad
 R=\{(P^\top z,Pz)\}.
$$
We have $P P^\top=P^\top P=5I$ and $P+P^\top=4I$. Thus $P,P^\top$ generate the unit ideal of the commutative ring $\mathbf Z[P]$, and so do $P^n,(P^\top)^n$ by expanding a power of a Bézout identity. Over every coefficient ring here,
$$
 R^n=\{((P^\top)^n z,P^n z)\}
     =\{(u,v):P^n u=(P^\top)^n v\}.                         \tag{5}
$$
Indeed a chain implies the last equality by commutation. For $X P^n+Y(P^\top)^n=I$ choose $z=Yu+Xv$, then take the intermediate states $(P^\top)^{n-i}P^i z$. The parametrization is split injective, so over the integers the plane is primitive. The transposed one-step equations give exactly $Pu'=P^\top v'$. Cancellation on the chain gives self-duality also with the actual integral witnesses.

On rational states the step is the rotation
$$
 T=P^2/5=\tfrac15\begin{pmatrix}3&-4\\4&3\end{pmatrix}.
$$
Its characteristic polynomial is $X^2-(6/5)X+1$. At 5 the valuations must be $1,-1$ by product and trace. At the other primes both are zero. The real map is an isometry. In ordinary point coordinates the Gram matrix of the integral basis in (5) is $2\cdot 5^n I_2$. Its log covolume is $\log(2\cdot 5^n)$, and the input lattice has index $5^n$. Thus the relation still records a growing cost.

### A fixed scalar test

Put $e=(1,0)^\top$ and take $J_n=\{a:ae\in\operatorname{dom}R^n\}$. Then $J_n=5^n L$. In fact $5^nz=aP^ne$ is necessary, and $P^ne\equiv4^{n-1}(2,1)^\top\bmod 5$ for $n\ge1$. The two entries and $5^n$ generate the unit ideal, which forces $a\in5^nL$. Conversely $z=P^ne$ works for $a=5^n$. Write $\check J_n$ for the transposed test with only one reported coordinate. In the finite rings it is the annihilator of $J_n$. Integrally it is zero, by evaluation against a nonzero integer in $J_n$.

Use the two tests independently and report
$$
 \Omega_n=\{(x,y): y-x\in J_n,\quad y+x\in\check J_n\}.           \tag{6}
$$
The integral image is $5^n\mathbf Z(1,-1)$, since 2 is prime to 5. Over the reals and at all primes other than 5 the reading is $y=-x$. Fresh at 5, it is $y=x$ whenever $h\le n$, while the raw reading then consists only of $(0,0)$. For $h>n\ge1$ it requires $y-x\in5^n E_h$ and $y+x\in 5^{h-n}E_h$. There are $5^h$ pairs, all with input divisible by 5, so the graph condition fails.

Even the relation (6) agrees with its signed dual in these computations. To check witnesses, write a presentation $F a+Gz=0$ for $a\in J_n$. The second test is $F^\top w=y+x,\ G^\top w=0$. Transposing the combined equations gives precisely
$$
   (x',y')=(-j-k,-j+k),\qquad j\in\check J_n,\quad k\in J_n .
$$
Over odd prime powers this recovers (6) since 2 is a unit. At 2 the terms are $j=0$ and arbitrary $k$. Over $\mathbf Z$ they are $j=0$ and $k\in5^n\mathbf Z$. All these transposed tests use only fixed endpoint equations and the same number of copies of the reversed chains. The assertion concerns the ordinary scalar and dual coordinates of §1.

For $N_n=5^n n!/5^{v_5(n!)}$ every displayed fresh graph is full. The ratio in the first bound of [the consecutive-port test](rational-flags-from-finite-equation-windows.md#5-a-test-on-consecutive-raw-input-ports) is $5/(n!/5^{v_5(n!)})$. Yet $h_{n,5}-v_5(c_n)=n-n=0$. This failure persists with a primitive paired state relation, a norm-preserving rational map, transpose witnesses, and local and real signs of absolute value one.

## 3. What survives many steps

The regular part is classical. Compare [Burghelea and Haller, §8.1, Propositions 8.2, 8.4 and Lemma 8.6](https://arxiv.org/pdf/1303.4328#page=50) for the field case and its forward quotient. We give the finite-length argument and the integral uniformity needed here.

For a linear relation on a module of length $\ell$ use four chains
$$
 D_j=\operatorname{dom}R^j,\quad K_j=\ker R^j,\quad
 I_j=\operatorname{im}R^j,\quad M_j=\{y:0\,R^j y\}.
$$
The first and third decrease and the others increase. Each is obtained by repeatedly taking relational preimages or images from the whole module or zero. Each stabilizes at its first equality and by index $\ell$. Denote the stable values by $D,K,I,M$. Padding by zero gives $K\subset D$ and $M\subset I$.

Restrict $R$ to pairs in $D$ and project both entries to $D/K$. The resulting relation has full domain by stability of $D$, and kernel zero because a successor reaching zero forces its predecessor to reach zero. Its output projection is injective and its input projection surjective. Length then forces both projections to be isomorphisms. Call the induced map $T$.

For every $n$ from simultaneous stabilization onward, $R^n$ gives an isomorphism $U_n:D/K\to I/M$. Outputs for one input differ by exactly $M$ and the quotient kernel is $K$. Conversely the four submodules and $U_n$ determine the entire relation. Choosing the first successor in $D$ gives $U_{n+1}=U_nT$. Over $E_h$ the group of automorphisms is finite. Thus the first index of periodicity is exactly simultaneous stabilization, since a periodic monotone chain is constant. This proves $t_p(h)\le dh$, including the possible value zero.

For $R^{\rm op}$ the regular map is conjugate to $T^{-1}$. Indeed if $z R y$ and $z,y\in I$, take $x R^n z$. Then $U_n[x]=[z]$ and $U_nT[x]=[y]$. For $R^\#$ over fields or $E_h$ the domain and kernel chains are respectively $\operatorname{ann} K_j$ and $\operatorname{ann}D_j$. For the first assertion, an input functional vanishing on the kernel defines a functional on the image by evaluation on any preimage. This extends to the ambient module by diagonal reduction, since an allowed value on a generator $p^i e$ is a multiple of $p^i$. The second assertion follows by using zero as output functional. Over a field the regular map is therefore inverse transpose on $(D/K)^*$, directly by evaluation on the pairs in $D$. Double annihilation is exact also over $E_h$. In particular the four stabilization times are the **domain** times for $R,R^{\rm op},R^\#,(R^\#)^{\rm op}$.

### Two uniformities away from finitely many primes

First, for $j=d,d+1$ the four submodules are projections of kernels of fixed integral systems. Outside finitely many primes these systems have only unit nonzero Smith entries locally. Take integral generators of the kernels and exclude also the primes where their indicated projections have nonunit nonzero Smith entries. The four projections over every $E_h$ are then the reductions of the corresponding saturated rational spaces intersected with $\mathbf Z_p^d$. Equality at these two indices over $\mathbf Q$ implies equality over every $E_h$ at all such primes. This proves the final assertion of Theorem C.

Second, over $\mathbf Q$ put $V=D/K$ and choose a linear section $s:V\to D$ such that $s(v) R s(Tv)$. To see existence choose a linear successor $H:D\to D$ carrying each $K_j$ into $K_{j-1}$ for $1\le j\le d$. Use an adapted basis, choosing a successor along a shortest path to zero for each kernel vector added to the basis. Complete on the remaining basis vectors by stability of $D$. Then $H^d$ kills $K$ and induces $T^d$ on $V$, so its image is an invariant complement giving $s$. Inverse iterates put $sV\subset I$, and $sV\cap M=0$ since $U_d[v]=[sT^dv]$. Dimensions now give $I=M\oplus sV$. Thus for every $n\ge d$
$$
 R^n=\{(k+sv,m+sT^nv): k\in K,\ m\in M,\ v\in V\}.               \tag{7}
$$
One can realize the two independent terms by paths to and from zero of length $d$ padded with zeros. The expression for the remaining term follows by iterating the section.

Use fixed rational bases for $K,M,V$, completing the input and output bases separately to ambient bases. Outside one finite set, (7) holds for **actual** $\mathbf Z_p$ solutions with parameters in the corresponding basis lattices, for all $n\ge d$. Exclude denominators in the bases and inverses, in $T^{\pm1}$, in the length-$d$ paths just used, and in one-step witnesses on the basis of $sV$. These finite exclusions suffice to construct all such paths integrally at $p$. Conversely the integral endpoints already force integral parameters by the basis inverses. All finite exclusions in this paragraph and the previous one may be made for the four orientations simultaneously.

## 4. How long can fresh readings change?

A related result for **matrix powers** is [Noferini, Theorem 1.1](https://arxiv.org/abs/2511.22814v2) on eventually periodic multiplicative increments of the Smith form. For the matrix preperiod compare also [the Jordan example](https://mathoverflow.net/questions/491493/preperiod-of-powers-of-matrices-modulo-m) and [the valuation argument](https://mathoverflow.net/questions/510967/bounding-the-preperiod-of-the-sequence-ak-bmod-n-in-m-p-mathbbz-n-mathbb). We give a proof for relations with independently quantified witnesses at every step. Diagonalizing a rational matrix and then reducing its powers could miss the effect of those witnesses.

### Uniform bounds on the domain

Fix a prime and one orientation. Work over $\mathbf Q_p$ with the section in (7). Split $V$ into $V_0$ for eigenvalues of valuation at least zero and $V_\alpha$ for each group of valuation $-\alpha<0$. These are rational subspaces over $\mathbf Q_p$ by grouping generalized eigenspaces, since valuation is Galois invariant and rational on algebraic elements (see [Sutherland, Theorem 10.4](https://math.mit.edu/classes/18.785/2021fa/LectureNotes10.pdf)). Choose a fixed basis lattice $\Lambda$ adapted to
$$
 K\oplus sV_0\oplus\bigoplus_{\alpha>0}sV_\alpha\oplus Z ,
$$
where $Z$ complements $D$. Let $E_{n,h}$ denote the diagonal scaling of these summands by powers of $p$ with exponents respectively
$$
 0,\qquad 0,\qquad \min(h,\lceil n\alpha\rceil),\qquad h.
$$
Let $\mathcal D_{n,h}\subset\mathbf Z_p^d$ be the full inverse image of the domain of the fresh length-$n$ relation modulo $p^h$. There is a constant integer $c\ge0$ independent of $n\ge d$ and $h\ge1$ such that
$$
 p^c E_{n,h}\Lambda\ \subset\ \mathcal D_{n,h}\
                      \subset\ p^{-c}E_{n,h}\Lambda .            \tag{8}
$$

We use sup norms with $|p|=p^{-1}$. The powers $T^j$ on $V_0$ are bounded for $j\ge0$. On $V_\alpha$ the norms of $T^j$ and $T^{-j}$ are at most fixed constants times $p^{j\alpha}$ and $p^{-j\alpha}$ respectively. Indeed in a Jordan basis over a splitting field, the extra terms after taking out the scalar power are fixed nilpotent powers times $\binom{\pm j}{i}$ and fixed inverse powers of the eigenvalue. The binomial coefficients are integral. Changing the basis costs only fixed factors.

For the first inclusion take paths on $K$ padded with zeros and the exact paths $sT^jv$ with witnesses linear in $T^jv$ from §3. Scaling by the indicated exponents keeps all coordinates and witnesses bounded through time $n$ on each summand with exponent below $h$. One extra fixed power of $p$ makes them integral. The terms with exponent $h$ can be made zero modulo $p^h$ by a fixed extra factor as well.

For the second inclusion lift a fresh path, including all witnesses, to integral representatives. A fixed rational row vanishing on all exact solutions of a fixed system belongs to its row space. It therefore evaluates on these approximate solutions with norm at most $C p^{-h}$, with $C$ depending only on the row and the fixed system. Apply this to the length-$d$ system to bound the initial $Z$ component. For an expanding component let $v_i$ be the projected coordinate in $V_\alpha$ at time $i$. For $0\le i<n-d$ the length-$(d+1)$ system starting at $i$ has both its first two exact states in $D$. Hence
$$
 v_{i+1}=Tv_i+\epsilon_i,\qquad \|\epsilon_i\|\le C p^{-h}.
$$
This uses only a fixed window, even on a very long chain. Iterate **backwards** from the bounded coordinate at $n-d$. The inverse-power bounds and ultrametric inequality give
$$
 \|v_0\|\le C'\max\{p^{-(n-d)\alpha},p^{-h}\}.
$$
The other coordinates are bounded already. Enlarging $c$ absorbs the fixed losses and rounding, proving (8).

Let $\rho$ be zero if there is no expanding summand and otherwise $1/\min\alpha$ for this orientation. The domain stabilizes at $\rho h+O(1)$. Indeed for $n\ge\max(d,\lceil\rho h\rceil)$ the comparison lattice stops changing. The gap between the two bounds has length $2cd$, and each step until stabilization loses at least one. For the lower bound if $\rho>0$, choose a slowest expanding coordinate. While $\lceil n/\rho\rceil+c<h-c$, the first inclusion supplies a vector outside the second bound at saturation. Thus stabilization is impossible then. The maximum of the four rates in §3 is exactly $\kappa_p$. In particular the bounded-error assertion does not require a periodicity theorem about matrix Smith forms.

### Exact loss of integral inputs

**Theorem D.** Write $\Phi$ for the primitive integer multiple of $\det(XI-T)$ with positive leading coefficient $a_+$, and put $a_-=|\Phi(0)|$. Use $\Phi=1$ in dimension zero. Put $P_n=\operatorname{dom} R_{\mathbf Z}^n$ and $Q_n=\operatorname{im} R_{\mathbf Z}^n$. Then for all sufficiently large $n$,
$$
               [P_n:P_{n+1}]=a_+,\qquad [Q_n:Q_{n+1}]=a_-.
$$
Thus the two actual endpoint indices inside their stable rational spaces intersected with $\mathbf Z^d$ stay bounded exactly when $S$ is empty. These are costs of the **whole chain**, before applying an observation.

For automorphisms compare the classical stabilization of successive indices in [Giordano Bruno and Virili, Lemma 2.10](https://arxiv.org/pdf/1507.08469#page=7) and the local scale formula in [Berlai, Dikranjan and Giordano Bruno, Theorem 5.2](https://arxiv.org/pdf/1210.1749#page=17). Here we allow multiple successors, partial domains and integral witness conditions.

For $n\ge d$ the $P_n$ have the same rank by clearing denominators, so successive indices are finite. For $n>d$ there is an injection
$$
 P_n/P_{n+1}\ \longrightarrow\
 P_{n-1}/\big(P_n+(\operatorname{mul}R_{\mathbf Z}\cap P_{n-1})\big),
 \qquad \operatorname{mul}R_{\mathbf Z}=\{y:0 R_{\mathbf Z} y\}.
$$
Send an input to any first successor of a length-$n$ path. Two choices differ by the displayed multivalued part. The image is zero exactly when one may subtract such a difference to obtain a successor in $P_n$. Thus each index **divides** the preceding index and they stabilize to some positive integer $a$.

For fixed $n$ the intersection over $h$ of the lifted domains in (8) is $P_n\otimes\mathbf Z_p$. Indeed the finite sets of variables have compact spaces of integral lifts, the congruence conditions are nested, and the exact integral kernel and projection commute with extension to $\mathbf Z_p$ by Smith form. In (8) the complement $Z$ disappears in the intersection and the expanding exponents become $\lceil n\alpha\rceil$. Hence
$$
 v_p([D\cap\mathbf Z^d:P_n])
       = n\sum_{\alpha>0}\alpha\dim V_\alpha+O_p(1)
       \qquad(n\ge d).
$$
This follows by determinants on $D$ since the adapted lattice and the standard intersection there differ by a fixed index in each direction after passing to their common sublattice. Consequently $v_p(a)=\sum_{\alpha>0}\alpha\dim V_\alpha$.

The maximum $p$-adic coefficient norm is multiplicative on polynomials. Scale two factors separately to norm one and reduce to nonzero polynomials over the residue field to see it. Applying this in a splitting field to the monic polynomial gives norm $\prod_\lambda\max(1,|\lambda|_p)$ with multiplicities. Since $\Phi$ is primitive, its norm is one. This proves $v_p(a_+)=v_p(a)$ for all $p$. Apply the same argument to the opposite relation with reciprocal polynomial to get the second formula. $\square$

This gives a stopping rule. Compute the rational quotient and $a_+,a_-$ first. Starting at $n=d$, compute successive losses by integral kernel projection and Smith reduction. Once a loss reaches its predicted value it can never change again by divisibility. The proof ensures termination separately on both sides.

The starting index depends on the witnesses even in dimension one. Take $x=p y+p^l z$ with $l\ge1$. Its rational relation is full. The length-$n$ equation for $n\ge1$ is exactly $x=p^n y+p^l z'$ because the first free witness can supply any multiple of $p^l$. Thus $P_n=p^{\min(n,l)}\mathbf Z$. The input losses stay equal to $p$ up to a freely chosen cutoff and then drop to one. At this prime $t_p(h)=\min(h,l)$ since the domain falls strictly until then and the whole relation is constant thereafter. A long stretch of equal losses alone need not determine the final loss.

### Why the bounded correction is eventually periodic

Return to the domain time in Theorem C. The bounded-error estimate alone would not imply periodicity. For $n\ge d$ the normalized lattice
$$
 U_{n,h}=E_{n,h}^{-1}\mathcal D_{n,h}
$$
lies in the finite set of lattices between $p^c\Lambda$ and $p^{-c}\Lambda$. There is a deterministic transition on this set selected by a finite collection of linear inequalities and congruences in $n,h$.

Indeed fix representatives $z$ for the finite quotient $p^{-c}\Lambda/p^c\Lambda$ and a basis for every possible state $U$. To test $z$ for the next state put $u=E_{n+1,h}z$. Require $u\in\mathbf Z_p^d$ and
$$
 Au\in B E_{n,h}U + C\mathbf Z_p^w + p^h\mathbf Z_p^r,           \tag{9}
$$
where $w$ is the number of witness coordinates and $r$ the number of equations in (1). This is exactly one more preimage with a fresh witness. For an attained state the tests determine the next one by (8). Arbitrary outputs can be assigned to inconsistent tables for unattained states. The initialization at $d$ uses the same test with the fixed length-$d$ system, allowing all remaining variables freely.

Membership in the full-rank lattice on the right is equality of the minimum valuations of full-size minors before and after adjoining the proposed column. This follows by elementary divisors, including after clearing any fixed denominators. The empty minor has value one. After splitting by the minima and rounding in $E_{n,h}$, every determinant or coordinate tested is a finite sum
$$
                   \sum_i a_i p^{L_i(n,h)}
$$
with fixed $a_i\in\mathbf Q_p$ and integer-valued affine exponents on each residue class and region. Compare term valuations. A unique minimum gives the valuation. On a tie the exponent differences of the tied terms are **fixed integers**, so combine them into one fixed coefficient times a single power, deleting a zero sum. This reduces the number of terms and proves the assertion about finitely many comparisons, allowing valuation $+\infty$.

For clarity, consider the state at $\lfloor\rho h\rfloor+j$ and at the next index for each fixed integer $j$ in the bounded range that can contain stabilization. Omit queries before $d$ for the moment. Cut the interval of transition indices at the queries and at the finitely many changes of linear inequalities. For fixed $h$ each inequality with nonzero coefficient of $n$ changes at most once, at a rounded rational affine function of $h$. On residue classes of $h$ modulo a common multiple of the denominators these endpoints are affine, with eventually fixed order. Refine the classes to fix endpoint residues modulo all transition congruences. Tests involving only $h$ are then eventually constant on each class. Between cuts the transition list is repetitions of one fixed finite list followed by a fixed remainder. The repetition count is affine on the class, constant or tending to infinity. Powers of a map on a finite set are eventually periodic, so after another finite refinement the states at all queries are eventually constant on each class. This also covers $\rho=0$ for queries at or after $d$.

Equality of successive nested domains is equality of the valuations of their lattice determinants. These valuations are the sum of the scaling exponents and the valuation of a determinant for the normalized state in fixed ambient coordinates. At the queries these are eventually affine on the refined classes. Equality tests are consequently eventually constant there. For any queried index before $d$, use Smith form on the fixed system directly. Its kernel modulo $p^h$ lifts to generators with exponents $\max(0,h-v_p(s_i))$ on nonzero Smith entries $s_i$ and exponent zero on free coordinates. Project and include $p^h\mathbf Z_p^d$. The same minor test gives eventual affine determinant valuations at these fixed indices. Thus the first equality index differs from $\rho h$ by an eventually periodic function. Taking the maximum over four orientations proves (4), since strictly smaller rates eventually drop out. No effective starting height is asserted.

## 5. Fresh graphs and the exact boundary of a uniform guarantee

**Proof of Theorem A.** At a fixed $p,h$ the report is a fixed function of the power relations. All four orientations are periodic from $t_p(h)$ since swapping or taking a signed annihilator commutes with taking powers here. An eventually constant report is therefore constant from that index. In particular every $n\ge d$ gives the prescribed graph modulo $p$ for every prime.

Fix such an $n$. For all but finitely many primes the full equations and their projection have the good Smith reductions used in §3. The rank of the report and the rank of its input projection over $\mathbf Q$ must both be $a$, as they are so modulo these primes. Thus $V_n$ is a rational graph. It agrees with $V_d$ modulo infinitely many primes avoiding the denominators of both rational matrices. The matrices coincide. Call the common one $F$.

At $p\notin S$, Theorem C bounds $t_p(h)$ independently of $h$. Fix $n$ beyond this bound and at least $d$. For each exact $\mathbf Z_p$ input the closed sets of integral lifts satisfying the full equations modulo $p^h$ are nonempty, nested and compact in a fixed finite power of $\mathbf Z_p$. The intersection realizes the exact output $F_p x$, and every actual solution has this output by reduction. The $\mathbf Z_p$ report is $L_n\otimes\mathbf Z_p$ by Smith form on the full integral equations. Hence $F=F_p$ at this prime. If $S$ is empty a single starting index suffices simultaneously for all primes by §3. The input projection of $L_n$ then has finite index divisible by no prime, so the integral graph is full.

There is also a quantitative cost when $F\ne F_p$. Let $c_n$ be the index of the projection of $L_n$ in $\mathbf Z^a$. Then
$$
             v_p(c_n)\ \ge\ n/\kappa_p-O(1).
$$
Indeed take $h=\lfloor(n-C)/\kappa_p\rfloor$ with $C$ bounding the error from above. The graph already holds at this depth by periodicity. Every $c_n$ times a standard basis input occurs integrally, so $c_n(F-F_p)$ vanishes modulo $p^h$. Use any fixed nonzero entry of the difference. The rotation in §2 attains the rate.

### Constructing a failure from any nonempty $S$

Use both the original and opposite orientations. In each take a rational basis of its stable domain with integral coordinates. For one scalar $a$ require that **every** listed vector times $C a$ admit a length-$n$ path in its own orientation. The paths have separate witnesses. Denote the resulting scalar ideal by $I_n$. Here $C$ is a fixed positive integer chosen as follows.

At every $p\notin S$ all these basis vectors admit arbitrarily long paths after a fixed local scaling independent of $n,h$. Indeed the lower inclusion in (8) on the stable domain has only constant scale there. Paths of lengths below $d$ follow by cutting a length-$d$ path. Outside a finite set no scaling is necessary by (7) and its integral bases, excluding any denominators of basis changes. Take $C$ clearing the finitely many required local scalings. Thus $I_n$ is full at all the good primes in every finite ring, and it is full rationally.

At each $p\in S$ one of the two orientations has an expanding component. At least one listed vector has a nonzero projection there. By the upper inclusion in (8), at each fixed depth $h$ and all sufficiently large $n$, membership forces $v_p(a)\ge h-c'_p$ on integral representatives, where $c'_p\ge0$ is fixed independently of $h$. This follows by evaluating one nonzero coordinate of the scaled vector in the chosen basis. Put
$$
             B_0=\prod_{p\in S}p^{c'_p},\qquad J_n=B_0 I_n
$$
with integer choices of the bounds. This is still a fixed system. The fresh ideal is eventually zero at each fixed bad depth and still full at every good one. Use its transposed test and (6). A full ideal gives $y=-x$ and a zero ideal gives $y=x$, without division by 2. This realizes the stated signs, including at 2 where they first differ at depth two. The rational reading is $-1$ and the integral input has finite index at each stage by clearing denominators. The transposed test uses (3) on the reversed copies and fixed linear equations on their endpoints. This construction imposes no claim of self-duality at intermediate depths in the general case. $\square$

## 6. What changes with actual integral witnesses?

**Proof of Theorem B.** We need a return to the same **exact rank**, since reducing a saturated kernel at a rank drop can change its dimension. We first arrange that rank uniformly, then return locally at each prime.

By (7), for $n\ge d$ the rational report is a fixed coordinate projection of the kernel of a matrix $H_n$ of fixed size. Keep the external variables, substitute each pair of endpoints from (7), and include the fixed equations. Its entries are rational polynomials in the entries of finitely many powers $T_i^n$ of invertible rational matrices, one for each orientation used. By the second uniformity of §3 this very description works over $\mathbf Z_p$, giving $L_n\otimes\mathbf Z_p$ for every $n\ge d$ outside a single finite set of primes. Exclude also the primes where $T_i^{\pm1}$ are nonintegral.

Choose one remaining prime $q\ge3$. Select $m\ge1$ with $T_i^m\equiv I\bmod q$ for all $i$. On each progression $n=n_0+mj$ starting at or above $d$, interpolate powers by
$$
              T_i^{n_0}\sum_{k\ge0}\binom{z}{k}(T_i^m-I)^k
              \qquad(z\in\mathbf Z_q).
$$
This is a restricted power series, since the coefficients of the $k$-th summand have norms bounded by $q^{-k+v_q(k!)}\to0$. It agrees with the given powers at all nonnegative integers $j$. Thus each minor is either identically zero there or has only finitely many zeros by [Strassmann's theorem, Conrad §4](https://kconrad.math.uconn.edu/blurbs/gradnumthy/strassmannapplication.pdf). For the latter assertion, dividing by $z-z_0$ at a root in $\mathbf Z_q$ gives coefficients $\sum_{i>j}a_i z_0^{i-1-j}$ in degree $j$ for a series with coefficients $a_i$. This decreases by one the last index attaining the maximal norm, proving finiteness. Taking the finitely many progressions and minors gives $N\ge d$ such that the **rational** ranks of $H_n$ are constant on each progression past $N$. This threshold is independent of all subsequent local choices.

Now fix any nonexcluded prime $p$ and any $n\ge N$. Choose $b_p$ with $T_i^{b_p}\equiv I\bmod p$. The indices
$$
                  n_k=n+m b_p p^k
$$
tend to infinity with $H_{n_k}\to H_n$ over $\mathbf Z_p$ by binomial expansion, also for $p=2$. The ranks are equal. At each fixed depth the exact kernel lattices consequently have identical reductions for all large $k$. To verify this choose a $\mathbf Z_p$ basis extending one of the saturated kernel of $H_n$. In the complement columns take a nonzero full-rank square minor using independent rows. The same submatrix stays invertible over $\mathbf Q_p$ nearby. Those rows solve for the complement coordinates in terms of the kernel coordinates by a matrix tending to zero. The remaining rows follow from equal rank. Eventually the correction is integral and zero at the given depth, proving equality of reductions. Rank zero and zero nullity give the same statement directly.

Projection preserves this equality. By raw (2) the reduction of $L_n$ is therefore the prescribed graph at **every** depth for this $p,n$. Compactness, or closedness of the image of a finite lattice over $\mathbf Z_p$, gives
$$
             L_n\otimes\mathbf Z_p=\operatorname{graph}(F_p)
             \quad(n\ge N,\ p\text{ nonexcluded}).
$$
One such prime suffices to make all the $V_n$ on this tail one rational graph. Its integral input projections have finite index supported only on the excluded primes. At those finitely many primes raw (2) at depth one makes the projections surjective modulo $p$ eventually, so none can divide the index then. This gives the full integer graph of one matrix $F$. At every excluded prime return to (2) at each depth to obtain $F=F_p$. $\square$

**Why no dimension-only threshold works.** Iterate the shear $(u,z)\mapsto(u+z,z)$ starting at $(0,z)$, impose terminal $u=Az$ for a fixed positive integer $A$, and report $y=x+z$. The raw reading is the identity except at $n=A$, when $z$ is free. Freshly modulo any $q>1$ the exceptional freedom recurs whenever $n\equiv A\bmod q$. This is why the return in the proof uses exact rank. The argument supplies no effective last exceptional index for general observations.

## 7. Changing words, including every intermediate prefix

Let a finite alphabet act by unimodular integer matrices and observe every prefix product by fixed endpoint equations. Transposed and opposite products may also be used. Unlike §1 the next letter can now depend on the position.

**A positive case.** Suppose each finite initial word occurs again arbitrarily far out. Then fresh (2) forces the full common integral graph at **every prefix**. The same conclusion on a tail holds if the recurrence starts after a fixed initial word.

Indeed at one prime power all prefix products lie in a finite group. Among returns with lengths of agreement tending to infinity, pass to a subsequence with a single product $g$ up to the return position. Returns with product $g^j$ and arbitrarily long agreement exist for every $j\ge1$. Given one return with product $g^j$ at position $r$ agreeing on the next $l$ letters, first make a much later return with product $g$ agreeing on $r+l$ letters. Going another $r$ letters gives $g^jg$ and agreement on $l$ letters. Taking $j$ the order of $g$ yields identity returns. Every fixed prefix product therefore recurs arbitrarily late by continuing those returns along that prefix. The same is true with a fixed earlier product on the right. Each fresh report is a function of these finite products and hence must already equal the eventual graph. Apply the compactness and lattice argument of §5 at every such prefix. No bounded-gap return assumption is needed.

**A negative case.** Use four registers $(x,y,z,w)$, initially all equal to a free scalar $t$. Report $(x,y)$. Use just three symmetric unimodular letters, the first two acting only on the last pair:
$$
   J:(z,w)\mapsto(w,z),\qquad
   H:(z,w)\mapsto(z+w,z),\qquad
   Q:(x,y,z,w)\mapsto(z,w,x,y).
$$
Here $HJ$ raises $z$ by $w$ and leaves $w$ fixed. In round $k=1,2,\ldots$ repeat $HJ$ on the hidden pair until its first coefficient of $t$ is $1+k!$, then apply $Q$. The number of repetitions uses only the integer coefficients of the word, independent of the input or ring. Each new hidden pair starts with second coordinate $t$ and first coefficient below the target.

At every prefix after the last completed round $k$ the visible pair is $((1+k!)t,t)$, including halfway through a hidden update. Use menu $k!$ there and menu 1 before completing the first round. The index $c=1+k!$ is a unit on this menu. The raw and fresh readings coincide at all moduli, satisfy (2) with $F_p=1$ everywhere, and have unbounded visible precision on the menus. The real slopes converge to zero. At the next pair swap the overlap ratio is at least
$$
                  \frac{1+(k+1)!}{k!}\longrightarrow\infty .
$$
Every letter is its own transpose, so the reversed word is available letter by letter. The signs of §2 and the limit here separate the two losses in (9) of the consecutive-port test. They also show why the repetition count and the quantifier over prefixes matter. Reversal alone does not impose the return hypothesis.

## 8. Evidence and remaining scope

The author’s [standard-library checker](https://github.com/artuskg/Absolute-shtukas-reverse-engineering/blob/89e254ebb38a77a4c882ed4770546db416ba31e2/research/foundations-rebuild/check-repeated-word-equations.py) reports the following output on CPython 3.12.16. The reviewed arguments do not rely on that run.

```text
finite relations [5, 67, 2825, 212, 15, 37, 23, 1983] total 5167
matrix rate pairs 384 pairs of restricted tests 48
delayed domain powers 1008
integer domain chains 128
rotation powers 80 windows 72 reported pairs 780
unipotent windows 493 visible prefixes 90728 pair swaps 8
first returns [48, 48, 96, 1008, 544, 192, 96, 384, 384, 96]
OK
```

* For $(p^h,d)=(2,1),(2,2),(2,3),(3,2),(4,1),(8,1),(9,1),(4,2)$ it enumerates **all** additive subgroups of the pair space, adjoining one generator at a time. It compares first repetition of the entire relation with stabilization of the four chains, checks both reversals and divisibility of consecutive losses, and annihilates the square directly. The bound $dh$ is attained in each range.
* For $p=2,3,5$, $k=1,2,3,5$ and $1\le h\le32$ it multiplies the companion with rows $(0,1),(p^k,0)$ and the Jordan block with rows $(p,1),(0,p)$. The first zero powers are $2\lceil h/k\rceil$ and $h+\mathbf1_{p\nmid h}$, by squaring the first matrix and using the off-diagonal entry $np^{n-1}$ for the second. In particular at $p=2$ the extra step occurs for odd $h$, as follows directly from that entry. For $p^h=2,4,8,3,9,5$, $k=1,2,3$ and $0\le s\le h$ the paired relation checks multiply the companion equations by $p^s$ or restrict input to $p^s E_h$ for multiplication by $p^k$.
* For the delayed domain in Theorem D the test uses $p=2,3,5,7$ with $1\le h\le6,4,2,2$ respectively, $1\le l\le8$ and $1\le n\le9$. It compares the powers of the one-step table with the explicit formula and checks the preperiod.
* The 128 integral chains use the eight matrices $A$ in `price()` with $a=1,2,3,5$, $q=1,2,5,9$ and $1\le n\le10$. Each step requires $Ax=ay$ and $q\mid x_1$ on the first input coordinate. The checker constructs input lattice bases by two Bézout reductions, checks the indices independently by minors, then computes the output lattice from the actual numerator power. Both final losses match the primitive coefficients, with divisibility checked along the way.
* The rotation test checks integral identities through $n=80$ and composes the one-step relation independently for $1\le n\le6$ at $q=2,3,4,5,7,8,9,11,13,16,25,27$. It recovers the two scalar tests and compares (6) directly with the transposed report.
* The shear uses $A=1,3,6,13$, $q=2,3,4,5,7,8,9$ and $0\le n\le A+2q$. The changing word runs eight complete rounds. For the first 8192 Thue–Morse letters acting by $J,H$ on a pair, the last control finds identity returns with 24 subsequent letters repeated at moduli $2,3,4,5,7,8,9,11,16,27$.

These finite computations check examples and small instances. They cannot certify the quantifiers over depths, primes and observations. The proof base is [21baa693](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/21baa693bac2a7668f099197fbee0ffc6c41b58c). The five local note and plan links in §§1–2 and the introduction refer to that revision. The AP-007 inputs specify operations and marks. The scalar tests supply the comparison question. The linear and arithmetic arguments here use no measured inequality.

**Open next question.** For a specified allowed family of marked presentations, show that its scalar reports actually factor through a repeated relation with the unit condition or through recurrent unimodular products with fixed endpoint equations. Alternatively find an admissible family outside those classes and identify a different restriction on witnesses or on order. An unbounded number of changing internal tests, independent real labels, and the unrestricted marked, mixed and tensor comparisons are outside the theorems.
