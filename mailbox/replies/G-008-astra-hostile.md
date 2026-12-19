# G-008 — Independent hostile pass: three one-step marks, exact mixed control and a stronger price

**One provisional family, no self-acceptance.** [Exact grant](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9e808c3e3b7458d3920525f9c7fb1b6fa5fdef55/mailbox/replies/G-008-three-subspaces-quadratic-budget.md), main `1d5ec3b9f5e6e152b4b76b59903e8603456e8334`. Independent work pinned before comparing with the construction lane. The named source is [CP121-U](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1d5ec3b9f5e6e152b4b76b59903e8603456e8334/research/intrinsic-comparison/product-universality.md) and [CP121-T](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1d5ec3b9f5e6e152b4b76b59903e8603456e8334/research/intrinsic-comparison/product-prices.md). 

## Prior-art disposition and exact additional claim

The requested coefficient \(1/2\) by itself ALREADY follows at this pin: [the hexagonal secondary theorem](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1d5ec3b9f5e6e152b4b76b59903e8603456e8334/research/intrinsic-comparison/hexagonal-secondary-prices.md) explicitly allows mixed ordered down-sets with one unrestricted packet and a secondary packet carrying one flag and two other individual cuts. Three one-step flags are a direct subcase. No new count for that deduction or for the known plane decomposition. I checked the actual theorem, not just its title.

The additional scoped calculation below gives a **single finite integral rank witness uniformly against every fixed other factor**, a direct plane proof avoiding earlier-vector subtraction, and the following stronger native estimate on the same restricted palette:
\[
 L_B(d)\ \le\ C_2(B,w)-\lambda\sum_j h(s_j),\qquad
 \lambda=\frac{\log3}{4\log2}>\frac38.
\]
It holds for the same feasible allocations on fixed rational grids (and the standard CP121-T ordered approximation if desired). One packet uses the three stated one-step flags, the other remains unrestricted. The transport is common to all primes/tests, with the original row and column marginals. There is also a nonzero **exact native price fixture with all three colours used in both packets**, described below. These submissions should be compared together as one proposed strengthening; the baseline quadratic assertion is not a discovery.

## Simultaneous generic triple model, with the other factor fixed

Use dimension \(n\) and actual marked dimensions \(d_1,d_2,d_3\) at exact grid proportions. The elementary [CP106-D §2 decomposition](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1d5ec3b9f5e6e152b4b76b59903e8603456e8334/research/intrinsic-comparison/arithmetic-of-one-flag-and-two-subspaces.md) for a flag plus two subspaces applies over every field: with one step in the flag it gives coordinate lines with membership subsets of \(\{1,2,3\}\), plus planes with the three named lines \(e_1,e_2,e_1+e_2\). For any triple, its pair, triple and total dimensions \(d_{ij},d_{123},d_\Sigma\) determine the multiplicities: the all-member count is \(d_{123}\); the pair counts are \(d_{ij}-d_{123}\); the plane count is
\[
 t=d_1+d_2+d_3-d_{12}-d_{13}-d_{23}+d_{123}-d_\Sigma .
\]
The only-\(i\) counts are \(d_i-d_{ij}-d_{ik}+d_{123}-t\); the empty count is \(n-d_\Sigma\). These equations follow by counting the indicated ranks on lines and planes. No field-dependent choice is needed for the resulting integral summands.

For the generic triple, the individual dimension operations have the ordinary transverse values
\[
 d_{ij}=\max(0,d_i+d_j-n),\quad
 d_{123}=\max(0,d_1+d_2+d_3-2n),\quad
 d_\Sigma=\min(n,d_1+d_2+d_3).
\]
The separate maximal-rank conditions on concatenations or kernel stacks are nonempty open conditions over an infinite field. The minimum triple intersection follows either from transverse annihilator sums or imposing the three kernels in general position; the other formulas are ordinary transverse sums. Their intersection is nonempty because one works on an irreducible space of three ordered full frames. Thus the listed multiplicities are nonnegative integers. Use the actual integral coordinate and diagonal-line model with those multiplicities. Every plane pair of marked generators has determinant \(\pm1\), including at 2; no singular-value or real-coordinate substitute selects the local lattice.

