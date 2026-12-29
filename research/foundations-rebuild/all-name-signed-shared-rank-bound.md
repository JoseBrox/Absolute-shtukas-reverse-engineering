# AP-007.34n: a shared-rank lower bound allowing signed word mixing on fixed ports

The [tapeless rank obstruction](all-name-signed-tapeless-pair-obstruction.md) treats arbitrary independent hub maps when the shared auxiliary alphabet has size one. A pivot-quotient argument gives a growing lower bound on an actual shared name alphabet even with signed, noninvertible **fixed hub maps**. The elementary [held-word bound](all-name-held-word-tape-boundary.md) has a different scope and sharper fibre accounting. Here the hubs can mix word blocks coherently; it is still a fixed-port pure word problem, not an arbitrary spatial arithmetic transformation.

## Fixed maps, a shared label and two complete original origin records

Let each raw endpoint have \(D\) word labels. The original source word wires give \((x,y)\) to each of two separated origin copies. Supply one common auxiliary label \(r\in[R]\) to both origins, independent of the two raw words. Allow each origin to apply its arbitrary signed linear map to its complete local record \((x,y,r)\). At the two independent hubs allow arbitrary fixed signed linear maps \(A,B\) on their raw word labels. They are **not** controlled by \(r\) or another erased shared state. The target has its actual name tuples \(\ell=(u,v,z)\), each present once, with the entire named tuple at each origin and the literal \(u,v\) at the hubs. There are \(M=\gamma D^2\) retained tuples. The argument works over real or complex scalars, without positivity.

Let \(P\) be the number of literal endpoint pairs appearing in the target name table, and \(d_U,d_L\) be the ranks of the output hub maps on their active output spaces. The target endpoint flattenings force those ranks to be at least the active endpoint counts, hence at least \(\gamma D\) in the original permutation-name table: for any fixed endpoint word, each name determines at most one partner. Then a necessary condition is
\[
                        R\ \ge\ \frac{M}{P+D^2-d_Ud_L}.
\]

## Simultaneous two-hub pivots

Choose \(d_U\) independent raw upper columns and \(d_L\) independent raw lower columns as pivot bases of the two hub images. Quotient the first origin output by the span of the images of every \((x,y,r)\) with either raw hub index off its pivot list. At most \(R(D^2-d_Ud_L)\) dimensions are killed. Choose a set \(J\) of target literal name basis vectors whose first-origin images in this quotient are linearly independent and span them. Thus
\[
                |J|\ge M-R(D^2-d_Ud_L).
\]
On the second origin output, project onto the **literal** coordinate vectors in \(J\). This need not be the same map as the first quotient. It keeps the name records distinct and avoids using independence of all projected target coordinates at once.

Now apply a dual upper pivot and a dual lower pivot to the two hubs. On the transformed source only the one raw pivot pair survives, since the nonpivot origin contributions were removed. Its two-origin matrix has rank at most \(R\), one rank-one contribution per shared label. On the target, for each name in \(J\) whose two hub coefficients under these duals are nonzero, the corresponding term is a nonzero scalar times an independent first-origin vector and a distinct second-origin basis vector. The rank is exactly the number of such terms, with no possible signed cancellation among them. For every fixed target pair \((u,v)\) there exist a dual upper and a dual lower pivot with nonzero coefficients on those two literal words. With that choice all names in \(J\) for \((u,v)\) occur in this independent matrix. There can therefore be at most \(R\) names in \(J\) for each pair. Consequently \(|J|\le RP\); combining gives the claim.

## Consequences on original type support

For the single original pair, \(P\le DD_{\max}\) since permutation names preserve type. Substituting \(d_U,d_L\ge\gamma D\) yields
\[
                  R\ge \frac{\gamma}{D_{\max}/D+1-\gamma^2}.
\]
In particular when \(1-\gamma\le D_{\max}/D\) and \(\gamma\to1\), one needs \(R\) at least a constant times \(D/D_{\max}\), a polynomial in word length. This proves an additional \(\Omega(\log n)\) shared log-alphabet under the displayed fixed-map architecture **even with arbitrary signed word mixing**. The rate hypothesis is explicit: \(\gamma\to1\) alone does not give that particular logarithmic decay comparison. In the original full-positive-read random menu one can make \(1-\gamma\) inverse-polynomial of arbitrarily prescribed exponent by increasing the constant in logarithmic prefix slack (the type-orbit collision bound in the [original conversion](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6fef85bc1e2368ab3ffa52f361250dfec9c905ec/research/foundations-rebuild/print/simultaneous-pairings-on-product-columns.tex#L372-L403)). For a fixed old menu the displayed quantitative lower is used as it stands.

There is also a joint version for newly paired slots when the old matched roster, names and controls are **held fixed and not loaned** to the new word operation. Condition on those old literal data and the stipulated new whole-slot pairing. Each side now has raw word tuple alphabet of size
\[
 D_{\rm tot}=\prod_i D_i^{\,N-c}.
\]
The remaining target names have \(\gamma_{\rm new}D_{\rm tot}^2\) entries, with \(\gamma_{\rm new}=\prod_i\gamma_i^{a_i-c}\); each endpoint tuple is incident to at most \(D_{\rm tot}\) entries. The supported endpoint pair proportion is at most \(\prod_i(D_{i,\max}/D_i)^{a_i-c}\), by the original equal-type tests on the new pairs and ordinary full words elsewhere. Apply the same proof with \(D_{\rm tot}\) and this pair count. This permits coherent signed mixing across all these remaining word slots at each independent hub. If the original menu has been chosen with density defect smaller than this pair proportion at fixed \(N\), the lower log-alphabet is of the order of the sum of the newly paired type losses. It does **not** assert that this defect comparison holds for unbounded \(N\) under one prescribed fixed prefix slack. The exact inequality above remains valid with the actual retained fractions.

The obstruction does not cover erased controls that choose a different hub map for each \(r\), or protocols that mix the old marked name wires before restoring them, or the full arithmetic-geometric transfer. The conditional name-rank fallback is still allowed and costs real shared width; this bound identifies a class of signed word rechartings that cannot make that resource disappear. Independent rank and coefficient audit; no Lean compilation.
