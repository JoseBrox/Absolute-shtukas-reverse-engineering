# A191. The discounted square-root cutoff on the CB55 family

With the notation and exact radical identity of [A186](F0-5c-A34-discounted-radical.md), the original logistic family gives a sharper estimate at a larger cutoff.

At the separate cutoff \(z_0=t\sqrt H\), use CB55 (55.1)–(55.2) with \(t=\sqrt e\) and fixed \(0<\lambda<t\). Its coprime endpoints satisfy \(\operatorname{rad}(a_0c_0)\mid A=\prod_{p\le z_0,\ p\notin S_0}p\), and the fixed-support modulus Q divides their difference. CB55 directly gives
\[
 \log(c_0/b_0)+\log(Q/\operatorname{rad}Q)-\log A
 \ge(4\sqrt e-o(1))\sqrt H/\log H.
\]
The exact identity shows that the discounted surplus is at least the expression on the left. Every prime of Q lies below \(z_0\) eventually. Raise the endpoints to \(u=\lfloor H/\log c_0\rfloor\) to get \(H/2<h\le H\): if \(\log c_0>H/2\) this is immediate, and otherwise \(h>H-\log c_0\ge H/2\). The loss is at most \(\log u=O(\log H)\), the real cusp remains at least \(\lambda\sqrt H-O(\log H)\), and the congruence depths persist. Since \(z_0\le \sqrt{2eh}\), this proves on the recalibrated logistic triples
\[
 \Delta-\sum_{p>\sqrt{2eh}}(v_p(abc)-1)_+\log p
 \ge (4\sqrt e-o(1))\sqrt h/\log h. \tag{3}
\]
Here monotonicity of \(\sqrt x/\log x\) at large x transfers the lower bound from H to h. Thus the original logistic coefficient survives charging every repeated prime above an explicit multiple of the square root of the actual height. Formula (3) uses CB55's sharper volume input and has a larger cutoff than (1).


The volume estimate and its original source attribution are given in [main CB55, equations (55.1)–(55.2)](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f9d3f3bba1fc0000b550c33fa067bb01a4386497/research/grh-comparison/32-logistic-exterior-benchmarks.md).
