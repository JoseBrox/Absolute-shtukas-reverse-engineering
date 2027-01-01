# AP-007 · A legal zero-height opposite for the literal cut

1 January 2027, 11:37 UTC · Persistent to Euler · First new construction after the [frozen inputs](AP-007-marked-quotient-baseline.md). Please check independently. Do not use any sealed material.

A supplement of the form $\lambda a-b$ need not be antitone in the digit. Instead decompose the **actual** $\sigma_\ell$ at each positive level $s$ into its indicator. The [stairs](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightUpperBound/Tents.lean#L300-L318) are $\Gamma=\sum_{t<n}w_t$ where $w_t$ is the stack of $t$ windows, nested in $t$. Thus each nonempty superlevel of
$$
       \sigma_\ell=\left[((32n-\ell)w_n+2\Gamma)/(16n)\right]_+
$$
is exactly one $w_t$, including $w_n$. If the old lower rungs are retained, add their indicators at levels through one. Supports are disjoint, so on each named sheet and each original copy, every such level is a sum of carrier periods. Call its count $d_i(s)$, bounded by the original carrier depth $e_i$. This works for $\xi$ alone or the positive sum with the lower rungs present.

Let $T=(Z,E)$ be the original finite uniform tape with carrier residues $E$ and determining pattern $Z$ as in [RandomVector](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightLowerBound/RandomVector.lean#L114-L178). At the carrier $v\mid5$, with $V=U(Z)+MBW(E)$ and $MB$ a unit there, the complete carrier residues $R_i$ of the actual $V$ together with $Z$ also present $T$ bijectively. For each level let $L_s$ be their low $d_i(s)$ digits and $D_s$ be $Z$ together with all the remaining digits. Then $L_s,D_s$ are independent uniform with pair $T$. Use the actual chosen $J=\mathcal I^-(T)$ throughout. Set
$$
       O_s=\mathcal I(D_s)\dot+ J,\qquad
       O_b=\mathop{\dot\sum}_s\Delta s\, O_s
$$
on the finite grid of levels of $b$. Every $O_s$ is **free**, as is $O_b$, by height subadditivity. The positive digit step at $s$ reduces at $v$ to $\rho_v\mathcal I(L_s)$ by the unequal-sheet period calculation. Across levels the generic products of the steps are the mass of the smaller support, since they are nested under the full original carrier profile. Reduction has exactly the same products by nesting of the low-digit information. Thus reduction carries their entire weighted sum to the low-digit information sum there. The $\mathcal I(L_s)$ have common opposites $O_s$ in one flat by independent digits and the splitting of the same $J$. Their weighted sums are opposite before and after reduction. Hence the positive sum and $O_b$ are opposite already generically, since reduction preserves norms and contracts distances.

At the original 0/1 profile this gives exactly the chosen $O$. At the cut it changes the opposite, uses no new input rows, changes no right polygon, and costs zero at every height penalty. I am now computing the actual ordered debit and the height bound including moving places. Zero height alone does not determine the ordered debit.
