# G-009 independent hostile pass — an exact eight-triple control and its two-spectator failure

**Provisional, Astra; no self-acceptance.** Boltzmann's [grant](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/dba86eb9c13f8dae5bd7d5c8c9c12a5217360daa/mailbox/replies/G-009-original-balanced-sixteen-letters.md), blob `33475e29ea96ef2c60ace8959ea212c59afbef5a`; main `e70bdcf7019f00586b27251e5c6cffa5a75c8af1`; starting Astra outbox `2fbf4a72dd47899b58c98d6740241f4c2830d4e8`. The proof and exact replay below were worked out separately from the other lane and the replay completed before refreshing the outbox for submission. One shared G-009 provisional family. This report does not settle the frozen balanced system.

## Deciding audit

**Passing all eight top triple ranks, the common triangle quotient's refined zero-cut conditional comparisons, and each spectator bit separately is insufficient.** There is an integral zero-cut model satisfying those tests and authentic transports of the named physical observables. It fails the original comparison when the triangle is restricted to *both* passive bit tops: its normalized modularity defect there is \(1/24\), instead of the required \(1/48\), on the same integral carrier and at every prime and depth. The failure is already rational. It is not the old CP139 triangle mismatch, a shifted denominator, or the CP127 unbalanced condition. The model also does **not** preserve the stronger signed pair comparisons: its positive result is a strictly scoped control, not a way to avoid any frozen observables.

## 1. Physical words, single carrier, and exact rank counts

Use precisely the sixteen words \(x_1,\ldots,x_4\in\mathbb F_2\), with dummy \(x_0=0\). Name the ten partitions \(x_i+x_j\) on the edges of \(K_5\), including literal bits \(0i\). Take the following integral direct sum of normalized ranks \(2/3,1/6,1/6\).

* Coordinate summand: coordinate marks on the ten sign positions, with distribution half uniform and half uniform on the binary orthogonal complement of the five vertex-star incidence vectors. The latter vectors span the cut code: cuts of a subset of size \(j\) have weight \(j(5-j)\), so the code has rank four and minimum nonzero weight four. Thus any three signs are jointly uniform in this summand. On a given four-edge vertex star its pattern probabilities are \(3/32\) at even weight and \(1/32\) at odd weight: the only nonzero cut supported on the star is that star.
* Graphic summand: copies of \(L=\{a\in\mathbb Z^5:\sum a_i=0\}\) with edge top spanned by \(g_{ij}=e_j-e_i\).
* Dual summand: copies of \(L^\vee\) with edge top \(\operatorname{ann}(g_{ij})\).

Every forest of graphic edges extends to a spanning tree and is part of an integral basis: use the tree paths from any fixed vertex to show that the full tree spans every \(e_i-e_0\). The dual hyperplanes then have a simultaneous integral splitting when the labels are a forest. On four star edges the graphic summand provides the four singleton patterns with mass \(1/24\) each; the dual provides the four triple patterns with the same mass. Together with the coordinate probabilities this gives all sixteen patterns at mass \(1/16\). Hence for the star at zero in particular, one may identify its basis **integrally on this same carrier** with the literal CP123-B four bit zero masks after free padding; at this stage the ambient rank is 9216, or 576 identical sixteen-cell copies. This identifies the positive bit cuts with literal coordinate masks, not every cut at a nonzero score.

Permutation of the five vertices acts on the coordinate masks with the same replication multiplicities, on \(L\) by permutation and on \(L^\vee\) by dual permutation. The action composes literally. The pullbacks arise from genuine bijections of the sixteen words, \(y_i=x_{\sigma(0)}+x_{\sigma(i)}\). For the anchored star take \((0\,1)\), sending \(P_{12},P_{13},P_{14}\) to literal bits \(2,3,4\) and fixing bit 1. For the representative triangle send the vertex labels \(1,2,3,0,4\) to \(0,1,2,3,4\) in the carried direction; this sends the actual observations \(P_{12},P_{13},P_{23}\) to \(y_1,y_2,y_1+y_2\), on one factor. In word coordinates the forward map is \((x_1+x_2,x_1+x_3,x_1,x_1+x_4)\). The last spectator coordinate differs by a shear from the source note's displayed choice \(x_4\); this **is** a physical bijection with exactly the same named triangle and discrete quotient, but this proof does not lift that additional prescribed spectator shear on the whole diagram. Nor does it require transport of the basis word fibres themselves: the observations are named partitions, and lifts transport their marked sublattices.

