# CP-IR20 — Full-weight marked degree and excess contact

Independent all-lines experiment, branch `research/independent-all-bottlenecks`, scope [issue #20](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/20). Main pin `a26553bc902baaeecc984869e18ca43cecc0be38` for CB39/41/43/46–49/53/62/67/98/100. Specialist pin [C39 `3a87dff`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/3a87dff68e9fc4bae46e994df17c5521a24142a9) for AP63–70 and AP105. The arithmetic bound uses the stated actual indexed, period, and mixed-image lattice inputs and the original real regulator normalization. [IR20](../research/independent/22-degree-and-escaping-contacts.md) · [IR19](../research/independent/21-arithmetic-degree-tail.md)

**BN-01 / BN-06, F0.5c.** At each eligible primitive triple with all three channels active, use every even $4\le k\le K=\lfloor(1+\log c)^{1/5}\rfloor$ of the actual CB100 family. The mean log index is at most

$$
3E_{>Y}+O(K^2\log(2+K)+\sqrt{1+h}+hY/K),\qquad 3\le Y\le K,
$$

where $E_{>Y}=\sum_{p>Y,\ p\mid abc}(v_p(abc)-1)\log p$ and $h=\log c$. The local capped average is AP105.4–6 with CB62/67 on the complete interval, including weights of infinite raw order. The proof charges the CB41 source order, AP70.5 mixed saturation and CB100 real norm on the same marked line. [AP105, C39](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/58-class-number-averaging-and-marked-lifting.md) · [CB67](../research/grh-comparison/41-class-number-anchor-cutoffs.md)

With tight normalized excess contact, the mean negative degree is $o(h)$ without deleting weights. The fixed-support height input is the $S$-adic Subspace Theorem as in IR10. The effective version bounds the number of exceptions to $L_S\ge h-\lambda$ on $X\le c<2X$ by $(1+C\log X/\lambda)^{3|S|+1}$ for $\lambda\ge5$, by packing the valuation vectors together with $\log(c/a)$. Outside those exceptions the mean negative degree is at most $\lambda+E_{\mathrm{out}}(S)+3E_{>Y}$ plus the displayed error. When excess off a fixed set is $o(h)$ and the weight-four raw orders on that set are finite, the weight-four degree is at least $-o(h)$ individually. These are deductions on the cited inputs and remain subject to independent review.

1. Bound the excess beyond growing cutoffs on a broader class of arithmetic triples, or construct an independent comparison on the same detector that controls its effect.
2. Retain the original supported comparison, both native maps, conormal and real costs, and calibration/abundance hypotheses in any extension to the unrestricted BN-01/BN-06 programme.
