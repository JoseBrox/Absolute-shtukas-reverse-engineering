# One Witt relation and the largest perfectoid subfield

**AP-007.19e.** Let $K$ be any complete rank-one nonarchimedean field of mixed characteristic $(0,p)$, with $v(p)=1$. Set
$$
          S=\varprojlim_{z\mapsto z^p}\mathcal O_K/p,\qquad
          F=\operatorname{Frac}S,\qquad
          \theta:W(S)\longrightarrow\mathcal O_K .
$$
Here $\theta$ sends a Teichmüller representative $[z]$ to $z^\sharp$. In the graph geometry these are the ring, field and map of [AP-007.19d §§2–3](witt-operations-and-the-tilt-of-the-coefficient-field.md#2-the-first-window). The full first graph window determines $S$ and $F$ even before deciding which individual graphs lift. Evaluating $\theta$ uses the compatible higher graph operations; testing its kernel is not a one-window calculation.

**Theorem.** The following conditions are equivalent.

1. There is a nonzero element of $\ker\theta$.
2. There are $\rho\in S$ of value one and a unit $U\in W(S)$ such that $p=\rho^\sharp\theta(U)$.
3. $K$ contains a perfectoid subfield, with the induced valuation.

In this case $\ker\theta=([\rho]-pU^{-1})$ and
$$
              K_0=\operatorname{Frac}(\theta(W(S)))
                  \quad\text{is the largest perfectoid subfield of }K .
$$
Its valuation ring is $\theta(W(S))$ and its tilt is canonically $F$. Thus either $\theta$ is injective or a single relation with unit coefficient of $p$ suffices for the whole kernel. This is a criterion for the presence of a perfectoid subfield, without assuming $K$ itself perfectoid.

We give a proof of the implication from an arbitrary relation. It uses a rescaling of power series over a perfect valuation ring, followed by descent with ordinary Hensel approximation and a characteristic-$p$ trace. No factorization theorem for Witt series is required.

## 1. Preliminaries

We use the usual $p$-typical Witt polynomials and elementary complete valued field facts, including the algebraic closedness of the completion of an algebraically closed rank-one valued field. For clarity, $S$ is a perfect valuation ring. The valuation of $z\ne0$ equals $p^n$ times the truncated value of its $n$th coordinate once this coordinate is nonzero. We use $v$ also for this valuation. The compatible sequence of sharps of the successive tails determines $z$. In ordinary field notation $z^\sharp=\lim_n\tilde z_n^{p^n}$ for any integral lifts of the residues. The binomial precision estimate
$$
     v(a^p-b^p)\ge\min(pv(a-b),1+v(a-b))\qquad (a,b\text{ integral})
$$
gives the limit, and the Witt ghost identities give $\theta$ as in 19d. Its reduction modulo $p$ uses only the first Witt coordinate. Dividing the sharps of two sequences tail by tail when their valuations allow it proves the valuation-ring assertion. Completeness follows by stabilizing each residue coordinate. All these operations commute with isometric field inclusions. The valuation on $F$ can be trivial.

A perfectoid field here is a complete nondiscretely valued field of mixed characteristic with Frobenius onto modulo $p$. For such a field the map $\theta$ is onto, by successively lifting residues and dividing by $p$. Its tilt has an element of value one. Indeed choose a value $0<c<1$, take residues of values $c$ and $1-c$, and extend each to a compatible Frobenius sequence. Their product in the tilt has value one.

## 2. A relation with a unit coefficient

More generally take a complete perfect valued subfield $L\subseteq F$, put $A=\mathcal O_L$ and suppose
$$
          p=\rho^\sharp\theta(U),\qquad \rho\in A,\ v(\rho)=1,\quad
                       U\in W(A)^\times .
$$
Write $B=\theta(W(A))$. We show $B$ is a complete valuation ring with perfectoid fraction field.

If the image of $w=[a]+p w'$ has value at least one, then $v(a)\ge1$. With $\xi=[\rho]-pU^{-1}$ we get
$$
                  w=\xi[a/\rho]+p\big(w'+U^{-1}[a/\rho]\big).
$$
Thus $B\cap p\mathcal O_K=pB$, and for $w$ in the kernel the new parenthesis is in the kernel as well. Iterating and taking a $p$-adic limit proves that $\xi$ generates the kernel on $W(A)$. The same saturation gives $B\cap p^n\mathcal O_K=p^n B$. The image is complete: for a Cauchy sequence take a subsequence with successive differences in $p^n B$ and sum lifts of those differences in $p^n W(A)$.

Every element of $B$ of value zero is a unit there since its Witt lift has invertible first coordinate. A nonzero element of $B$ can be divided by powers of $p$ until it has value in $[0,1)$. Write the result as $a^\sharp+p b$. Then $v(a)<1$ and
$$
                  p/a^\sharp=(\rho/a)^\sharp\theta(U)\in B
$$
has positive value. Consequently $a^\sharp+p b$ is $a^\sharp$ times a unit of $B$. As $p$ itself has this form of factorization, every nonzero element is a sharp times a unit. Division of sharps in value order is available in $A$, which proves that $B$ is a valuation ring. The value group is that of $L$, nondiscrete by perfection and $v(\rho)=1$. Completeness passes from $B$ to its fraction field, because the tails of a Cauchy sequence are bounded and multiplication by a fixed power of $p$ brings a bounded tail into $B$. Frobenius on $B/pB$ is onto by saturation and perfection of $A$. This proves the assertion.

If condition 3 of the theorem holds, apply §1 to a perfectoid subfield of $K$. Its element $\rho$ of tilt value one and a Witt lift of the unit $p/\rho^\sharp$ give condition 2 by functoriality. Conversely §2 with $L=F$ gives condition 3 from 2, as well as 1. In this case every perfectoid subfield has valuation ring in $B$ by its own surjectivity of $\theta$. Thus $\operatorname{Frac}B$ is the largest one. Its tilt is $F$ since all the sharps of all tails of elements of $S$ already lie in $B$. It remains to derive condition 3 from 1.

## 3. Producing the unit coefficient over an algebraically closed tilt

We work for the moment with any mixed-characteristic field as above and a complete algebraically closed nontrivially valued subfield $L$ of its tilt. Put $A=\mathcal O_L$. Suppose
$$
          0\ne \sum_{i\ge0}p^i[x_i]\in W(A),\qquad
                         \sum_{i\ge0}p^i x_i^\sharp=0.                \tag{1}
$$
In the application $v(L^\times)$ contains one. In fact the minimum of $i+v(x_i)$ is attained at least twice, so $v(L^\times)$ contains a nonzero integer and is divisible. Choose $\rho\in A$ with $v(\rho)=1$. We will construct $U$ as in §2 **over $A$**.

Use $[\rho]$-adically restricted power series over $W(A)$, meaning that the coefficients tend to zero in the $[\rho]$-adic topology. We record two elementary details.

* $W(A)$ is complete and separated in this topology. In the expansion $\sum p^i[a_i]$, divisibility by $[\rho]^n$ means $v(a_i)\ge n$ for all $i$. Modulo $p^m$ the same criterion uses the first $m$ entries. Each truncated ring is complete in the indicated topology by completeness of $A$ and continuity of the finite Witt operations, including the inverse Frobenius powers used in these coordinates. Passing to compatible limits in $m$ proves the assertion. More generally the same divisibility criterion applies to any nonzero $[\lambda]$.
* If $C_i\to0$ in this topology and $C_i=[c_i]+pD_i$, then $[c_i]\to0$ and $D_i\to0$, directly by that criterion. The map $\theta$ is continuous for this topology since $v(\rho^\sharp)=1$. Restricted series therefore evaluate after $\theta$ at every integral argument. Integral translations of their variable are allowed.

Let $\beta\in L$ have value $\min_i(i+v(x_i))$. The restricted series
$$
                  H_0(Y)=\sum_{i\ge0}[x_i\rho^i/\beta]Y^i
$$
has integral coefficients and vanishes after $\theta$ at $y_0=p/\rho^\sharp$. The largest index $d$ whose coefficient modulo $p$ has value zero is finite and at least one. Choose a fixed $\lambda\in A$ of value $\delta=1/(2d)$.

Inductively we have an integral $y_j$, a restricted series $H_j$ vanishing there after $\theta$, and a linear polynomial
$$
        \Lambda_j(Y)=[\rho]\big(U_j+[\lambda]^jY\big),\qquad
                   \theta(\Lambda_j)(y_j)=p,\qquad U_0=0 .
$$
Here $\theta$ on a polynomial or series acts on the coefficients. The largest unit index $e$ of $H_j\bmod p$ is between $1$ and $d$. We give the step in detail.

**Finding a center.** Reduce the coefficients modulo $p$ to $A$, and truncate after an index large enough that omitted coefficients have value at least one, in particular retaining the unit at $e$. This polynomial over $L$ has Gauss norm one and exactly $e$ roots in the closed unit ball counted with multiplicity. Indeed factor it into a unit scalar, monic factors $Y-b$ for integral roots, and factors $1-Y/b$ for the other roots. The latter reduce to one over the residue field, and reduction has degree $e$. Apply $a\mapsto a^\sharp\bmod p$ on $A$, a ring homomorphism, and evaluate at $y_j\bmod p$. The product vanishes there. The outer factors and scalar give units. Thus one of the integral roots $b_j$ satisfies
$$
                      v(y_j-b_j^\sharp)\ge 1/e .
$$
This conclusion uses only the product modulo $p$, without requiring that taking sharps preserve sums in characteristic zero.

**Rescaling and restoring integral coefficients.** Put
$$
 \begin{split}
        y_{j+1}&=(y_j-b_j^\sharp)/\lambda^\sharp,\\
        U_{j+1}&=U_j+[\lambda]^j[b_j],\\
        H_j([b_j]+[\lambda]Y)&=\sum_i C_iY^i,\qquad C_i=[c_i]+pD_i .
 \end{split}
$$
The new argument is integral and $\Lambda_{j+1}(Y)=\Lambda_j([b_j]+[\lambda]Y)$. In the reduction to $A$, translating by $b_j$ keeps the unit coefficient at index $e$ and every higher coefficient has positive value. Consequently
$$
         v(c_e)=e\delta,\qquad v(c_i)>e\delta\quad(i>e).
$$
Choose $\mu\in A$ with $v(\mu)=\min_i v(c_i)\le e\delta\le1/2$. Define
$$
      H_{j+1}(Y)=
       \frac{\sum_i[c_i]Y^i+\Lambda_{j+1}(Y)\sum_iD_iY^i}{[\mu]} .
$$
This is an integral restricted series. The second summand in the numerator is divisible by $[\rho]$, so after division it still has positive coefficient values modulo $p$. The first summand supplies a unit at some index at most $e$. Vanishing at $y_{j+1}$ after $\theta$ is exact since $\Lambda_{j+1}$ there evaluates to $p$. Having zero as the largest unit index is impossible for a series vanishing at an integral argument. This verifies all inductive conditions. In particular we replaced the error terms divisible by $p$ **before** dividing by $[\mu]$. Divisibility of the first Witt coordinate alone would not have justified the division.

Now $U_j$ converges $[\rho]$-adically to a Witt vector $U$. Since $v((\lambda^\sharp)^j y_j)\ge j\delta$, the identities for $\Lambda_j$ give
$$
                          p=\rho^\sharp\theta(U).
$$
Its value shows $U$ is a unit. This completes the construction over $A$.

## 4. A Galois approximation in the tilt

Return to $K$ under condition 1. Its tilt $F$ has nontrivial value group by the minimum argument for (1), hence the group is dense since $F$ is perfect. Let $C$ be the completed algebraic closure of $K$. Write $\Gamma=\operatorname{Gal}(\overline K/K)$, acting isometrically on $C$ and $C^\flat$.

We recall briefly why $C^\flat$ is algebraically closed here. For a monic polynomial with integral coefficients in $C^\flat$ take the $p^m$th roots of its coefficients, apply the map to $\mathcal O_C/p$, lift the resulting monic polynomial to $\mathcal O_C$ and take a root in $\mathcal O_C$. Lift its residue back to $\mathcal O_{C^\flat}$ using surjectivity of Frobenius on $\mathcal O_C/p$. The polynomial with rooted coefficients has valuation at least one at this argument. Raising to $p^m$ gives approximate roots of the original polynomial of arbitrarily high accuracy. In a finite splitting field, one root must be approached along a subsequence by the product formula for the linear factors. Completeness gives a root in $C^\flat$. Scaling the variable handles arbitrary monic polynomials.

Thus $C^\flat$ contains an algebraic closure $\overline F$ of $F$. Put $L=\widehat{\overline F}$ there. We claim the restrictions of $\Gamma$ to $\overline F$ are dense in its absolute Galois group over $F$. It suffices by Galois theory to show that a fixed $b\in\overline F$ belongs to $F$. Scale to make $b$ integral, and take a polynomial $P=\sum a_i T^i$ over $\mathcal O_F$ with $P(b)=0$, $P'(b)\ne0$, possible by perfection. Put $D=v(P'(b))$. For each $m$ set
$$
       z_m=(b^{1/p^m})^\sharp,\qquad
       P_m(T)=\sum_i(a_i^{1/p^m})^\sharp T^i\in\mathcal O_K[T].
$$
Then $z_m$ is fixed by $\Gamma$. The homomorphism modulo $p$ gives $v(P_m(z_m))\ge1$ and $v(P_m'(z_m))=D/p^m$ once the latter is less than one. For $D/p^m<1/2$, Hensel's lemma gives a root $c_m$ of $P_m$ within valuation distance at least $1-D/p^m$ of $z_m$, unique in the ball $v(c_m-z_m)>D/p^m$. It is algebraic over $K$ and fixed by $\Gamma$, so lies in $K$. For every fixed $r$, $c_m^{p^{m-r}}$ tends to $z_r$ by the binomial estimate of §1. Thus every $z_r$ lies in $K$, and their compatible residues put $b$ in $F$. This proves the claim without any assertion about the full fixed field of $C$.

It follows that for $b\in\mathcal O_L$ with $v(\sigma b-b)\ge1$ for every $\sigma\in\Gamma$, and any $\epsilon>0$, there is $a\in\mathcal O_F$ with
$$
                            v(a-b)\ge1-\epsilon                       \tag{2}
$$
where it suffices to take $\epsilon<1$. Indeed choose $b'\in\overline F$ with $v(b-b')>1$. Every conjugate of $b'$ over $F$ is within valuation at least one of $b'$, by the density just proved. The conjugations are isometric since the valuation on a complete rank-one field extends uniquely to its algebraic closure. In $F(b')$ choose an element of trace one and take a sufficiently high $p$-power root of it. The field is perfect, so this gives an element $h$ there of trace one and value at least $-\epsilon$. Then $a=\operatorname{Tr}_{F(b')/F}(hb')$ works by subtracting $b'$ times the trace of $h$.

## 5. Descent of a perfectoid subfield

Include the original relation in $W(\mathcal O_L)$ and evaluate in $C$. Its image still vanishes. By §§2–3,
$$
          \widetilde B=\theta_C(W(\mathcal O_L))
$$
is the valuation ring of a complete perfectoid subfield $\widetilde K$ of $C$. Let $M=\widetilde K\cap K$. This is a closed subfield, and it contains $a^\sharp$ for every $a\in S$. Thus its value group is nondiscrete.

For $c\in\mathcal O_M$ choose $b\in\mathcal O_L$ with $v(c-b^\sharp)\ge1$ by the description of $\widetilde B$. As $c$ is fixed by $\Gamma$, the equality of the residues of $b^\sharp$ and $(\sigma b)^\sharp$ implies $v(b-\sigma b)\ge1$ in the tilt. Apply (2), for example with $\epsilon=1/8$, and use the homomorphism modulo $p$ again. We get $a\in S$ with
$$
                             v(c-a^\sharp)\ge7/8 .
$$
Choose $d\in S$ with $1/3<v(d)<1/2$. Apply the same approximation to $(c-a^\sharp)/d^\sharp\in\mathcal O_M$. It gives $a'\in S$ with
$$
                    v(c-a^\sharp-(da')^\sharp)>1 .
$$
Each sharp has a $p$th root in $\mathcal O_M$ by perfection of $F$. Thus $c$ is a $p$th power modulo $p$ in that ring. This proves $M$ perfectoid, establishing condition 3 and completing the proof.

## 6. The alternative can occur with nontrivial tilt

For example give $\mathbf Q_p(T^{1/p^\infty})$ the Gauss valuation with $v(T)=\alpha>0$ irrational, and complete to $K$. Its value group is $\mathbf Z+\alpha\mathbf Z[1/p]$, unchanged by completion. The compatible roots of $T$ give a nonzero element of positive tilt value. But every tilt value is divisible by all powers of $p$ in the value group of $K$, using the successive tails. Such values lie in $\alpha\mathbf Z[1/p]$, which contains no nonzero integer. The minimum argument in (1) shows directly that $\theta$ is injective. This also illustrates why a nontrivial tilt or nondiscreteness alone cannot replace the relation in the theorem.

For the integral graph application, the relation is an equality through every precision via [AP-007.19d (3)](witt-operations-and-the-tilt-of-the-coefficient-field.md#2-the-first-window). It is not enough for one nonzero finite Witt vector to vanish in a single finite graph ring.

## Relation to standard tilting and the prior criterion

For standard perfectoid tilting see [Scholze, *Perfectoid Spaces*, §3](https://doi.org/10.1007/s10240-012-0042-x); for the primitive degree-one correspondence see [Kedlaya and Liu, *Relative p-adic Hodge theory: Foundations*, Theorem 3.5.3](https://arxiv.org/abs/1301.0792). The distinctive implication proved here is from an arbitrary actual nonzero Fontaine-kernel relation to existence of a perfectoid subfield. Shahoseini and Kedlaya's [first version, Theorems 1.5 and 2.5](https://arxiv.org/pdf/2210.08567v1), considers the same maximal-subfield and full-tilt question with a criterion in terms of a nontrivial tilt. That paper [was withdrawn because of an error in the proof of Theorem 1.5](https://arxiv.org/abs/2210.08567); we do not use that assertion or claim priority for the maximality argument once a perfectoid subfield exists. The example in §6 separates the two hypotheses for general rank-one fields; it is not a counterexample restricted to subfields of $\mathbf C_p$.
