# A209. Prime-exponent calibration and a restricted higher-order tail

**Scope:** A-023, refining CB87 on main CP-066 (e820404a10d9e1662a34999868559e3fcbc56354), using the CB82 prescribed dyadic calibrations and A186's discounted radical identity. This is a theorem for the constructed family, not a uniform estimate on arbitrary primitive triples.

## Remove the odd divisor-count loss

Keep CB87's \(z=\kappa H^{1/5}/(\log H)^2\), \(H_0=8z^2\), collision with coprime odd \(z\)-smooth precursor \((a_0,c_0)\), \(h_0=\log c_0\le H_0\), its exact dyadic depth and real separation. Keep CB82's \(A=\lfloor\log_2(\log H/\log\log H)\rfloor\) and its selected \(s<2^{A+1}\). The transfer exponent is \(u=2^s w\). Put \(X=H/(2^s h_0)\). For either prescribed dyadic calibration separately, CB82 fixes one odd residue of \(w\) modulo \(q=2^{A+3}\). This modulus is \(O(\log H/\log\log H)\), **not** \(2^{s+A+3}\) once the odd factor is separated.

The uniform prime number theorem in arithmetic progressions (Siegel–Walfisz, e.g. Kedlaya, *Notes on analytic number theory*, [Theorem 11.5](https://kskedlaya.org/ant/chapter-11.html)) gives, for fixed \(B,C>0\), error \(O_{B,C}(x/(\log x)^C)\) in the counting function of a reduced residue class with modulus at most \((\log x)^B\). Only the standard asymptotic statement is used; no effective Siegel constant is assumed. CB87 gives \(X\ge H^{3/5-o(1)}\) and \(X\le H/\log 2\). Thus \(\log X\asymp\log H\), \(q\ll\log X\), and the main term for the interval
\[
 ((1-1/\log H)X,X]
\]
in the prescribed class is \(\gg X/(\log H)^3\). Take \(B=2,C=5\), and subtract the two uniform estimates. For all sufficiently large \(H\) the interval contains a prime \(w\) in the prescribed class. No short-interval prime theorem beyond this application of Siegel–Walfisz is needed. The bound is asymptotic, with an ineffective onset allowed.

The positive primitive triple \(a=a_0^u,\ b=c_0^u-a_0^u,\ c=c_0^u\) has \((1-1/\log H)H<h=\log c\le H\). The real and dyadic savings of CB87 still give
\[
 \Delta-\sum_{p>z}(v_p(abc)-1)_+\log p\gg z/\log z>0.
\]
Indeed that proof uses the chosen dyadic residue and the height interval, not the method of selecting the odd factor. Both prescribed calibrations exist on their separate triples. The actual common weight bands retain their original cutoff \(z\).

For every odd \(p>z\) dividing \(b\), write \(m_p=\operatorname{ord}_p(c_0/a_0)\). By CB87's cyclotomic factorization and LTE,
\[
 v_p(b)=v_p(\Phi_{m_p}(c_0,a_0))+v_p(u),\qquad m_p\mid u,\quad m_p\mid p-1.
\]
Here \(\Phi_m(c_0,a_0)\) is the homogeneous cyclotomic value. The formula includes \(m_p=1\). Since \(\tau(w)=2\), the exact dyadic grouping in CB87 now gives
\[
 \sum_{\substack{p>z,\ p\mid b\\m_p\le Y}}v_p(b)\log p
 \le 2(h_0+\log2)Y+\log u.
\]
In particular at the **actual height**
\[
 \boxed{Y(h)=h^{3/5}(\log h)^4/\log\log h}
\]
the bound is \(O(h/\log\log h)\), gaining a full factor \(\log h\) over CB87's cutoff. Use \(Y(h)\le Y(H)\) eventually and \(h/H\to1\). This controls all contact mass for primes \(z<p\le Y(h)\), and also larger primes of precursor order at most \(Y(h)\). It controls the corresponding distinguished residual pointwise in the allowed weights and hence its mean.

## Constrain the still uncontrolled orders

Even the sum of *all* layers with \(m_p\) a power of two is negligible:
\[
 (h_0+\log 2)\sum_{j=0}^s\varphi(2^j)+\log u
 =(h_0+\log 2)2^s+\log u=o(h),
\]
since \(h=u h_0\) and \(w\ge H^{3/5-o(1)}\). Consequently all remaining possible positive-order contributions above the controlled range have \(m_p=2^j w>Y(h)\), and are supported on the single progression \(p\equiv1\bmod w\). On that remainder \(v_p(u)=0\), since \(p\ne 2,w\). All contact comes from the actual cyclotomic value \(\Phi_{2^jw}(c_0,a_0)\), and the total logarithmic budget at that order is bounded by \(\varphi(2^jw)(h_0+\log2)\).

This separates the high-order weighted arithmetic question into a short list of individual homogeneous cyclotomic values. For example, an applicable sufficient condition would be a uniform negligible upper bound for the distinguished high-order mass at each of these values, relative to its individual totient budget, on the same weight bands. Summing such a bound would cost only \((h_0+\log2)\sum_{m\mid u}\varphi(m)=h+o(h)\) times its negligible multiplier. The necessary congruence \(p\equiv1\bmod w\) alone does not establish such a bound; large powers and large higher Coleman orders on that progression remain uncontrolled.

**Proof status and verification.** The new step is the displayed analytic counting argument and its elementary consequence \(\tau(w)=2\); the exact finite grouping and dyadic calibration inputs are CB82 and CB87, not rerun here. No claim to a computed asymptotic threshold or to an unrestricted weighted-prime theorem. The positive discounted radical surplus is the smaller \(\gg z/\log z\) surplus of CB87, not the fixed leading surplus of A204. This does not close the central inequality.
