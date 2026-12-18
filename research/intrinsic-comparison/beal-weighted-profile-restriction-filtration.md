# Coherent weighted Beal profile restriction and the exact hidden deletion defect

Uses the actual normalized row and conductor links in [the weighted-row note](beal-weighted-row-receiver-kernel.md), from [the pinned Beal paper d8a83e95, the rational \(D\) cover and flags, raw 724–829](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L724-L829), [source profile, raw 1168–1229](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1168-L1229), and [the actual weighted column, raw 1483–1510](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1483-L1510). The original dyadic \(D\) profile has at most three slots \((2,1,1)\); additional high slots below are an explicit extension in the same actual Witt/monic orders, not additional terms of Beal's gain functional.

## 1. A general exact filtration, before any claims of additivity

For profiles \(I\supset J\supset K\) write \(L_I\) for the exact normalized row kernel and \(D_{I,J}=\operatorname{coker}(L_I\to L_J)\), using the inherited maps. The kernels themselves are always functorial under receiver restriction (images of literal zeros are zero). What can fail is surjectivity. There is the exact sequence
\[
0\longrightarrow
 \frac{\ker(L_J\to L_K)}
      {\ker(L_J\to L_K)\cap\operatorname{im}(L_I\to L_J)}
 \longrightarrow D_{I,J}\longrightarrow D_{I,K}
 \longrightarrow D_{J,K}\longrightarrow0.
\tag{*}
\]
Indeed the middle map is induced by \(L_J\to L_K\), and a class maps to zero exactly when a representative differs from an image from \(L_I\) by a vector killed on \(K\). The last arrow comes from the inclusion of the two inherited images in \(L_K\). Hence lengths add for the **visible** part of the intermediate defect; the first term is the exact hidden class group lost after the next restriction. For longer chains, filter \(D_{I,K}\) by the nested images of all the intermediate kernels in \(L_K\). The graded terms are the corresponding adjacent defects modulo their classes that already die in \(K\). This does not presume split arithmetic bases or force a canonical direct sum of the graded terms.

## 2. An actual non-scalar family with coherent restriction arrows for every retained profile

Fix \(p=2\), \(O=W(\mathbf F_4)\), maximal receiver index \(n\ge1\), \(d_i=2^{n-i}\), and CP216's common actual bracket \(X\) of base value \(1/d_0\). Put \(P=O[X]\), \(f_i=X^{d_i}-2\). In the maximal test profile the lower slot has order two, all higher slots have order one. A retained profile is \((r,H)\), where \(r=0,1,2\) is the remaining order of slot 0 and \(H\subseteq\{1,\ldots,n\}\) is the set of high surviving slots. Write \(F_H=\prod_{i\in H}f_i\), \(E_H=P/(F_H)\), and \(E_0^{(r)}=P/(f_0^r)\). Set \(E_\varnothing=E_0^{(0)}=0\) and \(F_\varnothing=1\). These are all literal monic quotients on the same bracket, not fresh selected roots after restriction.

Choose odd \(c\ge\max(3,n+1)\) and the actual rational \(D\) point \(U=1+2^c\). As in the source, put \(q=(U^3-1)/(U^3+1)\), and in lowest terms \(q=N/D\); take \((A,B,C)=(N^2-D^2,N^2,-D^2)\). Here \(q\in(1/\sqrt2,1)\), \(v_2(q)=c-1\), and the sum is primitive with \(|A|\le\min(|B|,|C|)\). In the measured short flag \(\alpha=(0,1),\ \beta=(1,0)\), its actual slope is
\[
        s=2^c u,\qquad u=-1/(\zeta-\zeta^2 U)\in O^\times,\quad u\equiv1\pmod2.
\]
At receiver \(i\) take the unramified representative \(2^c u_i= \sigma^{-i}(s)\). Choose \(\tau=(c-1)/2\), so the normalized row is \((a,b)=(T^2,b)\) with \(a=X^{(c-1)d_0}\) and \(b\) the given slope tuple. This is genuinely non-scalar in its dominant side: at 0, \(a\) is smaller in valuation; at every high slot, \(b\) is smaller. When \(n=2,c=3\) it is exactly the \(U=9,\tau=1\) example in the actual three-slot band; \(n=3,c=5\) gives an extended four-slot example. In fact the same \(U=9,c=3\) also works at \(n=3\), as the bounds below show.

