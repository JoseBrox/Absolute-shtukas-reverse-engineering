# Quadratic prime moments at polynomial discriminant

**Status.** The previous affine cube yields exact finite sign independence at logarithmic discriminant \(O((\log x)^2)\). Here actual squarefree discriminants of polynomial size give a sharper power estimate. Two methods are distinct: elementary approximate higher moments with a prescribed split \(q\), and the quadratic large sieve at much smaller discriminant, with most \(q\) available. Neither method supplies an estimate in a fixed field at unbounded scales.

## 1. Audit of the exact cube

In the preceding quadratic-cube note the avoidance condition is imposed on the integer progression \(a_i=u_i+8q n\), not on \(a_i\)'s residue as an independently selectable formal character. A retained divisibility class has progression step \(8q b\); if \((b,m_S)>1\) its Jacobi character is identically zero, and otherwise the step is a unit modulo \(m_S\). The Bonferroni error really counts original progression points, with at most one error per divisibility class. Since \(Z\le x^{B+2}\), the displayed fixed exponent \(D>(B+2)(r+k/2)+2\) dominates both the remainder \(Z^r/Y\) and the Gauss error \(Z^{r+k/2}\log(2Z)/Y\). Each generator then has
$$
 \log d_i\le (D+B)\log x+O(\log\log x),
$$
and \(h+1=O_{B,k}(\log x)\), so the logarithmic discriminant bound follows even if every squarefree product retains all its prime factors. All private markers are below the active range and the modulus \(8q\) stays coprime to every sieve prime. Division by odd squares preserves the square unit class mod \(8q\).

For the polynomial window \(t\in[x,x^A]\), with \(q\in[x^A,2x^A]\), the fixed truncation \(Z=q x^{2A}\) has \(Z\le2x^{3A}\); one therefore reruns the construction with a polynomial exponent depending on \(A\), rather than invoking the single-scale constants unchanged. On the common active set \(P\) with lower endpoint \(L=x^{1/3}\), below \(L\) the deterministic error is \(O_A(x^{1/3}\log t/t)\le O_A(t^{-2/3}\log t)\), above \(Z\) it is \(O(qt/Z)\le O(t^{-1})\), and the fixed \(q\) costs \(O_A(\log t/t)\). The derivative sum underlying the previous net is indeed \(O(1/t)\) with a constant independent of \(q\): \(\sum_p\log p\,|K'_t(p)|\ll1/t\) and \(q\sum_p\log p\,|K'_{qt}(p)|\ll1/t\). This follows by the two derivative branches and Chebyshev as in the band note. The geometric summation over dyadic scale blocks gives \(O((\log x)^j x^{\delta-j(1-2\delta)})\) when its exponent is negative. In particular no additional factor depending on \(q\) or a polynomial number of blocks was hidden. These are checks of that proof, not distinct new claims about exact independence.

## 2. Elementary polynomial-height family with a prescribed split prime

Fix \(A\ge1\), \(U=x^A\), a prime \(q\in[U,2U]\), \(P=\{p:x^{1/3}\le p\le Z=q U^2,\ p\ne q\}\), and a fixed even moment order \(k\). Take squarefree integers
$$
 \mathcal D(q,H)=\{D=1+8q n:1\le n\le H,\ D \text{ squarefree}\},\qquad H=\lceil x^C\rceil .
$$
Each \(D\) is the discriminant of a distinct real quadratic field in which 2 and \(q\) split. Set \(D_{\max}=1+8qH\). The usual identity \(\mathbf1_{D\ {\rm squarefree}}=\sum_{d^2\mid D}\mu(d)\) and counting one residue class of \(n\) modulo \(d^2\) for \((d,8q)=1\) give
$$
 |\mathcal D(q,H)|=H\prod_{p\nmid 8q}(1-p^{-2})+O(\sqrt{D_{\max}}).
$$
Extending the main term past \(\sqrt{D_{\max}}\) costs \(O(H/\sqrt{D_{\max}})\), already within the displayed error. The main proportion is bounded below by the absolute constant \(1/\zeta(2)\); take \(H\gg q\).