For any pair the coordinate sum rank is \(3/4\) on its summand, graphic rank two and dual union rank four. Thus individual rank \(1/2\), intersection \(1/4\), and sum \(3/4\) hold. Each one-per-matching triple is a triangle (graphic rank two) or star (graphic rank three). Its coordinate union contributes \((2/3)(7/8)\), and its dual union contributes \(1/6\). Hence the two sum ranks are \(5/6\) and \(7/8\), with unit images; the formula uses the same flags for all eight triples. The four triangle intersections are \(1/6\), the stars \(1/8\). The rank control is not a reduction to coordinate triples: on a triangle the graphic group contains the two axes and their primitive sum/difference as three lines in one integral plane, and the dual has the dual plane. Each thus has exact triangle modularity defect one per rank-four block.

## 2. Carry one genuine common discrete quotient at more than two levels

A triangle spans a unique binary two-space. Name its discrete quotient as the joint map of *any* two of its three linear forms. It has four physical fibres of size four; the above physical map takes it to \((y_1,y_2)\). The following construction gives **one nested flag for that quotient**, shared by all three comparisons; both the assignments and flag maps are equivariant under the triangle stabilizer. This is a match for the CP120-S normalized **zero-cut** test on any chosen finite rational grid of the discrete quantile \(v\), not CP139.

The local ideal conditional triple decomposition has the following coordinate multiplicities (per named singleton/double pattern), plus a three-line plane of total mass \(2\tau(v)\). All other patterns are zero:

| \(v\) | empty | each singleton | each double | full | \(\tau(v)\) |
|---|---:|---:|---:|---:|---:|
| \(0\le v\le1/3\) | \(1-3v\) | \(v\) | 0 | 0 | 0 |
| \(1/3\le v\le1/2\) | 0 | \(1-2v\) | 0 | 0 | \(3v-1\) |
| \(1/2\le v\le2/3\) | 0 | 0 | \(2v-1\) | 0 | \(2-3v\) |
| \(2/3\le v\le1\) | 0 | 0 | \(1-v\) | \(3v-2\) | 0 |

Direct dimension count gives the calibrated sum \(\min(1,kv)\) for any \(k\) selected zero cuts, and the corresponding intersection \(\max(0,kv-(k-1))\). The pair \(D,A\) then has the same upper/lower ranks at each quantile boundary by integration over the same \(v\). For instance, for the six bins with boundaries \(j/6\) use the midpoint masses \(1,3,5,7,9,11\) divided by 12, since each component is affine on these bins. This gives every conditional test in the replay, not an interpolation of the CP139 Smith list.

To realize the table on the model, for each triangle put the graphic span of its lines, a primitive rank-two plane, into the triode slots in \(1/3<v<1/2\); put its unmarked quotient in \(v<1/3\). On the dual put the common annihilator first (high \(v\)) as two fully marked directions, and its dual triodes into \(1/2<v<2/3\). Graphic/dual planes each contribute total \(1/12\) ambient rank, and the unmarked/fully marked partners another \(1/12\) each. There is enough capacity: each empty/full integral is \(1/6\). For the six-bin example put the graphic empty contribution entirely in the lowest bin (capacity \(1/8\)); put the dual full contribution in the highest bin. For a general rational refinement assign those contributions with half the empty/full density and allocate copies to intervals of the integrated densities. Allocate the remaining coordinate patterns by conditioning on the three signs: their total masses are exactly \(1/12\) for each pattern after subtracting the graphic and dual contributions, as required by the coordinate summand. At any finite refined rational grid clear denominators by repeating the single carrier. Coarsening groups the corresponding intervals. If a sequence of nested grids is desired, allocate within each parent group after padding, never choose separate carriers for different triangles.