Here are simultaneous integrality checks. The slope tuple differs from its constant \(s\) by terms supported at the high slots, each of valuation at least \(c+1\). Its isolated conductor at any high slot in the maximal shared core has valuation
\[
       2+(i-1)+\sum_{j>i}2^{i-j}\le n+1 .
\]
Hence \(b\) glues in the actual shared ring, and in the monic core as each supported quotient in the high Eisenstein DVR is integral. The same inequality actually permits \(c=3\) when \(n=3\). On the high profile alone the ratio \(A_H=a/b\) is integral. Each local value has valuation \(2^i(c-1)-c\ge i\), and the isolated conductor for its high-only profile has valuation at most \((i-1)+\sum_{j>i} 2^{i-j}<i\). Thus the individually supported terms glue. The high generator \(g_H=(1,-A_H)\) is canonical and restricts literally on every \(H'\subset H\). At the lower jet the ratio \(B_0=b/a=2u_0-(c-1)u_0 f_0\) is exact modulo \(f_0^2\), hence integral and divisible by 2 for our odd \(c\). Its line \(g_0=(-B_0,1)\) restricts to either order. In the link \(P/(f_0^r,F_H)\), where \(2\) is nilpotent, the determinant of the two lines is a unit (it is up to sign \(1-B_0 A_H\)). Therefore their reductions intersect trivially. This remains true in the actual full \(A_{\inf}\) links: a power of \(2\) kills the link by the conductor, or one may use the explicit inverse already in the monic link.

It follows from the exact conductor pullback that on **every** retained profile
\[
 K_{r,H}=F_H g_0 E_0^{(r)}\ \oplus\ f_0^r g_H E_H .
\tag{2}
\]
The summands are supported on the lower and high groups respectively. The indicated multiplier is the exact isolated conductor; it is injective on each supporting quotient, by monic cancellation, so (2) also gives coordinates \((x,y)\) on these two modules. At the two degenerate profiles use the convention of a zero missing summand. For any restriction \((r,H)\to(r',H')\), \(r'\le r,\ H'\subseteq H\), the exact map in these coordinates is
\[
 (x,y)\longmapsto
 \left(F_{H\setminus H'}\,x\bmod f_0^{r'},\
                      f_0^{\,r-r'}\,y\bmod F_{H'}\right).
\tag{3}
\]
There is no choice of a new lift, primitive basis, or relative unit in this formula. Both factors multiply compatibly in every square, giving a coherent whole profile diagram. Formula (2) and the maps also apply to full actual receiver rings with the corresponding conductors, although the finite \(O\)-length claims below refer to the monic cores.

Consequently the exact direct defect is
\[
 D_{(r,H),(r',H')} \cong
 E_0^{(r')}/(F_{H\setminus H'})\ \oplus\ E_{H'}/(f_0^{\,r-r'}).
\tag{4}
\]
Writing \(W(H)=\sum_{i\in H}d_i\), its finite \(O\)-length is
\[
             r' W(H\setminus H')+(r-r')W(H').
\tag{5}
\]
For the first summand use the \(f_0\)-power filtration: \(v_2(f_i(x_0))=2^{-i}\) in the lower Eisenstein field, so each summand contributes \(r'd_0\,2^{-i}=r'd_i\). For the second use the high slot filtration and \(v_2(f_0(x_i))=1\). The determinant of multiplication is unchanged on associated graded, as the evaluated multipliers are nonzero there. In particular the **sum along every elementary deletion chain** (delete one high slot or lower one jet layer at a time) is the potential drop \(rW(H)-r'W(H')\). The direct defect is less than that sum by the sharp number \((r-r')W(H\setminus H')\); it is additive on the lower-preserving face or when only the lower order changes, not on all composites.

More precisely, for \((r,H)\to(s,J)\to(t,K)\) the hidden first term of (*) is
\[
    E_0^{(s-t)}/(F_{H\setminus J})\
          \oplus\ E_{J\setminus K}/(f_0^{\,r-s}).
\tag{6}
\]
For the lower coordinates the cancellation of \(F_{J\setminus K}\) reduces to the kernel of the quotient from order \(s\) to order \(t\) modulo \(F_{H\setminus J}\), and multiplication by \(f_0^t\) identifies that kernel with the first term of (6). For the high coordinates cancel \(f_0^{s-t}\) after restricting to \(K\); the kernel of the order-\((r-s)\) quotient \(E_J\to E_K\) is represented by multiplying by \(F_K\), giving the second term. The cancellations hold because \(F_{J\setminus K}\) is a nonzerodivisor in \(P/(f_0^t)\), \(f_0\) in \(P/(F_{H\setminus J})\), and similarly for the two high factors. Equivalently use the fact that the relevant polynomials have no common prime factors in the polynomial domain. This proves the exact lost modules; their \(O\)-length is \((s-t)W(H\setminus J)+(r-s)W(J\setminus K)\).

**Actual three slots.** For \(n=2\), \((d_0,d_1,d_2)=(4,2,1)\), start at \((2,\{1,2\})\). Keeping only 2 directly gives \(O/(4)\), length 2. Dropping 1 first leaves defect length 4, then dropping the lower receiver gives length 2; all of the first defect is hidden on the final receiver. Dropping the lower receiver first gives length 6, then dropping 1 gives none, but 4 of the previous classes are hidden. Keeping only 0 instead gives the full additive length 6 and the exact \((O/4)^3\) of the previous note. These are different final target profiles, not a relabeling of the same cost.

