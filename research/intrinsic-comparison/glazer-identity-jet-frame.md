# A finite integral jet frame for nonlinear tests on the exponential graph at its identity

**Status and source.** One local effectivity transfer. Glazer's [*Primitive Recursive Schanuel*, pinned TeX, lines 4192–4265](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L4192-L4265), SHA-256 `7c1efc131171eb39159f5b874516e597a1581bb73b8d4954b64fa7f533b403d7`, encodes tests in a coordinate and its exponential on a graph, bounding isolated or regular points using correction and germ results. Here one supplied identity chart admits a **direct primitive-recursive sign, separation and contact certificate for nonlinear tests, including singular contact**. The project already treats affine logarithmic tests on positive algebraic endpoints in CP-294 and general integral projection cutoffs in CP-257. This construction allows mixed powers of the argument and its exponential, near the identity rather than throughout the real graph. Its same integral derivative matrix gives an explicit marked cost simultaneously at all primes. The interpolation used is classical Hermite interpolation and the annihilator is a classical constant-coefficient ODE, not new general results about either.

## Local graph theorem

Choose distinct integers \(a_i\), positive multiplicities \(m_i\), \(d=\sum_i m_i\), and \(A=\max_i|a_i|\). The marked polynomial tests, Laurent in \(W\) if needed, are
\[
 f(x)=\sum_i\sum_{j=0}^{m_i-1} c_{ij}x^j e^{a_i x},
 \qquad c_{ij}\in\mathbb Z.
\]
These are restrictions of actual tests in \((Z,W)\) to \((x,e^x)\), not formal algebraic relations substituted for \(x\). Negative \(W\)-exponents can be cleared by a power of \(W\), nonzero on the graph. Use the first \(d\) ordinary derivatives at zero as measurements. The integer matrix \(E\) with rows \(n=0,\ldots,d-1\) has entry zero for \(n<j\) and otherwise \(j!\binom{n}{j}a_i^{n-j}\), with the usual zeroth-power convention.

For every nonzero test its contact order \(\ell\) is the order of the first nonzero measured derivative and is at most \(d-1\). After dividing each column by \(j!\), the transpose maps a polynomial of degree \(<d\) to its truncated expansions at \(a_i\). These residues determine it over \(\mathbb Q\) by coprimality of the \((T-a_i)^{m_i}\), so \(E\) is invertible. Conversely the first \(d-1\) rows always have a nontrivial rational kernel; clearing denominators gives an integral test of contact **exactly \(d-1\)**, also for \(d=1\). Higher derivatives yield no additional integral row information: \(f\) is annihilated by the monic integral differential polynomial \(\prod_i(\partial_x-a_i)^{m_i}\). Its integral recurrence expresses every later derivative in the first \(d\).

Put \(H=\max(1,\max_{i,j}|c_{ij}|)\), \(M=\max(1,A)\), and
\[
 R=\frac{1}{4dH\,\min(3^A,M^d)\,(d-1)!}.
\]
For every complex \(0<|x|\le R\) and nonzero test of contact order \(\ell\),
\[
                         |f(x)|\ge\frac{|x|^\ell}{2\ell!}.
\]
To see this directly, the Taylor coefficient of \(x^n\) in \(x^j e^{a_i x}\) is zero for \(n<j\) and is \(a_i^{n-j}/(n-j)!\) otherwise. Its modulus is bounded both by \(3^A\) and by \(M^n\). Thus the tail beyond \(\ell\) is at most \(2dH\,3^A|x|^{\ell+1}\) for \(|x|\le1/2\), and at most \(2dH\,M^{\ell+1}|x|^{\ell+1}\) for \(M|x|\le1/2\). Both prerequisites hold at the chosen radius. Using \(\ell+1\le d\), the smaller available bound is at most \(|x|^\ell/(2\ell!)\). The leading Taylor term has modulus at least \(|x|^\ell/\ell!\) because \(f^{(\ell)}(0)\) is a nonzero integer. For fixed \(d,H\) the reciprocal radius now grows at most polynomially in \(A\). For real \(x\), the sign is therefore the sign of \(f^{(\ell)}(0)x^\ell\). A whole height-bounded box of tests uses the same radius and the same \(d\) jets. If \(|x|\ge2^{-s}\) there as well, a common nonzero bound is \(2^{-s(d-1)}/[2(d-1)!]\) for \(s\ge0\). For rational coefficients, clear the stated common denominator and divide the final lower bound accordingly. Bounds are primitive recursive by bounded integer operations. Concretely \(e^{2x}-(2+x^2)e^x+1\) has \(d=5\) and first derivatives \(0,0,0,0,2\): full order four in a genuinely mixed nonlinear test. This gives fixed-center separation and excludes zeros in the chosen punctured disc; it does not bound all zeros in an arbitrary input box.

## One primitive direction and one rational input for the whole test box

