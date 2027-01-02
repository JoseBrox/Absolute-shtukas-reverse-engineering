# A primitive rank-two transport of both physical forms on the original split branches

**AP-007, 2 January 2027.** This is a linear transport on the entire indicated two-parameter split branch of one literal CP397 Gaussian record, not a pair of separately optimized points or two copied slots. The old raw coordinates and embeddings are those of the [held-aggregate compensation calculation](AP-007-native-two-form-compensation-in-held-aggregate-fibres.md). The graph uses genuine previously free original positions; those positions cannot also be required to keep their old integer values.

## The full original branch and a common Gram

Fix \(M\ge1\) and odd split depth \(N=P^d>1\), \(\gcd(M,N)=1\). Choose the named root \(\alpha^2=-1\bmod N\), and set
\[
 L_+=\{(x,y):x+\alpha y=0\bmod N\},\qquad
 L_-=\{(x,y'):x-\alpha y'=0\bmod N\}.
\]
For \(a=28\), write \(r(z)\) for the original unaugmented registered raw record with \(t=az,k=-4519z,\ell=z\). Its two forms on the same original raw carrier are \(Q_j(r(z))=g_j|z|^2\). Choose any integer \(q\) with \(M^2q\equiv-\alpha\bmod N\), and put \(\gamma=2M^2q\). The shear \(y'=y+\gamma x\) is unimodular on the scalar integer coordinates, sends \(L_+\) bijectively to \(L_-\), preserves exact trace \(2x\), and preserves the whole fixed raw cap modulo \(M\). Indeed \(\alpha\gamma\equiv2\bmod N\), and \(\gamma\) is an \(M\)-multiple. Thus it preserves the separately named opposite split zeros, not literal equality of all edge values across the two branches.

Take a fixed genuine original tag/free vector \(w\) orthogonal to the whole registered plane in both forms, with site-three zero-sum, zero-contrast shape norm \(30a^2\) and squared free norm \(C=g_7-90a^2\). The held-fibre proof realizes it concretely by the two original norm-eight shape modes there: use coefficients \(54+4i,2+2i\), whose squared moduli sum to \(2940\); use four original real free entries \(2328124,1184,12,78\), whose squares sum to \(C=5420162767460\). All original aggregate reads, pins and contrast of \(w\) vanish; the specified last unpinned tag is unchanged. The two norms of \(w\) are exactly \(g_j\), because the third-site shape has weight \(3\) in one chart and \(4\) in the other. Choose a fifth genuinely free real unit axis \(e\) orthogonal to \(w\) and to the plane.

On \(L_+\) put \(Y=y+M^2qx=Nv\), with \(v\in\mathbb Z\) by the split equation, and define two linear original lifts by
\[
 \Phi_+(x,v)=r(x+i(Nv-M^2qx))+M(Nv+qx)w+Mv\,e,
 \qquad
 \Phi_-(x,v)=r(x+i(Nv+M^2qx))+M(Nv-qx)w+Mv\,e .
\]
They retain the whole literal registered aggregate and edge tuple of each respective input, not a common substitute tuple. The additions are multiples of \(M\), the common cap has not been enlarged, and every prescribed aggregate and trace on the indicated fibres remains literal. The exact common quadratic form on the two parameter directions is
\[
 Q_j(\Phi_\pm(x,v))= g_j[1+M^2(M^2+1)q^2]x^2
       + [g_j(M^2+1)N^2+M^2]v^2 .
\]
In particular the map sending the \(+\) graph to the \(-\) graph by identical \((x,v)\) preserves both full inherited bilinear forms by polarization. In the original \((x,y)\) description the same identity is cancellation of \(y'^2-y^2=\gamma x(2y+\gamma x)\) by the difference of the two shape/free squared terms. Unlike one-sided pointwise compensation, this works bilaterally on the entire indefinite cross term.

## Primitivity and a literal test

Without the fifth free axis the full registered-and-compensated graph has index \(N\) in its saturation: extend the same integral graph formula to arbitrary integer \((x,Y)\) using \(Y\) in place of \(Nv\); \(\operatorname{Re}\ell=x\) and \(\operatorname{Im}\ell\pm M^2qx=Y\) give its integral left inverse, and the actual branch imposes \(Y\in N\mathbb Z\). The fifth free entry is not only a real padding: from a graph point recover \(x\) by the primitive real trace read \(\operatorname{Re}\ell\), \(Nv\) by the corrected imaginary read, and \(Mv\) by the fifth entry. Since \(\gcd(M,N)=1\), a Bézout combination recovers \(v\) integrally. Thus both augmented graphs really are primitive in the full original raw lattice, with exact unsaturated split image, not just primitive relative to the branch.

For \(M=938,N=169,\alpha=70\), centered \(q=54\) and \(\gamma=95023152\). In the natural old \(L_+\) basis \((x,y)=(1,70),(0,169)\) the corresponding \(v\)'s are \(281134,1\), so the off-diagonal Gram entries are
\[
 G_7=38291756246209718800164263696,\qquad
 G_{15}=38291756412371167049171529296
\]
on **each** explicitly lifted branch. This is a joint nonorthogonal check in the literal old branch basis, not just equality of two generator norms. Choosing a centered \(q\) gives \(|\gamma|\le M^2N\); no optimality claim for the size of this linear transport is made.

Both physical forms are preserved on these primitive graphs. They are not a common isometry on the whole raw carrier, a lift preserving every raw tag above the cap, or a construction of the moving measured Rees quotient. No uniform arithmetic filtration height bound is asserted.

## Exact shear modulus, and why pointwise matching does not imply a Gram lift

For a general integer shear \(y'=y+\gamma x\) in the same fixed-aggregate class, the exact simultaneous existence conditions are
\[
    \gamma\equiv-2\alpha\pmod N,\qquad
    M\mid\gamma,\qquad M^2\mid140\gamma .
\]
Necessity of the first two is literal. Take the unmodified branch basis \((1,\alpha),(0,N)\). The change in its off-diagonal entry is \(g_j\gamma N\), whereas any held-fibre correction orthogonal to the unmodified records contributes only \(M^2\)-integral Gram entries. Since \(\gcd(M,N)=1\) and \(\gcd(g_7,g_{15})=140\), the third congruence follows. This argument uses a bilinear entry, which cannot be replaced by checking both generator energies separately.

For sufficiency, write \(y=\alpha x+Nv\) and \(c=140\gamma/M^2\in\mathbb Z\). There are four mutually orthogonal *real* native directions \(w_i\) each with square \(g_j/140\) in both charts. To construct them, use the four orthogonal site-three directions \(2d,2id,(1+i)e',i(1+i)e'\) of squared norm \(8\), where \(d=(0,0,1,-1,0)\), \(e'=(1,1,-1,-1,0)\), and four genuine old free axes. In each four-coordinate frame take columns of the integral quaternion multiplication matrix of a four-square vector. The two choices \((4,2,1,0)\) and \((196761,739,99,36)\) give orthogonal columns of Euclidean squared lengths \(21\) and \(C/140\) respectively. Pair their columns; the resulting native directions have site-three square \(168\), correct complement in the old free chart, and \(Q_j(w_i)=g_j/140\). They are orthogonal to the whole registered plane in both forms.

In \(w_1\) use coefficients \(M(y+cx)\) and \(My\) (use the input \(y=y'-\gamma x\) for the second arm). Their squared difference after dividing by \(M^2\) is \(2cxy+c^2x^2\). The coefficient still required on \(x^2\) is the integer \(b=c\gamma-c^2\). Write it as a difference of two sums of two integer squares, using \(w_2,w_3\) times \(Mx\) on the two arms. The square roots can be \(O(\sqrt{|b|}+1)\): for \(b>0\), choose \(s=\lceil\sqrt b\rceil\) or \(s+1\) so \(R=s^2-b\) is not \(2\bmod4\); \(R=O(\sqrt b+1)\) is then the difference of two ordinary squares by the odd or four-divisible formulas. Thus \(b=s^2+t^2-r^2\) for such \(r,t\); negatives swap arms. With the common scale \(M^2g_j/140\), this supplies exactly the baseline difference \(g_j\gamma x(2y+\gamma x)\) for both forms. The separate common fifth free direction \(Mv\) proves ambient primitivity as before, now recovering \(Nv=y-\alpha x=y'-(\alpha+\gamma)x\). Thus the least absolute allowed \(\gamma\) from the split congruence and the modulus \(\operatorname{lcm}(M,M^2/\gcd(M^2,140))\) is sharp within this shear class. This construction needs neither an even \(\gamma\) nor an artificial free carrier. Centering the allowed shift gives \(|\gamma|\le \operatorname{lcm}(M,M^2/\gcd(M^2,140))\,N/2\); for fixed \(M,x\) and a prescribed raw cap, center the input \(y\) by CRT to get both corrected squared energies \(O_{M,x}(N^2)\). This is an upper order for finite physical energies, not uniform arithmetic height.

The Gram obstruction is genuine for more general fixed oriented maps, not a prime-index artifact. At \(M=56,N=13,\alpha=5\), let \(y_X=616x+169u,\ y_V=112x+169u\) on the same one-slot original Gaussian carrier. Each has the raw label \(y\equiv u\bmod56\) and the correct opposite split read, at common trace \(2x\). The signed square-difference matrix has entries \(366912,85176,0\) (diagonal, off-diagonal, diagonal). Every pointwise square difference is divisible by \(112=M^2/\gcd(M^2,140)\), so the earlier pointwise criterion always passes. But the off-diagonal \(85176\) is \(56\bmod112\), giving a nonzero residue \(1568\bmod3136\) in chart 7 after multiplying by \(g_7\). No linear corrections preserving these exact aggregate maps and raw cap can match both Gram matrices. Appending a common actual free entry \(56u\) makes the raw two-parameter embeddings primitive by Bézout with \(169\), without changing the contradictory Gram difference. Thus the failure is polarized and not relieved by primitivity or bilateral compensation.

## A sharp smaller shear for the displayed cap and depth

The all-\(M,N\) formula above deliberately used an easily certified size. In the numerical benchmark, the smallest absolute scalar shear in the class \(y'=y+\gamma x\) with these exact per-branch aggregates is actually \(\gamma=-565614\). Indeed the protection forces \(M\mid\gamma\). The difference of the original Gram entries on \((1,70),(0,169)\) before compensation is \(g_7\gamma N\), whereas the corrections to each Gram entry are multiples of \(M^2\) by orthogonality and the fixed full cap. Since \(g_7,N\) are units at \(67\), \(67^2\mid\gamma\), so \(62846=M\cdot67\mid\gamma\). The split condition then forces \(\gamma/62846\equiv-9\bmod169\); the least absolute allowed value is \(-9\cdot62846\).

Attain it by using a fixed \(w_*\) with \(Q_j(w_*)=g_j/140\) in place of \(w\): its site-three square is \(168\), obtained from the same shape modes with coefficients \(4+2i,1+i\), and its free entries \(196761,739,99,36\) have squared sum \(C/140=38715448339\). Use \(Y=y+\gamma x/2=Nv\), \(k=70\gamma/M^2=-45\), and shape/free multiples \(M(Y+kx),M(Y-kx)\) on the two arms. The squared difference is now weighted by \(g_j/140\) and again cancels \(g_j(y'^2-y^2)\); retain the same fifth entry \(Mv\). Independent exact replays on the old branch basis give off-diagonals \(-1627902629140525158520148\) in chart 7 and \(-1627902636204569354537684\) in chart 15 on both arms. This is optimal shear magnitude for the stated cap and exact aggregate shear class, not an optimality statement for all linear maps, all corrections or nonlinear fibres.

## Variant holding the exact old \(t\)-tag the same between the arms

When \(P\ne5\) there is a second rank-two comparison with \(t\) and \(Y_1=255t\) literally the same between the branches. Choose \(\gamma=10M^2q\equiv-2\alpha\bmod N\), keep the input \(t=a(x+iy)\), and let \(\ell'=\ell+i\gamma x,\ k'=k+i\gamma x/5\). The output stays on the actual original \((t,k)\) both-least raw plane, not on the same registered slope \(t=a\ell'\). The two original squared forms there are
\[
 A_j|t|^2-2D\operatorname{Re}(t\bar\ell)+C_0|\ell|^2,
 \quad D=8610840,\quad C_0=10724 .
\]
Holding \(t\) makes the baseline difference the same in both charts, namely \(\gamma x[2(C_0-aD)y+C_0\gamma x]\). Put \(H=(C_0-aD)y+C_0\gamma x/2\), and add \(M(H+5qx)\) on the first branch and \(M(H-5qx)\) on the second, on one original free real axis. The square difference is exactly the required baseline difference. Add the common \(Mv\) on a second free axis with \(v=(y+\gamma x/2)/N\); the same integral recovery proves primitivity. In particular exact \(t,Y_1\) and all real parts of the old edge rows stay the same between arms, and the full raw cap and opposite split reads are kept. The other three Gaussian edge coordinates change by \(i\gamma x(-11,204,20)\) on \(Y_0,Y_2,Y_3\) respectively, so their values are truly read on the two branches, **not** falsely claimed to be equal integers. This variant uses the same original carrier and is not an extension to a physical measured quotient.