Let \(S,E\subset P\) be disjoint, \(1\le |S|\), and \(|S|+|E|\le k\). Put \(\chi_S(D)=\prod_{p\in S}(D/p)\), \(m=\prod_{p\in S}p\), and retain \(\prod_{p\in E}\mathbf1_{p\nmid D}\). For any integer \(1\le R\le\sqrt{D_{\max}}\) their normalized correlation on the squarefree family is bounded by
$$
 O_k\left(\frac{R\sqrt m\log(2m)}{H}+\frac1R+\sqrt{\frac qH}\right).
$$
To see this, expand the squarefree indicator, and truncate at \(d\le R\). The absolute tail count is at most \(\sum_{R<d\le\sqrt{D_{\max}}}(H/d^2+1)\). For the retained sum expand the unit conditions at \(E\) by inclusion-exclusion. Each term is an interval of a progression for \(D\) subject to \(d^2\mid D\), divisibility by the chosen subset of \(E\), and \(D=1+8qn\). If any of these divisors shares a prime with \(m\) the Jacobi character vanishes. Otherwise the progression step is a unit modulo \(m\). The Gauss/Pólya–Vinogradov bound used in the cube note applies to each of the at most \(2^kR\) progressions. Repeated primes in \(d\) and in \(E\) just use a least common multiple, with no change to coprimality with \(m\). Divide by the squarefree count.

For any requested \(J>0\), choose \(R=\lceil x^{J+1}\rceil\) and then a fixed \(C\) larger than
$$
 2J+A+3\quad\hbox{and}\quad 2J+3+3Ak/2 .
$$
Since \(Z\le2x^{3A}\), the displayed correlation is \(O_{A,k,J}(x^{-J})\), with \(D_{\max}=O_A(x^{A+C})\). This is approximate independence, not the exact Rademacher identity in the cube.

Let \(a_p(t)=\log p\,[K_t(p)-K_{qt}(p)]\), \(V(t)=\tfrac14\sum_{p\in P} a_p(t)^2\asymp_A\log t/t\), and \(S_D(t)=\tfrac12\sum_{p\in P}a_p(t)(D/p)\). For any \(2j\le k\), even powers at repeated primes are unit indicators; the correlation estimate therefore gives
$$
 \mathbb E S_D(t)^{2j}
 \le (2j-1)!!,V(t)^j + O_{A,k,J}\big(x^{-J}(\log t)^{2j}\big).
$$
All-even terms are at most the ordinary independent sign moment because their expectation is at most one. Other terms have a nonempty odd-exponent support; use the estimate above and \(\sum_p a_p(t)=O_A(\log t)\) from the rational kernel comparison. Taking \(J>Aj+2\) makes the second term negligible on all \(x\le t\le U\). For the variance lower bound, a unit indicator at \(p\) has expected value \(1-O(1/p+1/H)\) by counting the progression and dividing by the squarefree count. Thus \(\mathbb E S^2=(1+o(1))V(t)\) uniformly. The first moment is \(O(x^{-J}\log t)\), and the fourth is at most \((3+o(1))V(t)^2\); the earlier interpolation/Cauchy–Schwarz argument then gives positive proportions of both signed deviations at the square-root scale.

**Ramification does not undo the transfer.** For odd \(p\) and squarefree positive \(D\), the true split indicator has
$$
 w_{1,D}(p)-\tfrac12=\tfrac12\{(D/p)-\mathbf1_{p\mid D}\}.
$$
There are at most \(\log D/\log(x^{1/3})=O_{A,k,J}(1)\) ramified primes in \(P\). Each active coefficient \(a_p(t)\ll_A(\log t)^2/t\), directly from the two branches for \(K_t\) and \(a_p\le\log p K_t\). The total ramified correction is consequently \(O_{A,k,J}((\log t)^2/t)\), uniform on the family and smaller than the variance scale. The earlier discarded low, high, and split-parameter terms cost \(O_A(t^{-2/3}\log t)\). The same Markov-plus-net proof therefore gives any desired power exceptional fraction, for any fixed \(\delta<1/2\), throughout \([x,U]\) in a single chosen field and with the prescribed \(q\). In contrast to the exact cube, here \(\log|\mathrm{Disc}|=O_{A,k,J}(\log x)\). Constants may depend on the target exceptional exponent and there is no assertion of exact symmetry or zero off-diagonal moments.

