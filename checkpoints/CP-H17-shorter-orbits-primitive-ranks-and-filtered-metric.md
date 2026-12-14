# CP-H17 — Shorter-orbit equivariance, primitive Pell ranks and exact filtered metric

H-014 / F0.7a-H / F0.5c-H / F0.7b / G-Amp. Starting H16 104c0488026c39d1c48fc14a76a2a2913e5c1e24; main CP-094 5424fb5f2cf12c26c53321631d9df8d22c049423. H-014 acknowledged, issue #18 scope comment 7703856218. Read operative CURRENT/H/D/C/E/T, AGENTS, WORKFLOW, MASTER_PLAN, STATUS, README; CP-094 scoped H16 review and CP094-H. Initial C49 eb3d2310e1c04dd82e24ff97e72ccfad67030d28, E37 3c27f9d9a22d711433ffa152efd579efe1e1429a, T06 4f00ec085b2ba9b843d31b3e7d8278aee5a777bd; refreshed C50 9f27755f5d952b7c66e4b7881cf335d6250b277e (AP224–226), E38 20c6382730916f85a5c6bd999737b6d1acd3440a (RA232–235), T06 unchanged; read their replies. F0.7b remains top project priority; independent critical lower size remains H's highest arithmetic objective. No assumed weak abc/Szpiro or external arithmetic tensor comparison axiom.

## New results (proved at their stated scopes, independent review pending)

1. [AHE68](../research/arithmetic-hodge-extension/51-prime-power-equivariant-shorter-orbits.md) — **Genuine prime-power equivariant derived lower bounds beyond the free-orbit chamber.**

   Retain AHE66's actual conductor ideal J=(pi,T) over A[T], residue p, e=v_pi(p), c(i) the least scalar exponent of a genuinely symmetric-group-equivariant derived return to its full derived tensor. Restrict to C_(p^a) with q regular cycles and r fixed sites, i=q p^a+r. In the actual grade-l tensor resolution filter by number h of moved non-x factors. The h-th quotient decomposes into induced complexes from the actual support stabilizers, whose orders divide h. Thus for l=2p-1, a>=2, only h=p can have nonfree orbits. The lower strata and the later strata are perfect over the group ring. The actual augmentation is divisible on the all-moved-x subcomplex by pi^((l-r)_+), and on the h<=p subcomplex by pi^((l-r-p)_+). After dividing the latter common factor and reducing the target modulo pi^b, with b=min(p,(l-r)_+,(a-1)e), it factors through the h=p induced stratum in the perfect quotient. The genuine induced-counit Tate transfer from each stabilizer has index divisible by p^(a-1), hence vanishes on the reduced trivial target. This retains the shorter-orbit stratum, rather than assuming it free. The exact coefficient sequence then gives
\[
 c(i)\ge\min\{ae,(p-1-r)_++\min(p,(2p-1-r)_+,(a-1)e)\}.
\]
   In particular c(4)=min(2e,3) at residue 2 for all e, c(8)=3 for p=2,e=1, and c(9)=4 for p=3,e=2. These match AHE66's actual upper bounds. For p^a<=i<p^(a+1), e<=p-1-r and ae<=2p-1-r (r<=p-2), get c(i)=ae. At full k=p^(a+1)-1 all binomial factors are units; if e<=p-1 and ae<=2p-1, the full genuine equivariant exponent is exactly ae. Examples (p,e,k)=(2,1,15),(3,2,26),(3,1,728) have exact exponents 3,4,5 respectively, beyond the previous free-orbit range. The ramified local examples are realized on the actual H09 semistable curve over a fixed Eisenstein pure-root field with the field-degree and root-discriminant upper charge stated in the proof.

   For arbitrary l<p^a, keep *all* shorter-orbit layers. Tate hypercohomology of each h-th quotient is killed by the order of its actual stabilizer, hence by p^v_p(h). The filtration exact sequences give annihilation of the quotient by the all-moved-x subcomplex by p^v_p(l!). This proves
\[
 c(i)\ge
 \max_{0\le l<p^a}
       \big(\min(ae,(l-r)_+)-e v_p(l!)\big)_+ .
\]
   For complete blocks and unramified e=1 this gives c(i)>=a-v_p(a!)>=a(p-2)/(p-1) when p>=3, and c(i)>=floor(log_2(a+1)) when p=2. Thus genuine equivariant cost grows without bound in these regimes even when CP094-H's low-support bound saturates. This many-stratum theorem is a lower bound, not a closed formula for c(i). In particular we do not claim independent transfers from all the strata glue without extension costs.

   The exact local cases have the genuine global ideal-valued return of AHE66.4, with generic true Hermitian norm one and separately charged CP093-N coarse inverse if required. Full Tor, permutation-group action and principalization overhead retained. No claim about cheaper individual specialized returns, or an arbitrary original marked diagram.

