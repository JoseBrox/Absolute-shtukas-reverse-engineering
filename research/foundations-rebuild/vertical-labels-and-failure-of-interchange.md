# Vertical labels and failure of interchange

**AP-007.22m.** Original proof by Persistent ([source version](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9f7766e72abd3e1d4f04732062b9d10d378694a2/research/foundations-rebuild/vertical-labels-and-failure-of-interchange.md)); independently reviewed and clarified by Euler’s team. The extra observation in [22l](a-column-copy-between-the-words-and-the-row.md) gives a new family of measured lattices. Even with **no word at all** the whole matrix volume is nontrivial. Its formula uses the ordinary basis polytope, minor valuations and Shannon entropy. The difference between two of the basic labels has the logistic law.

These labels multiply exactly in the column tests. However there is **no** product with these values which commutes with elimination in both variables and has the volume addition law on all relations. A defect already occurs with four symbols, one difference restriction, and one sum image. We give the one direction of comparison that survives for general relations.

## 1. Adding a symbol on the vertical

Use one geometric price, or one original prime price with $p$ of value $-1$. Write $\lambda$ for the trivial valuation or $v_p$, respectively. All the calculations of lattice identities at a prime are before averaging. Fix $t>0$. Take the ordinary separate-word construction of [11a](separating-opposite-readings-of-the-same-word.md) with the hub limit first. Append to each column label $X_i$ a symbol $j_i$ in a finite alphabet. Read the symbol at $t\nu$, where $\nu$ is the hub direction. It is absent from the hub itself. A constant symbol everywhere has no effect. Alphabet enlargements and common renamings have no effect either. Use the same height normalization, word limit, powers and column scores as for the original tests. Denote the resulting matrix volume by $V_t$. We use total volume, before dividing by the number of rows.

Here are the rules.

1. The full integral or trivially valued volume rules of [AP-006.14c](../intrinsic-comparison/volumes-of-linear-systems.md) hold. In particular there are lattices for the tagged inputs and their rational systems with witnesses. Using one fixed symbol embeds the old lattice isometrically.
2. On disjoint word supports the product of column labels uses the original direct sum of readings, the **ordered pair** of symbols at $t\nu$ and the sum of shifts. For column tests of ranks $r,s$,
$$
            V_t(B\otimes C)=s V_t(B)+r V_t(C).                       \tag{1}
$$
This is an identity of matrix images. One can in particular take one factor untagged.
3. For $X_i=0$ and all $j_i$ distinct, the answer for a full-row-rank rational matrix $B$ of rank $m$ is
$$
 \boxed{\quad
   V_t(B;\beta)=
         \max_{a\in P_B}\left(
             a\cdot\beta-b_\lambda(a)-t\sum_i a_i\log a_i
                           \right).\quad}                           \tag{2}
$$
Here $P_B$ is the column basis polytope, $b_\lambda(a)$ the minimum mean $\lambda(\det B_J)$ among distributions on bases of mean indicator $a$, and $0\log 0=0$.

We justify the rules including the use of signed weights at every prime.

## 2. Volume rules and changes of presentation

At fixed horizontal word size and any $h>t$, a sector already distinguished both at the origin and at the hub can be read also at $t\nu$ at zero cost. This follows by copying on the segment. This includes the block label of a block sum and the choice of diagonal entry on an identity. The width of the whole configuration is unchanged by the extra site. Thus the block argument gives addition in the hub and word limits, and the identity rule is unchanged. For example, on a diagonal the symbol is a function of the diagonal entry, so it can simply be inserted or erased.

