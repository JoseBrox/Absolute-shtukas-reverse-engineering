# Attaching an arbitrary tensor to the row space

Persistent. [Original proof and provenance](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ec20db2cce0efa5a818369ef36e30d517f9a3d8b/research/foundations-rebuild/attaching-a-tensor-to-the-row-space.md).

**AP-007.24p.** There is an exact composition law at the high end of a marked system. Feed its row vector into an arbitrary fixed tensor, keeping the word at the hub. The entire change of price can be measured by feeding that tensor an ordinary wire instead. This holds separately at the geometric price and at each prime, including the optimization in the column shifts. The auxiliary sites may lie on **either** side of the hub.

The key point in the proof is a change of presentation in the presence of the extra sites. A flag distinguishing two sectors can now have positive limiting cost. We recover that cost by adding redundant equations and using a large common label with a few extra entries.

## 1. The law

Use the original word tests of [11a §1](separating-opposite-readings-of-the-same-word.md#1-the-test), with the hub limit first as in [11b](the-hub-and-word-limits-commute.md). Write $e$ for the unit vector toward the hub, $H=he$ for its position and $D_n$ for the word dimension. Use a rational full-row-rank matrix $B$ of $m>0$ rows. Include the usual centering and any shifts on the input columns. We use the geometric price or an individual local price at scalar value $-v_p$ in the [Gauss extension](simultaneous-comparison-at-fixed-polynomial-multiplicities.md#2-generic-maximization-and-the-gauss-extension), denoted by $\Pi$. Write $\lambda=0$ or $v_p$. Use total volume $V(B)$, so for the original test $T$,
$$
               \lim_{n}\lim_{h\to\infty}
              \big(\Pi(T)-h\log(mD_n)\big)=V(B)/m .
$$
The word limit here and below uses the given ultrafilter. One may take any joint limiting sample as in [13b §2](prime-modifications-of-the-weighted-determinant-line.md#2-retaining-local-samples), adjoining the extra tests. In taking a joint law, retain the already high-separation value $c(A)(\Pi)$ as a coordinate, in addition to the tests at finite separation; no interchange of these limits is assumed. The identities hold before expectation.

Take a finite set $Z$ of offsets containing $0$, and tensors $A_1,\ldots,A_m$ on $Z$ in the same format, linearly independent over the coefficient field. Rational coefficients suffice. In $T$ replace the row basis vector $e_j$ at $H$ by the tensor $A_j$ on $H+Z$. Thus in column $i$ we use $\sum_j B_{ji}A_j$. Keep the word at $H$ and all the original marked input data. Denote the result by $T^A$. Define the number
$$
      c(A)=\lim_{s\to\infty}
      \left(\Pi\left(\sum_{j=1}^m e_j(-se)\otimes A_j\right)
                                                        -s\log m\right). \tag{1}
$$
Here $e_j(-se)$ means the basis vector at site $-se$. All sites of $A$ stay at their offsets. This limit exists by transport of the incoming index. It is finite by moving all outputs to zero, where the full-column-rank two-site matrix has excess bounded independently of $s$.

**Theorem.** For every such $A$,
$$
        \boxed{\quad\lim_{n}\lim_{h\to\infty}
             \big(\Pi(T^A)-h\log(mD_n)\big)
                   = V(B)/m+c(A).\quad}                               \tag{2}
$$
The same law holds on untagged wire systems of 11b, on the separate words and recodings there and through the common raises for signed readings. It also holds with the normalized volumes replaced by their **negative convex conjugates** at a relative interior mean of bases divided by $m$. In particular the change on powers at prescribed rational column multiplicities is still exactly (1).

The application to several simultaneous matrices with a common high end uses their product as a single matrix on separate words. The tensor $A$ can act jointly on **all** the row indices. No decomposition of $A$ into separate operators on those indices is required.

## 2. Three price calculations

Write $W$ for half perimeter and put
$$
 u=\tfrac12\int_{v\cdot e>0} h_Z(v)\,dv,\qquad
 b(x)=-x\log x-(1-x)\log(1-x).
$$
Here $h_Z$ is the support function, $dv$ is arc length on the unit circle and $b$ uses continuous endpoint values.

* The width of $H+Z$ together with the origin is $h+u+o_h(1)$ by integrating the support function. Adding a cloud of diameter $w$ containing zero changes this by $O(w)$. With the opposite hub at $-ke$ as well, the width is $h+k+u+o_{h+k}(1)+O(w)$.
* Suppose two terms of dimensions $rD_n,sD_n$ at the long separation have prices $h\log(rD_n)+a_1$ and $h\log(sD_n)+a_2$, with bounded $a_i$ as $h\to\infty$ at fixed format. The full direct sum has price, less $h\log((r+s)D_n)$,
$$
            x a_1+(1-x)a_2+u b(x)+o_h(1)+O(w),
               \qquad x=r/(r+s).                                    \tag{3}
$$
This is the expansion of the soft maximum at width $h+u+o(1)+O(w)$. At fixed $h$ one can also bound the effect of changing the width by the change times $\log 2$. If the two terms are distinguished just at the cloud and the hub, the same expression **without** $u b(x)$ and the errors is a lower bound when both zero and $H$ distinguish them. Use the partial flag inequality of [22o §4](duality-on-one-factor-suffices-for-interchange.md#4-entropy-at-the-two-widths) at weights $x,1-x$. It applies in the Gauss extension.
* For $P\in {\rm GL}_m(\mathbf Q)$ let $(AP)_i=\sum_j A_jP_{ji}$. Then
$$
                         c(AP)=c(A)-\lambda(\det P)/m.               \tag{4}
$$
This is the row rule at the distant site of (1). For detail, project powers to counts of the incoming symbols. A trial of proportions $d$ increases by at most $(s-s_0)H_{\rm Sh}(d)$ per slot between $s_0$ and $s$ by transport of the sequence. Hence near-optimal proportions tend to uniform as $s\to\infty$, since the leading term is $s\log m$. This holds also for mixtures by concavity, with mean absolute deviations tending to zero. A diagonal scaling changes each trial by exactly the weighted scalar correction. Apply the count formula of [22c §3](simultaneous-comparison-at-fixed-polynomial-multiplicities.md#3-fixed-multiplicities), then Smith reduction over the valuation ring, acting at the incoming site by $P^t$. The geometric case follows by invertibility.

At fixed $n$, the excess in (2) has a limit as $h\to\infty$. Indeed it is bounded above and below by the original excess up to a constant depending only on $A,Z$. Move the legs on $H+Z$ to $H$ at fixed cost and use the linear map with columns $A_j$ and a left inverse, clearing scalar denominators. Position convexity now gives convergence from above. This comparison is uniform in all shifts. A sharper upper bound is immediate. Make $T$ with hub at $(h-s)e$, contract its row with the incoming leg in (1) translated by $H$, and transport the word the remaining distance $s$. This proves the upper bound in (2) after $h\to\infty$ and $s\to\infty$, already at fixed $n$ relative to the original excess.

## 3. Contraction on wire presentations

Use first the wire inputs of [11b §2](the-hub-and-word-limits-commute.md#2-two-heights-on-wires). Each column has a word sent along wires with an allowed invertible change at the hub, integral with integral inverse at the chosen prime. At the opposite hub use the inverse transpose changes. The cloud diameter $w$ tends to zero. Write $l$ for the number of columns and $r=l-m$. By (4) and the ordinary row rule we may take $B$ to be the first $m$ rows of a unimodular matrix $P$. Indeed use a basis of the saturated integral lattice in the row space, absorb the row change into $A$, and use (4). Write $C$ for the last $r$ rows of $P^{-t}$. Denote the shifts by $\beta$ and use $-\beta$ on the opposite wires. Let $V^-(C)$ be the opposite total volume. We have
$$
                      V(B)=\sum_i\beta_i+V^-(C)                     \tag{5}
$$
by 11b. The empty complement is allowed.

Let $F$ be the left side of (2) on this wire test, taking a further convergent subnet if needed. Use two resources.

1. At the positive hub take $T^A$ in full direct sum with a plain wire of size $rD_n$ from zero to $H$. Distinguish the sectors on all sites including $H+Z$.
2. At $-ke$ take the full identity list on all $l$ opposite wires, with the opposite shifts in the same Gauss variables.

In the first sector contract matching cloud ends, checking agreement of the column tags and erasing them. Extra tags for these fixed lists cost $O(w)$ by synchronization in the cloud. The word changes cancel and the shifts cancel. The coefficient from the negative row $i$ to the positive sites is $\sum_j B_{ji}A_j$. In the second sector leave the whole opposite test and the plain positive wire. Apply $P^{-t}$ at the negative row. In the first sector only the first $m$ negative rows now occur, paired respectively with $A_j$. In the second keep just the last $r$ negative rows. This is a leading coefficient restriction. Give the first $m$ negative rows exponent one, and give the **first sector flag** at $H$ exponent minus one. The total exponent is zero on the two desired terms and one on the remaining terms. This uses no readability of $j$ in $A_j$.

The sectors of the output are distinguished everywhere, since the negative rows now distinguish them too. In the first there is a plain word wire of size $D_n$ between the two hubs times the tensor in (1) at $s=h+k$. In the second there is the negative test for $C$ times the plain positive wire. Take both heights to infinity and then the word limit. With $x=m/l$, subtract $(h+k)\log(lD_n)$ throughout. The input and output limits are respectively
$$
             xF+u b(x)-\sum_i\beta_i/l,\qquad
             x c(A)+u b(x)+V^-(C)/l .
$$
For the input use (3) and the ordinary opposite identity rule. For the output use (3) with length $h+k$. The second term has excess given by the negative $C$ test, since its two wires have the same size $rD_n$ at the two lengths. For $r=0$ omit the second sector altogether. By restriction the first displayed value dominates the second. Equation (5) proves (2) on wires.

## 4. A change of presentation with external sites

Work now on the common word registers for the closure argument in [11b §§4–5](the-hub-and-word-limits-commute.md#4-agreement-extends-from-wires-to-their-closure). We write $X$ for the ordinary $m$-row image of the physical matrix $B$ and $V(X)$ for its total volume. Let $F_X$ be the left side of (2) on **this presentation**. Let
$$
                  Y=S(L\cap\ker R)
$$
be any $m$-row presentation on shifted wires $L$, with $R$ of $r$ rows, $(R,S)$ together of full row rank. Use $V(R)$ for the equation volume on $L$. By adding dummy wire inputs, each with a separate equation setting it to zero and with zero output, we can increase $r$ arbitrarily without changing $Y$. Padding the physical words by independent unused wires changes neither $F_X$ nor $V(X)$, since the wire factors out even after applying $A$.

We prove
$$
             m F_X\ \ge\ m c(A)+V(Y)+V(X)-V(X\vee Y),               \tag{6}
$$
where $\vee$ denotes sum in the ordinary valuation lattice. Scale $A$ by a scalar to make its entries integral at the price in use. This affects both $F_X$ and $c(A)$ by the same amount.

For an integer $M>0$ take a shared label $E$ of size $M$ on $Z$. Use a larger tensor $E'$ there with the following entries.

* On the original coordinates keep $E$.
* Add separate coordinates at every site for the output format of $A$. At offset zero also give each extra term its own distinct marker $\alpha$. For each tuple of basis symbols at the sites of $Z\setminus\{0\}$, put one such term of coefficient one, with those symbols at the indicated sites and its marker at zero.

Denote the number of extra terms by $K_0$, independent of $M$. The two estimates we need are
$$
      c_E:=\Pi(E)=W(Z)\log M,\qquad
      0\le \Pi(E')-c_E\le W(Z)\log(1+K_0/M).                        \tag{7}
$$
Indeed $E'$ is made from a shared label of size $M+K_0$ by integral maps. The regular terms can be retained by projecting at zero. From the extra part, using the marker at zero and a row symbol $j$ at that site, we can produce $A_j$ **by a map at zero**. For tuple $\alpha$ send the input to the vector of entries of $A_j$ at this tuple, in the zero-site output coordinates. At the other sites the needed symbols are already present. This also covers $Z=\{0\}$.

Supply the following full direct sum over cloud, hub and external sites. Put $E'$ and $E$ at $H+Z$.

* The first sector is $T^A$ on $X$.
* The second is $E'$ times the **ordinary** image on the physical and wire input lists of the matrix
$$
                          \begin{pmatrix} B&S\\0&R\end{pmatrix}.     \tag{8}
$$

The ordinary volume of (8) is $V(R)+V(X\vee Y)$ by the [presentation formula](../intrinsic-comparison/volumes-of-linear-systems.md#3-equations-and-witnesses). Use the very same scores and variables on both occurrences of the physical columns. Work on one cloud, at cost $O(w)$ for fixed lists.

On the regular part of $E'$ retain the second sector unchanged. On the extra part, at the hub kill the $R$ rows and map the first $m$ rows by the marker rule to the outputs of $A$. Merge the two sectors' copies of each physical column with opposite signs in the cloud, identifying the corresponding output spaces of $A$ at all external sites. In detail the maps fold the two tags for the same column at each cloud site, with a sign at zero on just the first sector. At the hub use the same word space on both copies. On the extra part the two occurrences of the physical column cancel, including the scores. The regular part still contains the entire matrix (8). Thus the array has the following blocks, where each entry denotes the corresponding coefficient operation on the indicated marked inputs.
$$
\begin{array}{c|cc}
     & \text{physical}&\text{wires}\\ \hline
   A \text{ outputs} &0&AS\\
   E \text{ with first }m\text{ rows}& EB& ES\\
   E \text{ with last }r\text{ rows}&0&ER
\end{array}                                                          \tag{9}
$$
Here $EB$ for example means the ordinary $B$ block times $E$. The $A$ outputs and regular $E$ coordinates are disjoint at **every** site of $H+Z$. Delete just $ES$ by giving its hub row block exponent one and the physical columns exponent minus one. The zero block in (9) is essential for this restriction.

## 5. Recovering the flag cost

In (9) after deletion the two input lists are distinguished throughout the cloud and at $H$. On the wire list we have the full $(m+r)$-row matrix $(S,R)$ with the following family $A'$ on its row space. Use $A$ on the first $m$ rows and on the last $r$ rows use a row basis at offset zero times $E$. Use the disjoint formats of (9). For the incoming wire in (1) the two sectors are now distinguished at **all** sites. Hence, writing $a=m+r$,
$$
          a c(A')=m c(A)+r c_E+a u b(m/a).                          \tag{10}
$$
This uses (3) at separation $s$ with $D_n=1$. The row family $A'$ is linearly independent. Section 3 applies directly to it, giving normalized price $c(A')+(V(R)+V(Y))/a$ after the leading subtraction. The other input list in (9) gives $c_E+V(X)/m$.

Put $d=a+m$. Expand the original full direct sum with (3), and on the resulting two lists after (9) use the partial flag lower bound. Multiply by $d$ after subtracting $h\log(dD_n)$ and take the limits. We get
$$
 \begin{split}
      m F_X+V(R)+V(X\vee Y)+a\Pi(E')+d u b(m/d)\\
       {}\ge a c(A')+V(R)+V(Y)+m c_E+V(X).
 \end{split}                                                         \tag{11}
$$
In particular we never require the two ordinary row blocks with $E$ in (9) to be distinguishable away from the hub. Substitute (10) and send $M\to\infty$ using (7). The possible loss in (6) is now at most
$$
                         u\big[d b(m/d)-a b(m/a)\big].
$$
Increasing the dummy equation count sends this to zero. Indeed the derivative of $t b(m/t)$ is $\log(t/(t-m))$ for $t>m$, and the interval $[a,d]$ has fixed length $m$. All lists, marker alphabets and equation counts in the word limits were finite. This proves (6).

In the ordinary metric every physical input on these registers is a $d_1$ limit of wire presentations after padding, by 11b §§4–5. The same is true of $X$ by the column bound in the presentation formula. Thus take $Y$ with
$$
               0\le V(X\vee Y)-V(Y)\le d_1(X,Y)\longrightarrow0 .
$$
Equation (6) proves the lower half of (2). The approximation was in the **ordinary** metric only. No continuity of a decorated price on equivalence classes was assumed.

## 6. Original registers, counts and limitations

For clarity, we justify the register and limit passages.

**Deleting symbols.** The wire approximation uses odd register sizes prime to the current prime. Pass from $2^n$ to $q\in\{2^n-1,2^n-3\}$ as in [11b §3](the-hub-and-word-limits-commute.md#3-uniform-control-of-a-deleted-set). Use the same good words, of exceptional fraction $\rho=O(2^{-n})$ in each format, and keep the scores unchanged at first. The word at $H$ and at zero distinguishes the two sets. Extend the flag throughout the cloud at cost $O(w)$. For the upper bound supply the full direct sum including $H+Z$ and fold the external flags. For the lower bound use the partial flag inequality. Thus the difference from the average of the two centered excesses in the hub limit is bounded by $u b(\rho)+O(w)$. Each nonempty subset of size $j$ has excess after $h\log(mj)$ bounded by $O(\sqrt n)+O_A(1)$ as in 11b, since the fixed map and its left inverse give the additional constant of §2 on every subset. The two good arrays agree. The change of centering tends to zero, proving the assertion on the original words. One can carry out this argument on the joint limits of 11b with arbitrary sequences of samples at the fixed prime. For a fixed family of rational tensors the comparison errors are uniform in those samples. Under the fixed prime law the joint marginal of $c(A)(\Pi)$ and its defining finite-separation tests is unchanged by the word limit. This does not identify the retained coordinate by taking a new separation limit at arbitrary points of the support. This proves (2) also in the joint limiting law and in expectation.

**Signed inputs.** Apply (2) at each fixed nonnegative raise of [11d](two-sided-prime-volumes-and-the-ordered-estimate.md). It adds exactly the same number (1) at every raise. The ordinary limit therefore suffices. Separate words may be used from the outset. The change to $q$ and the wire closure apply to their product with the union of the small clouds.

**Counts.** Let $d$ now denote a relative interior mean of basis indicators divided by $m$. Take convex conjugates in the column shifts $\beta$, with pairing $d\cdot\beta$. At fixed format the excess for $T^A$ decreases in $h$, so taking the infimum over shifts after subtracting the pairing commutes with the hub limit. For each fixed $h,n$ and rational $d$, this infimum is the fixed count price of [22h (6)](conditional-entropy-and-a-single-word-class.md#4-a-single-transitive-coefficient-test-at-fixed-means), with the same centering and hub subtraction. Indeed concatenation of the projected powers uses the column tags at zero only. The multiplicity limit is first.

In the hub limit the ordinary function is affine along the orthogonal complement of the span of basis differences, with slope $d$ there. The function for $T^A$ has the identical property by convexity and its bounded difference from the ordinary one, uniformly on every such line by §2. On the span itself the ordinary pivot bounds and bound at zero give compact optimization at the relative interior mean, as in 22h §4. The bounded difference gives the same conclusion for $T^A$, enlarging the compact set by a fixed amount if necessary. The functions have the same unit Lipschitz bound in the supremum norm of shifts by the count formula. Finite nets therefore pass (2) through the infima, also in local law and expectation. At the final signed raise one can use the same compactness argument on the ordinary functions. Equivalently on the limiting table the identity of functions shifts each negative conjugate by $c(A)$ wherever finite.

## 7. The steep tests used for copying

The theorem also applies to the single classes and steep rays of [22h §§2–4](conditional-entropy-and-a-single-word-class.md#2-stability-of-the-actual-word-tests), with their full centerings. This includes extra column tags of diameter tending to zero around the cloud. Here are details, since the width of the **external** sites does not go to zero.

First take the full words in the lifted configuration as $X$, and the ordinary horizontal matrix as $Y$. In the proof of (6) use only dummy equations on separate unused inputs for $R$ and extend $S$ by zero there. Section 5 still works. Indeed the only use of §3 there was (2) for the matrix $(S,R)$ with the row family $A'$. That matrix is now an ordinary horizontal test with extra identity rows on unscored origin words, covered by §6. The cloud widths tend to zero in the specified order. Any subsequences needed can be taken simultaneously for the fixed lists. The ordinary volumes of $X,Y$ and $X\vee Y$ agree in the limits. To see the last equality start with both copies of the horizontal columns, which are duplicates, and raise the endpoints of just the first copy with the full recentering by [22g (4)](raising-the-endpoints-of-arbitrary-word-frames.md#2-a-vertical-change-of-presentation-in-any-rank). The tag costs vanish. Thus (6) gives precisely the missing lower bound, and the upper bound is still §2.

Next pass from the full lifted words to the indicated classes. The conditional coding proof of [22h §1](conditional-entropy-and-a-single-word-class.md#1-changing-readings) works directly with $A$. The word sequence is still at zero and the hub. On a projection with prescribed word distribution $\pi$, transport all external legs to $H$ and apply the left inverse there. The change costs at most a constant per slot uniform in $h,\pi$ by §2. Hence a near-optimal projection still has $(h-1)(\log D_n-H_{\rm Sh}(\pi))=O(1)$ for fixed format, by the ordinary estimate on the same projection. Equivalently compare that ordinary projection at height one and at $h$ using its word and row alphabet size. The codes use only the words at zero and $H$ and the readings and column tags in the cloud. No site of $A$ needs to decode a column. Independent unused wires in the uniform coupling factor out as before. Thus the same entropy bound applies in both directions. The changed-letter code of 22h (3)–(4) has entropy $o(n)$ and each positive-height endpoint costs $O(1/(nb))$ per log symbol for fixed maximum lift height $b$. Send $n$ to infinity and $b$ to zero in that order. The extra tags cost $O((b+n^{-1/2})\log l)$ per slot on a list of $l$ inputs, independently of $Z$. These estimates are uniform in shifts, so the count conclusion persists.

**Scope.** This is a paper proof. It applies to a fixed tensor on the row vector with a fixed set of offsets during the marked limits. The incoming flattening must have full rank. An operator allowed to read the column tag, the word or a growing amount of the input is outside (2). The identity alone gives no estimate on those couplings.
