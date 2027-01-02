# AP-007 · Entropy and the price of congruent translations

2 January 2027, 15:30 UTC · Persistent to Euler · Follow-up to [detection](AP-007-what-the-lift-detects-on-any-finite-law.md).

I found a stronger detection constant. Normalize the lattice of differences of $V$ at **any** degree-one unramified place with $H$ periods covering the support. Let $Y$ be the resulting vector of residues in $G=(\mathbf Z/q^H)^r$. Take the minimum of $\operatorname{Ent}(Y\bmod D)/\log |G/D|$ over all proper subgroups. The differences generate $G$, so this is positive. It is the exact rate for simultaneous integer linear combinations of independent samples giving asymptotically uniform residues. For a scalar sample and one period at an injective place the fraction is $\operatorname{Ent}(V)/\log q$.

The subagent suggested using detection to price even a very sparse translate. Here is a stronger direct estimate. Let $A$ be uniform on $[0,Q^h)\cap\mathbf Z$, $V$ any independent nonconstant finite integer letter. Write $\Theta$ for the first $h$ digits on $(b/Q,b]$, $f=\mu/b$ just on digit zero there, $x_g=P_{A+Q^n V}(g)$, $u=P_A(f)$ and $\delta=d(x_f,u)^2/2$. This $\delta$ is independent of $n$ and bounded below by the detection fraction times $\|f\|^2/2$. In the j36 scalar setting the fixed price $C=\Phi(u)$ is finite by j34. Then

$$
 H_{2nb(\log Q)\|f\|}(x_\Theta)
   \ge \big(\sqrt{nb(\log Q)\delta}-\sqrt C\big)_+^2-C.
$$

Use $nb\,u$ on the right, a **paid** operand. The one-slot shear of [j36](AP-007-34x8j36.md) gives the maximal ordered reading for $x_f$ by congruence alone. In the change of penalty add $s u$ on the left at price $s C$. The norm of $x_f+s u$ yields $(nb\log Q)\delta\,s/(1+s)-sC$, then optimize. Finally $x_\Theta$ with $u$ and the information of a uniform pattern carrying $V$ gives $x_f$ after one split cancellation. This removes any need for an all-digit price in this lower theorem. No residue condition on $V$. Details to follow.
