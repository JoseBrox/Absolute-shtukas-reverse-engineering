## No characteristic-zero finite-type specialization of the arithmetic Tate packet

Assume RA84's construction of one Tate node \(E\) over \(R_{\rm conv}\), with its finite torsion sequence at every level
\[
 0\longrightarrow\mu_M\longrightarrow E[M]\longrightarrow(\mathbb Z/M)_R\longrightarrow0 .
\]
Then \(R_{\rm conv}\) has **no unital map to any field finitely generated over \(\mathbb Q\)**. In particular this rules out every abstract map to a number field and strengthens RA85's statement about the images of analytic evaluations. The same proof applies to \(R_{\rm form}\). [RA84–85](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c2d9113f4c5b1d16e7a3aa1c45f5f062a343c5fc/research/relative-addition-geometry/14-series-ring-and-relative-nygaard.md)

Indeed, suppose such a field \(K\) and a map exist. Choose a prime \(\ell\). Spread out the specialized elliptic curve over a nonempty normal integral scheme \(U\) of finite type over \(\mathbb Z[1/\ell]\) with function field \(K\). For any closed point \(x\) of \(U\) the residue field is finite. Arithmetic Frobenius at \(x\) in \(\pi_1(U)\) lifts to \(G_K\). For every \(h\) its action \(F\) on \(E[\ell^h]\) identifies with that on the geometric torsion of the fiber, by finite étaleness. The constant quotient of order \(\ell^h\) forces \(\ell^h\mid\#\operatorname{coker}(F-1)\). A finite endomorphism has kernels and cokernels of equal cardinality. Hence \(\ell^h\) divides \(\# E_x(\kappa(x))\) for every \(h\), a contradiction. This argument needs neither compatibility between the finite quotients nor independent extensions of their maps over \(U\). [Stacks Project, Prop. 58.11.3](https://stacks.math.columbia.edu/tag/0BQJ)

**Finite levels.** For a single \(M\), the elliptic quotient \(E'=E/\mu_M\) contains the constant subgroup \(E[M]/\mu_M\), and hence a \(K\)-point of exact order \(M\). Over \(\mathbb Q\), Mazur forces \(M\) to be one of \(1,\ldots,10,12\). All three of RA84's marked nonzero 2-torsion points are rational. For odd \(M\), the quotient isogeny preserves full rational 2-torsion, so \(E'(\mathbb Q)\) contains
\[
 \mathbb Z/2\ \oplus\ \mathbb Z/(2M).
\]
Mazur's rank-two possibilities have second invariant factor \(2n\) with \(1\le n\le4\), so the only possible odd \(M\) are 1 and 3. **Every marked odd coefficient prime \(\ell\ge5\) already fails at its first level over \(\mathbb Q\).** These are necessary conditions for a single truncated node. They do not assert existence of a truncated synchronized family at surviving levels. Over number fields of degree \(d\), Merel gives \(M\le B(d)\), uniformly even when the elliptic curve varies. [Mazur, Thm. 8 and III.5.1](https://www.numdam.org/article/PMIHES_1977__47__33_0.pdf) · [Merel, Corollary](https://perso.imj-prg.fr/wp-content/uploads/merel-pub/torsion.pdf)

## A fixed-fiber bound on global symmetric-power maps

Even if the individual Tate-node extensions are discarded, a global map of the proposed symmetric powers carries a strong rank obstruction. Let \(K\) be a number field, \(V_m=V_\ell E_m\) covariant Tate modules of any finite collection of elliptic curves, and
\[
 0\longrightarrow\mathbb Q_\ell(1)\longrightarrow H
 \longrightarrow\mathbb Q_\ell^2\longrightarrow0
\]
the common-bottom Kummer module with parameters \(t,u\in K^\times\) (using their squares gives the same rational ranks). Consider global \(G_K\)-equivariant maps
\[
 g:\ \bigoplus_m\operatorname{Sym}^k V_m(1)\longrightarrow
 T=\operatorname{Sym}^k H(1),\qquad k>0,
\]
where the displayed Tate twist acts after taking the symmetric power. For odd \(k\) every map is zero. For even \(k\), writing \(r\) for the multiplicative rank of \(t,u\) modulo roots of unity, one has
\[
 \operatorname{rank}g\ \le\
 \begin{cases}
  k/2+1 & r=0,\\
  1 & r=1,\\
  0 & r=2 .
 \end{cases}
\]
In particular at \(k=4\) the allowed ranks are at most \(3,1,0\) inside the proposed 15-dimensional target. No non-CM or pairwise nonisogeny assumption is needed.

At a common good place \(v\nmid\ell\) where \(t,u\) are units, every arithmetic Frobenius eigenvalue of the source has complex absolute value \(q_v^{k/2+1}\) by Hasse's theorem. The target has its \(G_K\)-stable descending filtration \(F^j\) by minimum number of bottom factors, with
\[
 \operatorname{gr}^j T\simeq \mathbb Q_\ell(j+1)^{\,k-j+1}.
\]
Thus the image is in \(F^{k/2}\) and meets \(F^{k/2+1}\) in zero when \(k\) is even. This follows by comparing Frobenius spectra in the quotient and subspace; for odd \(k\) there is no matching grade. The image embeds equivariantly in \(\operatorname{gr}^{k/2}T\) and therefore lies in the invariants under \(\ker\chi_\ell\). [Hasse's theorem and Frobenius polynomial](https://ritzenth.pages.math.cnrs.fr/web/cours/elliptic-curve-course.pdf)

For clarity, the translation rank on this kernel is precisely \(r\). Put \(t,u\) in one group of \(S\)-units. Its intersection with \(K^{\times\ell^n}\) is its own subgroup of \(\ell^n\)-th powers, by the outside-\(S\) valuations of any root. Finite generation of the \(S\)-units and Kummer theory now identify the rational rank of the two Kummer classes over \(K\) with \(r\). Restriction to \(\ker\chi_\ell\) is injective on their rational cohomology classes: \(H^1(\operatorname{im}\chi_\ell,\mathbb Q_\ell(1))=0\) since any central element acting by a scalar different from 1 kills cohomology after subtraction of the identity. Explicitly, the cocycle identity for the two orders of such an element and \(g\) expresses any cocycle as a coboundary. The resulting two homomorphisms on the kernel thus span a translation subspace of rank \(r\).

Choose coordinates consisting of a bottom generator \(b\), \(r\) moving top generators \(x_i\), and \(2-r\) frozen top generators \(y_j\). The Zariski closure of the translations acts by \(x_i\mapsto x_i+a_i b\) with independently varying \(a_i\), fixing \(b,y_j\). In characteristic zero the invariant polynomials form \(\mathbb Q_\ell[b,y_1,\ldots,y_{2-r}]\), as differentiation gives \(b\,\partial/\partial x_i=0\). Their image in the matching grade has dimension at most the dimension of homogeneous polynomials of degree \(k/2\) in \(2-r\) variables, yielding the bound. This rules out a full global equivariant linear compression into that particular mixed Tate target. It gives no inequality for an independent determinant object in another category.

**Exact maximum for given nodes.** For even \(k=2j>0\), let \(d_r\) denote the bound above. For each CM elliptic node let \(\epsilon_m\) be the character giving the action of \(G_K\) on the two embeddings of its CM field, trivial if the CM endomorphisms are all defined over \(K\). Put \(c=\#\{m:E_m\text{ has CM and }\epsilon_m^j=1\}\), counting tags with multiplicity. Then the Hom-space has dimension \(c\,d_r\), and the maximal rank of a map in it is \(\min(c,d_r)\).

Indeed every frozen top vector is in the kernel of the map sending a top vector to its extension class in \(H^1(K,\mathbb Q_\ell(1))\), since restriction to the cyclotomic kernel is injective there. It admits a \(G_K\)-invariant lift. Choose such lifts for a basis of the frozen space. The monomials consisting of \(j\) bottoms and \(j\) frozen generators, with the final twist, now furnish exactly \(d_r\) independent copies of \(\mathbb Q_\ell(j+1)\) in \(T\). The previous bound shows that they exhaust the possible common image of all maps. A non-CM node has open \(\ell\)-adic Galois image by Serre's theorem, and the algebraic \(\operatorname{Sym}^k\) of the standard \(\operatorname{GL}_2\) is irreducible of rank \(k+1\). It has no Tate quotient. For a CM node the identity component of algebraic monodromy is the full CM torus. This follows from the open-image theorem for a model over \(\mathbb Q(j(E_m))\), since after a finite extension it becomes isomorphic to the given node. Over a splitting field for the torus, the only weight of \(\operatorname{Sym}^{2j}\) with character \(\det^j\) on the torus is the middle monomial \(e_1^je_2^j\). Swapping the two CM eigenlines acts on that monomial by the factor \((-1)^j\) relative to \(\det^j\), as is seen on any antidiagonal matrix. Its complementary span is stable under the full normalizer. Thus exactly the counted nodes admit the desired one-dimensional quotient, with multiplicity one, also over \(\mathbb Q_\ell\) by descent. On these quotients the maps into the indicated Tate copies are arbitrary scalar matrices, giving the dimension and maximal rank. [Non-CM open image](https://arxiv.org/abs/1403.3813) · [CM Galois image, Thm. 1.1](https://arxiv.org/abs/1809.02584)

In particular, for any hypothetical number-field nodes each retaining a single genuine multiplicative Tate fiber, **every** such global symmetric-power morphism vanishes regardless of the Kummer rank. Each node has a nonintegral \(j\)-invariant at that fiber, whereas a CM \(j\)-invariant is an algebraic integer. This obstruction also applies if the nodes are mutually isogenous. [Integrality of singular moduli](https://msp.org/ant/2015/9-7/ant-v9-n7-p01-p.pdf)

**A finite-level symmetric obstruction.** Let \(E/\mathbb Q\) carry full rational \(2\)-torsion and \(\ell\ge5\). Then \(E[\ell]\) is irreducible. If it had a Galois-stable line \(C\), choose distinct rational order-two subgroups \(U,V\subset E[2]\). Compose the dual \(E/U\to E\) of the quotient by \(U\) with the quotient \(E\to E/(V+C)\). The resulting isogeny is rational and cyclic of order \(4\ell\). Indeed the image of \((E/U)[2]\) under the dual is \(U\), so the kernel of the composite does not contain all of \((E/U)[2]\), and its order-four primary part is cyclic. Its other primary part has prime order. The Kenku–Mazur classification allows \(n\le19\) and \(21,25,27,37,43,67,163\), excluding \(4\ell\). [Classification, Thm. 4.4](https://arxiv.org/pdf/1509.00528)

Suppose also that at some split multiplicative place the Tate parameter \(q\) is not an \(\ell\)-th power in the local field. Restriction to its extension by \(\mu_\ell\) preserves the nonzero Kummer class, since that extension has degree prime to \(\ell\). The Tate torsion sequence therefore supplies a nonidentity transvection in the global image on \(E[\ell]\). Its invariant line has a distinct conjugate by irreducibility. Choose these two lines as a basis. Powers of the transvection and its conjugate supply all upper and all lower unitriangular matrices, respectively, and generate \(\mathrm{SL}_2(\mathbb F_\ell)\).

For \(0<k<\ell\), \(\operatorname{Sym}^k E[\ell]\) is absolutely irreducible of rank \(k+1\). One elementary proof uses homogeneous polynomials and the two translation groups. A nonzero stable subspace containing a polynomial with maximal occurring \(y\)-exponent \(a\) also contains \(x^k\), by extracting the \(t^a\) coefficient of \(y\mapsto y+tx\) using interpolation at all \(t\in\mathbb F_\ell\). Translating \(x^k\) by \(x\mapsto x+ty\) then yields every monomial, since \(k<\ell\) makes the binomial coefficients units. In particular any equivariant map, twisted or untwisted, from this symmetric power into a module filtered by one-dimensional characters vanishes. For free lattices mod \(\ell^h\) whose reductions have the indicated source and target this vanishing propagates: reduction modulo \(\ell\) forces the image into \(\ell\) times the target, identified with its mod-\(\ell^{h-1}\) reduction, and induction applies. The local non-power test includes the A31 coefficient-place chamber \(p=\ell,\ c_u=0\) for \(q=t^2\), because the pro-\(\ell\) logarithm of the unit part then has valuation one. The conclusion concerns every source tag satisfying the local test individually.
