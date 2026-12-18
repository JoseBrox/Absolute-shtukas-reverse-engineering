# Independent audit: projected Kummer constraints and a genuinely cubic obstruction

**Scope.** Finite Kummer and polynomial evaluation calculations, not a general realization of Glazer's analytic measurement theorem or Proposition U. The correct pinned source anchor for last-row dyadic interpolation is [Glazer, raw TeX around lines 1890–1975](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L1890-L1975), not lines 2000–2117, which begin the next analytic jet section.

## 1. Rational-generator audit and invisible axes

Over the cyclotomic coefficient field, valuation at any irreducible factor of a rational polynomial generator forces its exponent to be divisible by $N$ if a product is an $N$th power. Characteristic zero guarantees squarefree factorization after base extension, and distinct rational irreducibles remain coprime. For the remaining positive rational constant $r$, if an $N$th root is in the cyclotomic field then so is its positive root, since the field contains $\mu_N$. Every conjugate of this root is real, because complex conjugation commutes with the cyclotomic Galois group. Thus for odd $N$ the root is rational, and for even $N$ its square is rational. In the latter case the rational prime exponents are multiples of $N/2$, and their residual binary character lies precisely in the positive squareclass code of the cyclotomic field. Conversely all those codewords are realized by taking the appropriate square root and rational factors. The dual-annihilator proof in the mixed-prime note is valid. For the explicit signs use the odd Legendre characters on the selected primes, times the mod-$4$ character if an odd number of their $p^*$ classes have negative sign, and times the mod-$8$ character when the code includes $2$. The correction characters are used only when that modulus is available.

For a concrete orientation check take generators $(2,3)$ and $N=12$. The augmented code is spanned by the column $e_2$ (sqrt 3); the separate dyadic code is zero. Take $D=\operatorname{diag}(1,4)$ and $V=I$ in the global Smith convention $A=UDV$. If
\[
 U=\begin{pmatrix}1&0\\1&1\end{pmatrix},
\]
then $A=\left(\begin{smallmatrix}1&0\\1&4\end{smallmatrix}\right)$, the monomial values are $(6,81)$, and $U^{-1}e_2=e_2$ is invisible modulo 4. Indeed the observed translations are $(u_1+u_2,4u_2)$; fixing the latter can impose $u_2\bmod3$ but never its parity. The actual joint fibre images equal the separate-prime fibre images. If instead
\[
 U=\begin{pmatrix}0&1\\1&1\end{pmatrix},
\]
then $A=\left(\begin{smallmatrix}0&4\\1&4\end{smallmatrix}\right)$, the values are $(3,6^4)$, and $U^{-1}e_2=e_1$ is visible. The first observed translation is now $u_2$ and the fibre index is exactly two. Substituting $U^\mathsf T e_2=(1,1)^\mathsf T$ would incorrectly erase it.

One cannot discard individual code generators just because each has an invisible component. For $N=60$ with generators $(3,5)$, both rational primes give independent augmented code columns. Use $U=\left(\begin{smallmatrix}1&0\\-1&1\end{smallmatrix}\right)$ and $D=\operatorname{diag}(1,4)$. Their transformed columns are $(1,1)^\mathsf T$ and $(0,1)^\mathsf T$. Neither can constrain the observed scalar modulo two by itself, but their sum $(1,0)^\mathsf T$ can. The actual observed parity is the sum of the two augmented sign bits, and the fibre again has relative index two. Direct finite enumeration checks both signs of each condition in these examples.

The odd evaluation Smith calculation also checks. Monic Newton divisibility gives a diagonal list of column orders; after dividing, the chosen simplex evaluation submatrix is unimodular over $\mathbb Z_p$ (equivalently the rectangular divided column image is primitive). This wording does not claim that the rectangular columns span every evaluation row. Total-degree ordering is triangular since a nonzero entry requires every row node index to be at least its corresponding column index. Sufficient finite precision is obtained by making $k$ larger than all column orders, as changing representatives by multiples of $p^k$ then preserves the unit determinant after division.

## 2. A fixed cyclotomic base, with rational generators

Let the base field be $B=\mathbb Q(\mu_m)$, replace $F$ by $B(T)$, and set $\ell=\operatorname{lcm}(m,N)$. For positive rational generators the very same argument gives the binary code of positive rational squareclasses lying in $K=\mathbb Q(\mu_\ell)$ when $N$ is even, and no constraints when $N$ is odd. The sign characters are restricted to the cyclotomic automorphisms of $K$ fixing $B$, i.e. exponents $\chi\equiv1\bmod m$. The separate dyadic code when $N$ is even is now that of $\mathbb Q(\mu_{\operatorname{lcm}(m,2^{v_2(N)})})$, and its visible intersection may be strictly smaller than the joint visible code. Compatibility of the local cyclotomic exponents over $B$ is exactly the independent CRT conditions modulo $p^{\min(v_p(m),v_p(N))}$. For example over $B=\mathbb Q(i)$ and $N=6$, $W=3$ already has a joint codeword absent from separate modulus two: the fields are $B$ versus $\mathbb Q(\mu_{12})$.

At a prime $p$ dividing $m$, put $a=v_p(m)>0$. In the inverse-limit cyclotomic coordinate the full allowed set over $B$ is now $1+p^a\mathbb Z_p$, not all units. Whenever translations are unrestricted by parity, replace the cyclotomic term of the Smith formula by $a n+v_p(n!)$, using Newton nodes $1+p^aj$. At $p\nmid m$ the same old full-unit term applies. For finite precision the lower terms merely reduce this lattice modulo $p^k$. The positive-rational proof does not assume that a general base field other than cyclotomic has these exact compatible cyclotomic characters.

