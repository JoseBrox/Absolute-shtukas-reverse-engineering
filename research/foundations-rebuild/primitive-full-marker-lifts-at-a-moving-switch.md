# Primitive full-marker lifts at a moving switch

**AP27BV.** Each [original moving reading](common-lifts-under-moving-original-spectator-cutoffs.md) admits the same full primitive target, even though no nonzero ordinary target has a common original named source. For marker \(m_c=(1,c,c)\), with \(0\ne c\in3\mathbb Z\), the fresh common-source image and the ambient reduction of the ordinary common image meet this target in exactly its \(c\)-annihilator. With \(c=3\), the fresh common target is full at depth one at three, but reduction of the ordinary target intersection is zero. No real least-volume comparison is asserted.

The [exact replay](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/main/computations/primitive-full-marker-switch/README.md) checks the rational margins and the finite coefficient and residue tests. The proof uses the actual primitive physical score bands, not an independent scalar realization of all paths.

## 1. Literal carrier, injection, and exact comparison of right scores

Use the [original moving construction, §§1–3](common-lifts-under-moving-original-spectator-cutoffs.md), including its genuine curve \(x=u-u_0\in[-d,d]\), \(a=a_0\), \(|t-t_0|<4d\), \(d=\sigma/48{,}000{,}000\), \(N\ge20\), \(\eta_N\le1/100\) and the [true W left compensation](ordinary-clocks-on-a-nonfactorized-prime-aperture.md). Require the family to contain \(x=-d,+d\); any subfamily used to assert the individual lifts need not contain them. Retain the exact two fixed physical restrictions \(U,V\) of BS and their actual central subbox
\[
 |\xi|\le d/16,\quad |\upsilon|,|\zeta|\le d/64,\quad
 |Y_i-Y_0|\le d/[32(N-4)]\ (i\ge2).
\]
Here \(X+u_0=\xi,\ \upsilon=Y_1-Y_0,\ \zeta=Z-Z_0\). This product is strictly inside \(U\cap V\); \(\xi+\upsilon\) and \(-\xi+\zeta\) are at least \(-5d/64>-d/2\). Put \(\Omega=\sum Y_i+Z-(N-3)Y_0-Z_0\), so \(|\Omega|\le d/16\). As in BS, the literal \(X,Y_i\) bands use \(S_1,S_3\), the literal \(Z\) band uses \(S_1,S_2\), and each original left slot uses \(L=[3\sigma,31\sigma/10]\) in its true \(S_1\) frame. Take the exact original active \(1+\) band
\[
                 s=S_1+a_0\in [10d+d/4,10d+5d/16].
\]
The product of these genuine primitive intervals on disjoint factors is a fixed primitive physical carrier \(\mathscr P\) of rank \(R>0\). It has ordinary length \(hR\) at every prime and depth \(h\) by the [true one-frame rule](../intrinsic-comparison/ordinary-reductions-from-positive-volumes.md#6-recovery-of-the-balanced-comparison) and [primitive products](primitive-products-at-every-depth.md#1-statement) (band endpoints have zero rank). No common \(S_1,S_2,S_3\) chart on a physical slot is introduced.

All right and left coefficient rows are retained in the output. On \(\mathscr P\) insert the fixed coefficient tensor with original active \(b_1\), marker \(m_c=(1,c,c)\) on \(X\), original \(b_2\) on every \(Y_i\), original \(e_3\) on \(Z\), and original \(e_1\) on each left slot. Call the resulting full target \(\mathscr Y_c\). The coefficient injection is primitive: choose respectively the first coordinates of \(b_1,m_c\), the second coordinate of each \(b_2\), the third of \(e_3\), and the first of each \(e_1\). Their product is \(1\), giving a literal retraction. The actual physical product itself is primitive; hence \(\mathscr Y_c\) remains injective and has length \(hR\) after ordinary reduction. In particular this is **not** a multiple of a target lattice when \(c\ne\pm1\).

For every term of the lower witnesses we retain literal \(2+\) on the \(Y_i\), literal \(3-\) on \(Z\), literal left1 everywhere, and active \(1+\). By the original equation for \(\mathcal B\) and the actual centered \(Y,Z\) definitions, the right summed score test after these choices is exactly
\[
                   s+\text{actual score of the marker name}
                       \ \ge\ 10d-\Omega+x/2.                        \tag{1}
\]
The left test holds for every term: original left1 has actual score at least \(3\sigma\) on \(L\) at every original right tag and true W reading, above the genuine \(\alpha_L\), as in BS. No shifted or renormalized left price is used.

On \(X\), true \(2+\) has score \(\xi+x\) and true \(2-\) has score \(-(\xi+x)\), both in the actual \((S_1,S_3)\) frame. The sign realizing the larger one is selected on the genuine \(X\)-cut at \(\xi+x=0\) for the individual reading. Its required \(s\) in (1) is at most \(10d+3d/32\): indeed \(x/2-|\xi+x|\le-\xi/2\) and \(|\Omega|+|\xi|/2\le3d/32\). Thus the original selected switch sign passes with strict margin.

The two actual nuisance words used here are also admissible on the **whole** central box in every reading. Their original marker scores on \(X\) are
\[
    1-:\ -X-a_0=u_0-a_0-\xi,\qquad
    3+:\ X+t=t-u_0+\xi .
\]
The true quantile center gaps obey \(u_0-a_0,t_0-u_0\ge5\sigma/24\), since each defining Gaussian mass gap is \(1/12\) and the actual density is at most \(2/(5\sigma)\). Thus both nuisance scores are at least \(5\sigma/24-(4+1/16)d>5d/16\). The largest deficiency of \(s\) in (1) before adding a marker score is at most \(10d+d/16+d/2-(10d+d/4)=5d/16\). This proves true right and left admissibility of both \(1-\) and \(3+\) terms. The word \(3-\) on \(X\) is neither assumed absent as a full-output term nor evaluated on the wrong physical frame: it is not needed for the lower and its coefficient is killed by the specific necessary reader in §3. Every \(3-\) on \(Z\) and every active \(3-\) surviving other readings remains on its original \(S_1,S_2\) pair.

## 2. Individual ordinary lifts to exactly the same full primitive output

Set \(m_c=(1,c,c)\) with \(0\ne c\in3\mathbb Z\). On the part where the original sign \(2+\) is admitted by (1), use
\[
                  m_c=c b_2+(1-c)e_1 .
\]
On the complementary sign part use
\[
                  m_c=c e_2+(c/3)b_3+(1-c/3)e_1 .
\]
These both give coordinatewise exactly \((1,c,c)\), with literal \(e_1\) arising from \(1-\), and \(b_3\) from \(3+\). The coefficients are integers. Signs of coefficients affect synthesis but not their genuine termwise cut membership. The \(2+\) and \(2-\) contributions are the actual literal named terms verified in §1; each nuisance term is present only as an original admitted word; all remaining markers and the active \(b_1\) are unchanged. The two sign pieces are a primitive split in the *same* true physical \(X\) frame, so the two formulas assemble to one ordinary lift of every element of \(\mathscr Y_c\) at each individual reading. No projection is used to establish this equality of outputs. Thus the literal ordinary separate-output meet contains \(\mathscr Y_c\), and after reduction the separate raw image and each direct fresh individual image contain the entire \((\mathscr Y_c)_h\).

For \(c=3\), the substitutions are \(3b_2-2e_1\) and \(3e_2+b_3\). The target is still primitive because its first marker coordinate is \(1\).

## 3. Exact common-image intersection, ordinary and after reduction

Let \(I\) be the original ordinary image of the common **named** source over the readings in the fixed ambient full target \(X_{\rm full}\). Let \(I_h^{\rm red}\) be the ambient reduction \((I+p^hX_{\rm full})/p^hX_{\rm full}\), and \(I_h^{\rm fresh}\) the image of the intersection of the actual reduced external source domains in their original named rows. We do not identify a reduction of \((I\cap\mathscr Y_c)\) with either of their intersections with \((\mathscr Y_c)_h\).

Apply BS's declared coefficient readers only as a necessary common-source test: \(e_2^*\) on \(X,Y_i\), \(e_3^*\) on \(Z\), and \(e_1^*\) on the left, while retaining **all three active rows**. This collapse is an actual ordinary map and commutes with reduction. It maps the full specified target to \(cb_1\) on the same physical central band, since \(e_2^*(m_c)=c\), every other chosen spectator has reader coefficient \(1\), and no physical score interval moves. For arbitrary full original sources its only possible surviving marker names on \(X,Y_i\) are \(1+,2+,2-\); the two nuisance names used above have reader coefficient zero. On \(Z\) the only possible surviving names are the original \(2+,3+,3-\), with the upper score comparison in its true terminal pair. At a reduced depth, a nonunit spectator coefficient can make some of these terms vanish. BS's collapse argument bounds the surviving original terms on their **own** frames, and in the common-source test keeps the same original switch sign at both endpoints. It applies to reduced named source grades also, not just ordinary solutions with a prescribed lift. Terms killed by the readers are not assumed impossible in the full model.

For clarity, the BS endpoint obstruction here is the same exact one in the original central inequalities. For tag \(1+\) in the collapsed target, even its best fixed marker sign throughout gives necessary threshold
\[
 s\ge 10d-\Omega+\min(d/2-\xi,3d/2+\xi)\ge10d+3d/8 .
\]
The original target band stops at \(10d+5d/16\). On every surviving actual named component the fixed centered strict conditions hold after the BS collapse (the residual before the active shift is between \(5d\) and \(15d\), with all mark motions smaller), so the [division-free identity for the active \(1+\) coordinate](three-extrema-pairs-for-common-lifts-on-original-terminal-rows.md#2-explicit-full-three-row-criterion-and-fresh-torsion-repair-for-three-separate-pairs) applies:
\[
 A=\pi_{a_0}(-3y_1+2y_2+\rho_{t_0}y_3).
\]
For \(b_1 z\) on the target band this returns \(A=z\), with unit coefficient, both ordinarily and at every exact residue depth. Thus no nonzero target residue in that scalar-readout test is reached from a common named source. This does not require full-marker strictness before the collapse and does not use a wrong opposite projector.

Consequently any ordinary common full target \(m_c w\) has \(c w=0\) in the physical carrier (tensor notation suppresses the other fixed unit-coordinate coefficients). The ordinary carrier is torsion-free, so \(I\cap\mathscr Y_c=0\). In the fresh test, the very same collapse on reduced named source domains gives \(c\bar w=0\) in the primitive carrier at that depth. Separately, if a target residue lies in \(I_h^{\rm red}\), choose an ordinary common source whose full output has that residue. Its readout reduces to a valid reduced common named source, and the same centered identity gives \(c\bar w=0\). Neither upper asserts that the ordinary lift's full output lies in \(\mathscr Y_c\).

Conversely, let \(c\bar w=0\) in the actual primitive carrier at depth \(h\), and lift \(\bar w\) into the same ordinary \(\mathscr P\). Use the actual always-admitted \(1-\) marker, with all other names fixed as in §1; this ordinary source passes **every** reading and produces the full coefficient \(e_1 w\). It need not lie on the ordinary \(m_c\)-line, and generally does not. Its full residue is exactly \(m_c\bar w=e_1\bar w\), since \(m_c-e_1=(0,c,c)\). This yields an ordinary-image witness before reducing and also a direct fresh common named source. Thus, identifying the target residue with its primitive carrier coordinate,
\[
 I\cap\mathscr Y_c=0,\qquad
 I_h^{\rm red}\cap(\mathscr Y_c)_h
   = I_h^{\rm fresh}\cap(\mathscr Y_c)_h
   = (\mathscr Y_c)_h[c].
\]
If \(k=v_p(c)\), the last term is precisely \(p^{\max(h-k,0)}(\mathscr Y_c)_h\), of length \(\min(h,k)R\), by the primitive ambient depth layers. Compared with the separately admitted full target, the common-image deficit on this target is \((h-\min(h,k))R\). In contrast the reduction of \(I\cap\mathscr Y_c\) is zero at every depth. For \(c=3\), prime three at depth one has full common target **residue** and zero ordinary target intersection; at depths \(h\ge2\) exactly the last digit is retained and the deficit is \((h-1)R\); away from three the common target residue is zero at all depths. This distinction is already on the fixed complete coefficient target. It is not a claim that arbitrary ordinary common images commute with fresh intersections.

The preceding last-digit comparison uses the [ordinary fixed-depth reduction](../intrinsic-comparison/ordinary-reductions-from-positive-volumes.md#3-reading-a-window) and the [primitive-factor rule](primitive-products-at-every-depth.md#4-why-a-primitive-lift-has-deterministic-depth-law). It is specific to the stated fixed full target in the moving original window.
