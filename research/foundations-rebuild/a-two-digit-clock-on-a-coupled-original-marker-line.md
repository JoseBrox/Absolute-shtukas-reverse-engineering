# A two-digit clock on a coupled original marker line

**AP27BZ (two endpoints).** This fixture differs from the [centered two-marker window](two-coupled-original-marker-switches.md): no pair of original switch signs passes both readings. Use **exactly the two actual endpoint readings** defined below. On one fixed full primitive original marker target, each endpoint has an ordinary full lift, while the ordinary common image has zero intersection with the target. At every prime and depth, the ambient-reduced ordinary common image and the direct fresh common named source meet the full target exactly in its \(c_1c_2\)-annihilator. In particular two literal \(m_3\) markers give a \(9\)-annihilator, not the condition of two separately imposed single-marker annihilators. No product of two independently raw projected images or any real norm estimate is used. The [exact replay](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/main/computations/two-coupled-marker-switches/README.md) checks the finite cutoff and residue calculations.

## 1. The actual W family, fixed supports, and one shared right cutoff

Use the [original W array](ordinary-clocks-on-a-nonfactorized-prime-aperture.md) and the [original moving-window construction](common-lifts-under-moving-original-spectator-cutoffs.md), with \(a=a_0\), \(u_R=u_0+x\), with \(d=\sigma/48{,}000{,}000\), \(|x|\le d\), and \(N\ge20\) with the actual \(\eta_N\le1/100\). The right columns in tag order \(1+,1-,2+,2-,3+,3-\) are \(b_1,e_1,b_2,e_2,b_3,e_3\), with \(b_1=(1,2,0),b_2=(1,1,1),b_3=(1,0,3)\). The original left charge tuple and left price are unchanged. Keep one active right slot, two actual switch slots \(X_1,X_2\) in the \(S_1,S_3\) opposite frame, \(N-4\) genuine right spectators \(Y_i\) in that same frame, and one terminal spectator Z in its actual \(S_1,S_2\) frame. There are \(N\) right slots in total.

Define
\[
  \begin{gathered}
  \mathcal B_2(u_R,t)=N(\alpha_R-\sigma\eta_N)-(N-4)u_R+t,\\
  \mathcal B_2(u_0+x,t)=\mathcal B_{20}+x/2,\\
  \alpha_R=[g(a_0)+g(u_R)+g(t)]/3
  \end{gathered}
\]
where \(\mathcal B_{20}=\mathcal B_2(u_0,t_0)\), and \(g(v)=\mathbb E|S+v|\) for the actual centered normal \(S\) of variance \(\sigma^2\). This is an equation in the genuine physical level \(t\), not independently assigned right offsets. On \(|x|\le d, |t-t_0|\le4d\) the W cube contains every tested point by \(|\Phi'|\le2/(5\sigma)\) in physical units. As in BS, \(g'(u_R)\in(.49,.51)\) and \(g'(t)\in(.65,.68)\). The partial in \(t\) is \(1+Ng'(t)/3>0\), and the ratio of minus the partial in \(u_R\) to this partial for the zero-function \(\mathcal B_2-\mathcal B_{20}-(u_R-u_0)/2\) is
\[
       \frac{3-(21/2)/N-g'(u_R)}{g'(t)+3/N}\in(2,4).
\]
For \(N\ge20\) the lower bound is \(>(3-21/40-.51)/(.68+.15)>2\), and the upper is \(<(3-.49)/.65<4\). Along the horizontal and slope-four paths from the center, the function changes with opposite signs in the direction of \(x\), bracketing the unique root, with \(|t-t_0|<4d\). Use just the two true roots at \(x=\pm d\) and their unchanged W left accommodations.