**Four slots.** For \(n=3\), \((d_0,d_1,d_2,d_3)=(8,4,2,1)\), keeping only 3 gives direct length 2 while every elementary chain costs 14; the lost total is 12. For example first delete 1 and 2, keeping the lower jet and 3. The intermediate length is 12 and is wholly hidden on the final receiver 3. This can use the same actual measured rational point \(U=9\) at the added test slot. The six physical marks tensor with these coherent maps: by their universal integer 1/2/0 diagonal and 2-regularity, there are 16 identical copies of each defect, or 15 after a literal physical cell projection, with all free zero-pivot directions unaffected.

## 3. Fixed marked residue and primitive local exterior data do not force descent

Even with the original source pair \((2,1)\), fix the same \(\tau=1/2\), flag, and monic parameter \(X\). Compare the actual points \(U=9\), \(U=17\), whose contacts are \(c=3,4\). The normalized row has \(a=X^2\) in both cases. On both individual sites \(a\) divides \(b\), so their raw first Fitting ideals are the **same exact** ideals \((a)\). Their normalized rows are primitive, with the same marked line and normalized kernel residue modulo \(2\). Nevertheless in the pair link \(Q=O/4\) the lower ratio \(b/a\) reduces to \(0\) for both, and the upper ratio is \(2u_1\) versus \(4u_1'\). The respective defects are \(O/(2)\) and \(0\). This is not a failure to handle unit scalings: the primitive linking wedge is nonzero only in the first genuine source example.

The failure persists with every requested finite marked precision. Fix integers \(1\le h<D=n+1\) and the same maximal receiver profile (one order-two lower slot and \(n\) order-one slots) and the same bracket at both points. Choose \(m=4(D+n+1)\), set \(\tau=m/2\), \(a=X^{m d_0}\), and take actual rational \(D\) points \(U=1+2^c\) and \(U'=1+2^{c'}\), where
\[
               c=2^n m+h,\qquad c'=2^n m+D.
\]
Their constructions as primitive rational \(D\) sums and short flags are the same as above; this argument does not need \(c\) odd. On every separate site \(a\) divides \(b\) in the actual integral receiver; at the lower jet use its exact ratio \(2^{c-m}u_0-m2^{c-m-1}u_0 f_0\), and similarly with \(c'\). Both row ideals are thus \((a)\) at every isolated site, and both primitive ratios are divisible by \(2^h\) there. The two **full** integral raw rows agree mod \(2^h\) in the maximal shared ring, not just separately at the sites: \(b/2^h\) glues by the supported conductor bounds, using that \(s_i-s_0\) has valuation at least \(c+1\). Thus all finite raw exterior presentations and their Fitting ideals agree at that precision, including the native graph tensors.

On the kept earlier block \(0,\ldots,n-1\), both normalized ratios \(b/a\) are in \(2^D\) times the actual shared order. For every earlier ordinary site the value after dividing by \(2^D\) is \(c-m2^i-D\), exceeding its isolated conductor valuation. At the lower jet the two coefficients after dividing by \(2^D\) are divisible by \(4^{n-1}\), since \(c-m-1-D\ge2(n-1)\). This makes the lower term supported on its isolated conductor: in \(E_0^{(2)}\) one has \(4/f_i\) integral for every high \(i\). Indeed multiply \(f_i=X^{d_i}-2\) by the usual finite geometric sum to obtain \(X^{d_0}-2^{2^i}=f_0+2v\) with \(v\in O^\times\); \(4/(f_0+2v)\) is integral at the lower jet by the square-zero expansion. This proves simultaneous gluing of the divided ratios also for the monic orders. The linking quotient to the last slot is \(Q=O/(2^D)\), because all preceding \(f_i\) have value 1 there and the lower one is squared. In it the earlier-block kernel line is \((0,1)\). At the last slot the other primitive ratio is \(2^h u_n\) (respectively \(2^D u'_n\)); the linking determinant generates \(2^h Q\) in the first case and zero in the second. The deformation therefore changes the exact excess from \(O/(2^{D-h})\) to zero while preserving the specified finite primitive data. The two-slot example uses \(h=1\); the actual \(n=2\) profile already permits \(h=2\); higher precision uses explicit extended profiles, not new source terms. The same full actual Witt links detect the nonzero defect by \(2\)-saturation.

The scope boundary is sharp: a **globally** unimodular normalized row gives a split surjection and no defect, as does a global principal row ideal with a nonzerodivisor generator remaining regular on the kept profile. And fixing the *exact* original row ideal and conductor fixes (1), while fixing the exact primitive linking wedge fixes its ideal where the rank-one formula applies. The counterexamples concern matching physical residue, primitive local row data, and any finite exterior data below the relevant conductor depth, not a claim that the exact linking ideal itself is insufficient.

[Exact checker](../../computations/check_beal_weighted_profile_restriction_filtration.py).
