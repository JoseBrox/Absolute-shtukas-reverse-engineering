# GT32. The elliptic 1-motive of the synchronized coefficient and its real determinant

**F0.5c-D/E, at main CP-060. Status: proved here on the Tate series-ring inputs of E13.** The result concerns the full symmetric **coefficient** and its tagged Betti comparison. The determinant of the distinguished arithmetic quotient, its integral matching defect and the nonzero global comparison remain open. We use [RA84–86, pinned E13](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c2d9113f4c5b1d16e7a3aa1c45f5f062a343c5fc/research/relative-addition-geometry/14-series-ring-and-relative-nygaard.md). All formulas below omit the common Tate twist on both sides. Giving its standard generator a different fixed absolute norm rescales the indicated ambient covolumes in the same fixed rank.

## An elliptic 1-motive over the actual series ring

Use the convergent arithmetic ring of RA84. Thus the series in $t$ have integral Laurent-polynomial coefficients in $u$ before bounded rationalization, and absolute normal monomial convergence on the domain $0<|tu^m|<1$ for $m\in I=\{-2,\ldots,k-1\}$, $k\ge4$. Invert $t$. Let $q=t^2$, $z=u^2$. The elliptic Tate curve $E_q$ has an algebraic section $P=[z]$ on this ring, including $u=1$. Form Deligne's smooth 1-motive
$$
                      M=[\mathbb Z\longrightarrow E_q],\qquad 1\longmapsto P .
$$

Here is the section argument, which matters at the diagonal. In the Tate coordinates $X(z,q),Y(z,q)$, the zero-index summands are $z/(1-z)^2,z^2/(1-z)^3$. The remaining terms, after rewriting negative indices using $q^n/z$, are arithmetic series in $q^n z,q^n/z,q^n$ for $n\ge1$. Since $m=0,\pm1$ occur, all three quantities have absolute value strictly below one, uniformly on compacts. Geometric expansions and the usual summable factors $q^n$ give absolute normal convergence with integral Laurent-polynomial coefficients at each power of $t$. Write the remainders as $X',Y'$. Projective coordinates for the section are
$$
 [\ z(1-z)+(1-z)^3X':z^2+(1-z)^3Y':(1-z)^3\ ].