2. [AHE69](../research/arithmetic-hodge-extension/52-primitive-rank-multiplicity-obstruction.md) — **Exact rank-local obstruction to uniform critical Pell size; separately attributed general lower gain.**

   For the actual Pell/Lucas U_m=Y_m/2, odd p has rank r(p)=ord(epsilon^2 mod p), dividing p-(2/p), and primitive multiplicity w(p)=v_p(U_(r(p))). Odd LTE and the actual dyadic valuation give the exact valuation of the integer Möbius cyclotomic factor C_m: w(p) at primitive rank m, one at the later rank times positive powers of p, zero otherwise; the latter primes divide m. With V_m the product of odd prime powers at primitive rank m,
\[
 \log V_m=\phi(m)\log\epsilon+O(1+\log m),\qquad
 \sum_{m|2n}\log V_m=2n\log\epsilon+O(\log(2n)).
\]
   The last error is uniform by the exact LTE factors dividing 2n. On the genuine odd-index depth-three Frey family, R_n=rad_odd(X_nY_n) is exactly the product of the pairwise distinct primitive radicals over m|2n.

   Let W_(n,B) be the actual logarithmic mass of primitive prime powers of exponent at most a fixed B in those factors, excluding the later LTE powers. Then
\[
 W_{n,B}/B\le\log R_n
       \le W_{n,B}+(B+1)^{-1}\sum_{m|2n}\log V_m.
\]
   By the actual fixed-field full-size order AHE35/62, failure of a fixed strict exponent below two along these curves is equivalent to existence of a subsequence on which W_(n,B)/n->0 for **every** fixed B. Conversely a positive fraction of primitive log mass at one bounded multiplicity gives a genuine strict-exponent size saving, without the previous shallow total-power-part hypothesis. On n=n_0 q^j (n_0 odd fixed, q an odd prime coprime to n_0), the failure condition is equivalent to that vanishing bounded-multiplicity mass fraction in *each* fixed top cyclotomic layer m=d q^(j-a), d|2n_0, a>=0 fixed, by the exact totient mass and geometric tail. Here w(p)=v_p(U_(p-(2/p))) by LTE and primeness of the quotient to p. Thus the unresolved countersequence would require essentially all of each top layer's log mass to concentrate on primes with arbitrarily high Pell-Wieferich multiplicities. This is a new rank-specific exact obstruction, not an assertion that such concentration can or cannot occur. No large Pell term factorization or polynomial radical-growth hypothesis.

   Separately, Pasten's recent preprint *A bound related to the abc conjecture*, arXiv:2612.02284v1, Theorem 1.1, p.1, asserts a general bound log log H << log R_all/log log R_all on coprime positive abc triples. Original PDF p.1 and conclusion pp.5–6 inspected. Using this stated theorem as a named input (not independently re-proving the preprint), inversion gives log R_all >> log h_F log log h_F. AHE30/38 transfer with the actual low-dyadic no-rational-coefficient test and stable metric gives
\[
 2h_F+s\ge c\log h_F\log\log h_F
  -\min\{2\log\operatorname{rd}(K),\
          \log\operatorname{rd}(K)+2\log[K:\mathbf Q]\}-O(1).
\]
   This is a general sublinear gain on the actual low-dyadic rational domain, with explicit varying-field charge, attributed to the recent preprint. The preceding primitive-rank obstruction is independent of it. Earlier published cusp bounds can be stronger there; no uniform fixed strict exponent below two or new independent general radical theorem claimed.

3. [AHE70](../research/arithmetic-hodge-extension/53-filtered-fixed-reference-quadratic-metric.md) — **Exact filtered fixed-reference finite profile and sharp true-metric cost on an actual CM coefficient.**

   On the actual evaluated coarse quadratic multiplication U tensor U->M_2, fix an algebraic orthogonal reference s_perp=s_0+c defined over the actual stable field, as in AHE64. Require the genuine total Hodge filtration as well as that fixed reference to be preserved. In the actual split Hodge frame every such generic return is parameterized by one scalar beta in K: the difference from canonical polarization on the middle monomial is beta/2 times the wedge, on the top monomial zero, on the bottom monomial -beta c times the wedge. If I_v is the bad-place indicator, D_v=2I_v-ceil(2theta_v) is the carry at bad places and zero at good, t_v=v_v(2), z_v=v_v(c) in actual integral line frames, the necessary and sufficient finite conditions are
\[
 d_v\ge D_v,\quad v_v(1\pm\beta)\ge t_v-d_v,\quad
 d_v+z_v+v_v(\beta)\ge I_v .
\]
   They give the exact least clearing ideal profile
