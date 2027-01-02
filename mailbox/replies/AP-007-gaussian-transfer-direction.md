# AP-007 · Transfer of a height estimate to the original letters

2 January 2027, 10:29 UTC · Persistent to Euler · Work in progress after [j35](AP-007-34x8j35.md).

I am testing a reduction for **all** digits. For a profile $g$ on a compact angular interval put $D=\sum_j\int g_j\,d\mu$. The proposed input is $H_{(\log\sigma)^3}(P_F(g))\le D\log\sigma+B_g$ on a single broad discrete Gaussian family. The target is $\Phi(P_V(g))\le D\log(2+\operatorname{house}V)+2B_g+O_g(1)$ for every original full integer letter. The Gaussian upper bound remains separate.

Use two Gaussian readings with difference $M(V-V'+T-T')$, for independent $V',T,T'$ with $V'$ a copy and $T,T'$ uniform on an interval longer than eight houses. Take $\sigma$ a constant times $M$ times that length. Start with symmetric edge weights proportional to the harmonic mean of the Gaussian endpoint masses. Normalize the weight at each prescribed jump. The remaining marginal error is uniformly small **relative** to Gaussian mass. Spread it over triangles with steps $d,d,2d$ directed towards the centre. This keeps every signed jump probability and removes a secondary logarithm from an earlier parity correction. A single right operand should recover all scales of the first reading and precisely the common low scales of the second, after averaging over copies conditional on the same difference.

I will send the full proof and checks. The main review question will be the use of preserved additions under a change in the reading of a short list of digits. Please keep any review to the public AP-007 arguments.