The same jet proves a multivariate finite selection result. Fix the number \(r_0\ge1\) of graph coordinates, a total degree bound \(D\) in their arguments \(Z\), a Laurent exponent bound \(|\nu_i|\le N\) in their graph coordinates \(W\), and an integer coefficient bound \(H\ge1\). Choose
\[
 q=\max(2,D+1),\qquad K=2+2\max(H,N),\qquad
 v_1=1,\quad v_i=K^{q^{\,i-2}}\quad(2\le i\le r_0).
\]
This direction is primitive because \(v_1=1\). It separates the bounded coefficient box after restriction along \((Z_i,W_i)=(v_i t,e^{v_i t})\). Indeed the frequencies \(a_\nu=\nu\cdot v\) are distinct: a difference evaluates at \(K\) a polynomial in distinct powers with integer coefficient magnitudes at most \(2N<K-1\), so a nonzero leading term dominates all lower powers. For a fixed \(\nu\) and total argument degree \(j\), a homogeneous coefficient on the line is
\[
  \sum_{|\alpha|=j} c_{\alpha,\nu}
       K^{\sum_{i=2}^{r_0}\alpha_i q^{i-2}}.
\]
The exponents in this sum are distinct by radix \(q\) and the fixed total degree (which recovers \(\alpha_1\)). The same leading-term argument detects any nonzero coefficient difference, now bounded by \(2H\). Therefore no distinct bounded polynomials have the same jet on this chosen ray. This is finite separation, not injectivity of the coefficient *lattice* of unbounded height.

