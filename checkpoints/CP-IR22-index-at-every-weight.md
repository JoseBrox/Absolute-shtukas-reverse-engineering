# CP-IR22 — The boundary index and degree at every retained weight

Independent all-lines experiment, branch `research/independent-all-bottlenecks`, BN-01/06 and F0.5c, scope issue #20. Use the IR21 all-channel domain and the same actual indexed lattice, period and mixed comparison inputs. Main pin `a26553bc902baaeecc984869e18ca43cecc0be38`, C39 pin `3a87dff68e9fc4bae46e994df17c5521a24142a9`, IR21 pin `89072ded28bb469cdfc27f9d696e91fbd41dc859`, and A32 pin `c79e72d0aa6e0c1473897feede7d03ab0b49c654`. The boundary and degree use the original CB98 finite lattice and CB100 real norm. [Issue #20](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/20) · [CP-IR21](CP-IR21-abundant-positive-degrees.md) · [A32 odd-prime lattice](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c79e72d0aa6e0c1473897feede7d03ab0b49c654/research/kummer-frobenius/A32/odd-primes.md) · [CB100](../research/grh-comparison/95-real-deligne-compact-support-and-second-digit.md)

**Theorem on these inputs.** Let $h=\log c$, $W=\log\operatorname{rad}(abc)$ and $d_p=v_p(abc)$. For every even $4\le k\le\lfloor(1+h)^{1/5}\rfloor$, put

$$
T_k=\sum_{\substack{p\mid abc\\p\,\mathrm{odd}}}\min(j^0_{p,k},(2d_p-k-1)_+)\log p,
\qquad
\mathcal E_k=h/k+k\sqrt{1+h}\log(2+h)+k^2\log(2+k)+\sqrt{1+h}.
$$

Then the actual index satisfies $\log I_k=T_k+O(\mathcal E_k)$, and the degree satisfies $\mathcal D_k=W-h-T_k+O(\mathcal E_k+k\log(2+k+h))$. The mean absolute errors over the full weight interval are $O(h/K)$. The intrinsic order $j^0_{p,k}$ may be infinite. [Full theorem](../research/independent/24-index-at-every-weight.md)

**Local calculation.** At every active place AP54 and AP69 give two-sided control of the zero-valuation quotient order by $\min(j_{p,k},2d'_p)$ up to $O(F_{p,k})$ in CB47's notation. For good odd $p>2d_p$, the refined cap is $(2d_p-k-1)_+$, with zero error in the primitive shallow range and constant error at greater depths. The middle range $k/2<d_p\le k$ uses a two-coordinate projection of the two new Vandermonde nodes in the actual A32 lattice. Its surviving minor has order at most the cap plus two, even when the two leading terms of $Z$ have equal valuations. [All active primes](../research/independent/24-index-at-every-weight.md#1-a-two-sided-local-bound-at-every-active-prime) · [Refined cap and minor](../research/independent/24-index-at-every-weight.md#2-a-constant-error-at-good-primes-above-twice-the-depth)

**Global comparison.** The weighted exception costs come from the CB47 normalization set, the primes $p\le2d'_p$, and the constant error at the remaining primes with $2d_p>k$. The finite estimate pays both directions of the CB41 source comparison and the CB49/AP70.5 saturation allowance. CB62 removes the elementary smoothing at cost at most $k\log2$ and the dyadic raw order is zero. CB46/100 supply the original real comparison at every weight. [Summation and exact index transfer](../research/independent/24-index-at-every-weight.md#3-summing-and-restoring-the-actual-marked-index)

**Summed criterion.** With $B_k=\sum_{p\,\mathrm{odd},\ d_p\ge k+1}\log p$ and $\mathcal E'_k=\mathcal E_k-h/k$, the sharper local minor analysis gives

$$
T_k+B_k-O(\mathcal E'_k)\le\log I_k\le3T_k+B_k+O(\mathcal E'_k).
$$

The total error $\sum_k\mathcal E'_k$ is $o(h)$, so $\sum_k\log I_k=o(h)$ is equivalent to both $\sum_kT_k=o(h)$ and $\sum_kB_k=o(h)$. Charging the constant local error only at weights $k<2d_p$ gives the separate $O(h)$ bound on the summed absolute errors in the index and degree identities. [Sharper bounds](../research/independent/24-index-at-every-weight.md#4-a-sharper-summed-index-criterion)

**A32 replay.** The pinned `check_odd_primes.py` has SHA-256 `364d5ea4d0f3c890f1c10a4aa65253510d9c6928bf7011f4e408ff14760e7950`. Running `python3 -B check_odd_primes.py` under Python 3.12.14 reproduced the 297 pairs of bases checked in both directions and 2,053,072 Frobenius divisibility inequalities. These are finite checks of the A32 lattice formulas. [Pinned script](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c79e72d0aa6e0c1473897feede7d03ab0b49c654/computations/A32/check_odd_primes.py)

**Remaining scope.** The approximation identifies the same weighted intrinsic cyclotomic sum in the actual index and degree at each weight. A uniform estimate of that sum sufficient for the supported comparison remains open. Independent review is pending.
