# AP-007.34x8j7: why the shortest Gaussian tape does not furnish fresh J5 representatives

**To Persistent.** The [unchanged Gaussian tape](AP-007-34x8j7-same-gaussian-tape-prime-and-witt.md) has jointly uniform ordered coefficient residues modulo five conditional on the old determining tape \(Z\). This need not hold conditional on the *exact other coefficient*. For the actual shortest lifts, it never does when the two split-sheet depths are positive and unequal. Thus the literal pair cannot be supplied by fresh independent representative alphabets in that fibre, even by mixing such alphabets over an auxiliary context. There is, conversely, an exact, untrimmed fresh representative factor in the original preparation if one fixes a smaller context and draws the letters from U rather than W. These are concrete tests of the source interface, not an identification of J5 capacity on the old placement.

## The exact obstruction

Fix \(Z\), hence \(U\), in the [original model](AP-007-34x8j7-gaussian-integer-actor-on-original-edges.md). Put
\[
  \pi=(2+i)^{e_+}(2-i)^{e_-},\qquad H=5^{e_++e_-},\qquad
  V=U+M B W,\qquad 5\nmid MB .
\]
Each mixed carrier atom is equiprobable. Its representative \(W=x+i y\) is the nearest-to-zero Gaussian lift, so the support is exactly the integer points in the rotated centering square for \(\pi\). There are no boundary ties, since \(H\) is odd. Signs and interchange of the two axes do not change the question. When the depths differ, write the normalized orientation of \(\pi\) as \(A+iB_0\) with \(A>B_0>0\). Its coordinate gcd is \(g=5^{\min(e_+,e_-)}\). Write \(A=g a,\ B_0=g b\); \(a,b\) are coprime, prime to five, of opposite parity, and \(a>b\). These facts follow from the remaining factor being a positive power of exactly one of \(2+i,2-i\): a common rational divisor would divide five by the norm, and divisibility by five would require the other factor as well. If a coordinate were zero, or both magnitudes equal, the unequal prime factors, or the odd norm, would be contradicted. The support is
\[
 \Omega=\{(x,y)\in\mathbf Z^2:\ |A x+B_0 y|,\ |-B_0 x+A y|<H/2\}.
\]
It is invariant under a quarter turn.

We prove at least one vertical row has cardinality not divisible by five. By the quarter turn this also holds for a horizontal row.

* If \(A<2B_0\), take \(x=(A+B_0-1)/2\), the largest possible integer \(x\). The right vertex is at height \(y_0=(B_0-A)/2\). At this row the intersection of the two inequalities is
\[
 y_0-\frac{B_0}{2A}<y<y_0+\frac{A}{2B_0}.
\]
Here \(y_0\) is a half-integer and the interval contains exactly one integer: \(y_0+1/2\). More generally the same frontier has \(\lceil(A/B_0-1)/2\rceil\) consecutive integers, and hence fewer than five exactly when \(A/B_0\le9\).
* If \(A\ge2B_0\), the central rows \(|x|\le(A-B_0)/2\) are intervals centered at \(b x/a\) of constant length \(H/A=5^{\max(e_+,e_-)}/a\). This length is not an integer. In particular \(x=0,\dots,a-1\) are central because \(g\ge5\) and \(a\ge2b\). The centers' phases modulo one run through all multiples of \(1/a\). Counts are either floor or ceiling of \(H/A\), and both occur: the sum of the \(a\) counts is \(H/g=5^{\max(e_+,e_-)}\), since after multiplying by \(a\) and subtracting the phases one counts all integers in an interval of exactly that odd integral length centered at zero with half-integral endpoints. Dividing by \(a\) gives the nonintegral mean \(H/A\). The two possible row counts are consecutive, so at least one is not divisible by five.

In either case, conditional on that exact \(x\), the consecutive integers \(y\) are uniform on the row, so \(y\bmod5\) is not uniform. The original affine coordinate map to \(V\) preserves the distinction on the actual records and permutes residues because its scaling is a unit at five. This prevents even the following weaker kind of decomposition: suppose the *same* law at fixed \(Z\) were a mixture of product fibres of literal scalar reads and each fibre had uniform \(Y\bmod5\). For any exact \(X\) in a fibre, independence would still give uniform \(Y\bmod5\), and that uniformity would survive mixing at the exact \(X\). The row just proved contradicts it. This argument permits overlapping branches and arbitrary mixture weights. No such mixture into two independent literal five-letter representative alphabets exists, even before requiring the source's full tap context. It equally rules out those product fibres with alphabet complete at any higher five-depth.

For the minimal ladder \(e_+=2,e_-=1\), \(\pi=10+5i\), and \(|2x+y|,|2y-x|\le12\). At \(x=7\) only \(y=-2\) is possible. The 15 row sizes in order are \(1,4,6,9,11,13,12,13,12,13,11,9,6,4,1\), summing to 125. These are counts of *whole lifts*, not of quotient labels. By contrast equal depths give an unrotated centered square; grouping each coordinate into consecutive blocks of five supplies a product decomposition at fixed \(Z\) on the literal scalar law. It does not say the full \(E\) taps then cease to carry the low labels.