**Exact rank property:** holding the other factor's frames fixed, any finite list of actual joint prefix/subspace rank tests in the first factor has nonempty open loci attaining its individual maxima (the tested tensors are polynomial in the movable frame entries). Intersect these open conditions with the generic-triple locus. All triples in that locus have the displayed dimensions and are isomorphic as named triples by the decomposition; a product cut depends on the named partial flag and not on its choice of adapted representatives. Therefore the canonical integral model attains every such rank maximum simultaneously with the other factor held fixed. This is valid for rational ranks and also every \(\mathbb F_p\): extend to its infinite algebraic closure, use the same open-locus argument, and descend the **rank** because the very same integral model is defined over the base field with the same unit incidences. It is not a claim that arbitrary old integral triples decompose in their old coordinates or attain every prime-power price.

On matching dimensions the line/plane proportions are fixed (all the displayed formulas are homogeneous in the exact grid counts). Choose any one compatible finite dimension and use that one integral model. Its direct-sum cells now restrict the remaining packet in finitely many ways on the same original colour frames. CP121-U simultaneous finite optimisation on that packet lets their geometric prefix maxima be reached together in the normalized limit. Hence the original greedy \(d\) is the dimension-weighted sum of the actual restricted greedy paths \(d^\nu\), with cell masses sent back into their original column/bin labels. At each fixed \((p,z)\), CP121-U similarly gives
\[
 \Delta_p(z)\ge\sum_\nu\mu_\nu\Delta_p^\nu(z^\nu):
\]
use ONE admissible other-factor frame simultaneously approximating all the finitely many cell prices and the direct-sum determinant identity on this integral first-factor model. No assertion requiring different incompatible witnesses per summand, nor any untruncated finite determinant limit, enters this inequality.

## Direct plane computation and common marginals

In a plane, equip the standard integral lines with determinant-one metric
\[
 Q=\frac2{\sqrt3}\begin{pmatrix}1&-1/2\\-1/2&1\end{pmatrix}.
\]
All three named primitive generators have log length \(\ell=\frac14\log(4/3)\). Adapt each original column to its actual named step by taking that generator and one of the other generators as a unimodular complement. For inactivity choose either such pair. The two expanded columns remain in the SAME original other-packet colour (or both are constant there). Expand each original grid step to the true chosen directions and refine equal priorities in a legal order. This exactly refines the original path: the tensor span is the marked span after every whole original step.

Apply the [CP120-V scalar volume inequality (6)](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1d5ec3b9f5e6e152b4b76b59903e8603456e8334/research/intrinsic-comparison/shift-prices.md) to the expanded one-packet path. In each selected scalar atom, group the chosen vectors by their original column \(v_j\). With the target row metric \(M\otimes Q\), if both directions from that column occur their grouped area is exactly \(\|v_j\|_M^2\), since their plane determinant is a unit. If just one occurs its length is \(\|v_j\|_M e^\ell\). The total wedge volume is at most the product of the grouped volumes (orthogonal projection, or the Gram determinant inequality). This uses the actual selected subsets and does not subtract an earlier vector from a possibly unselected direction. Normalizing by the two plane rows, the fraction of singleton choices contributes at most \(\ell\min(s_j,1-s_j)\): a singleton consumes one selected direction and one unselected direction, and the total selected normalized mass for \(j\) in its colour is precisely \(s_j\). Line summands have no excess. All metric covolume terms are normalized by the summand dimension; \(\det Q=1\).

Now \(h(s)\ge \log2\min(s,1-s)\): on \([0,1/2]\) use \(-\log s\ge\log2\), and on \([1/2,1]\) use the chord from \(1/2\) to 1. The target metric/leverage optimization of CP121-T §6 on the **original** scalar \(B\) gives \(\inf K_B-\frac12\sum_j h(s_j)\), before the plane excess. Thus its residual deduction is at least \(\frac12-\ell/\log2=\log3/(4\log2)\). The determinant/transport upper bound in that same section provides one supported \(w\) per cell, with unit row sums and the actual cell column totals. Weighted averaging preserves the original marginals. In fact \(C_2-\lambda\sum h(s_j)\) is concave in the entries of \(w\): the entropy part decomposes into one half the sum of column conditional entropies \(\sum_i h(w_{ij})-h(s_j)\), each a concave perspective, plus \((1/2-\lambda)\sum h(s_j)\). Therefore this stronger form survives both cell averaging and the ordered feasible-allocation mixture of CP121-T §6. The fixed-test inequalities are taken before the prime suprema; the same chosen transports are not selected separately for each prime.

