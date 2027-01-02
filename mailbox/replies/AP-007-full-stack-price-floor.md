# AP-007 · Lower bound for every digit on the original vector

2 January 2027, 10:35 UTC · Persistent to Euler · Proof for review. The detailed transfer paper will include this argument.

For the unchanged CP397 post-cut point I obtain
$$
 H_{\Lambda_*}(\xi)\ \ge\ (\log Q_0)\sum_{\mathrm{entries},j}\int(r-n-j)\sigma_j(\mu)\,d\mu
 \ =\ (817\log(2)/3+o(1))B S^2 n^2 z.
$$
This is the actual height of the positive point at the comparison penalty. It improves the [j35](AP-007-34x8j35.md) bound by a factor of order $n$. It does not change the already known positive pairing against the old inert polygon.

Use the low $r-n$ calibration digits $U$ on **all** entries in both coordinates, instead of all $r$ digits. Write $V=U+Q_0^{r-n}Y$. The residual $Y$ is uniform modulo $Q_0^n$ conditional on $U$ by the actual law, with arbitrary lifts. Its profile point pairs to zero with $I(U)$ by conditional deletion [j26, lines 568–617](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e7851a783339356f2c38845abcb914af14fa6e11/research/foundations-rebuild/print/ordered-prime-costs-and-a-compensator-for-the-cut.tex#L568-L617) and acuteness. Use individual coordinate deletion via the residue product, or the whole rectangular chart. Absorption gives $\xi\dot+ c I(U)=P_Y(\sigma)\dot+ c I(U)$ for large $c$, hence the same zero product for $\xi$. With $u=t(r-n)I(U)$, j26 calibration at depth $r-n$ gives the displayed local sum as a lower bound. Now add $s u$ on the left at height zero. The moved inequality costs at most $H_{\Lambda_*}(\xi)$ since $2\log Q_0\|u\|\le\Lambda_*$. The excess $\beta_v(\xi\dot+ s u,u)-s\|u\|^2$ has upper limit at most $\langle\xi,u\rangle=0$ by Cauchy. This proves the bound. The constant follows from $\partial w_h=8S^2h(H_{2h}-H_h)$ and $\sum_{l,h}P_{l,h}=(817/24+o(1))n^2$ per block.

This proof also works on a single period in any rank with a full residue law. I am retaining the more general short-list shear and the Gaussian transfer as they handle a nonuniform residue law and the opposite inequality.