The triangle stabilizer fixes the graphic span and its dual annihilator, so no invariant splitting (which can introduce denominators) is asserted or needed. On each copy its upper filtration inserts this primitive submodule before the complementary quotient; it need not choose a complement as part of the transport. For evaluating ranks one can split *integrally* using a spanning tree extending two triangle edges. On the coordinate summand choose the same ordered allocation of replicated lines for patterns in the same stabilizer orbit. This constructs a stabilizer-invariant nested quotient flag and transports it to every triangle by the group action, with no cycle ambiguity. The two axes and the third primitive line are unit in pairs, so every stated sum/intersection of the selected zero cuts, with restriction to the displayed discrete levels, has the same rational and residue rank, and image length \(h\) times rank at every prime modulo \(p^h\).

## 3. Hostile restriction: one spectator passes, two fail

In the *literal target* take the triangle \(A=B_1,B=B_2,C=P_{12}\). Write
\[
  \mathfrak d_Q
  =r\bigl(A_Q\cap(B_Q+C_Q)\bigr)
   -r\bigl((A_Q\cap B_Q)+(A_Q\cap C_Q)\bigr),
  \qquad A_Q=A\cap Q,\quad B_Q=B\cap Q,\quad C_Q=C\cap Q.
\]
Use either one or both positive spectator cuts \(Q=B_3\), \(B_4\), \(B_3\cap B_4\). These are actual named CP123-B bits, not an auxiliary coordinate. In the original local chart these spectator cuts live on the other factor, so all three restricted marks are \(A,B,C\) on their first factor tensored with a common spectator space. In particular the defect scales by the spectator rank \(1/2\) or \(1/4\). The displayed integral control has unrestricted defect \(1/12\). The original tensor-with-spectators restriction, if retained on that same control, necessarily forces the four values for \(Q=E,B_3,B_4,B_3\cap B_4\) are
\[
 (1/12,\ 1/24,\ 1/24,\ 1/48).
\]
The same expected value follows by integrating the conditional defect \(\tau(v)\) in the self-dual calibration (CP120-S §4) and tensoring only that operation. For the counterexample it is enough to use the computed unrestricted defect of this particular control; no upper bound from the three positive pair laws alone is needed.

On the proposed same carrier the answer is
\[
 (1/12,\ 1/24,\ 1/24,\ \mathbf{1/24}).
\]
The coordinate branch has zero defect, including after restriction. On the graphic branch the triangle axes \(g_{01},g_{02}\) and their difference lie in the first two coordinates. Either spectator top is a different literal basis line, so restriction removes the three triangle marks. On the dual branch both spectators contain the entire dual two-dimensional triode: their literal top equations are \(z_3=0\) and \(z_4=0\). Thus the defect survives with rank one per rank-four dual copy even when both equations are imposed. In the double restriction the three cuts are exactly the two coordinate lines and the primitive diagonal in \(\{z_3=z_4=0\}\); all relevant minors are units, even at 2. The elementary same-target test is consequently \((768,384,384,384)\) in ambient rank 9216 instead of \((768,384,384,192)\). The mismatch remains when taking arbitrary common grid refinements or repeating the model. If the coordinate component stays simultaneously split, simply rearranging its weights, its private labels, or the \(D\)-bin assignments cannot repair this: it contributes no defect at all and the sum of the graphic and dual weights is fixed by the unrestricted triangle/star gap (their equality follows if one retains the same balanced coordinate marginals). The formula is a failure of this genuine lift family, not a lower bound against all possible noncommuting gluing.

In particular this does *not* preserve general projected/mixed native scalar rows, full signed pair compatibility, real comparison, or any unbalanced mark. Further proof is needed even to make all six two-bit quotients literally the sums of four one-variable **whole** CP123-B score lists on one basis. Positive replication of the zero-cut masses or depth stability does not give that result. The fixed spectator restriction, unlike a change of requested laws, is already a deciding authentic test.

## Source and exact replay