## 3. Nonrational constants can introduce an odd mixed-prime obstruction

A binary code or a claim of unconditional odd-prime freedom is false for arbitrary constants in a fixed cyclotomic base. A single non-torsion constant over $B=\mathbb Q(\omega)$, $\omega=\zeta_3$, already yields an odd **mixed** constraint. On $\mathbb F_7^\times$ choose the cubic character $\chi$ with $\chi(3)=\omega$, and put
\[
      t=\sum_{a\ne0}\chi(a)\zeta_7^a,\qquad
      g=t^3=7(2+3\omega^2).
\]
Under the automorphism $\zeta_7\mapsto\zeta_7^b$ over $B$, the nonzero sum $t$ is multiplied by $\chi(b)^{-1}$. To check the cube, the ordinary product identity gives $t^2=J(\chi,\chi)\tau(\chi^2)$ and $t\tau(\chi^2)=7$; the finite Jacobi sum $J(\chi,\chi)=2+3\omega^2$ follows by checking the five nonzero terms. Its integral norm is seven. Consequently $g$ is not a cube in $B$, because every cubic root would differ from $t$ by an element of $\mu_3\subset B$ whereas $t$ transforms nontrivially. Separate modulus three has the full translations.

At $N=21$ take $\alpha^{21}=g$ with $\alpha^7=t$ and compatible $\zeta_{21}^7=\omega$. The joint cyclotomic field is $K=B(\mu_7)$, and an automorphism above $b$ with translation $\zeta_{21}^u$ must satisfy
\[
                     \omega^u=\chi(b)^{-1}.
\]
For the identity cyclotomic automorphism it forces $u\equiv0\bmod3$, unlike the separate modulus three orbit. The seven-primary direction is free: the two primes over seven split in $B$, and valuations of $g$ there are one and two (norm of the Jacobi sum is seven). On extension to $K$ these are six and twelve by total local ramification of the seventh cyclotomic extension. Thus $t$ has respective integral valuations two and four, and its seventh root generates degree seven over $K$. The projected index for the monomial $W=g$ is exactly three. This example has neither a rational-generator dependence nor a torsion constant: it uses the single nonrational constant $g$ of norm $7^3$.

The same argument gives an example at every odd prime $p$. For an odd prime $q\equiv1\bmod p$, take an order-$p$ character modulo $q$, let $t$ be its Gauss sum, put $B=\mathbb Q(\mu_p)$ and $g=t^p$. The eigencharacter ensures $g\in B$ and $t\notin B$, and $|g|=q^{p/2}$ confirms that $g$ is nontorsion and nonrational. At $N=pq$ the joint $p$-coordinate is pinned by that order-$p$ eigencharacter. The $q$-coordinate remains free: $t$ and its conjugate are integral and multiply to $q$; as $q$ splits in $B$ and is totally ramified of degree $q-1$ on adjoining $\mu_q$, there is a prime at which $0<v(t)<q$ in integer normalized valuation. Thus $t$ is not a $q$th power in the joint cyclotomic field. The relative mixed index is exactly $p$ in this family.

For general constants work instead with the full exponent annihilator $D_N\subset(\mathbb Z/N)^g$ of radicand relations, consisting of all $a$ for which $\prod_i g_i^{a_i}\in K^{\times N}$. At fixed cyclotomic automorphism $\sigma$, translations satisfy exactly
\[
          \zeta_N^{\langle u,a\rangle}
          =\sigma(\prod_i\alpha_i^{a_i})/\prod_i\alpha_i^{a_i}
           \qquad(a\in D_N,\quad \alpha_i^N=g_i).
\]
The displayed product on the right belongs to $K$ because the field contains all $N$th roots of unity. Kummer duality or finite double annihilation proves exactness; the equations are no longer binary. For the monomial projection with kernel $J$, the visible equations are exactly $D_N\cap J^\perp$. With the global integral Smith form, in transformed coordinates $J^\perp$ consists of columns whose entry $i$ is divisible by $\gcd(N,d_i)$ on a nonzero diagonal factor and zero elsewhere. Embed the separate primary annihilators by multiplication by $N/p^k$ for $p^k\parallel N$ (use compatible local radicals $\alpha_i^{N/p^k}$). Their sum $D_{\mathrm{sep}}$ is contained in $D_N$. Once the cyclotomic characters themselves are compatible, the relative projected index is
\[
          \frac{|D_N\cap J^\perp|}{|D_{\mathrm{sep}}\cap J^\perp|},
\]
and the discrepancy group of translation fibres is dual to the quotient of these two constraint groups. An arbitrary algebraic base can impose its own cross-prime restrictions on cyclotomic exponents; this formula is conditional on compatibility of those exponents before the radical constraints.

**Independent exact controls.** The checker verified the visible, invisible, and linear-combination projected fibres above at moduli $12,60$, the cubic Gauss/Jacobi identities and all six eigencharacters inside $\mathbb Z[x]/\Phi_{21}$, and 144 complete Smith controls on simplex grids with unrestricted and fixed-base cyclotomic coordinates. These are finite checks, not substitutes for the Galois or divisibility proofs.

[Exact checker](../../computations/check_glazer_mixed_code_audit.py).