Set \(Z_0=t_0+\sigma/2\), \(Y_0=(\mathcal B_{20}-Z_0-10d)/(N-4)\). The true bounds \(\alpha_R^0>.79\sigma\), \(u_0<.7\sigma\) give \(Y_0>.08\sigma\), since \(N(\alpha_R^0-\sigma\eta_N)-\sigma/2-10d>.78(N-4)\sigma\). Each \(Y_i,Z\) score is in its genuine band about \(Y_0,Z_0\) with radius \(d/[1024(N-3)]\), giving
\[
 D=\sum_i Y_i+Z=\mathcal B_{20}-10d+\Omega,\qquad |\Omega|\le d/1024.
\]
Write \(\xi_i=X_i+u_0\) on each genuine \(S_1,S_3\) frame, and use the exact physical intervals \(|\xi_1-d/32|\le d/1024,\ |\xi_2+d/32|\le d/1024\). The active literal \(1+\) score band is
\[
                     |s-(10d-3d/4)|\le d/1024,\qquad s=S_1+a_0.
\]
On every left slot keep the actual \(L=[3\sigma,31\sigma/10]\) band and literal left1 as in BS/BV; its original score is above each genuine \(\alpha_L\), even as the original right tags differ. Let \(F\) be the [primitive product](primitive-products-at-every-depth.md#1-statement) of all these true bands on disjoint slots, and \(r_F>0\) its rank. These fixed score restrictions re-use the original W primitive paths, not a simultaneous scalar frame for \(S_1,S_2,S_3\).

For lower witnesses keep original active \(1+\), \(2+\) on all \(Y_i\), and literal \(3-\) on Z. As in BS, the exact original right inequality then is
\[
                s+\operatorname{score}(X_1)+\operatorname{score}(X_2)
                      \ge 10d-\Omega+x/2.                             \tag{1}
\]
The two marker scores are genuinely summed with **one** common budget. Literal marker \(2+\) has score \(\xi_i+x\), and \(2-\) has score \(-(\xi_i+x)\), both in its own \(S_1,S_3\) frame. In \(d\)-units the total needed from them is \(1/4\pm2/1024\) at the minus endpoint and \(5/4\pm2/1024\) at the plus endpoint. At the minus endpoint only the sign pair \(--\) passes (score \(2d\pm2d/1024\)); at the plus endpoint only \(++\) passes (same score bound). Both mixed pairs have score at most \((1/16+2/1024)d\), below even the lowest needed score by \((47/256)d>0\). The wrong same-sign score is at most \((-2+2/1024)d\). The winning margin is at least \(191d/256\). In particular no pair of original switch signs is admissible in both readings on this exact active band. This fixture does not assert individual full lift at intermediate readings.

The original permanent marker names \(1-\) and \(3+\) have respective scores \(u_0-a_0-\xi_i\) and \(t-u_0+\xi_i\) in the true marker frame. Each is at least \(5\sigma/24-(4+33/1024)d\): both central mass gaps are \(1/12\), and use the original density bound. The other marker, if any literal switch name, has score at least \(-(1+33/1024)d\). Thus **every** pair containing one permanent nuisance and any switch or permanent nuisance on the other marker passes (1) on the **whole** chosen product for both endpoints. These are literal true ordinary word admissions at the fixed scores on all other factors.

## 2. Primitive fixed full target and ordinary separate endpoints

For each fixed nonzero \(c_i\in3\mathbb Z\), use the [primitive full-marker direction](primitive-full-marker-lifts-at-a-moving-switch.md) \(m_{c_i}=(1,c_i,c_i)\), with
\[
 m_{c_i}=c_i b_2+(1-c_i)e_1
        =c_i e_2+n_i,\qquad
 n_i=(1-c_i/3)e_1+(c_i/3)b_3.
\]
The full target \(\mathscr T\) inserts original active \(b_1\), the two fixed marker directions \(m_{c_1},m_{c_2}\), all \(Y\) original \(b_2\), Z original \(e_3\), and every left original \(e_1\), on \(F\). Choose its distinguished coefficient coordinate \(1,1,1\) on active and the two markers, \(2\) on Y, \(3\) on Z, and \(1\) on left: the resulting coefficient is exactly \(1\), so \(\mathscr T\) is primitive with rank \(r_F\) and the same actual ordinary full reduction length \(h r_F\).

At the minus endpoint use the \((c_i e_2+n_i)\) formula on each slot, at the plus endpoint the \((c_i b_2+(1-c_i)e_1)\) formula. Distribute these two exact integral coefficient identities as a finite linear combination of **original named pair words**. The sole term with no permanent nuisance uses the actual winning same-sign pair; every other term contains a verified nuisance, with every other original tag held fixed. This is a literal ordinary endpoint lift in all full coefficient rows, not a formula multiplying independently reduced raw images. Each of the two separate ordinary image intersections contains all of \(\mathscr T\), and the separate ambient-reduced and direct fresh endpoint images also individually contain the full appropriate target.

## 3. Necessary all-source two-marker reader and the fixed active extraction

Use the original scalar coefficient reader \(e_2^*\) **at both** X slots and each Y, \(e_3^*\) at Z and \(e_1^*\) at each left slot. This is only an ordinary and reduced **necessary** readout of arbitrary full outputs; it does not define the target. On X and Y the surviving right names are among \(1+,2+,2-\), with the original same \(S_1,S_3\) frame. Original \(1+\) at either X is dominated by \(2+\) on the same true score \(S_1\), since \(a_0<u_R\); treat it as the fixed plus-sign class for upper necessity without changing a source word. On positive Y, \(2+\) dominates all survivors; Z's possible \(2+,3+,3-\) use its true \(S_1,S_2\) frame, and original \(3-\) wins uniformly since \(Z-t>\sigma/2-5d\). The two X markers use the same physical pair charts on their distinct factors; **no** \(3-\) at X survives these actual coefficient readers. At a reduced depth a coefficient can vanish, which only discards a term. The outer physical band readouts commute with each surviving word's right score test in its own genuine disjoint product frame, as in BS. The left restriction can be dropped for necessity. Thus on each original name, ordinary or in the direct fresh intersection of the actual reduced external source rows, (1) with literal switch signs is a necessary comparison. The plus-sign replacement just bounds the actual original score; it never replaces one sign with another between readings. Reduction of an ordinary admitted named tuple is separately a valid reduced tuple.

Before the active shift, the bound for any fixed signs \(\epsilon_i\) is
\[
 10d-\Omega+x/2-\epsilon_1(\xi_1+x)-\epsilon_2(\xi_2+x).
\]
It lies strictly between \(7d\) and \(13d\), by the stated boxes; the error from \(10d\) is at most \((5/2+67/1024)d<3d\). Every surviving active named coordinate therefore lies in the same **old centered strict** cut, since the mark moves by at most \(d\) at \(u_R\) and \(4d\) at \(t\). On this actual strict sextuple the division-free extractor
\[
                 \pi_{a_0}(-3y_1+2y_2+\rho_{t_0}y_3)
\tag{2}
\]
returns exactly its literal \(1+\) coordinate ordinarily and at every exact residue depth. Indeed \(\pi_{a_0}\) is the original \(P(a_0)/R(a_0)\) projection, and \(\rho_{t_0}\) uses the **original terminal** \(P(t_0)/Q(t_0)\) split. The \(2+\) coordinate is in \(P(u_0)\subset P(t_0)\), the \(3+\) coordinate in \(P(t_0)\), so (2) cancels both; terminal \(3-\) lies in \(Q(t_0)\) and is killed *there*; \(1-,2-\) lie in \(R(a_0)\), and \(1+\) is fixed. These are actual within-frame primitive decompositions. Subsequent readout of the designated active band is in its true \(S_1,S_3\) frame, with which the \(1+\) right cutoff commutes.

For any common named source, each fixed pair of marker signs is excluded at one or the other endpoint for the literal active \(1+\) score band by §1. The same holds for any original \(1+\) nuisance used in place of a plus marker sign by the same-path dominance above. Therefore after (2) the original active band component is zero, in both the ordinary and the direct fresh test. The full target under these readers is the active \(b_1\) direction multiplied by \(c_1c_2\); (2) is unit on that active target band. Consequently the ordinary upper requires \(c_1c_2 w=0\) on \(F\), and the reduced upper requires \(c_1c_2\bar w=0\) in \(F_h\), where \(w,\bar w\) are the physical coordinates of the full target. This is an all-source necessary test proved with true named support and absolute clocks. It is not a two-marker scalar target.

## 4. Exact common residues on the unprojected full target

Since \(c_1c_2\ne0\) and the ordinary primitive carrier is torsion-free, the ordinary common-source image \(I^\mathrm{com}\) has \(I^\mathrm{com}\cap\mathscr T=0\). If its ambient-reduced image meets the target at a residue, its ordinary representative is a [reduction](../intrinsic-comparison/ordinary-reductions-from-positive-volumes.md#3-reading-a-window) of one genuine common named source; the same already proved necessary reader applies. The direct fresh upper applies separately in the reduced named rows. Both force \(c_1c_2\bar w=0\).

Conversely expand the full **marked** tensor:
\[
 m_{c_1}\otimes m_{c_2}
 =n_1\otimes n_2+c_2 n_1\otimes e_2+c_1 e_2\otimes n_2
       +c_1c_2 e_2\otimes e_2 .
\]
The first three groups are true ordinary **common** original sources, since each literal summand has a permanent nuisance on at least one marker and every other tag is fixed. For \(c_1=c_2=3\) these are exactly the three literal pairs \(b_3\otimes b_3,\ 3b_3\otimes e_2,\ 3e_2\otimes b_3\) before reduction. Take an ordinary lift of any physical \(\bar w\in F_h[c_1c_2]\) in the same primitive product, and use only these first three groups. Their true full output need not be on the ordinary target direction; its **full residue** equals the target because the last displayed term vanishes. This supplies both ambient ordinary reduction and direct fresh common lower without tensoring raw maps.

Thus the ordinary common-source image has zero intersection with the target, but the ambient-reduced and direct fresh intersections with \(\mathscr T_h\) are exactly
\[
       \mathscr T_h[c_1c_2],\qquad
       \text{of length }\min(h,v_p(c_1)+v_p(c_2))\,r_F .
\]
The two separate images contain the full target at every depth. For \(c_1=c_2=3\), the entire target residue is common at the first two depths at three, only the last two layers survive at larger depths, and no nonzero target residue is common away from three. The two individual BV-style annihilator conditions imposed separately would instead force one last layer; that is not the common-source law for this genuine coupled fixture. This does not claim that a tensor operation on two arbitrary reduced images can account for the difference. It arises from the exact shared \(\pm\)-score tests and actual full nuisance-pair expansion.