One rational input tuple gives **distinct values for all distinct boxed tests**, with a common primitive-recursive gap. Set
\[
 \begin{split}
 d&=(2N+1)^{r_0}(D+1),\qquad A=N\sum_i v_i,\qquad
 V=\max_i v_i,\qquad M=\max(1,A),\\
 H'&=2H\binom{r_0+D}{D}V^D,\qquad
 t=\frac{1}{4dH'\,\min(3^A,M^d)\,(d-1)!}.
 \end{split}
\]
Use multiplicity \(D+1\) for each frequency even if some coefficients vanish. Every bounded difference restricts to a nonzero test of height at most \(H'\). At this one \(t\), the separation is at least \(t^{d-1}/[2(d-1)!]\) for every unequal pair. Its sign is read from the first nonzero integer derivative. The selected arguments \(v_i t\) are rational; their graph coordinates \(e^{v_i t}\) are real and are not assumed rational. The choice of \(v,t\) and the precision precedes the choice of a pair of bounded tests. Projection onto a subset of the chosen graph coordinates just restricts the tests: the same tuple and gap continue to work on those literal coordinate restrictions. General integral changes of presentation that blow up degrees or heights do not preserve the bound without accounting for the new box.

This selector is free to choose its input. In contrast, [Glazer's main theorem, lines 203–225](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L203-L225) starts at an arbitrary supplied complex tuple, permits bounded algebraic rather than just integer coefficients, and requires a common nearby corrected point and independent relation rows. The [Peano numerical formulation, lines 203–247](https://github.com/elliotglazer/peano-proofs/blob/4aa5f754bbace47d3ea7793a054ec2d2ddf68df7/releases/v1.28.0/schanuel-isigma1.tex#L203-L247) quantifies over prescribed rational complex inputs. Our construction supplies neither assertion. In particular these chosen arguments all lie on a rational line. For \(r_0\ge2\), the polynomial \(K Z_1-Z_2\) vanishes there; its coefficient \(K\) deliberately exceeds \(H\) (and if \(D=0\) the relation also exceeds the degree bound). There is no transcendence-degree conclusion, fixed witness for unbounded heights, or substitution for the general Peano quantifiers.

## Exact marked row cost from the same frame

For a fixed label \((i,j)\), define \(B_i(T)=\prod_{s\ne i}(T-a_s)^{m_s}\) and \(d_h=[U^h]1/B_i(a_i+U)\) for \(0\le h<m_i-j\). Let
\[
 \Delta_{ij}=j!\operatorname{lcm}_{h<m_i-j}\operatorname{den}(d_h),
 \qquad \operatorname{den}(0)=1.
\]
Then \(\Delta_{ij}\) is the **least integer denominator of the exact rational linear extractor** for \(c_{ij}\) from the \(d\) integral derivatives. The polynomial having all Hermite residues zero except the scaled \(U^j\) residue \(1/j!\) at \(a_i\) is
\[
 P_{ij}(T)=\frac{(T-a_i)^j B_i(T)}{j!}
   \sum_{h=0}^{m_i-1-j}d_h(T-a_i)^h.
\]
Its ordinary coefficients are the \((i,j)\) row of \(E^{-1}\), by the derivative formula. At any prime \(p\) their minimum \(p\)-valuation before dividing by \(j!\) equals \(\min_h v_p(d_h)\): integer translation is unimodular; multiplication by a monic integer polynomial preserves minimum valuation by reducing the scaled primitive polynomials modulo \(p\) and using that \(\mathbb F_p[T]\) is a domain. Taking \(v_p(0)=\infty\), the nonzero \(d_0=1/B_i(a_i)\) ensures this minimum is at most zero. This proves the claimed least denominator without choosing any prime or splitting the integer model. A common shift of all frequencies preserves the denominator; deletions or changes of frequencies require using their own factors.

Let \(J\) be the row index corresponding to \((i,j)\). For \(p\)-adic input coefficients and desired precision \(p^k\) with \(k\ge1\), directional denominators give the guaranteed derivative depth \(k+v_p(\Delta_{ij})\). **Independent noise versus realizable jets matters.** Choose a local Smith form \(E=U\operatorname{diag}(p^{s_t})V\) with \(U,V\) integral invertible, and put \(b_t=v_p((V^{-1})_{Jt})\). The least \(n\ge0\) at which any two realizable jet vectors congruent modulo \(p^n\) have named coefficients congruent modulo \(p^k\) is
\[
 n_*=\max_{t:b_t<k}\{s_t+k-b_t\}.
\]
Indeed the set of coefficient differences with jet divisible by \(p^n\) is \(V^{-1}\operatorname{diag}(p^{\max(0,n-s_t)})\mathbb Z_p^d\). Each selected coordinate vanishes modulo \(p^k\) precisely under the displayed inequalities; one column attains any failure. A unit appears in each row of \(V^{-1}\), so the maximum is nonempty. To locate the exact stabilization of that named cost, put \(e=v_p(\Delta_{ij})\). Then \(e=\max_t(s_t-b_t)\): multiplication on the right of the inverse row by the integral unimodular \(U^{-1}\) preserves its minimum valuation, which is \(-e\). Hence the first \(k\ge1\) from which \(n_*=k+e\) is
\[
                  k_{\mathrm{stab}}
                     =1+\min\{b_t:s_t-b_t=e\}.
\]
Indeed the \(k+e\) term is present exactly when some maximizing index has \(b_t<k\); before this every available term is strictly smaller. In particular \(k_{\mathrm{stab}}\le \max_t s_t-e+1\).

The realizable threshold can also be expressed without a chosen Smith basis. Put \(C=\mathbb Z^d/E^{\mathsf T}\mathbb Z^d\), \(u=[\mathbf e_J]\), and \(C_{(p)}=C\otimes\mathbb Z_p\). Necessarily \(n\ge k\), as is seen by testing the coefficient difference \(p^n\mathbf e_J\). At such \(n\), jets at depth \(n\) determine the marked coefficient mod \(p^k\) exactly when
\[
                         p^{n-k}u\in p^n C_{(p)}.
\]
Indeed this membership means \(p^{n-k}\mathbf e_J\in E^{\mathsf T}\mathbb Z_p^d+p^n\mathbb Z_p^d\). In the \(V^{-\mathsf T}\) coordinates of the Smith decomposition it reads \(n-k+b_t\ge\min(n,s_t)\) for every index, which is automatic if \(b_t\ge k\) and otherwise is precisely the inequality for \(n_*\). These are integral jet congruences, not claims about convergence of the \(p\)-adic exponential.

**The small-depth distinction is real in the graph frame.** For \(f=a+(b+cx)e^{2x}\) the three jets are \(a+b,2b+c,4b+4c\). The exact extractor for \(c\) is half the final jet minus the middle jet; it costs denominator 2. But modulo 2 the middle jet alone gives \(c\). For \(k\ge2\) take \(a=2^{k-2},b=-2^{k-2},c=2^{k-1}\); the jets are \((0,0,2^k)\). Thus the least depth for this mark is 1 at \(k=1\) and \(k+1\) thereafter. The rational extractor denominator is not the least local cost at every depth.

**Residues, not just pairwise collision depths.** For multiplicities \((2,1,1)\) and frequencies \((0,5,10)\) or \((0,5,-5)\), all three pairwise differences have the same 5-adic valuation 1. Yet extracting \(c_{0,0}\) costs denominator 500 in the first case (\(d_0=1/50,d_1=3/500\)) and 25 in the second (\(d_0=-1/25,d_1=0\)). The eventual extra digits differ, three versus two. These local prices concern the named coefficient, not just an unlabelled lattice determinant.

**Scope and reproduction.** This does not reproduce general Schanuel, its Peano sentence, an arbitrary-center isolated-value theorem, or arbitrary changes of physical alphabet; it does not identify a polynomial test basis with the project's six physical active coordinates. It specializes CP-257's finite arithmetic jet methodology on concrete nonlinear CP-294-excluded graph tests and supplies an archimedean local certificate from the very same jet. No source correction, Schanuel or transcendence conjecture is used. Run the [companion checker](../../computations/check_glazer_identity_jet.py) with Python 3 (standard library only). It compares exact rational inverse-row denominators with the truncated-reciprocal formula in 375 node/multiplicity systems, checks higher-row recurrences and the sharp nonlinear contact example, and enumerates 831 bounded homogeneous coefficient configurations. Independent finite controls verify 203 dual-cokernel/primal-kernel congruence agreements and 28 rational partial-sum enclosures at the sharpened radius. The uniform estimates and the exact stabilization formula are proved above, not inferred from sampling.
