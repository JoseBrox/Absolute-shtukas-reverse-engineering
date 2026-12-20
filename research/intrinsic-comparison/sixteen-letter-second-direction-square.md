# Exact rank 21 in a second original two-direction square

Use the original $m=6$, $L=2$ source and its $d=(0,3,2)$ splitter, with the same selected $g=7/5$ input, numerical parity and three-class cutoffs, and both endpoint fine cuts. The added direction here is $e=(0,3,3)$, rather than the [separate adjacent-face example](sixteen-letter-adjacent-face-hull.md). All conclusions concern the original marks restricted to this finite square and quotients that retain the good labels and have a primitive kernel in the bad coordinates.

The same original root and partner fine placement conventions apply; keep the d far face. Now the native full-square C bad projection is exactly the coordinate lattice of rank nine
  L₉=span(a0,a1,a5,A0,A1,A2,A3,A4,A5),
and its actual vertical is just ZA5. Here are the decisive original bad vectors:
  U0=−a0−2A0, U1=−a1−2A1, U5=−a5−2A5,
  V0=a0−a5−A2+A3,
  V1=a1−a0−A3+A4,
  V5=a5−a1−A1+A2.
From far U0,V0,U1 first get A0,A5,A1; then recover the near a0,a1,a5 by near U's, followed by A2 from V5, A3 from V0, A4 from V1. This is an integral generation, despite the displayed coefficients 2. For the vertical, far good pivots are B′0,B′1,B′2,B′3,B′5. Near good pivots have the same five β phases, but U1 has a B′4 term; subtract the near V5 with the same β1 pivot, obtaining unit B′4, absent in far C. After unit elimination the good image is primitive coordinate of rank11, with the sole kernel relation far V5−U1=A5. The same proof works modulo all prime powers, so the distinction from e=(0,0,2) does not rely on 2-adic collapse.

Far P forces A5 fixed under every fine/marked section (full P is injective on its good projection, and both its far columns remain in the full P mark). Hence Z_C∩K=0 and all nine L₉ directions are fixed. Sharp quotient rank21 follows, attained by coordinate kill of near a2,a3,a4, which never appear in these actual native columns and whose literal complement preserves all endpoint masks and transports. Thus a universal q9-per-face-bad budget would fail already on these two directions. This conclusion is about the declared literal class; it does not preclude the larger valid receivers or another architecture.

[Exact replay](../../computations/sixteen-letter-second-direction-square.js) builds the raw columns, checks primitive pivots and the literal bad retraction for both compared directions.
