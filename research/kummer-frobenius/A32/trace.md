## Absolute transgression for the elliptic factor

Let \(S\) be a quasiregular semiperfectoid (qrsp) test algebra over the good-field base, \(A/S\) the pulled-back elliptic scheme, and \(G_i=\mathrm{Fil}_N^i\Delta\) the ordinary, non-Nygaard-completed absolute qsyn coefficient sheaf. For every filtration index, forgetting the group law of an extension gives an isomorphism
\[
 \operatorname{Ext}^1_{S_{\rm qsyn}}(A,G_i)
 \xrightarrow{\sim}
 H^1\!\left(\operatorname{fib}(R\Gamma(A,G_i)\to R\Gamma(S,G_i))\right).
\]
This is the A150 transgression. The isomorphisms identify the reduced geometric degree-one filtered module with Mondal's rank-two vector-bundle F-gauge, including the divided Frobenius diagram. At a general qsyn base this identifies the **degree-one qsyn cohomology sheaf** computed on the qrsp basis. Derived sections over a general base require descent.

**Connectivity.** On \(A^m\) let \(e_j\) replace the \(j\)-th coordinate by the identity. Take the image of the commuting idempotent \(P_m=\prod_j(1-e_j^*)\). We claim
\[
 P_m R\Gamma(A^m,G_i)\in D^{\ge m}.
\]

First take unfiltered absolute prisms. The initial prism of \(S\) is \((\Delta_S,I_S)\). A prism over \(A^m\) lies uniquely over this initial prism, so the absolute site computes the relative cohomology of \(A^m_{\Delta_S/I_S}\) over it, by the structure map \(S\to\Delta_S/I_S\). Locally choose a generator \(d\) of \(I_S\). The Hodge–Tate comparison after reduction modulo \(d\) has graded terms \(R\Gamma(A^m,\Omega^a)[-a]\) with invertible base twists, for this base-changed elliptic scheme. Decompose the forms by their degrees on each factor and apply proper coherent Künneth. In degree zero on one factor, the projector retains the fiber of \(R\Gamma(A,\mathcal O)\to S\), a line in degree one, using the relevant base in place of \(S\). In degree one, the constant endomorphism kills relative differentials and the whole \(R\Gamma(A,\Omega^1)[-1]\) remains in degrees one and two. The lower Tor-amplitude bound on each factor is one, universally. The product has lower bound \(m\). The relative Hodge–Tate filtration is finite. Induction modulo \(d^n\) and derived \(d\)-completeness give the same bound before reduction.

For the absolute Nygaard graded terms take a perfectoid ring \(R_0\) surjecting to \(S\). Apply the absolute Nygaard graded comparison in the proof of Madapusi–Mondal, Lemma 8.2.7. Up to base twists the \(j\)-th graded piece has a finite conjugate filtration with layers \(R\Gamma(A^m,\wedge^u L_{A^m/R_0})[-u]\), \(0\le u\le j\), with derived \(p\)-completion. Transitivity filters the latter by
\[
 R\Gamma(A^m,\Omega^a_{A^m/S})[-a]\widehat\otimes_S
 \bigl(\wedge^{u-a}L_{S/R_0}\bigr)[-(u-a)] .
\]
These filtrations are natural for the constant-coordinate endomorphisms. The base cotangent factor has \(p\)-complete Tor amplitude bounded below by zero after the displayed shift, since \(L_{S/R_0}\) has \(p\)-complete Tor amplitude in \([-1,0]\) for a qrsp quotient of a perfectoid ring. The coherent Künneth bound already proved is universal. It gives the same lower bound \(m\) after tensoring. Reconstruction by derived \(p\)-completion and the two finite filtrations gives this bound for \(P_m\operatorname{gr}_N^j\). Starting with the unfiltered bound and using the finite succession of filtration triangles in degrees \(0,\ldots,i-1\) proves the claim for \(G_i\). For \(i\le0\) the filtration is constant. The perfectoid presentation enters only in a graded absolute calculation.