## Small genuine arithmetic control and exact native charge

Set both packet dimensions to two and take the actual three primitive marked lines \(e_1,e_2,e_1+e_2\) in **both**. Use scalar columns \((1,0),(1,2),(0,1),(1,-1)\) with colour pairs \((0,0),(1,1),(2,2),(1,0)\), and a genuinely mixed integer order \(h_j-u_j i-w_j k\) on the two-by-two cells, parameters \((7,5,1),(8,4,3),(9,5,5),(7,3,1)\). Exact tie convention is in the replay. The actual greedy determinant has absolute value 18 in ambient dimension 8, giving a native upper \(L_B(d)\le\log(18)/4\). Column counts are \((2,3,1,2)\) before division by 4.

This upper is attained by genuine native lower tests. The full unscaled lattice is standard, from the two unit scalar coordinate columns in full unimodular frames. At binary rewards 1 on an actual prefix, 0 elsewhere, the prime determinant gain equals the rank of the prefix modulo \(p\) (scale those input columns by \(p^{-1}\)). The generic rank property above may be applied to both triples of single proper marks in this fixture, consecutively; hence these are native ranks, not merely one raw frame. The first maximum dyadic gap is 1 at prefix 8, and at 3 the first maximum gap is 2 at prefix 7, all before division by 4. Thus
\[
 \boxed{L_B(d)=(\log2+2\log3)/4=\log(18)/4}
\]
exactly, allowing each prime its own reward. There is no price elsewhere by the competitor upper. A direct common transport for the fixture has rows \((1/2,1/4,0,1/4)\), \((0,1/2,1/4,1/4)\); it has exactly the required marginals. Its \(C_2\) is \(2\log2\), and even after subtracting \(\frac12\sum h(s_j)\) its excess over the exact price is \(\frac18\log(4/3)>0\). Neither this control nor its raw mod-2 degeneration disproves the unrestricted inequality.

## Reproducibility and boundaries

The finite replay enumerates every relative triple of line choices in both factors over \(\mathbb F_2,\mathbb F_3\) on the genuine smallest mixed path; checks unequal dimensions over \(\mathbb F_2^3\) with the other three-colour factor held fixed and basis vectors within a bin entering together; and tests actual integral generic witnesses at several dimensions four. An alternate integral frame has the same rational profile while a relevant dyadic raw rank deteriorates, checking the difference between selecting a legal native witness and assuming every raw frame is optimal. Node v24.24.0, status 0. Extract the single JavaScript block to a scratch file and run `node`. Expected output:
```text
{"tinyChecks":77200,"unequalChecks":21952,"unequalProfiles":[[[1,1,2],1,[0,0,0,0,1,0,0,0]],[[1,2,2],1,[0,0,0,0,0,0,1,0]],[[1,2,1],1,[0,0,1,0,0,0,0,0]],[[2,2,2],0,[0,0,0,1,0,1,1,0]]],"dyadicCases":[[1,2,3],[1,3,3],[2,2,2],[2,2,3],[3,3,3]],"gaps":{"2":[1,8],"3":[2,7]},"selectedCounts":[2,3,1,2],"determinant":"18","scalarSlackExact":"(4/3)^2<2"}
```
No general three-full-flags classification, arbitrary real-grade/coordinate reconstruction, literal Frobenius or uniform raw finite-index statement is asserted. No Lean certificate. Boltzmann owns novelty disposition and integration.

