# Recovering integral relations from a sheaf and its pairing

*Proof by Persistent. Audited for this edition against the [pinned outbox proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/94d8ded5e8f9653dea058f97fd1613bd7bfd6713/research/foundations-rebuild/recovering-integral-relations-on-the-projective-line.md).*

**AP-007.12c.** There is a converse to putting the [181-reader comparison](the-integral-pencil-of-the-181-readers.md) on an arithmetic curve. On the projective line over the integers one can start with a torsion sheaf, a perfect alternating linking form and four cohomology tests. These data reconstruct the two integral alternating maps up to **a single constant unimodular congruence**. Neither map is specified at the start. In particular an isometry of these objects cannot use unrelated changes of basis at different primes or parameters.

For arbitrary linear systems, including families with a kernel, the corresponding starting object is a complex on a product of projective spaces. There is a finite cohomology test for recognizing such objects. Coordinate multiplication and evaluation recover the coefficients, shared equations, and products on independent parameters. The construction commutes with arbitrary derived base change. It retains actual kernels at finite depth, including new solutions after reduction.

The tools are classical projective duality, the [resolution of the diagonal](https://doi.org/10.1007/BF01681436) and two-term free resolutions. The point here is the precise reconstruction, including vertical components, arbitrary base change and the distinction between the pairing on a torsion sheaf and the reversal required for positive degree. We first give the projective line proof without derived categories.

## 1. The paired correspondence

Put $X=\mathbf P^1_{\mathbf Z}$ with coordinates $s,t$, $\mathcal L=\mathcal O_X(-1)$ and $\mathcal K$ the sheaf of rational functions. Put $\mathcal P=\mathcal K\mathcal L/\mathcal L$, rational sections of $\mathcal L$ modulo regular sections. Consider coherent torsion sheaves $F$ on $X$ (zero at the generic point of the surface) with
$$
 \begin{gathered}
   U=H^0(F(-1)),\quad V=H^0(F)\quad\text{finite free over }\mathbf Z,\\
   H^1(F(-1))=H^1(F)=0.
 \end{gathered}                                                       \tag{1}
$$
Equip $F$ with an alternating $\mathcal O_X$-bilinear map $\lambda:F\times F\to\mathcal P$ inducing an isomorphism with $\mathcal H om(F,\mathcal P)$. Vertical support is allowed. Freeness in (1) is imposed only on the indicated cohomology groups.

**Theorem.** This groupoid with isometries over $X$ is equivalent to that of finite free lattices $V$ with a generically invertible linear pencil
$$
                  H=sA+tB:V^\vee\otimes\mathcal L
                                     \longrightarrow V\otimes\mathcal O_X
$$
of alternating matrices, with arrows the isomorphisms $T:V\to V'$ satisfying $H'=THT^t$. One direction takes the cokernel with pairing
$$
                    (x,y)\longmapsto x^tH^{-1}y\bmod\mathcal L .    \tag{2}
$$
Here $x,y$ denote local lifts. A full integral comparison is recovered even when the determinant has nontrivial integer content.

**Proof.** From a pencil the map of bundles is injective by generic invertibility. The free resolution and line bundle cohomology give (1), with $H^0(F)=V$ and $H^0(F(-1))$ identified with $V^\vee$ using the coordinates to identify $H^1(\mathcal O(-2))$ with $\mathbf Z$. Formula (2) is independent of the lifts. To check perfectness, a functional with values in $\mathcal P$ lifts locally on the free target to a rational row $r$. It descends precisely when $rH$ is regular. These rows modulo regular rows are exactly the rows $x^tH^{-1}$ modulo the image relation, since $H^t=-H$.

Conversely, from (1) the diagonal in $X\times_{\mathbf Z}X$ gives an exact sequence
$$
       0\longrightarrow U\otimes\mathcal L
          \xrightarrow{M} V\otimes\mathcal O_X
          \longrightarrow F\longrightarrow0.                       \tag{3}
$$
Indeed use the equation $s_1t_2-t_1s_2$ of the diagonal and tensor its resolution by the pullback of $F$ from the first factor. Exactness holds even for vertical torsion. Near the diagonal the equation is a difference of coordinates monic in the second variable, and off the diagonal it is a unit. Push to the second factor and use (1) and flat base change on its standard affine charts. Thus $M=t\,m_s-s\,m_t$ with $m_s,m_t:U\to V$ the two multiplication maps. The last arrow is evaluation. Generic vanishing forces equal ranks and generic invertibility.

Each global section of $\mathcal P$ has a **unique** rational lift since $H^0(\mathcal L)=H^1(\mathcal L)=0$. Lift $\lambda$ on the generating sections $V$ to an alternating rational matrix $B_0$ of sections of $\mathcal L$. Then $B_0 M$ and $M^t B_0$ are integral constant matrices, since the columns of $M$ give relations and these products take values in $\mathcal O_X$. Moreover
$$
                C=B_0 M:U\longrightarrow V^\vee
$$
is unimodular. To see this, the sheaf of functionals with values in $\mathcal P$ is presented by
$$
           V^\vee\otimes\mathcal L\xrightarrow{M^t}
                                      U^\vee\otimes\mathcal O_X .
$$
A functional is sent to its lifted row times $M$, modulo regular rows times $M$, as in the direct argument. Its global sections are $U^\vee$. The isomorphism induced by $x\mapsto\lambda(x,-)$ on global sections is $C^t$.

Now $H=MC^{-1}$ is linear over $\mathbf Z$, inverse to $B_0$ generically, and alternating. Its pairing is precisely $\lambda$ because the global sections generate. Finally an isometry induces $T$ on global sections with $T^t H'^{-1}T=H^{-1}$ by uniqueness of the lifts. Inverting gives the required congruence, and any such $T$ gives the isometry. Evaluation implies uniqueness on the sheaf. This proves the equivalence.

## 2. A finite recognition test in any number of variables

A comparison of two sublattices of the same rational space gives a pair of arrows into a common lattice by clearing denominators. A relation with witnesses gives arrows from the common witness module to the various visible modules. These examples need rectangular maps and sometimes nonzero generic kernel. The cokernel alone can forget the problem entirely. For instance the columns $(s,t)^t$ give an injection of bundles on the projective line, while the row $(s,t)$ surjects and its cokernel carries no record of its two inputs.

Let $D$ be a commutative noetherian ring and
$$
          X=\prod_{j=1}^r\mathbf P^{n_j}_D,\qquad
          L=\mathcal O_X(-\mathbf 1),\qquad r\ge1,\quad n_j\ge1 .
$$
Use a perfect complex $F$ on $X$. All tensor products of complexes and pullbacks below are derived unless a flat presentation is displayed. Use cohomological degrees. Here is a test with no supplied coefficients.

* $V=R\Gamma(F)$ is finite projective over $D$ in degree zero.
* For $Z$ the fibre of evaluation $V\otimes\mathcal O_X\to F$, put $U=R\Gamma(Z(\mathbf 1))$. Require $U$ finite projective in degree zero.
* For every multi-index $0\le i_j\le n_j$ other than the all-zero index require
$$
                    R\Gamma(Z(\mathbf 1-\mathbf i))=0.              \tag{4}
$$
The fibre is the mapping cone shifted by $-1$. In particular the tests on $Z$ use only twisted cohomology of $F$ and multiplication by sections on $X$.

**Theorem.** These conditions hold exactly for the objects with presentation
$$
       [\,U\otimes L\xrightarrow{d} V\otimes\mathcal O_X\,]
             \quad\text{in degrees }-1,0 .                          \tag{5}
$$
The arrow is a matrix of multidegree $(1,\ldots,1)$. Morphisms of degree zero between such objects are exactly pairs of maps on $U,V$ commuting with every coefficient. These statements are compatible with any change of the coefficient ring, including reduction modulo a prime power.

**Proof.** One uses the following detection property. If all $R\Gamma(G(-\mathbf i))$ on the grid $0\le i_j\le n_j$ vanish, then $G=0$. On a single factor resolve the diagonal by the Koszul complex of the map from the tautological line in the first factor to the tautological quotient in the second. Its zero scheme is the diagonal and the equations near any diagonal point are independent coordinate differences. In degree $-i$ this gives
$$
 \mathcal O(-i)\boxtimes\bigwedge^i Q^\vee,
$$
where $Q$ is the quotient bundle. Take external products over all factors. Tensor with the first pullback of $G$ and push to the second factor. The terms vanish by the stated grid tests and flat base change. The diagonal gives back $G$, proving detection.

Apply detection to the cone of $U\otimes\mathcal O_X\to Z(\mathbf1)$. The zero index vanishes by construction and the others by (4) and $R\Gamma(\mathcal O_X(-\mathbf i))=0$ at the nonzero indices. Thus $Z=U\otimes L$ and the fibre triangle gives (5). Conversely $R\Gamma(L)=0$ yields $V$ and then $Z=U\otimes L$ by the explicit triangle. For morphisms the sheaf Hom complex has terms involving $L,\mathcal O_X,L^{-1}$ in degrees $-1,0,1$. There is no higher cohomology and no global term in degree $-1$. The degree-zero cycles are precisely the asserted commuting squares. In particular every isomorphism gives invertible constant maps on both modules. The degree-one cokernel also describes infinitesimal changes of the coefficient matrices modulo infinitesimal basis changes. The proof uses the standard cohomology of line bundles, which here follows from the affine coordinate cover one factor at a time.

Finally (5) is a complex of vector bundles on a flat $D$-scheme. Pulling it to a new base preserves the form of the presentation, and the same reconstruction gives the base changes of both modules and all maps. This proves the claimed compatibility. In particular for the line case, twists $0,-1$ recover $V,U$ as derived sections, with $R\Gamma(F(-1))=U$ in degree zero since $R\Gamma(\mathcal O(-2))$ sits in degree one.

**Duals.** The operation $R\mathcal H om(F,L)[1]$ takes (5) to the transpose presentation on $V^\vee,U^\vee$. Use the sign convention giving differential $d^t$. A skew identification has components $-C^t:U\to V^\vee$ and $C:V\to U^\vee$ for an isomorphism $C$, with $Cd=-d^t C^t$. Over $\mathbf Z$ this is an alternating presentation after identification. Over a ring with 2-torsion one must require zero diagonal separately if starting with a skew identification. Reduction of an alternating presentation already has zero diagonal. For torsion sheaves as in §1, the dual complex is the sheaf of functionals used there, as is also seen from (3).

## 3. Operations internal to the geometry

**Relations.** For a relation in $X_0\oplus X_1$ with witness module $U$, let $V=X_0\oplus X_1$ and remember the two summands. Use $s\,i_0p_0+t\,i_1p_1$ on a projective line, with $p_j$ the two projections from $U$ and $i_j$ the inclusions. The object recovers both projections including common null witnesses. A chain of such objects, with the two versions of each shared variable identified, recovers the difference map on global modules. Its kernel imposes the matching equations and the image of the outside projection gives the composed relation. Taking the two-term complex of the difference map also retains unsolved equations. These are intrinsic operations under isomorphisms preserving the named summands and identifications, by the morphism assertion. The integral image must be formed at the requested base. Image formation itself need not commute with reduction.

**Independent product.** Write $Z_F\to V_F\otimes\mathcal O_X$ for the fibre arrow above. On a second independent parameter space $X'$ take $G$ satisfying the same tests. Form the cofiber on $X\times_D X'$ of
$$
      Z_F\boxtimes Z_G\longrightarrow
             (V_F\otimes\mathcal O_X)\boxtimes(V_G\otimes\mathcal O_{X'}).
                                                                       \tag{6}
$$
This operation is defined by evaluation and the external product of arrows. The recognition theorem puts (6) in the same class. Its coefficients are exactly $d_\alpha\otimes e_\beta$ for the two sets of recovered coefficients. It is symmetric and associative under the canonical permutations and associations of factors. The ordinary external tensor of the **complexes** has two intermediate terms and retains different cohomological information. In the scalar case of two nonzero equations over $\mathbf Z$, (6) adds the two Cartier divisors after pullback. The ordinary derived tensor of the two structure sheaves instead computes their derived intersection.

**Tensors and specializations.** For scalar source and target the section lies in
$$
                  H^0(X,L^{-1})=\bigotimes_j H^0(\mathbf P^{n_j}_D,\mathcal O(1)).
$$
Thus a multilinear coefficient array occurs as an equation on independent projective parameters. The multidegree condition, including both scalar modules of rank one, has the cohomological test of §2. With no chosen bases of the two lines one recovers the array with their line factors. On $\mathbf Z$ the remaining scalar ambiguity in trivializing them is a sign. With general $U,V$ the same assertion includes $U^\vee\otimes V$. In particular two legs can be moved to the source and target by the universal evaluation pairing, and recovered again on the product with the two corresponding projective spaces. A one-dimensional leg just contributes a line factor.

A substitution by an integral linear map in one set of variables acts on its degree-one sections, hence on the reconstructed arrow, including when the proposed projective substitution has base points. Where the projective map is defined this agrees with pullback using its induced identification of the tautological lines. Keeping the sections gives a specified extension through the base points. Dividing out a common factor there can change the integral answer. For example multiplying all coordinates of one input by $p$ preserves the rational projective map but inserts a vertical component over $p$ in a nonzero scalar equation. The product, permutation, linear substitutions and addition of sections in a common line bundle give the based multilinear operations. A synchronized direct sum uses the direct sum of the parameter modules at each tagged position, extends each summand by projection, and adds the resulting sections. The two retained summand maps are part of this operation.

These constructions do not require treating a tensor array as the primitive object. They do require enough integral linear data to retain coefficients through changes of base. An unmarked isomorphism class of a generic projective hypersurface need not suffice.

## 4. What returns to the 181 readers

Apply §1 to the rank-18 quotient in [AP-007.12b (1)](the-integral-pencil-of-the-181-readers.md#1-one-basis-for-the-family). Multiplication by $s$ and $t$ on the two global modules together with the pairing on the arithmetic curve reconstruct both alternating forms in one lattice. Equivalently the two maps from (3) and the identification induced by the linking form give the entire pencil. Using only the affine cokernel would omit, for example, the summands from $sJ$ at infinity. To recover the full labelled pair on $R$ one must also remember the inclusion $V=Y\subset R^\vee$ into the dual word presentation. Applying that inclusion on both legs extends the form from the quotient, including the 163 common zero directions.

When the recovered modules or their embeddings have the reversible presentations of [AP-007.12a](integral-relations-and-their-determinant-lines.md), the determinant metrics, the coarea corrections and the real norm of each integral coefficient section are fixed. For example, on a scalar equation with based parameter modules this squared norm is the sum of squares of all coefficients in word coordinates. It follows from the trace pairing on the products of word points. For a section regarded as a line in the space of all sections, its norm also follows from the finite relative index of the line and its reversed dual. The degree therefore sees the inserted vertical component in the example of §3.

There is an exact limit to what the unpointed paired curve itself can force. Even the pencil $sJ$ has the constant isometry group $\mathrm{SL}_2(\mathbf Z)$. A positive real form on its global sections invariant under this group would give all $(1,n)$ the same length, which is impossible. The same obstruction occurs on a direct summand of the 181-reader pencil. Thus we cannot extract a functorial positive norm from just the linking form, even with its whole integral sheaf over the projective line. Retaining word reversal is one sufficient enrichment. Determining how much of that enrichment can be recovered from the original marks, and passing from the finite geometry to compatible measured limits, remain separate questions. Paper proof.