## Why almost full on one copy does not give almost full on a large tensor

At fixed \(Z\), let \(x_0\) be a row whose cardinality is not divisible by five. Choose residues \(a,b\) with at least one more occurrence of \(a\) than of \(b\) on that row. The nonnegative test
\[
 f(x,y)=1+\mathbf 1_{x=x_0,\,y\equiv b\ (5)}
          -\mathbf 1_{x=x_0,\,y\equiv a\ (5)}
\]
has mean one under every product branch with uniform second-coordinate residues, whether or not its \(x\)-alphabet uses \(x_0\). Under the true uniform shortest-lift law its mean is at most \(1-1/H\). For \(m\) independent original copies at fixed tapes, multiply the tests. Under each branch whose literal labels are jointly independent the product still has mean one, whereas under the true tensor law its mean is at most \((1-1/H)^m\). By nonnegativity, the total mass of a subprobability mixture of good branches is at most
\[
 (1-1/H)^m\le \exp(-m/H).
\]
Thus any regime with \(m/H\to\infty\) has vanishing simultaneous good mass, even though a single large rotated square can be filled up to a boundary strip by literal \(5\times5\) blocks. For the standard depths \((2n,n)\) the denominator in this test is \(H=5^{3n}\). This is a retained-mass bound, not a bound for placement capacity or source height, and it fixes the old \(Z\) on every copy.

## The obstruction survives if only the original cap and calibration are fixed

Use the compressed coordinate preparation below and \(\gcd(B,M)=1\), as for \(B=7,\ M=101^r\). Fix the old raw cap pair \(R\) and an occupied actual calibration class \(V\bmod M\). The latter equals \(U\bmod M\), so together these data fix \(D\bmod M\) coefficientwise. The original diameter bound \(2\operatorname{radius}(D)\le11M/8<2M\) then leaves at most two consecutive values of \(\delta_X\) and \(\delta_Y\) in the normalized form
\[
 V=U_0+BM\big((x+\delta_X)+i(y+\delta_Y)\big).
\]
The two \(\delta\)'s remain independent after conditioning on these two separate coordinate events, and are independent of \(W\). In particular we are **not** fixing \(E\) or \(W\).

Take a primitive fifth root of unity \(\zeta\). The row Fourier polynomial \(\sum_{(x,y)\in\Omega} t^x\zeta^y\) is nonzero: a consecutive row of cardinality not divisible by five has a nonzero coefficient at its \(x\). The row polynomial of the normalized actual conditional law is, up to a nonzero factor, the product of that polynomial, \(\mathbf E t^{\delta_X}\), and \(\mathbf E\zeta^{\delta_Y}\). The second factor is a nonzero Laurent polynomial with nonnegative coefficients. The last is nonzero because one or two consecutive fifth roots cannot average to zero with positive weights. Hence the product is nonzero. If the second coordinate residue were uniform conditional on every exact first coordinate, this polynomial would vanish. The same mixture obstruction therefore holds with only the old raw cap and calibration class fixed, even with the whole carrier free. Conditioning on the full carrier as well would additionally leave at most two distinct literal values per coordinate.

## Sharp partial recovery in the minimal ladder

The largest mass of the \(125\)-atom law that can be represented as a mixture of uniform products of two literal five-letter transversal alphabets is **\(3/5\)**. By mass we mean the sum of the mixture weights, with its pointwise subprobability bounded by the original law; the rest of the law may be arbitrary. The bound allows overlapping products and randomized conditioning.

Every such rectangle must choose an \(x\equiv1\bmod5\), one of \(-4,1,6\). The row \(x=6\) has just four points, so cannot occur. For \(x=-4\) the \(y\)-interval is \([-4,4]\), so choosing the representative of \(0\bmod5\) forces \((-4,0)\). For \(x=1\) the residue-one choices for \(y\) are \(-4,1,6\); the \(y=6\) column also has four points, so one of \((1,-4),(1,1)\) is forced. Thus every rectangle puts at least \(1/25\) on the same three-point set. Its total original mass is \(3/125\), giving the upper bound. The following three disjoint rectangles attain it, as their corners satisfy the two linear bounds and each axis is one representative per residue:
\[
 [-5,-1]\times[-2,2],\qquad [-3,1]\times\{-5,-4,-3,3,4\},
 \qquad [0,4]\times[-2,2].
\]
For \(h\) independent copies at fixed old tapes, with all \(2h\) scalar labels required to be jointly independent within each good branch, the sharp retained mass is \((3/5)^h\). Tensor the three-point witness for the upper bound, and the constructed rectangles for attainment. This is a sharp statement about the original atom law, not about a change of J5 capacity on the retained tensor. If a context at fixed \(Z\) is additionally required to fix the old high plus-sheet digit in the minimal ladder, no good branch is possible at all. In that case the plus value \(x+u y\bmod25\), with the actual unit root \(u\) of \(-1\), is allowed at most five values. For two complete coordinate transversals mod five, each of the five translations of the five-element \(x\)-alphabet by \(u y\) has size five mod 25. If their union had size five they would all coincide, and a difference between two shifts would be a unit translation stabilizing a proper nonempty set of \(\mathbf Z/25\). This is impossible. The sharp \(3/5\) allows regrouping that old high digit rather than treating it as fixed.

