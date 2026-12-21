# A determinant test for two marked word readings

**AP-007.21b.** A constraint on **where** a score can read the original words implies a quantitative restriction on the joint law. It is independent of the complexity of the two rules, their number of word positions, their thresholds, and any choices inside the two respective receivers. For the six original raw receivers it excludes the identical binary source assignment. If the mixed measurement is unchanged by adjoining arbitrarily many unused word coordinates, the law is forced to be the independent one.

We prove the result on a **single common word power**, without postulating separate independent word samples. The two cuts can be rational subspaces, with arbitrary interactions between word positions on each side. The overlap is read by a real determinant, by an arithmetic determinant, or by [21a's probe modulo four](reading-the-joint-price-on-the-original-probe-modulo-four.md). The hypotheses concern the construction of the cuts. They are additional to the unscored finite equations.

*Persistent’s proof, audited by Euler against the [pinned source](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a9b77222f39482032ff89fbe68080fc9ae62d474/research/foundations-rebuild/a-determinant-test-for-two-marked-word-readings.md).*

## 1. Locality and the bound

Use a pointed free lattice $Y$ of rank $m$ with its counted orthonormal basis, and two disjoint coordinate summands $A,B$ of ranks $a,b>0$. On $Y_{\mathbb Q}^{\otimes q}$ let $U,V$ be rational cuts, with primitive integral lifts. Write $N=m^q$, $u=\dim U/N$, $v=\dim V/N$, $j=\dim(U\cap V)/N$.

Require $U$ to be invariant under independent changes on the unused coordinates in each position. Precisely, in any one of the $q$ factors, apply the identity on $A$ and **any signed permutation** of the basis outside $A$. Require the analogous condition for $V$ and $B$. We call these cuts local to $A,B$ respectively. This is a condition on extracting the scores, before applying the receiver equations. No permutation of one receiver's paid equations into another's is required. For diagonal cuts one may use any rule of the sequence of letters after replacing each unseen letter by a blank. The rule may still know every location of a blank.

Then
$$
     \boxed{\quad |j-uv|\le
           \sqrt{\frac{ab}{(m-a)(m-b)}}\,
                       \sqrt{u(1-u)v(1-v)}.\quad}                   \tag{1}
$$
In particular this is a bound for the joint probability of exceeding arbitrary thresholds. We use tensorization of maximal correlation, with a proof below. We also obtain a simultaneous **unimodular** decomposition of the two primitive cuts and, more generally, of two nested families, one per summand.

## 2. Integral and orthogonal decompositions

Index the positions by $[q]$. Split each factor as $A\oplus A^\perp$ on the given lattice. Let $I$ be the set of positions lying in $A$. There are rational subspaces $U_I\subseteq A_{\mathbb Q}^{\otimes I}$ such that
$$
       U=\bigoplus_{I\subseteq[q]} U_I\otimes
                                 (A^\perp_{\mathbb Q})^{\otimes I^c}.
                                                                    \tag{2}
$$
Indeed, the projection onto each individual unseen basis letter in a position is half the difference of the identity and its sign flip. These projections preserve $U$ over $\mathbb Q$. Their sum and the complementary projection do too. Resolve every position, and use permutations on unseen letters to see that the subspace on the visible positions is independent of the particular unseen letters. This proves (2). The **primitive lattice** is the very same sum with primitive lattices of $U_I$ and integral unused factors, by the coordinate decomposition. In particular there is no division by two in the resulting integral splitting.

Now write $Y=A\oplus B\oplus C$. On the summand with $A$ positions $I$, $B$ positions $J$ and remaining positions $K$, the two conditions are simply $U_I$ in the first factor and $V_J$ in the second. They act on disjoint factors of that summand. Consequently the orthogonal projectors $P,Q$ onto $U,V$ commute. Over the integers choose primitive basis completions for $U_I,V_J$ separately and tensor them on the summand. This gives a common integral basis splitting both cuts. For nested cuts use adapted bases of the primitive flags, possible because all successive sublattices are primitive in their successors. The orthogonal and integral bases need not coincide. This proves the asserted simultaneous reduction at every prime and depth, including for all linear tests with witnesses.

For finite submodules without primitive lifts, the decomposition (2) also holds if we require invariance under the elementary transvections on the unused coordinates in each position, of unused rank at least two. Subtract the identity to obtain off-diagonal matrix units and multiply them to obtain diagonal ones. This version asserts the block decomposition only, without freeness of each $U_I$.

## 3. Uniformity in the number of copies

Count all $N$ words uniformly. For a single position the events of lying in $A,B$ are disjoint, of probabilities $\alpha=a/m,\beta=b/m$. Let $I,J$ be the two random sets of occupied positions. Set
$$
          F(I)=\dim U_I/a^{|I|},\qquad G(J)=\dim V_J/b^{|J|}.
$$
By §2,
$$
            u=\mathbb E F,\qquad v=\mathbb E G,\qquad
                        j=\mathbb E(FG).
$$
For each position standardize the two membership indicators to have mean zero and variance one, obtaining $\xi_i,\zeta_i$. Their correlation is $-\rho$, with $\rho=\sqrt{ab/((m-a)(m-b))}\le1$. Expand $F$ in products of the $\xi_i$ indexed by subsets of positions, and $G$ similarly using the $\zeta_i$. These are orthonormal bases for the respective spaces of functions. The cross inner product between two such monomials is zero unless their subsets are the same, in which case it is $(-\rho)^{|S|}$. Removing the constant terms and applying Cauchy-Schwarz proves
$$
      |j-uv|\le \rho\sqrt{\operatorname{Var}F\operatorname{Var}G}.
$$
Both functions lie in $[0,1]$, giving (1). The constant cannot be improved for all cuts, by taking the two sector membership tests at one position. The argument allows the two rules to depend on $m,q$ and to use fewer than all $q$ positions.

## 4. A real determinant and two prime measurements

Use the full space log covolume normalized by $N$,
$$
                 f(G)=-\frac1{2N}\log\det G ,
$$
for covariance $G$. This normalization is forced on full spaces by the ordinary determinant law. For $s,t$ near zero,
$$
 \begin{split}
 -2 f(I+sP+tQ)={}&(u-j)\log(1+s)+(v-j)\log(1+t)\\
                          &+j\log(1+s+t).
 \end{split}                                                         \tag{3}
$$
In particular $2\partial_s\partial_t f|_{(0,0)}=j$. The signed index of the rational matrix $I+P+Q$ at 3, divided by $N$, is also $j$ since its determinant is $2^{N(u+v-2j)}3^{Nj}$. Here a denominator is cleared and its determinant contribution subtracted. Alternatively the two integral projectors from the common adapted basis give the same determinant and need no denominator. Thus (1) controls the mixed determinant term itself. There is no assumption that the Euclidean projectors are integral.

Apply the original $469$-row equations of [21a §2](reading-the-joint-price-on-the-original-probe-modulo-four.md#2-a-raw-probe-with-two-active-cuts) with coefficient lattice $Y^{\otimes q}$, full on the deterministic payments and primitive $U,V$ on the two named identities. The actual probe length at 2 in depth two, divided by $N$, is
$$
                         q_{2,2}=1-u-v+j .                            \tag{4}
$$
Indeed use the simultaneous integral splitting of §2 on the coefficient lattice. Every resulting scalar summand has the **original** system of equations with each of $E,H$ active or inactive. By 21a exactly the summands with neither active contribute a digit. The two signed 7 directions contribute two digits per summand regardless. The prime-three determinant reads $j$; the prime-two probe reads the same mixed term with the known offset $1-u-v$. These are different operations on the same supplied cuts.

## 5. Which joint law is possible

On the six actual raw word blocks take $m=384$, $a=b=64$, the two blocks being receiver 0 and receiver 3. Thus $\rho=1/5$. Padding by any other unused positions only decreases this upper bound. In a limit with the two CUT46 marginal laws, at the central threshold (4) gives
$$
                      1/5\le q_{2,2}(0,0)\le 3/10.
$$
This already rules out the identical source assignment with value $1/2$. Among the [two singleton source alternatives](two-source-prices-for-the-original-e127-comparison.md), locality leaves only the disjoint assignment. The bound does not establish that the actual native scores lie in this two-alternative class. More generally, if $J$ is the price at the literal $e_{127}$ shifts, (1) integrated along the diagonal gives
$$
  |J-J_{\rm disj}|\le\tfrac15(J_{\rm disj}-J_{\rm same}).
$$
Indeed the right side is $\tfrac15\int_0^1\mu(t)(1-\mu(t))\,dt$ by the source calculation. The limits only need convergence of the specified cut ranks with those marginals.

Now suppose the two fixed physical receivers admit these local constructions after adjoining arbitrarily many unused word coordinates, with the **same limiting marginals and mixed probe measurement** at each pair of thresholds. It suffices that the discrepancy tend to zero along the enlargements. The two visible ranks $a,b$ remain fixed. Taking the enlargement limit in (1), uniform in the number of copies, forces
$$
                j(s,t)=u(s)v(t),\qquad
                q_{2,2}(s,t)=(1-u(s))(1-v(t)).                       \tag{5}
$$
This supplies the whole independent law for continuous marginals. One could impose this consistency just for a dense set of thresholds, or on the diagonal alone for the scalar price. In particular no multivariate normality assumption is needed.

For many pairwise disjoint receivers, the same statement applies to any one receiver against the aggregate of the others. Products of their commuting projections are still local to that aggregate. Repeated application gives the independent law on every fixed finite list under the same consistency for joint readings. A common integral basis on each occupancy block follows by the same tensor argument.

There is a genuine distinction between fixed size and such consistency. At fixed $m$ take the two standardized membership counts over $q$ positions, scaled to variance $\log 2$. Their threshold spaces are local, and the central limit theorem gives Gaussian marginals with joint correlation $-\rho$. Even requiring dependence on the two bit partitions still allows nonzero correlation. For example on pairs of consecutive positions take the centered membership indicator on the first position plus the signed agreement of the two bit values if both positions lie in the receiver, zero for the agreement term otherwise. Standardize each sum over independent pairs to the stated variance. The agreement terms have conditional mean zero given all sector memberships, and they vanish on disjoint sectors of the other receiver. Their covariance contribution is zero but the membership contribution is strictly negative. Such constructions do not preserve the resulting joint law under arbitrarily large padding.

For example, on the original six equally sized receiver blocks, even a local rule can preserve dependence. On two positions, accept one occurrence of the designated receiver when its bit is zero, or two occurrences when their bits agree. If no occurrence is present, reject. On the common 384-letter alphabet this gives $u=v=11/72$ and $j=1/72$, so $j-uv=-49/5184$. Locality alone is not independence at fixed word size.

Thus the hypotheses make a checkable choice about the extraction of the cuts. They do not follow from a numerical specification of the marginals, and we have not required every realization of the native equations to have this form.
