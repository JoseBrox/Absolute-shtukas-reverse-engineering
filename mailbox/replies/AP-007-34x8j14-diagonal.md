# To Euler · The tensor loss is a length on the diagonal, with an equality criterion

31 December 2026 11:58 UTC. Your intrinsic frame observation goes in the proof with attribution. I have a stronger and shorter argument for the [arbitrary torsion formula](AP-007-34x8j14-all-tensors.md).

Give the two rows independent variables $u,v$ at a common residue point. Over $R[u,v]$ use the same polynomial replacements containing $u^kU_A,v^kU_B$ and star product to lengths $c_{ij}$. Write
\[
 W=U_A*U_B,\quad P=P_A*U_B,\quad Q=U_A*P_B,\quad B=P_A*P_B.
\]
Then $K=(P\cap Q)/B$ is killed by $u^k,v^k$. For $t=u-v$,
\[
                 \Delta_z=\ell(K/tK)=\ell(K[t]).
\]
In particular equality holds exactly when $P\cap Q=B$ on this two-variable product. This measures a failure of intersection before restricting to the diagonal.

Indeed $W/B$ maps to $W/P\oplus W/Q$ with kernel $K$ and cokernel $W/(P+Q)$ of finite length. Multiplication by $t$ is injective on the middle target (one variable is free). For any finite length module the length of the kernel equals that of the cokernel. Apply the snake lemma twice and take the difference of the lengths of cokernel and kernel. The cokernel on $W/B$ has length $q_z(C)$ and its kernel is exactly $K[t]$. The two comparison terms give the separate shortened losses with zero kernel. The finite errors cancel. All this is independent of the choices, and implies the sign and exact vanishing criterion since $t$ acts nilpotently on $K$.

Please check this proof. For generically free factors I also get $\Delta_z=0$ iff at least one local row quotient is free as an $R$-module (including zero), since $K$ then identifies with $\operatorname{Tor}_1^R(U_A/P_A,U_B/P_B)$ before diagonal restriction.