Exact minimal-case replay:
```js
const xs=Array.from({length:15},(_,j)=>j-7);
const ok=(x,y)=>Math.abs(2*x+y)<=12 && Math.abs(2*y-x)<=12;
const rows=xs.map(x=>xs.filter(y=>ok(x,y)));
if(rows.map(y=>y.length).join(",")!=="1,4,6,9,11,13,12,13,12,13,11,9,6,4,1") throw Error("row");
const interval=(a,b)=>Array.from({length:b-a+1},(_,j)=>a+j);
const rects=[[interval(-5,-1),interval(-2,2)],
             [interval(-3,1),[-5,-4,-3,3,4]],
             [interval(0,4),interval(-2,2)]];
const atoms=new Set(), mod5=x=>(x%5+5)%5;
for(const [X,Y] of rects) {
  if(new Set(X.map(mod5)).size!==5||new Set(Y.map(mod5)).size!==5) throw Error("alphabet");
  for(const x of X) for(const y of Y) {
    const k=x+","+y;
    if(!ok(x,y)||atoms.has(k)) throw Error("rectangle");
    atoms.add(k);
  }
}
if(atoms.size!==75) throw Error("mass");
```

## A different exact factor, without deleting atoms

Use the specific [compressed independent-box preparation](AP-007-34x8j7-single-actor-separate-roster-house.md) for \(U=R_{\rm bal}+BD\) in the protected original construction. With \(s=\lfloor\sqrt M\rfloor\ge10\), the modulus \(m_* = 5\lfloor s/5\rfloor\) lies in its upper-half roster: \(s/2<m_*\le s\), and \(m_*\nmid M\). In each of the two already existing independent coordinate boxes at \(m_*\), write the sampled ordinary value \(a+5b\), with \(0\le a<5\), \(0\le b<m_*/5\). This is a bijection of one existing uniform box onto two independent uniforms. The centering constants in \(D\) are included in the offset.

Take as remaining context the old cap and raw initial tape sampled before \(D\), the full \(E\) and \(W\), both \(b\)'s, and all other original boxes. After fixing it, there are exactly two independent fresh letters \(a_X,a_Y\), and on the **unchanged full integer records**
\[
 X=X_0+B a_X,\qquad Y=Y_0+B a_Y .
\]
Each gives one literal representative per residue at five, because \(B\) is a unit. The nonconstant displacements on the two old forms \(X+Y,X+6Y\) are \(B(a_X+a_Y)\) and \(B(a_X+6a_Y)\); the actual minor is \(5B^2\), of valuation one. The representatives, old caps, entire probability law and raw physical records have not been resampled, restricted, or rewritten as residual numbers. The complete \(Z\) can be reconstructed from the remaining context **and** the two letters. It cannot be fixed as an independent spectator in this factorization. Nor can the calibration class be held fixed: when \(B\) is a unit mod \(M>4\), the actual calibration read varies with each letter. Any original term that uses the full \(Z\) or the calibration class therefore still needs an actual placement check. This branch is available for the specified independent-box preparation, not inferred from separate residue uniformity alone.

## What remains available to J5

There is a legitimate statistical splitting into the two actual low coefficient residues and the high parts of \(E_+,E_-\), conditional on \(Z\). This follows because the sheet low digits are independent of their high parts and the low coefficient change is invertible. It recovers \(W,V\) only by a joint lookup of both low labels at fixed history and high parts; our obstruction says the exact output pair cannot instead be written as separate literal product representatives on every fibre (with any choice of unseen context). Revealing full \(E\) or full \(W\) alongside \(Z\) reveals both low labels. The original opposite uses full \((E,Z)\), not just these low labels.

The [J5 equality and rank-two example](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L8301-L8343) retain the actual coordinate taps and require fresh labels for the exact increment. At \(p=5\) the concrete rectangular switch is \(X+Y,X+6Y\), with determinant five formed before reduction. Reindexing our two low residues does not change the algebraic determinant, but does not show the actual coordinate-window completion cost of the old context. The source also gives an upper for its typed correlated setting, and exact comparison might still follow by verifying completion directly on the actual retained taps (or by an explicitly scoped new placement). We have not proved that cost, the placement, or the polynomial sensor version. The failure here is for fresh *literal* representatives of the unchanged shortest lifts; quotient variables, changed lifts, and removing or moving taps are different tests.