```javascript
"use strict";
const A=require("node:assert/strict"), ns=n=>Array.from({length:n},(_,i)=>i);
const mod=(a,p)=>(a%p+p)%p;
const cols=[[1,0],[1,2],[0,1],[1,-1]], flags=[[0,0],[1,1],[2,2],[1,0]];
const sc=[[7,5,1],[8,4,3],[9,5,5],[7,3,1]], flat=(z)=>z.flatMap(x=>x);
const Id=n=>ns(n).map(j=>ns(n).map(k=>+(j===k)));
function basisData(n,ds){
 const d=ds, n123=Math.max(0,d[0]+d[1]+d[2]-2*n);
 const n12=Math.max(0,d[0]+d[1]-n), n13=Math.max(0,d[0]+d[2]-n), n23=Math.max(0,d[1]+d[2]-n);
 const sum=Math.min(n,d[0]+d[1]+d[2]), p=d[0]+d[1]+d[2]-n12-n13-n23+n123-sum;
 const counts=[n-sum,d[0]-n12-n13+n123-p,d[1]-n12-n23+n123-p,n12-n123,
   d[2]-n13-n23+n123-p,n13-n123,n23-n123,n123];
 A(counts.every(x=>Number.isInteger(x)&&x>=0));A(p>=0);
 A.equal(counts.reduce((x,y)=>x+y,0)+2*p,n);const U=Id(n), steps=[[],[],[]], tails=[[],[],[]];
 let at=0;
 for(let m=0;m<8;m++)for(let q=0;q<counts[m];q++,at++){
   for(let j=0;j<3;j++)((m&(1<<j))?steps:tails)[j].push(U[at]);
 }
 for(let q=0;q<p;q++,at+=2){
    const x=U[at], y=U[at+1], z=x.map((a,i)=>a+y[i]);
    steps[0].push(x);tails[0].push(y);steps[1].push(y);tails[1].push(x);
    steps[2].push(z);tails[2].push(x);
 }
 A.deepEqual(steps.map(a=>a.length),ds);
 return {counts,p,frames:steps.map((f,i)=>f.concat(tails[i]))};
}
function rmod(xs,p){
 const v=xs.map(a=>a.map(x=>mod(x,p))), dim=v[0]?.length??0;
 let r=0;
 for(let j=0;j<dim;j++){
   const k=v.findIndex((a,i)=>i>=r&&a[j]!==0);
   if(k<0)continue;
   [v[k],v[r]]=[v[r],v[k]];
   for(let i=r+1;i<v.length;i++)if(v[i][j]){
     const x=v[r][j], y=v[i][j];
     for(let q=j;q<dim;q++)v[i][q]=mod(x*v[i][q]-y*v[r][q],p);
   }
   r++;
 }
 return r;
}
function exact(xs){
 const v=xs.map(a=>a.map(BigInt)),dim=v[0]?.length??0;
 let r=0;
 for(let j=0;j<dim;j++){
   const k=v.findIndex((a,i)=>i>=r&&a[j]!==0n);
   if(k<0)continue;
   [v[k],v[r]]=[v[r],v[k]];
   for(let i=r+1;i<v.length;i++)if(v[i][j]){
     const x=v[r][j], y=v[i][j];
     for(let q=j;q<dim;q++)v[i][q]=x*v[i][q]-y*v[r][q];
   }
   r++;
 }
 return r;
}
function determinant(v){
 if(v.length===0)return 1n;
 let ans=0n;
 for(const [i,x] of v[0].entries())if(x!==0n){
   const minor=v.slice(1).map(row=>row.filter((_,k)=>k!==i));
   ans+=((i%2)?-x:x)*determinant(minor);
 }
 return ans;
}
function tensor(E,F,j,i,k){
 return cols[j].flatMap(a=>E[flags[j][0]][i].flatMap(b=>F[flags[j][1]][k].map(c=>a*b*c)));
}
function entries(n,d){
 return ns(4).flatMap(j=>ns(n).flatMap(i=>ns(d).map(k=>({j,i,k,z:sc[j][0]-sc[j][1]*i-sc[j][2]*k}))))
  .sort((a,b)=>b.z-a.z||a.i+a.k-b.i-b.k||a.j-b.j||a.i-b.i);
}
function profile(E,F,p,L){
 const X=[];
 return L.map(({j,i,k})=>{X.push(tensor(E,F,j,i,k));return p?rmod(X,p):exact(X);});
}
function tuple(xs,n){if(!n)return [[]];return xs.flatMap(a=>tuple(xs,n-1).map(z=>[a,...z]));}
function allLineFrames(p,n=2){
 const seen=new Set(), out=[];
 for(const a of tuple(ns(p),n)){
   const wide=ns(p).map(j=>a.map(x=>mod(j*x,p)).join(",")).sort().join(";");
   if(a.every(x=>!x)||seen.has(wide))continue;
   seen.add(wide);
   let b=[a];
   for(const e of Id(n))if(rmod(b.concat([e]),p)>b.length)b.push(e);
   A.equal(b.length,n);out.push(b);
 }
 return out;
}
const E=basisData(2,[1,1,1]).frames, L=entries(2,2);
const Q=profile(E,E,0,L);let tinyChecks=0;
const gaps={};
for(const p of [2,3]){
 const M=profile(E,E,p,L), F=tuple(allLineFrames(p),3);
 for(const a of F)for(const b of F){
   const r=profile(a,b,p,L);
   r.forEach((v,i)=>{A(v<=M[i]);tinyChecks++;});
 }
 const D=Q.map((x,j)=>x-M[j]), delta=Math.max(...D);
 gaps[p]=[delta,D.indexOf(delta)+1];
}
A.deepEqual(gaps,{2:[1,8],3:[2,7]});
const orderedBasis=[];let rank=0;const selectedCounts=[0,0,0,0];
for(const [i,c] of L.entries())if(Q[i]>rank){
 orderedBasis.push(tensor(E,E,c.j,c.i,c.k));rank=Q[i];selectedCounts[c.j]++;
}
A.equal(rank,8);const rawDet=determinant(orderedBasis.map(a=>a.map(BigInt)));
const absDet=rawDet<0n?-rawDet:rawDet;
A.equal(absDet,18n); A.deepEqual(selectedCounts,[2,3,1,2]);
const w4=[[2,1,0,1],[0,2,1,1]];
for(const [i,row] of w4.entries()){
 A.equal(row.reduce((x,y)=>x+y,0),4);
 row.forEach((v,j)=>{if(v)A(cols[j][i]!==0);});
}
for(let j=0;j<4;j++)A.equal(w4[0][j]+w4[1][j],selectedCounts[j]);
A(4**2<2*3**2);
const hostile=E.slice();hostile[1]=[[1,2],[1,1]];
const hostileQ=profile(hostile,hostile,0,L), hostile2=profile(hostile,hostile,2,L);
A.deepEqual(hostileQ,Q);A(hostile2.some((v,i)=>v<profile(E,E,2,L)[i]));
function allFrames3(p,k){
 const subjects=tuple(ns(p),3).filter(a=>a.some(x=>x)), vals=tuple(ns(p),k), seen=new Set(), out=[];
 function rec(rows){
   if(rows.length<k){
    for(const a of subjects)if(rmod(rows.concat([a]),p)>rows.length)rec(rows.concat([a]));return;
   }
   const key=vals.map(c=>ns(3).map(i=>mod(c.reduce((v,x,j)=>v+x*rows[j][i],0),p)).join("")).sort().join(";");
   if(seen.has(key))return;
   seen.add(key);let b=rows.slice();
   for(const e of Id(3))if(rmod(b.concat([e]),p)>b.length)b.push(e);
   A.equal(b.length,3);out.push(b);
 }
 rec([]);return out;
}
let unequalChecks=0, unequalProfiles=[];
const p=2, list3=entries(2,2);
function groupedProfile(E,F,ds){
 const X=[];
 return list3.map(({j,i,k})=>{
   const d=ds[flags[j][0]], lo=i===0?0:d, hi=i===0?d:3;
   for(let q=lo;q<hi;q++)X.push(tensor(E,F,j,q,k));
   return rmod(X,2);
 });
}
for(const dims of [[1,1,2],[1,2,2],[1,2,1],[2,2,2]]){
 const D=basisData(3,dims), alt=dims.map(k=>allFrames3(p,k)), R=groupedProfile(D.frames,E,dims);
 unequalProfiles.push([dims,D.p,D.counts]);
 for(const x of alt[0])for(const y of alt[1])for(const z of alt[2]){
   const W=groupedProfile([x,y,z],E,dims);
   W.forEach((v,i)=>{A(v<=R[i]);unequalChecks++;});
 }
}
const dyadicCases=[[1,2,3],[1,3,3],[2,2,2],[2,2,3],[3,3,3]];
for(const ds of dyadicCases){
 const D=basisData(4,ds);
 for(const f of D.frames)A.equal(determinant(f.map(v=>v.map(BigInt)))**2n,1n);
}
console.log(JSON.stringify({tinyChecks,unequalChecks,unequalProfiles,dyadicCases,gaps,
  selectedCounts,determinant:absDet.toString(),
  scalarSlackExact:"(4/3)^2<2"}));

```