**Bar edge and normalization.** In the bar presentation \(A^\bullet\to BA\) in the qsyn topos with coefficients \(G_i\), the normalized term in cosimplicial degree \(m\) is the intersection of kernels of the codegeneracies restricting a coordinate to the identity. Their splittings by the coordinate projections give exactly \(P_m\). The degree-zero column is concentrated in cohomological degree zero because \(S\) is qrsp. In total degree two the sole possible normalized term is \((1,1)\). Its \(d_1\) and \(d_2\) targets \((2,1)\) and \((3,0)\) vanish by connectivity, and the degree-zero column supplies no incoming differential. The first-quadrant spectral sequence gives the edge isomorphism \(H^2(BA,G_i)\simeq H^1(A,G_i)_{\rm red}\). Under the extension-to-bar-class construction this edge forgets the group law. The transition torsor on \(A=*\times_{BA}*\) is the underlying \(G_i\)-torsor of the extension, with multiplication giving its coherence on \(A^2\). Choose the bar orientation in which the map is pullback along \(\mathbb Z[A]\to A\). Mondal's Prop. 3.4.2, Construction 3.4.3, Remark 3.4.5 and Construction 3.4.7 identify the source with the filtered Dieudonné module and its extension with the pushout of the universal multiplication torsor. Naturality in the coefficient maps gives both filtration transitions and Frobenius maps with their given domains and codomains.

Madapusi–Mondal's Prop. 8.2.6 and the proof of Lemma 8.2.7, especially pp. 37–38, supply the absolute graded calculation and cotangent transitivity. Mondal's §3.4, pp. 48–50, gives the gauge, Ext and multiplication torsor inputs. Bhatt–Scholze give the relative Hodge–Tate comparison and the initial prism of a qrsp algebra. [Madapusi–Mondal](https://arxiv.org/pdf/2509.01573) · [Mondal](https://arxiv.org/pdf/2405.12967) · [Bhatt–Scholze](https://arxiv.org/pdf/1905.08229)

## The descent datum of the Chern cofiber

For the rigidified \(L_P\) on the elliptic factor, the homotopies that split the cup-by-\(c_1(L_P)\) model can be specified on a division cover. For each qsyn base \(S\), take the tower of division fibers \([p^n]^{-1}P\) of the dual elliptic scheme. The transition maps are finite faithfully flat lci. The completed direct limit of their coordinate rings is a qsyn cover. Faithful flatness modulo \(p\) passes to this direct limit, and the relative cotangent amplitude follows by transitivity, filtered colimits and derived completion. Bounded \(p\)-power torsion passes from \(S\) to the flat stages and their completion. On this cover there are rigidified coherent roots \(L_{Q_n}^{\otimes p^n}\simeq L_P\), with \([p]Q_{n+1}=Q_n\).

Put \(K=R\Gamma_{\mathrm{ét}}(A,\mathbb G_m)[1]\), using formal cochains obtained by affine descent. The elementary completion triangle
\[
 R\varprojlim(K\xleftarrow p K\xleftarrow p\cdots)\longrightarrow K
       \longrightarrow K_p^\wedge
\]
follows by taking the inverse limit of the cofiber diagrams for \(p^n\). The roots lift the point \(L_P\in\Omega^\infty K\) to the homotopy fiber. They supply a particular nullhomotopy of \(c_1(L_P)\) in \(R\Gamma_{\rm syn}(A,\mathbb Z_p(1))[2]\simeq K_p^\wedge\) by Bhatt–Lurie, Thm. 7.5.6 and descent. On a double overlap, the difference between two such paths, at precision \(p^m\), is the degree-one Kummer pair
\[
 \left(L_{Q'_m-Q_m},\,L_{Q'_m-Q_m}^{\otimes p^m}\simeq\mathcal O\right)
\]
up to the common path orientation. Indeed, reducing the completion triangle to its \(p^m\) cofiber identifies the difference of the two divisions with that torsion pair. On triple overlaps the differences add by rigidified tensor product. The change of splitting of the cup cofiber is therefore cup product by this degree-one class. This determines the descent datum of that cofiber and the images of its path under the filtered and ordinary syntomic realization maps. [Bhatt–Lurie, §7.5](https://arxiv.org/pdf/2201.06120)

At the pointwise completed scalar level AP95(a) already supplies the geometric comparison: for each of the filtered, unfiltered and syntomic weights, the two-section Gysin matrix is \((a,b)\mapsto(c_1(L_P)a,a+b)\) under the projective bundle formula. Cancelling its identity summand identifies actual compactified scalar cochains with the cup cofiber. Hence on the division cover the displayed path splits those completed scalar cochains, and on overlaps the change is the displayed Kummer cup. The orientations respect \(\mathrm{can}\) and divided Frobenius by BLMP's Theorem 3.21. This gives geometric content to the descent formula already at \(p=2\). [BLMP, Theorems 3.21–3.22](https://arxiv.org/pdf/2312.13129)

The full compactified supported generic arrow still requires identifying the specified logarithmic geometric cochains and all their descent homotopies with the Chern-cofiber model. The proper bar argument uses everywhere-defined multiplication. Multiplication on the open semiabelian variety need not extend on the product of the chosen compactifications. Normalization of the non-strict supported ordinary–extraordinary transfer and descent before the good-field extension also remain open.
