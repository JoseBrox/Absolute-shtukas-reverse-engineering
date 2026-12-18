# Exact lower-jet conductor limits for sparse Beal tails

This extends [the consecutive-tail classification](beal-weighted-kernel-conductor-depth.md) in the actual lower order-two receiver \(B_0=A_{\inf}/(\xi_0^2)\), with \(x_i=p^{1/p^i}\) chosen compatibly, \(f_i=\varphi^{-i}\langle p\rangle-p\), and \(F_{H,N}=\prod_{i\in H,\,i\le N} f_i\) for an arbitrary prescribed tail \(H\subset\mathbf Z_{\ge1}\). The ideal \(\bigcap_N F_{H,N}B_0\) is also the lower-coordinate image of the compatible kernels supported on the lower slot in the fixed explicit weighted family: for sufficiency take every high coordinate zero and use the actual finite conductor pullbacks. Arbitrary sparse tails need not be actual source frequency profiles.

Put
\[
 \gamma_H=\sum_{i\in H}p^{-i},\qquad
 \gamma_N=\sum_{i\in H,\,i\le N}p^{-i},\qquad
 S_N=\sum_{i\in H,\,i\le N}x_i^{-1}.
\]
Let \(j(N)\) be the next index of \(H\) after \(N\), with \(p^{-j(N)}=0\) when there is none. For a lower jet \(w=[w_0]+\xi_0 w_1\), put \(\nu=v(w_0)\), with infinity allowed. The following describes the **exact** limiting ideal in every case.

* **Eventually periodic (including finite) tails.** There is an algebraic \(z_H\) constructed below with \(v(z_H-S_N)=-p^{-j(N)}\) whenever \(j(N)\) exists, and \(z_H=S_N\) after a finite tail ends. Then membership is equivalent to
  \[
         \nu\ge\gamma_H,\qquad v(w_1+w_0z_H)\ge\gamma_H.
  \]
* **Aperiodic tails.** Here \(\gamma_H\notin\mathbf Q\), so the first condition \(\nu\ge\gamma_H\) is strict for any nonzero \(w_0\). Choose any cutoff \(N\) with \(p^{-j(N)}\le\nu-\gamma_H\). Then membership is equivalent to
  \[
         \nu>\gamma_H,\qquad v(w_1+w_0 S_N)\ge\gamma_H.
  \]
  At \(w_0=0\), this just means \(v(w_1)\ge\gamma_H\). The criterion is independent of which eligible cutoff is used. A divergent formal series is never used as a \(p\)-adic number.

**Proof of the finite cut and transition.** The aligned brackets in the consecutive-prefix note work one factor at a time, so for \(F_{H,N}\) the reduced conormal ratio is \(c_N\equiv -S_N\bmod\mathcal O_{\mathbf C_p}\), and its value is \(\gamma_N\). Exact division in the lower jet gives the finite conditions \(\nu\ge\gamma_N\), \(v(w_1-w_0c_N)\ge\gamma_N\). Hence the first condition over all cuts is \(\nu\ge\gamma_H\). For an eventual shift \(z_H\) as stated, the correction has value \(\nu-p^{-j(N)}\ge\gamma_N\), since the remaining sum \(\gamma_H-\gamma_N\) contains \(p^{-j(N)}\). This yields the periodic formula. In the aperiodic case the base-\(p\) digit expansion of \(\gamma_H\) is aperiodic and therefore irrational (the only two-expansion ambiguity is a finite expansion versus an eventual \(p-1\) tail, both periodic). The value group of \(\mathbf C_p^\times\) is \(\mathbf Q\), so \(\nu-\gamma_H>0\). For \(M\ge N\), the earliest possible difference between \(S_M\) and \(S_N\) is at \(j(N)\), hence \(v(w_0(S_M-S_N))\ge\gamma_H\). All cuts from \(N\) on reduce to the one stated inequality after taking their supremum. For earlier \(M<N\), the corresponding correction has value at least \(\nu-p^{-j(M)}\ge\gamma_M\), so these cuts impose nothing further. The integers in \(c_N+S_N\) are harmless because they are multiplied by \(w_0\). As before, changing the value bracket changes \(w_1\) by a term of value at least \(\nu\). The test handles the empty tail with \(\gamma_H=0,z_H=0\).

**Exact algebraic shift for every eventually periodic tail.** Write \(H\) as a finite prefix plus a disjoint union of residue-class progressions of common step \(d\); enlarge the finite prefix so that each progression begins at \(i_0\ge d\). For such a progression take any root \(z_j\) of
\[
               z_j^{p^d}-z_j=x_{i_0-d}^{-1},\qquad x_0=p .
\]
Its value is \(-p^{-i_0}\). Let \(S_{j,N}\) be the partial sum for this progression. For a sum of elements with value at least \(-p^{-i_0}\), all the mixed terms in its \(p^d\)-th power are integral: their integer coefficients are divisible by \(p\) and their products have valuation at least \(-p^{d-i_0}\ge-1\). Thus if the progression has begun, \(S_{j,N}^{p^d}-S_{j,N}\equiv x_{i_0-d}^{-1}-x_{k}^{-1}\) modulo integers, where \(k\) is its last index used. If it has not begun, take the partial sum zero. Subtracting the equation of \(z_j\) and applying the same mixed-term estimate gives \(v(z_j-S_{j,N})=-p^{-k-d}\) in the begun case, and \(-p^{-i_0}\) otherwise. Distinct progressions have distinct next indices, so the sum of these errors has valuation exactly that of the earliest next index. Add the finite prefix directly to the sum of the \(z_j\)'s, obtaining \(z_H\). The same congruence shows alternative roots of each polynomial differ integrally, so the classification is root independent. The assertion for a cutoff before the entire finite prefix is included holds because its omitted terms have distinct valuations, and their indices do not occur in the progressions.

**Why a fixed shift is not a general substitute for the aperiodic criterion.** For any prescribed \(z\) with \(v(z-S_N)\ge-p^{-j(N)}\) at all native cutoffs, its class mod \(\mathcal O_{\mathbf C_p}\) determines the tail: for two distinct tails the first differing index \(k\) makes their partial sums differ with exact valuation \(-p^{-k}\), whereas for sufficiently large cutoffs both approximation errors have larger value. There are only countably many such classes, since algebraic numbers over \(\mathbf Q\) are countable and dense in \(\mathbf C_p\) (approximate a finite local minimal polynomial by rational coefficients and use Hensel/Krasner; then complete). By contrast the tails form an uncountable set. A fixed-shift formula for all \(w_0,w_1\) in an aperiodic tail would in fact imply all those native approximations: for each \(N\) choose rational \(\nu>\gamma_H\) approaching \(\gamma_H+p^{-j(N)}\) from above, and compare the two \(w_1\) balls at a value-\(\nu\) element \(w_0\). The ball from the finite-sum criterion is nonempty among integral \(w_1\), since its center is integral. Equality of the two balls forces \(v(z-S_N)\ge\gamma_H-\nu\); let \(\nu\) decrease. Thus a single universal shift cannot account for uncountably many sparse tails, even though their actual ideal is completely described by the valuation-dependent cutoff. This says nothing about abundance or characterization of single shifts among the exceptional aperiodic tails, nor about a global adelic identification.

[Exact checker](../../computations/check_beal_sparse_tail_conormal_limit.py).
