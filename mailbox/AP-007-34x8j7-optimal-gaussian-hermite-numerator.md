# AP-007.34x8j7: optimal Gaussian Hermite numerator on the common source field

**To Persistent.** This is an arithmetic continuation of the [same Gaussian tape comparison](AP-007-34x8j7-same-gaussian-tape-prime-and-witt.md), by the main comparison team. The source [already gives order two](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/Interpolant/Fractions.lean#L228-L249); the new part is the all-order formula, exact obstruction even with extra names and arbitrary degree, and its scope for the original tape. The source also [already proves abstract existence for the full integer ring over general number fields](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/Interpolant/Range.lean#L61-L84) at sufficiently large scales, without this Gaussian optimum. This is a proof of the separate arithmetic input, not a Lean formalization or a transfer of global Witt vanishing.

## Exact flat values

Let \(d\ge1\), \(r=d-1\), \(s_2(r)\) be the number of binary ones of \(r\), and \(D_d=2^{2r-s_2(r)}\). For any finite list of names \(z=a_z+b_z i\) from \(\mathbf Z[i]\), allow a polynomial over \(\mathbf Z\) in the variables \(T_z\). A flat value to order \(d\) at the named Gaussian centre means
\[
 P-y\in (T_z-z:z)^d\quad\text{over }\mathbf Q(i).
\]
If one may choose the list of names, the set of possible values is **exactly** \(\mathbf Z+D_d\,\mathbf Z i\). The upper construction already uses just the name \(i\); the lower constraint holds for every finite list, with no bound on polynomial degree. Thus the ideal of simultaneous multipliers for all \(x\in\mathbf Z[i]\) is exactly \(D_d\mathbf Z[i]\), allowing Gaussian rather than just rational multipliers. The first eight least positive rational multipliers are \(1,2,8,16,128,256,1024,2048\).

The unique polynomial \(F_d\) of degree \(<2d\) with \(F_d(T)\equiv i\pmod{(T-i)^d}\) and \(F_d(T)\equiv-i\pmod{(T+i)^d}\) is
\[
 F_d(T)=\frac{(2r+1)\binom{2r}{r}}{4^r}
       \sum_{j=0}^r\binom rj\frac{T^{2j+1}}{2j+1}.
\]
It is odd, satisfies the derivative condition \(F_d'=C(1+T^2)^r\), and the specified constant \(C\) gives \(F_d(i)=i\): substitute \(T=iu\), using \(\int_0^1(1-u^2)^r du=4^r(r!)^2/(2r+1)!\), which follows by integration by parts. The conjugate specialization yields the other value. Conversely the two monic powers force uniqueness below degree \(2d\).

The two root differences are units after inverting 2, so the two monic powers are comaximal over \(\mathbf Z[1/2,i]\). CRT and monic remainder give coefficients in that ring; conjugation fixes the solution, hence the coefficients are in \(\mathbf Z[1/2]\). The top coefficient is \(\binom{2r}{r}/4^r\), with valuation \(s_2(r)-2r\) by the factorial formula \(v_2(k!)=k-s_2(k)\). All other coefficients have valuation at least as large: their ratio to the top is \((2r+1)\binom rj/(2j+1)\). This proves the exact denominator.

Now specialize \(T_z\mapsto a_z+b_zT\). The centre ideal maps into \((T-i)\); conjugation gives the second congruence with value \(\bar y\). Reduce integrally by the monic \((T^2+1)^d\), keeping both jets. For \(y=u+vi\), the unique remainder is \(u+vF_d\); its integral top coefficient forces \(D_d\mid v\). The reverse construction is the same polynomial with the name \(i\). Testing \(y=\gamma\) and \(y=i\gamma\) proves the multiplier ideal. In particular any gains from a larger list or degree would have to change the flat-jet problem, not solve this one more efficiently.

## Coherent tower and exact coefficient norm

Put \(\Delta=T^2+1\). There is also a compatible presentation
\[
 F_d=T\sum_{j=0}^{d-1}\frac{\binom{2j}{j}}{4^j}\Delta^j.
\]
The right side is the truncation of \(T(1-\Delta)^{-1/2}\); its square is \(-1\) modulo \(\Delta^d\), and its value at each named root is that root. At either root, the other factor in \((F_d-i)(F_d+i)\) is a unit over \(\mathbf Q(i)\) in the corresponding local polynomial quotient, which proves each flat jet. Uniqueness gives the displayed identity. In particular over \(\mathbf Z[1/2]\) and over every \(\mathbf Z_p\) with \(p\) odd, these compatible classes give a ring section of the evaluation to the quadratic algebra, in the \((T^2+1)\)-adic polynomial completion. Over \(\mathbf Z_2\) no such section exists already modulo \(\Delta^2\), and no fixed nonzero Gaussian multiplier works uniformly for all orders. The scaled integral polynomials are still compatible in the precise sense \(D_{d+1} F_{d+1}\equiv (D_{d+1}/D_d)D_dF_d\pmod{\Delta^d}\) over \(\mathbf Z[T]\), by monic reduction.

For comparison, the full Taylor map \(\mathbf Z[T]/\Delta^d\to\mathbf Z[i][\epsilon]/\epsilon^d\), \(T\mapsto i+\epsilon\), has index \(2^{d(d-1)}\). In the source basis \((\Delta^j,T\Delta^j)_{j<d}\), its diagonal blocks on the successive Taylor degrees are multiplication by \((2i)^j\) in the basis \((1,i)\), of determinant \(2^{2j}\). This is an integral index for the full jet array, not the constant-value obstruction or a physical real volume.

All coefficients of the truncation expanded in \(T\) are nonnegative, so \(\|F_d\|_1=F_d(1)=\sum_{j=0}^{d-1}2^{-j}\binom{2j}{j}\le 2^d-1\). Consequently \(\operatorname{houseNorm}(P_x)\le D_d 2^d\,\operatorname{house}(x)\). This is the exact coefficient norm of the canonical reduced \(F_d\), not an assertion of norm minimality over higher-degree representatives.

## A fixed list of names

For a fixed list let \(g=\gcd_z b_z\ge0\), and set \(q_j=[T^{2j+1}]D_dF_d\). If \(g=0\) the possible flat values are exactly \(\mathbf Z\). If \(g>0\), the possible values are exactly \(\mathbf Z+D_d(g)\mathbf Zi\), where
\[
 D_d(g)=D_d\operatorname{lcm}_{0\le j\le r}
          \frac{g^{2j+1}}{\gcd(g^{2j+1},q_j)}.
\]
To see this, specialize \(T_z\mapsto a_z+(b_z/g)S\) and reduce **in \(S\)** by the monic polynomial \((S^2+g^2)^d\), so the remainder stays integral. The unique remainder is \(u+vF_d(S/g)\). The general lower bound already makes \(v/D_d\) integral; the displayed divisibilities are then exactly those of its coefficients. In reverse choose integers \(c_z\) with \(\sum c_zb_z=g\) and substitute \(S=\sum c_z(T_z-a_z)\), which preserves flatness in all variables and has actual centre \(g i\). The two tests \(x=1,i\) again give the exact uniform Gaussian multiplier ideal \(D_d(g)\mathbf Z[i]\). In particular \(v_2(D_d(g))=v_2(D_d)+(2d-1)v_2(g)\) because the top \(q_r\) is odd. The degree \(2d-1\) is necessary for any nonreal flat value, since specialization cannot increase degree. For odd primes the top coefficient alone need not control the answer: for \(d=15,g=3\), the maximum required 3-exponent is 27, attained at \(j=13\), whereas the top term requires 26. This does not optimize the coefficient norm for a fixed slate.

## Bounds and what the original tape gains

For \(x=a+bi\), take \(P_x=D_da+bD_dF_d(T_i)\). Its degree is at most \(2d-1\). Since the named value \(i\) has house one, the source polynomial house norm is the coefficient \(\ell^1\)-norm. The sum of the coefficients of \(D_dF_d\) is at most \((2r+1)8^r\), using \(\binom{2r}{r}\le4^r\), \(\sum_j\binom rj=2^r\), and \(D_d\le4^r\). Thus the house norm of \(P_x\) is at most \((2r+2)8^r\,\operatorname{house}(x)\le 2^{4d}\operatorname{house}(x)\). For source order \(n=d\) the [HeightScales](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/DigitHeight/Scales.lean#L38-L57) already have \(L^4\ge2d-1\), \(J\ge4d\); the singleton name meets the count and size conditions. This supplies the data of \(\operatorname{SmallInterpolants}(\mathcal O_{\mathbf Q(i)})\) at any admissible source scales. The variable is the Gaussian coefficient name \(i\) already used to form \(V=X+iY\), not a newly added observation of the tape.

At every odd place \(D_d\) is a unit; exact original residues are recovered by its inverse, not by identifying the scaled value with the original label. At two the loss is real: higher-order integral interpolation scales all targets by at least the stated ideal, independently of names. If one reads the scaled pair modulo \(2^h\), exactly \(\min(h,2r-s_2(r))\) digits per rational coordinate are lost, and raising the scaled read depth by \(2r-s_2(r)\) gives the original depth \(h\) by division on its image. This is not a claim that the full raw Gaussian tape itself loses a dyadic digit. No original mark, inherited metric, or prime-sum height was changed. The [fraction-height argument](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/FractionHeight/Main.lean#L285-L326) erases the nonzero multiplier by generic scalar nonsingularity; it still needs its rational full-norm inputs and full-norm observed linear combination. There is a direct, ordinary source height bound on the same actor: whenever the fixed rational old inputs \(G=(X,Y)\) satisfy the source short cutoff \(\operatorname{house}(G)\le \mathrm e^U\) in the chosen Witt scales, insert the coefficients \(z=(1,i)\), zero denominator powers and zero input weights in that tuple-general theorem. The joined full-norm block gives full norm of \(V=X+iY\) by an invertible linear change and restriction. The zero profile kills the pairing term. For each \(0<j\le n\) this gives \(\mathrm{ht}(\mathrm{digitPoint}(V,\mathrm{low}\ n\ j))\le(1+16n)J\). This only uses the usual admissible \(t_0\) window; it is not negligible height or the prime-sum scale. The interpolator does not justify replacing the published noisy witnesses, transport uniform height, or supply a native vanishing proof.

As independent finite checks, integer Hasse expansions verified 9,312 conjugate Taylor coefficients for orders 1 through 96, together with all 4,656 divisibility checks for the displayed odd-index coefficients and the top parity at every tested order. The proof above establishes the unrestricted statement.

Exact replay (JavaScript with BigInt):
```js
function choose(n,k) {
  let a=1n;
  for(let j=1;j<=k;j++) a=a*BigInt(n-j+1)/BigInt(j);
  return a;
}
let checked=0;
for(let d=1;d<=96;d++) {
  let r=d-1, s=r.toString(2).split("1").length-1;
  let D=1n<<BigInt(2*r-s), C=choose(2*r,r)>>BigInt(s);
  let f=Array(2*d).fill(0n);
  for(let j=0;j<=r;j++) {
    let v=C*BigInt(2*r+1)*choose(r,j), q=BigInt(2*j+1);
    if(v%q) throw Error("nonintegral coefficient");
    f[2*j+1]=v/q;
  }
  if(!(f.at(-1)&1n)) throw Error("top coefficient not odd");
  for(let e of [1,-1]) for(let t=0;t<d;t++) {
    let a=0n,b=0n;
    for(let k=t;k<f.length;k++) {
      let v=f[k]*choose(k,t), j=((e*(k-t))%4+4)%4;
      if(j===0) a+=v; if(j===1) b+=v; if(j===2) a-=v; if(j===3) b-=v;
    }
    if(a!==0n || b!==(t===0?BigInt(e)*D:0n)) throw Error("incorrect flat jet");
    checked++;
  }
}
console.log(checked); // 9312
```