## 3. Shorter discriminants by the quadratic large sieve

Fix \(A\ge1\), \(U=x^A\), \(0<\gamma<1\), and take all squarefree \(1<D\le Y=U^\gamma\) with \(D\equiv1\pmod8\); there are \(N\asymp Y\) such fields by the same squarefree count with modulus 8. Fix \(q\in[U,2U]\) for now. Use [Heath-Brown, *A mean value estimate for real character sums*, Theorem 1](https://matwbn.icm.edu.pl/ksiazki/aa/aa72/aa7234.pdf#page=2): for odd squarefree indices \(m,n\),
$$
 \sum_{m\le M}^{*}\left|\sum_{n\le N_0}^{*} b_n(n/m)\right|^2
 \ll_\nu (MN_0)^\nu(M+N_0)\sum_{n\le N_0}^{*}|b_n|^2
 \quad(\nu>0).
$$
When \(D\equiv1\pmod8\), \((D/p)=(p/D)\) by reciprocity; this holds also at common factors since both sides are zero. Coefficients supported at odd primes meet the theorem's squarefree hypothesis. The average over our restricted D-family is bounded by the unrestricted nonnegative sum divided by \(N\asymp Y\).

For \(t\in[x,U]\), use \(a_p(t)\) and the fixed active set from §2. Both \(|a_p(t)|\) and \(|t\partial_t a_p(t)|\) are bounded by \(2\log p K_t(p)\): for the derivative use \(0\le -tK'_t(p)=K_t(p)-\Phi'(t/p)/p\le K_t(p)\), and \(K_{qt}(p)\le K_t(p)\). In a dyadic prime interval \((W,2W]\) either coefficient's squared norm is therefore at most
$$
 \ll\begin{cases}
 W\log(2W)(1+\log(t/W))^2/t^2,& W\le t,\\
 \log(2W)/W,& W>t .
 \end{cases}
$$
If a block straddles \(t\), both formulas give the same order. These estimates follow by the piecewise kernel and Chebyshev. Multiplication by the quadratic-sieve factor \(1+W/Y\) gives \(O(\log(2W)(t^{-1}+Y^{-1}))\) in each block: for \(W\le t\) absorb the logarithmic square into \(W/t\) or \((W/t)^2\). There are \(O_A(\log x)\) blocks and \(YZ\ll_A x^{A(3+\gamma)}\). Cauchy–Schwarz across the blocks and the sieve yield for every fixed \(\epsilon>0\)
$$
 \mathbb E_D |S_D(t)|^2 + \mathbb E_D |t S'_D(t)|^2
 \ll_{A,\gamma,\epsilon} x^\epsilon(t^{-1}+Y^{-1}),
$$
uniformly in \(q,t\), taking \(\nu\) sufficiently small and absorbing the fixed powers of logs.

**No power loss for a continuum of windows.** For each dyadic scale interval \([y,2y]\) meeting \([x,U]\), restrict to its intersection \(I\). To avoid a short final intersection, one may take full dyadic intervals with upper endpoint at most \(U\) and use \([U/2,U]\) for the last overlap (take \(A=1\) as the single-scale case). For any differentiable function \(f\) on such an interval \(I\) of length comparable to \(y\), choose a point where its squared value is at most its average, and apply Cauchy–Schwarz to the integral of \(f'\). This gives
$$
 \sup_I |f|^2\le \frac{2}{|I|}\int_I |f|^2+2|I|\int_I |f'|^2 .
$$
Thus the mean supremum square of \(S_D\) on the scale block has the same bound \(O(x^\epsilon(y^{-1}+Y^{-1}))\) as a single point, with no factor \(y^\delta\) from a net. Markov and geometric summation give, for \(0<\delta<\gamma/2\), an exceptional fraction at most
$$
 O_{A,\gamma,\epsilon,\delta}\left(x^\epsilon\big[x^{2\delta-1}+U^{2\delta-\gamma}\big]\right)
$$
for exceeding a fixed multiple of \(t^{-\delta}\) at any \(t\in[x,U]\). Here \(\delta<1/2\) automatically. As \(\log D=O_{A,\gamma}(\log x)\), the deterministic ramification and cutoff corrections of §2 still apply, so this is a bound for the true centered paired moment. For each passing field the paired weighted sum on every finite prime set is bounded above by half the full rational moment plus this error, by positivity.

**The same auxiliary prime can be required to split.** In the same sieve now put \(m=q\) and let the coefficients on squarefree \(n=D\) select the family \(1<D\le Y, D\equiv1\pmod8\). The Legendre convention is now exactly \((D/q)\). The PNT gives \(\#\{q\in[U,2U]\}\asymp U/\log U\); normalizing the sieve bound over those primes gives
$$
 \operatorname*{mean}_{q\in[U,2U]}\left|\operatorname*{mean}_{D}(D/q)\right|^2
 \ll_\epsilon U^{-\gamma+\epsilon}.
$$
Hence all but a power-small fraction of those \(q\) split in \((1/2+o(1))N\) family members. There is no ramification at any such \(q\), since \(Y<U\). For each of these primes the passing fraction *conditioned on q splitting* still has the same power exceptional order, because the divisor \(\#\{D:q\text{ splits}\}\) is \(\asymp N\). This gives actual discriminants as small as \(U^\gamma\), a fixed \(q\) shared on the passing slice, and a single passing field for the full polynomial range. It does not claim optimality of the condition \(\gamma>2\delta\) or that the field or prime can be held fixed while this construction's scale parameter grows. The smaller-height mean-square argument imports Heath-Brown's theorem; the higher-moment prescribed-q argument in §2 does not.

**Rational baseline, if supplied separately.** If the rational Chebyshev function satisfies \(\vartheta(v)=v+O(v^\beta\log^K(2v))\) for \(0<\beta<1\), then the unweighted full prime moment is \(4\log(X/t)+O(t^{\beta-1}\log^K(2t))\), uniformly for \(X\ge t\). Indeed \(\int_0^R K_t(v)dv=\int_0^{R/t}\Phi(1/u)du\), and subtraction at \(X\) followed by \(R\to\infty\) gives \(4\log(X/t)\) from \(\Phi(1/u)=4/u+O(u^{-2})\); the integral at zero converges. Integrate the Chebyshev remainder by parts using \(|\partial_v K_t(v)|=1/(tv)\) for \(v\le t\) and \(\le4/v^2\) beyond \(t\); both boundary terms vanish. Thus an externally supplied rational RH upgrades the centered finite-family conclusions to the literal source main term \(2\log q\) at the named power scales. No rational RH or fixed-field comparison is proved here.

**A discrete lower threshold for the exception rate.** An apparently stronger power-exception statement at subpolynomial height, if made for the nested family of *all* squarefree \(1<D\le Y(x)\), \(D\equiv1\pmod8\), \(Y(x)\to\infty\), would cease to be only a finite-family result. Indeed a uniform exceptional fraction \(O(x^{-a})\) gives **no** exceptions eventually whenever \(Y(x)=o(x^a)\). In particular this applies to any \(a>0\) at subpolynomial height, or to \(a>\gamma\) at height \(Y(x)=x^\gamma\). If the estimate is the centered two-sided compact-band power bound at scale \(x\), every fixed \(D\) in the nested list then satisfies that estimate eventually. The previous nonvanishing Mellin filter gives holomorphic continuation of the nontrivial character's prime logarithmic derivative to \(\Re w>1-\delta\), and the absolutely convergent prime-power remainder gives a nonvanishing holomorphic continuation of its L-factor there. Available for all \(\delta<1/2\), this implies GRH for those quadratic character L-functions by their functional equations, without a rational RH assumption. The observation only applies to a nested list that eventually contains each specified field, not to an arbitrary moving or thin subfamily, nor to a bound on a sparse range of scales. It explains a meaningful arithmetic boundary of pushing both height and exception exponents simultaneously, not an independence or impossibility theorem.

**Verification boundary.** The original and renamed Alpöge moment definitions and the auxiliary split condition are as in the preceding note. The squarefree progression count and the Jacobi moment with nonunit even-power factors are tested by exact finite arithmetic, not by asymptotic numerical estimation. No Lean replay.

**Exact control.** The [reproducible finite checker](../../computations/check_quadratic_small_height.py) was rerun with Python 3.12.16; these finite checks are not asymptotic evidence used in place of proofs.
