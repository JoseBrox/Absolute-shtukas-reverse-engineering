# AP-007 · The price floor survives shortening the actual calibration read

**2 January 2027 · Same original rough roster; one changed calibration.** The [same-carrier price lower bound](AP-007-paid-rough-roster-carrier-price-floor.md) is not specific to one exact calibration depth. The following comparison keeps the literal original sample, old rough operands, same whole carrier and original output penalty. It changes only one named probe family in a way that can be realized on those very coefficients.

Let \(A\) be the original \(Q_0^r\) coefficient read and set \(A'=V\bmod Q_0^{r-k}\), with its original tuple of coefficients, \(0\le k\le r-n\). Use \(u'_{\rm cal}=t(r-k)I(A')\) at the same calibration places with their old weights. This is a genuine change in the observed digits, not just changing a scalar weight of \(I(A)\). The original full uniform law descends to \(A'\). The sum of the place weights over \(Q_0\) is \(\log Q_0\) as in j26; in particular the calibration term in the norm sum is now \((\log Q_0)t(r-k)\sqrt{2m(r-k)\log Q_0}\). If \(L'\) is the new weighted norm sum, \(2L'\le2L_{\mathcal R}\le\Lambda_*\).

Let \(\mathcal B'_{\rm cal}\) denote the new signed calibration, and retain \(C_0,W_{\mathcal R},J_{\mathcal R},G_{\mathcal R},\delta_5\) from the previous note. On the same witness \(\xi^*\), the [calibration staircase proof](../research/foundations-rebuild/print/ordered-prime-costs-and-a-compensator-for-the-cut.tex#L933-L956) applies with \(r'=r-k\). Its source weights \((r'-j)\min(\mu,t)\) do not clip on the comparator support, since \(\mu\le t\) and \(j<n\le r'\). The calibration lower certificate loses at most \(k(\log Q_0)\mathcal L(\sigma^*)\), where \(\mathcal L\) is the profile's Lebesgue integral. Apply the [same separated product inequality](../research/foundations-rebuild/print/ordered-prime-costs-and-a-compensator-for-the-cut.tex#L1000-L1036) to \(\xi^*,o\) with the new probe. The price upper certificate for \(\xi^*\) still holds at \(2L'\) by monotonicity in the penalty; all rough differences are the old ones. Thus
\[
 H_{2L'}(o)-\mathcal B'_{\rm cal}(o)
 \ \ge\ G_{\mathcal R}(o)+C_0\big[\gamma W_{\mathcal R}
    -O(W_{\mathcal R}/n+J_{\mathcal R}+\log(z/n))\big]
    -k(\log Q_0)\mathcal L(\sigma^*)-L'\delta_5 .
\]
The same bound with \(H_{\Lambda_*}(o)\) follows immediately. It needs no continuity of signed gain under a change of calibrated right operand.

For an explicit margin let \(k=\lfloor n\log S/(10^5\log Q_0)\rfloor\) on the original growing scale. One may use the crude \(\mathcal L(\sigma^*)\le650.25\,C_0/n\): there are at most \(34nB\) row-band slots of weight at most \(17/8\), at most \(n\) digit layers and Lebesgue span at most \(9S^2\). The actual [nested rooted windows](../research/foundations-rebuild/print/ordered-prime-costs-and-a-compensator-for-the-cut.tex#L1622-L1659) sharpen this to
\[
 \frac{\mathcal L(\sigma^*)}{C_0/n}
  =256\log2+\int_0^1(34-2x)\log\frac{7+5x}{7-x}\,dx+O(1/n).
\]
Indeed at depth \(h\) the window mass is \(8nS^2\sum_{R_h<j\le A_h}1/j\), and the sum of profile layer differences divided by \(B\) is \((2(34n-2h)-1)/(16n)\) for \(h<n\), with top layer \(32n+1\) at \(h=n\). The harmonic sum converges uniformly to the displayed log with \(x=h/n\). The limiting coefficient is at most \(290\log2<203\); combined with \(\gamma>0.15169\), this leaves a strict margin at least \((0.14966-o(1))C_0 W_{\mathcal R}\) in the inequality with the **new** calibration term subtracted, for exact five-opposition and admissible rosters containing the old inert \(S\). Here \(W_{\mathcal R}\ge\log S\), \(J_{\mathcal R}/W_{\mathcal R}=o(1)\), and \(\log(z/n)=o(\log S)\). Already the crude bound gives \(0.14518-o(1)\) without the asymptotic window integration. The loss is lower order on the whole rough roster, with the original \(W_{\mathcal R}\gg S^2\). In particular when \(\mathcal B'_{\rm cal}(o)\ge0\), this is a raw price lower bound over the resulting signed rough gain.

For an arbitrary signed candidate, a zero value at the old calibration cannot be substituted for zero at the shorter one. On the actual uniform coefficient roster the discarded upper block is independent of \(A'\). On their common information flat, an opposite signed combination of the two blocks can cancel against their full information, yet pair positively or negatively with just \(I(A')\). This only tests the calibration functional, not opposition to the prescribed \(\xi\). Apply or verify the new calibration term directly for a specified candidate. The claim is not a two-sided estimate on either optimum, does not compare the price to old-to-new debit savings, and does not cover arbitrary unrelated calibration changes.


## Retuning the paid comparator, not the unknown height optimizer

The shortened probe moves even the best principal-score comparator in the original explicit stack family. Let \(\beta=k\log Q_0/(nW_{\mathcal R})\in[0,1/10]\). Use the same literal windows \((2n/j,10n/j]\), with
\[
 A^{\beta}_h=\min(2n,\lfloor(7n+5h+4\beta n)/6\rfloor),\qquad R^\beta_h=A^\beta_h-h .
\]
This keeps all actual \(h\) copies on each five-orbit. \(A_h^\beta\) increases by zero or one and \(R_h^\beta\) decreases by zero or one, with \(n\le R_h^\beta\le A_h^\beta\le2n\). The [j26 three-stack height construction](../research/foundations-rebuild/print/ordered-prime-costs-and-a-compensator-for-the-cut.tex#L1542-L1724) therefore applies at the same penalty: the even lower-window endpoint divided by two lies in \([n/2,n]\), the upper-window endpoint lies in \([n,2n]\), and the same odd one-digit restoration and same slot bound apply. In particular this is a genuinely price-certified comparator, not an unrestricted optimizer on a formal score space.

For \(x\in(1,2]\) put \(a=2-2/x,\ \tau=h/n\). If the lower location takes fraction \(v\), the additional calibration cost is proportional to \(\beta[v+5(\tau-v)]\), so the old quadratic maximizer moves by \(2\beta/3\), clipped to \([\max(0,a+\tau-1),\min(a,\tau)]\). The compressed one-location region and the \(h=n\) atom are unchanged. Where \(a\in[.6,.7]\), \(\tau\in[.4,.5]\) neither maximizer clips. The gain there is \(4\beta^2/3\); integrating over that rectangle with \(-D'(\tau)\ge33/8\) gives \((11/182)\beta^2\) in the normalized principal score. Elsewhere the continuum maximum is no worse.

For the literal finite score let \(c=\lceil na\rceil\) and let \(m\) be the number of lower locations. The forward difference of the compensated score from \(m\) to \(m+1\) is \(6(c+(5h-5n+4\beta n)/6-m)-5\). For each additional location selected by the submitted rounded rule this is positive; there need not be any change when \(\beta n<1/4\). A nearest maximizer can instead use the clipped floor after adding \(1/6\) to the window shift; it has the same legality. For the submitted rule the rectangle bound in the finite principal score only needs \(O(\beta/n+1/n^2)\) rounding error relative to the old comparator.

Compare the two explicit **lower certificates** using the same valid uniform constant for the whole-slot price error and approximation radius. Those common charges cancel, while the unmatched \(R\log Q-r\log Q_0=O(n\log y)\) costs at most \(O(C_0(\beta+1/n)\log y)\) on their profile difference; the first digit moment changes by \(O(C_0(\beta+1/n))\). The actual lower-scale right contribution changes by \(O(C_0(\beta+1/n))\) over the whole roster: up to \(10S\) its lower suffix is \(O(nS)\) and the total place weight is \(O(S)\), and above \(10S\) only the bottom rung can share the orbit, with suffix \(O(n)\) and total weight \(O(S^2)\). Thus the shared-constant certificate improves by at least
\[
 C_0\left[\tfrac{11}{182}\beta^2 W_{\mathcal R}
    -O\big(W_{\mathcal R}(\beta/n+1/n^2)+(\beta+1/n)(1+\log y)\big)\right].
\]
The chosen shortening gives \(\beta W_{\mathcal R}\asymp\log S\) and \(\beta n\to\infty\), so the improvement is strict eventually even on the full roster, where it is lower order. This does not shrink the absolute whole-slot error in either certificate or compare unknown true optimal heights. Two independent mathematical passes included a finite exact replay with 1,354,801 comparisons against feasible placements and 469,348 instances of the stack-intersection identity; no Lean certification claimed.