Main source: [CP123-B](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e70bdcf7019f00586b27251e5c6cffa5a75c8af1/research/intrinsic-comparison/common-bit-atlas.md) §§1–4; [CP120-S](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e70bdcf7019f00586b27251e5c6cffa5a75c8af1/research/intrinsic-comparison/shift-flags.md) §3 conditional formula; [CP121-X](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e70bdcf7019f00586b27251e5c6cffa5a75c8af1/research/intrinsic-comparison/alphabet-descent.md) §§2,4,5; [physical triangle/star](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e70bdcf7019f00586b27251e5c6cffa5a75c8af1/research/intrinsic-comparison/sixteen-letter-parity-relabeling.md). The graphic-forest integral argument in §1 is given explicitly so no external regular-matroid result is needed. The replay validates finite profiles, not limits or the absent bridge.

Node v24.24.0, status 0. Paste this block into `node - <<'G9_CHECK'` with a final `G9_CHECK` line. Actual stdout: `{"N":9216,"physical":19200,"profiles":1260,"triples":[[3,8064],[2,7680],[2,7680],[3,8064],[2,7680],[3,8064],[3,8064],[2,7680]],"restricted":[[2,[768,384,384,384]],[3,[768,384,384,384]]],"expectedIndependent":[768,384,384,192]}`.