$$
These generate the unit ideal: any prime containing the last coordinate contains $1-z$, while the middle coordinate is one modulo $1-z$. The cubic identity holds on the complex open where the Tate formulas are regular, hence in the ring by uniqueness of the series. At $z=1$ the coordinates give the origin. This construction uses the Tate formulas themselves, not algebraization of an arbitrary holomorphic map. [Tate formulas (4)–(5) and Theorem 1 in Kedlaya's notes](https://kskedlaya.org/18.727/tate-curve.pdf)

For every $N\ge2$, the finite realization of $M$ is the extension of $\mathbb Z/N$ by $E_q[N]$ formed from pairs $(b,Q)$ with $NQ=bP$, modulo $(Nn,nP)$. Trivialize on the finite étale cover adjoining $N$-th roots of $t,u$ and $\mu_N$. A basis is the primitive root of unity and the Tate point $[q^{1/N}]$ in $E_q[N]$, followed by $(1,[z^{1/N}])$. The chosen roots of $q,z$ are the squares of the respective roots of $t,u$. These sections exist over this cover: for $z^{1/N}$ the same projective formula works since $|qz^{\pm1/N}|<1$. For $q^{1/N}$ the series converge on the intermediate Tate annulus, and the roots of unity and the identity use the ordinary Tate torsion formula. Grouping powers of the root variables by their residues modulo $N$ puts these convergent expansions in the finite extension, just as in RA84. The multiplication identity $N[z^{1/N}]=[z]$ is the Tate identity on the complex domain and descends by uniqueness of the expansions. The first two generators are a basis of the actual finite elliptic torsion by RA84. The last maps to the generator of the quotient. Changing the two roots gives precisely the two Kummer cocycles of $t^2,u^2$ in the *same* multiplicative bottom. This identifies the underlying entire finite sheaf with RA84's toric 1-motive $[\mathbb Z^2\to\mathbb G_m]$, compatibly in $N$. The two 1-motives equip this underlying sheaf with different weight filtrations.

In particular all RA85 étale node kernels, equal-trace and matching maps, and both secondary classes with their original boundary and curvature can be carried across this finite-sheaf isomorphism. The AP97 global two-row cup map remains the one in RA85's actual cochain pullback. The construction provides no new surjectivity of the global-to-family lifting map. A pair consisting of an elliptic curve and a section is finite-type moduli data. It therefore supplies a smaller algebraic model for this **ambient coefficient alone**. On the diagonal $u=1$, the pair has zero section and the relative extension splits. A number-field elliptic curve with zero section gives that split coefficient at its matching split Tate places. The secondary finite differences vanish there. Matching twists at other places, the off-diagonal nodes, and the global marked diagram require separate descent.

## The full quotient filtration is mixed Hodge

On the complex domain use $t=e^{\pi i\tau}$, $u=e^{\pi i\sigma}$ locally. Set $Y=\Im\tau>0$, and $Y_m=\Im(\tau+m\sigma)>0$. Deligne's integral Betti realization of $M$ has basis $a,e_0,e_r$ with period map $\pi(a)=1,\pi(e_0)=\tau,\pi(e_r)=\sigma$ to $\operatorname{Lie}E_\tau=\mathbb C$, with the quotient-lattice coordinate of $e_r$ equal to one. In particular these are three independent Betti generators even at $P=0$. With the covariant convention,
$$
 W_{-2}=0,\quad W_{-1}=\mathbb Za+\mathbb Ze_0,\quad W_0=T_{\mathbb Z}M,
 \qquad F^0=\ker(\pi_{\mathbb C}),\quad F^{-1}=T_{\mathbb C}M .
$$
These formulas are Deligne's constructions (10.1.3), (10.1.5) and (10.1.10), checked in the original text. On the analytic domain the filtration is holomorphic, the weight filtration is flat under continuation of the logarithms, and transversality for this two-step Hodge filtration is immediate. Its graded pieces are the polarized elliptic homology and the constant lattice. This gives a graded-polarizable variation on the open domain. We require no extension or admissibility assertion at its boundary. [Deligne, *Théorie de Hodge III*, §10.1](https://www.numdam.org/item/10.1007/BF02685881.pdf)

For each $m$, the actual node map sends the node's two Betti generators to $a$ and $e_0+me_r$. Thus its $F^0$ vector maps to $h_0+mh_r$, with $h_0=e_0-\tau a$ and $h_r=e_r-\sigma a$. Consider the usual symmetric coefficient $\operatorname{Sym}^k T(M)$. The Hodge filtration indexed by at least $i$ factors of $F^0$ is exactly the image filtration from the tagged nodes: for each $j\ge i$ their images contain $a^{k-j}(h_0+mh_r)^j$. At $j+1$ distinct nodes these span $a^{k-j}\operatorname{Sym}^j\langle h_0,h_r\rangle$ by Vandermonde interpolation. These spaces sum to the asserted full filtration since $a,h_0,h_r$ form a basis, and the reverse inclusion holds by construction. Thus RA86's full rank $\binom{k+2}2$ is retained, including all 15 dimensions in each of the two weight-four coefficients. RA86's non-opposed filtrations at a single pure weight are the actual mixed Hodge filtration once the indicated algebraic weight filtration is kept. For $m\ne0$ the node image does not preserve elliptic weight $-1$, since $e_0+me_r\notin W_{-1}$. The joint tagged map is filtered for $F$, and is not a morphism of mixed Hodge structures with all source nodes pure. Additional weight-changing maps would have to be justified on the marked extensions.

## Exact real determinant of the tagged comparison

Use the elliptic polarization norm $|w|/\sqrt Y$, the standard norm of $1$ on the lattice $\operatorname{Gr}^W_0=\mathbb Z$, and the unique real Hodge splitting of this two-weight extension. Explicitly, let $x,y\in\mathbb R$ be determined by $\sigma=x+y\tau$. Then $D=e_r-xa-ye_0$ is the unique real vector of top coordinate one annihilated by $\pi$; it is of type $(0,0)$. Declare these two graded pieces orthogonal. In period coordinates the norm is
$$
        \|v\|^2=|\pi(v)|^2/Y + |b(v)|^2 ,
$$
where $b$ is the top coordinate. The ambient Betti lattice has covolume **one**: the polarized elliptic parallelogram has area $Y/Y=1$ and the top has unit length in the orthogonal quotient. This normalization uses only the actual elliptic polarization and integral constant top. With the symmetric tensor quotient metric, the monomial lattice in $\operatorname{Sym}^k T(M)$ has fixed covolume
$$
        C_k=\prod_{i+j+d=k}\sqrt{i!j!d!/k!}.
$$
Indeed these are the norms of the orthogonal monomials in an orthonormal basis; the determinant of $\operatorname{Sym}^k g$ is $(\det g)^{\binom{k+2}3}$.

Let $P_k$ be the actual tagged sum of RA86 into this full coefficient, with its source the orthogonal sum of each elliptic polarization metric using the same symmetric convention. We compute the ratio of the **induced quotient covolume** of a fixed target lattice to its covolume in the preceding mixed metric. Put $r_m=Y_m/Y$, $b_m=m/r_m$. The result is
$$
 \frac{\mathrm{covol}_{\rm quot}}{\mathrm{covol}_{M}}
 =\det(P_kP_k^*)^{-1/2}
 =Y^{\binom{k+2}{3}/2}\prod_{j=0}^k
 \left[
   \prod_{l=0}^j {j\choose l}
   \sum_{\substack{J\subset I\\|J|=j+1}}
       \prod_{m\in J}r_m^k
       \prod_{m<n\in J}(b_n-b_m)^2
 \right]^{-1/2}.                                            \tag{32.1}
$$
Here the adjoint uses the indicated motivic target metric. The formula compares the *same lattice* for the two real metrics, leaving actual finite node indices intact.

To prove it, take the orthonormal basis $A=\sqrt Y\,a, B=(e_0-\Re(\tau)a)/\sqrt Y,D$. The comparable orthonormal node basis maps to $\sqrt{r_m}\,A,\sqrt{r_m}(B+b_mD/\sqrt Y)$. Ordinary symmetric monomials with $j$ factors from the second node vector produce the orthogonal target block $A^{k-j}B^{j-l}D^l$, $0\le l\le j$. In normalized monomials its matrix is
$$
             (P_j)_{lm}=\sqrt{{j\choose l}}Y^{-l/2}b_m^l r_m^{k/2}.
$$
Cauchy–Binet on each block and $\sum_{j=0}^k\sum_{l=0}^j l=\binom{k+2}3$ give (32.1). All blocks have full row rank since $b_n-b_m=(n-m)/(r_m r_n)$. For even $k=2s$ the full shape dependence can be bounded without a compact-shape assumption. Put $\delta=\min_m r_m\in(0,1]$. The squared Vandermonde in (32.1) rewrites each subset weight as
$$
                  \prod_{m<n\in J}(n-m)^2\prod_{m\in J}r_m^{k-2j}.
$$
All $r_m=1+m\alpha$ are uniformly bounded for $-1/(k-1)<\alpha<1/2$. After deleting the smaller endpoint, the other $k+1$ ratios are uniformly bounded away from zero: for $\alpha\ge0$ their minimum is at least $1/2$, and for $\alpha\le0$ it is at least $1/(k-1)$. Each sum for $j\le s$ is therefore bounded above and below by positive constants depending only on $k$, by taking a subset of the safe nodes for the lower bound. For $j>s$ the sum is comparable to $\delta^{k-2j}$: subsets meeting the deleted node have that order and there is at least one, while the others have bounded weight. Consequently, on the **entire** synchronized cone,
$$
  \frac{\mathrm{covol}_{\rm quot}}{\mathrm{covol}_{M}}
       \asymp_k Y^{\binom{k+2}{3}/2}\delta^{s(s+1)/2}.
$$
At $k=4$ this is $Y^{10}\delta^3$, up to constants, per rank-15 coefficient. A right inverse using only $j+1$ safe columns per Vandermonde block has norm $O_k(\max(1,Y^{k/2}))$ throughout the cone. The forward norm can grow at a collapsing node, and growing weight still requires its own constants.

The metric on the ambient determinant gives neither the independently metrized **marked** quotient nor its global boundary lifts. RA85's lack of a common off-diagonal specialization, simultaneous comparison with the moving relation, the full finite affine and node indices and the two global cup defects all remain. The next test is a common arithmetic specialization of the elliptic pair together with the tagged classes and marked relation that retains a nonzero secondary comparison.

**Checks.** With Python 3 and SymPy 1.14.0, run `python research/grh-comparison/check_gt32.py`. Nine rational period inputs (weights 2,3,4; diagonal and two nonrectangular shapes at each weight) check both the squared ambient covolume and (32.1) exactly. The script constructs Gram matrices directly in the fixed monomial lattices and evaluates the integral node matrices against those Gram matrices, independently of the orthogonal block proof. No global specialization, Selmer computation or numerical Hodge-class reconstruction is inferred.

**Arithmetic update.** [GT34 and A168](54-arithmetic-node-obstructions.md) rule out the proposed full tagged linear specialization over number fields. The revised E-016 test asks which smaller marking or higher comparison can carry the actual secondary class.