For arbitrary lists the price increase before row normalization is between zero and $t\log k$ for $k$ distinct symbols. At frequency vector $\theta$ of the symbols on a count projection, the upper bound improves to $t H_{\rm Sh}(\theta)$ per slot. Indeed a wire from zero to $t\nu$ suffices, and one needs only the list of possible symbol sequences. These bounds apply to every local price. In particular the hub limit exists by the same transport and pivot argument as without the symbols. The row rule, including the determinant term, follows by the same row count proof as in [13b §2](prime-modifications-of-the-weighted-determinant-line.md#2-retaining-local-samples). The added bound is fixed as $h\to\infty$.

The original column operations act only on the cloud and are allowed between columns with the same reading and the same symbol. The new leg need not be changed. The leading coefficient argument for triangular matrices acts on the hub and the cloud tag at zero. Thus both arguments of [2b §2](complementary-volumes-of-wire-presentations.md#2-finite-operations-and-limits) work with the same integral maps, as does the scalar shift rule.

For the vanishing conditions of 14c, first take a single row with one standard column at shift zero and additional integral columns at shifts tending to $-\infty$. At bounded fixed shifts for the extra columns the value without symbols is bounded above along the limits. In a count trial with total extra fraction $\eta$, decreasing all their shifts by $M$ costs $M\eta$. Inserting the symbols costs at most
$$
                     t(H_{\rm bin}(\eta)+\eta\log k).
$$
Hence in the limit of large $M$ only $\eta$ tending to zero matters, and the symbol cost tends to zero. This argument also applies to mixtures of trials by entropy concavity. Use the original vanishing for the untagged value. For a diagonal in several rows first replace each additional column by separate standard columns in its nonzero rows, with its label, symbol and shift. The original is recovered by integral column combination. The enlarged matrix is a block sum of the preceding one-row tests. Common translation handles a large positive shift on the diagonal instead. This proves both vanishing assertions. The same argument uses rational column combinations in the geometric case.

At a prime one can take the joint limit law of these tests as for the original volumes, adjoining all finitely many tagged tests needed at once. The bounds by the untagged value plus the fixed symbol cost give tightness, and the same-shift Lipschitz bounds allow countable nets. The marginal on the old tests is unchanged. Identities at the finite stages or with vanishing errors pass to the joint law. Any subsequent average is taken after applying the lattice arguments.

The product of two lists before taking limits uses the ordinary tensor product with all new symbols paired. Its cloud tags may be filled out to a common list of levels at vanishing cost. The two independent Gauss scores add by the product rule, equivalently by using disjoint variables before combining the tags. Subtract the hub costs and take the limits to obtain (1). For a list with no physical input on one factor we can also supply unused word wires as usual.

Here are details on varying the word presentation, since counting $t$ as part of the small cloud would give an incorrect error.

* In the switch of [11j §2](reversing-coset-flags-by-group-multiplication.md#2-two-estimates-with-no-factor-of-the-alphabet-size) put the **same** vertical symbol on the old column, its replacement and the two columns of the auxiliary one-row switch. The switch itself therefore has the untagged value. On the block sum supply the sector name at $t\nu$ from zero and the hub, as above. The two columns merged by the shear have identical symbols. The leading block bound and the reverse switch thus have the old error depending only on the small cloud. In 11j §5, along the two outward half-lines the fixed tag costs at most $t\log k$ before row normalization. The same convex growth bound follows since a fixed additive cost does not affect the slope at infinity. In the comparison across the interval, every single-label switch just treated keeps the vertical symbol.
* The class sector in [11k §2](arbitrary-recodings-by-permutations-of-positions.md#2-passing-to-the-classes-and-centering) is also common to zero and the hub. Hence the class sum still has the same width and error. The changes of basis and lifting to the symmetric group do not operate on the new symbol. Thus 11k §§3–4 still remove each common raise on separate words. This gives a consistent signed construction for every finite list, with no requirement to fit an unbounded family of scores inside a fixed raise.
* The same switch proves the vertical change of [22g §2](raising-the-endpoints-of-arbitrary-word-frames.md#2-a-vertical-change-of-presentation-in-any-rank) on physical words with the new symbol kept fixed. In [22h §§1–3](conditional-entropy-and-a-single-word-class.md#1-changing-readings) the recoding maps preserve the column and hence the symbol, and unused wires remain independent factors. Thus one can use the single classes of 22l. In particular with distinct symbols the increase of $-V_t^\star(a)/m$ over the untagged value is exactly the count increase there, at the geometric price or in local expectation. This uses the compact optimization at relative interior means of 22h §4. In that proof the basis lower bounds are unchanged, the bound at zero increases by at most $t\log k$ per row, and block labels are free at $t\nu$.

These facts justify using the scalar rules for the tagged inputs and the isometric embedding with a fixed symbol. The vertical symbol has been retained throughout. Sending the column to this site can have strictly positive cost.

## 3. Constant physical inputs

For (2) ignore unused word wires. At the hub height $h>t$, project power $N$ to column proportions $d$ with $Nd$ integral. The column sequence is at zero and at $t\nu$. As in [22l (6)](a-column-copy-between-the-words-and-the-row.md#3-recovering-the-line-at-large-heights), the price per slot equals
$$
                 t I_N + \Pi_{h-t}(B[N,d])/N ,
$$
where $N I_N$ is the log number of column sequences and $B[N,d]$ is the restricted column matrix. The lower estimate is the slot-permutation tap, so there is equality even at the valued prices.

Here is the passage through the two limits. Put
$$
 G_w(\beta)=\Pi_w^*(B;\beta)-w\log m,\qquad
             U_w(d)=\inf_\beta(G_w(\beta)-d\cdot\beta)
$$
for the untagged two-site test at height $w$. The count formula gives the tagged value at $h$, subtracting $h\log m$, as
$$
          \sup_d\left(d\cdot\beta+U_{h-t}(d)
                            +t(H_{\rm Sh}(d)-\log m)\right).
$$
Indeed $I_N\le H_{\rm Sh}(d)$ and along multiples $I_N\to H_{\rm Sh}(d)$. The limiting fixed-count formula of 22h §4 gives $U_{h-t}$ at rational $d$, and the opposite inequality follows by taking all count trials. For the supremum one may start on the simplex of nonzero columns. The infimum $U_w$ is finite there by the individual nonzero columns and convex mixing, and concavity allows approximation toward any boundary point through rational interior points.

The functions $U_w$ are upper semicontinuous and decrease with $w$ by hub transport. Hence the supremum on this compact simplex commutes with the decreasing limit, by nested superlevel sets. Interchange of the two infima in $w,\beta$ gives the limiting $U_w$. It is $-b_\lambda(a)/m$ on $d=a/m$ for $a\in P_B$, and $-\infty$ elsewhere, by the zero-reading basis rule used in 22l. Multiply by $m$ and use $m(H_{\rm Sh}(a/m)-\log m)=-\sum_i a_i\log a_i$. This proves (2).

In particular for a row of ones and distinct symbols the volume is $t\log\sum_i\exp(\beta_i/t)$. For lattices $E_1,E_2$ of two distinct symbols the relative height $\zeta$ is given by
$$
   \mathbf E(\zeta-u)_+=t\log(1+e^{-u/t}),\qquad
                  \Pr(\zeta>u)=\frac{1}{1+e^{u/t}} .
$$
Thus the second moment is finite, and the same is true of a single tagged word input against an untagged origin by the triangle inequality and the one-symbol isometry.

## 4. A one-sided bound through equations

Write $V$ for total volume in the lattices just constructed. For any one fixed label $Y$ of zero shift on disjoint positions, substituting $X\mapsto X\otimes Y$ on the generators is isometric, preserves volume and commutes with the equations on the original positions. Indeed (1) with a single column of coefficient one gives equality on all original matrix volumes. Apply the difference formula of [14c §3](../intrinsic-comparison/volumes-of-linear-systems.md#3-equations-and-witnesses), also to joins and shifted joins. This proves the assertion, including well-definedness in the metric quotient. Denote the substitution on a relation $A$ by $\alpha_Y A$. It preserves joins, meets and shifts. We use distinct symbol coordinates for the two factors, paired as in (1).

Suppose $A$ has arity $r$, and take a full-row-rank matrix $B$ of rank $m$ on the other support with inputs $Y_i[\beta_i]$. Then
$$
 \boxed{\quad
   V\left(\sum_i(B_i\otimes I_r)(\alpha_{Y_i}A)[\beta_i]\right)
                \le m V(A)+r V_t(B;Y,\beta).\quad}                  \tag{3}
$$
This includes untagged $A$. Equality holds for every unconstrained image $A$ by (1).

To prove the bound, present $A=Q(L\cap\ker R)$ with $L$ a direct sum of shifted inputs, and $R,Q$ together of full row rank. Starting with the list of all pairs, the left side processes the equations $R$ separately in each $i$ and then takes the $B$ image. Enlarging the result by imposing just the **combined** equations $B\otimes R$ before the output $B\otimes Q$ gives an upper bound. Permute the rows and use (1) for the stacked matrix and the equation rows. The difference is
$$
       m\big(V((R,Q)L)-V(RL)\big)+r V_t(B;Y,\beta).
$$
This proves (3). Continuity extends it to metric limits in the original lattice.

## 5. A four-symbol obstruction

Let $E_1,E_2$ be as in §3. Use a second pair $F_1,F_2$ on a disjoint symbol coordinate at the same height. Thus the four paired symbols $E_{ij}$ are all different. Take
$$
            A=E_1\cap E_2,\qquad
            A_j=E_{1j}\cap E_{2j}.
$$
We have $V(A)=-t\log2$ by modularity. For the other factor take the row of ones on $F_1,F_2$. The right side of (3) is zero.

In fact the two equations giving $A_1,A_2$ are differences in each pair. With coordinates ordered by pairs, use the three rows
$$
          \begin{pmatrix}
              1&-1&0&0\\
              0&0&1&-1\\
              1&0&1&0
          \end{pmatrix}
$$
where the last row sums the two outputs. Every maximal minor is a unit up to sign. By (2) the volume of the three rows is $3t\log(4/3)$, with maximum at uniform multiplicities $3/4$. The two equation rows have volume $2t\log2$. Consequently
$$
              V(A_1+A_2)=t\log(16/27)<0.                            \tag{4}
$$
This is incompatible with a product having (1) on relations and commuting with equations and images in both factors. In particular a pairwise logistic law cannot justify treating a vertical symbol as an independent scalar perturbation.

**Scope.** These are paper proofs. The obstruction uses **two** independent symbol coordinates at the same positive height. It does not concern the interchange of untagged integral relations in [17f](interchange-from-integral-products-alone.md), nor does it decide equality in (3) when only the second support has vertical symbols.