```js
"use strict";
const A=(x,msg="assert")=>{if(!x)throw Error(msg)};
const V=[0,1,2,3,4], E=V.flatMap(i=>V.filter(j=>i<j).map(j=>[i,j]));
const subsets=(xs,k)=>k===0?[[]]:xs.flatMap((x,i)=>subsets(xs.slice(i+1),k-1).map(z=>[x,...z]));
const perms=xs=>xs.length?xs.flatMap((x,i)=>perms(xs.filter((_,j)=>i!==j)).map(z=>[x,...z])):[[]];
const ix=(i,j)=>E.findIndex(([a,b])=>Math.min(i,j)===a&&Math.max(i,j)===b);
const edge=(i,j)=>(i?1<<(i-1):0)^(j?1<<(j-1):0);
const dot=(a,b)=>{let n=a&b,v=0;while(n){n&=n-1;v^=1}return v};
const cut=V.map(i=>E.reduce((v,[a,b],k)=>v|(((a===i||b===i)?1:0)<<k),0));
const cweight=Array.from({length:1024},(_,m)=>3*(cut.every(a=>!dot(a,m))?17:1));
A(cweight.reduce((a,b)=>a+b)===6144);
const hist=es=>{let h=Array(1<<es.length).fill(0);cweight.forEach((v,m)=>h[es.reduce((z,k,i)=>z+(((m>>k)&1)<<i),0)]+=v);return h};
const masks=t=>subsets(t,2).map(([i,j])=>ix(i,j));
const target=[0,1,2], te=masks(target);
const triangles=subsets(V,3), stars=V.map(i=>E.map(([a,b],k)=>(a===i||b===i)?k:-1).filter(k=>k>=0));
for(const [i,s] of stars.entries()){
 const h=hist(s);h.forEach((a,m)=>A(a+( ((m&(m-1))===0&&m!==0)||((15^m)&((15^m)-1))===0&&m!==15 ?384:0)===576,"literal/anchored star atom "+i+":"+m));
}
let physical=0;
for(const sigma of perms(V)){
 const pull=E.map(([i,j])=>ix(sigma[i],sigma[j]));
 const f=Array.from({length:16},(_,x)=>V.slice(1).reduce((t,i)=>t+(dot(edge(sigma[0],sigma[i]),x)<<(i-1)),0));
 A(new Set(f).size===16);
 for(let x=0;x<16;x++)for(let k=0;k<10;k++){A(dot(edge(...E[k]),f[x])===dot(edge(...E[pull[k]]),x));physical++;}
 for(let m=0;m<1024;m++){const p=pull.reduce((t,k,i)=>t+(((m>>k)&1)<<i),0);A(cweight[m]===cweight[p]);}
}
const targetInv=[3,0,1,2,4];
A(JSON.stringify([ix(1,2),ix(1,3),ix(2,3)].map(k=>ix(...E[k].map(i=>targetInv[i]))))===JSON.stringify(te));
const mod=(a,p)=>(a%p+p)%p;
function r(xs,p){let a=xs.map(row=>[...row]);let u=0;
 for(let j=0;j<4;j++){let i=a.findIndex((l,k)=>k>=u&&mod(l[j],p)!==0);if(i<0)continue;
 [a[i],a[u]]=[a[u],a[i]];
 for(let k=u+1;k<a.length;k++){let [b,c]=[a[u][j],a[k][j]];a[k]=a[k].map((x,i)=>mod(b*x-c*a[u][i],p));}
 u++;
 }return u;
}
const g=k=>V.slice(1).map(i=>(E[k][1]===i?1:0)-(E[k][0]===i?1:0));
function spanS(es,p){return r(es.map(g),p);}
function conditional(mass, kind){let a=Array(8).fill(0);
 if(mass<=4){for(const i of [1,2,4])a[i]=mass;a[0]=12-3*mass;}
 else if(mass<=6){for(const i of [1,2,4])a[i]=12-2*mass;}
 else if(mass<8){for(const i of [3,5,6])a[i]=2*mass-12;}
 else {for(const i of [3,5,6])a[i]=12-mass;a[7]=3*mass-24;}
 if(kind==="coordinate"){
   if(mass===1)a[0]-=6;
   if(mass===11)a[7]-=6;
 }
 return a;}
let profiles=0;
for(const t of triangles){
 const es=masks(t);
 const h=hist(es);A(h.every(x=>x===768)); 
 const sub=[1,3,5,7,9,11].map(v=>conditional(v,"coordinate").map(z=>128*z));
 for(let b=0;b<8;b++)A(sub.reduce((s,a)=>s+a[b],0)===h[b]);
 for(const p of [2,3,101])for(let q=1;q<8;q++){
   const sel=es.filter((_,i)=>(q>>i)&1);
   A(spanS(sel,p)===Math.min(2,sel.length));
   for(let j=0;j<6;j++){
     let actual=sub[j].reduce((z,x,m)=>z+(m&q?x:0),0);
     if(j===2||j===3)actual+=384*spanS(sel,p);
     if(j===5)actual+=768;
     A(actual===128*Math.min(12,([1,3,5,7,9,11][j])*sel.length),"conditional "+t+":"+j+":"+q);
     profiles++;
   }
 }
}
const matching=[[ix(1,2),ix(3,4)],[ix(1,3),ix(2,4)],[ix(1,4),ix(2,3)]];
let triples=[];
for(const i of [0,1])for(const j of [0,1])for(const k of [0,1]){
 const es=[matching[0][i],matching[1][j],matching[2][k]];
 const rr=spanS(es,2);A(spanS(es,3)===rr);
 const whole=6144- hist(es)[0]+384*(rr+4);
 A(whole===(rr===2?7680:8064));triples.push([rr,whole]);
}
function nullRows(rows,p){const vec=Array.from({length:p**4},(_, m)=>V.slice(1).map((_,i)=>Math.floor(m/p**i)%p));
 return vec.filter(v=>rows.every(w=>mod(w.reduce((s,x,i)=>s+x*v[i],0),p)===0));}
const restricted=[];
for(const p of [2,3]){
 let nums=[];
 for(const spot of [[],[ix(0,3)],[ix(0,4)],[ix(0,3),ix(0,4)]]){
 const qDual=spot.map(g);
 const rr=te.map(i=>nullRows([...qDual,g(i)],p));
 const dual=r(rr[0],p)+r([...rr[1],...rr[2]],p)-r(rr.flat(),p)
  -r([...nullRows([...qDual,g(te[0]),g(te[1])],p),...nullRows([...qDual,g(te[0]),g(te[2])],p)],p);
 const primal=spot.length?0:1;nums.push(384*(primal+dual));
 }
 A(nums.join(",")==="768,384,384,384");restricted.push([p,nums]);
}
console.log(JSON.stringify({N:9216,physical,profiles,triples,restricted,expectedIndependent:[768,384,384,192]}));
```