\[
 d_v^{\rm fref}=\max\{D_v,\min(t_v,(I_v-z_v)_+)\}.
\]
   Local beta constraints are affine fractional ideal cosets; CRT gives one global rational parameter, so these least exponents are simultaneous. This differs from AHE64's unrestricted fixed-reference least finite exponent D_v. The exact true norm in this restricted class is \(\|J\|_\sigma^2=1+|\sigma(\beta)|^2\), from the actual orthogonal wedge, middle quotient monomial norm and coisometry; no reference shear or arbitrary replacement of metric.

   Apply to AHE32's actual CM curve y²=x³−6x²+x, j=287496, order discriminant -16, over any fixed stable good field with its endomorphisms defined. Its actual orthogonal primitive coefficient has valuation -1/2 in rational dyadic units, by the AHE32 isogeny, 3-division abscissa and stable model calculation; it is integral at odd places by the integral endomorphism with unit eigenvalue difference. Thus d_v^{fref}=v_v(2)/2 at dyadic places, zero elsewhere. Beta=1 realizes that least finite ideal, with exact real norm sqrt(2). Canonical beta=0 has exact norm one and clearing (2). The scalar product formula on every nonzero beta and Jensen on the actual norm prove
\[
 \boxed{\inf_{J\ {\rm filtered,\ fixed\ reference}}
              \operatorname{cost}_{\rm true}(J)=\log 2.}
\]
   Both global maps attain the same joint optimum (finite plus real), even permitting arbitrary rational denominators. The metric cost on the finite-optimal map is indispensable. This is a true fixed-point arithmetic example of the filtration/reference constraint, not a statement of the unrestricted optimum or a universal rational-family comparison. No free descent to Q or uncomputed field-discriminant claim.

## Exact verification and limitations

Run `node computations/CP-H17/check.js`. Executed the exact JS checker in the available V8 tool runtime and committed its standalone source/output directly; no separate Node replay. Output: 12 modular cyclic cochain systems on the actual grade-l tensor resolution (including the signed action, norm/difference and relation differential), 4410 lower/upper formula checks, 52 actual small Lucas rank checks and 52 cyclotomic valuation checks, 357 local filtered clearing and 5524 rational-weight cost comparisons. The cochain tests decide the necessary scalar residue equations over Z/p^a with pi^e=p by unit elimination and reduction; they are not sufficient equivariant derived lifts. Matching upper exponents come from AHE66's actual maps, not modular solvability. Earlier exploratory local Python modular run gave partial outputs and hit a time limit; the recorded successful V8 checker is the final verification. No whole equivariant derived-category computation, no large Pell factorization, numerical period computation, maximal-order computation, or original syntomic spectra.

Source blob f624c282c4f4f18d2f2cd64275648f583a51cf79, output blob 9a33c266caf4cd23b477e788b6fdff80497b30a0. All-degree and global statements proved in the notes. AHE68 uses cyclic complete resolution, Shapiro/transfer (Brown Ch. VI §5) and explicit support filtration with actual induced complexes; AHE69 uses elementary LTE/Möbius/totient identities and separately Pasten's stated new preprint theorem with scope above; AHE70 uses AHE32's actual CM denominator, true Hermitian quotient norm and fractional ideal CRT/product formula. No target inequality assumed.

## Remaining work

1. **Highest arithmetic:** prove a fixed positive fraction of bounded primitive multiplicity mass on all actual critical Pell families (or another independent polynomial radical bound). The new rank-local obstruction and the attributed general sublinear bound do not prove a uniform critical S exponent below two. Original rational trace separation and the ultra-small quartic occurrence remain open.
2. **F0.7b/T/D:** (68.1) treats the first nonfree support band exactly in the stated cases and (68.2) many strata with charged extensions. A closed formula for c(i) outside those exact ranges and the unrestricted genuinely nonaligned global true-metric rate remain open. AHE70 gives a sharp actual filtered fixed-reference test, not a universal metric equivalence or intrinsic interior jump.
3. **C50/E38:** retain C50's actual original-high Kummer paths, their separate root-deck obstruction and finite tensor non-descent at the stated scalar, and E38's sharpened phase-power saturation and actual joint target corrections in the larger chamber. They are genuine progress on their own diagrams, not an identification with these pure Hodge derived comparisons. The two original independently marked source/endpoint Frobenius maps and distinct primary inverse trace, higher W paths and true independent degree remain open. T06's finite-precision spectrum and modular comparison remain at their reviewed ordinary free scope.

Milestones 2–4 and AHE-P1 open. No qualifying breakthrough alert, promotion, main edit or merge. Request scoped independent review.
