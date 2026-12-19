# An integral extension of two complementary triangle diagrams

This example adds one genuinely mixed label to a product of two marked triangles. It preserves all independent triples and four-element bases among the resulting seven labels, but gives another nontrivial three-line plane on the mixed triangle. It shows why an argument about an isolated product of planes does not apply to a larger diagram containing scalar summands.

## The seven physical labels and cuts

Let $a,d,b,f$ be independent forms on $\mathbf F_2^4$, and put $e=a+d,\ g=b+f,\ c=a+b$. Choose $U=\mathbf Z^2$ with three marked lines $L_a,L_d,L_e$ given by $u_d+u_e,u_d,u_e$ for a basis $u_d,u_e$. Similarly choose a plane $V$ with lines $L_b,L_f,L_g$, any two of which form a basis. For the first diagram add scalar directions $z_d,z_e$, in the respective marks $\{a,e\}$ and $\{a,d\}$. For the second add a scalar $t$ that belongs to none of its three marks. Take the tensor product of these rank-four and rank-three objects. The six old cuts act on their respective factors.

Define $F:U\to\langle z_d,z_e\rangle$ by $F(u_d)=z_e,\ F(u_e)=z_d$; it is unimodular. Fix a generator $v_b$ of $L_b$. The cut of $c$ is the primitive graph
\[
  C=\{\,u\otimes v_b+F(u)\otimes t:u\in U\,\}.
\]
It has rank two on the rank-twelve lattice.

## Integral splitting on the named lists

Without $c$, the two triangle diagrams remain a literal tensor product. For a list with $c$, two first-triangle marks and one second-triangle mark $j\ne b$, write $V=L_b\oplus L_j$. The shear adding $F(u)\otimes t$ on $U\otimes v_b$ fixes all first-triangle cuts and the $j$-cut. Before the shear the added cut is $U\otimes L_b$, which splits integrally with the indicated marks. For a list with $c$, two second-triangle marks and one first-triangle mark $i\ne a$, shear in the other direction, adding $F^{-1}(z)\otimes v_b$ on $z\otimes t$. It fixes all second-triangle cuts and the cuts for $d,e$, and sends the coordinate cut $\langle z_d,z_e\rangle\otimes t$ to $C$. In either case all basis changes are unimodular. These are precisely the independent four-element lists containing $c$. Every independent triple among the seven extends to one of the independent four-element lists, because the whole label set spans the physical four-dimensional space. In particular these decompositions are valid at every prime and finite depth.

By contrast, the three cuts for $a,b,c$ have a plane with three marked lines. In $U\otimes v_b+\langle z_d,z_e\rangle\otimes t$, take a basis of $U$ consisting of a generator of $L_a$ and $u_d$; pair each corresponding row $x=u\otimes v_b$ with $y=F(u)\otimes t$. For the first pair the $a$-cut is full and the $b,c$-cuts are the primitive lines $x,x+y$. For the second pair the three cuts are the primitive lines $y,x,x+y$. The other coordinates split. Thus the mixed triple has a rank-one modularity defect, integrally.

## What this example does and does not give

For the first triangle use the usual modularity quotient, taking $a$ as the distinguished mark. It is the product of the one-dimensional defect line with the entire second factor $V+\langle t\rangle$. The image of the corresponding quotient restricted to $C$ is the line with second factor $L_b$: each restriction to $C$ is the graph of the corresponding first mark, and the added $t$-component lies in the denominator of the unrestricted quotient. This image cuts the other triangle's plane along a genuine line. It is not a union of whole plane factors. For the second triangle the restriction to $C$ has zero image, since the nonzero $t$-component of every nonzero graph vector excludes it from all second-triangle cuts. Consequently the example does not give the required independent half spectator laws. Even on the first triangle the induced rank is $1/3$, not $1/2$, and its image meets the induced $f$- and $g$-cuts trivially. The point is to exhibit a coupled integral block outside the exterior and isolated-plane models, not to claim calibration.

The [finite replay](../../computations/check_sixteen_letter_seven_label_extension.js) verifies all 32 independent triples, all 21 independent four-element bases, and the mixed defect over three residue fields. The integral splitting proof does not depend on these fields. Extending the seven labels to all fifteen while retaining the full target, as well as the discrete, signed, and unbalanced comparisons, remains open.
