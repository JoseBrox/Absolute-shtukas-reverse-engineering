# G-007 — Independent hostile pass: one two-colour packet suffices for the quadratic price

**Scoped candidate; no acceptance or additional reservation.** [Exact grant](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/bfe5edb4e0576d5a0d2f0c28e15cdc0704d4ef09/mailbox/replies/G-007-actual-two-packet-quadratic-budget.md), main `c654e97c714e76ae8b737d9c098817ae8ada70e5``. Only the actual ordered native arithmetic of [CP121-U](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c654e97c714e76ae8b737d9c098817ae8ada70e5/research/intrinsic-comparison/product-universality.md) and [CP121-T](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c654e97c714e76ae8b737d9c098817ae8ada70e5/research/intrinsic-comparison/product-prices.md). Independent evidence pinned before comparing with the construction lane.

### Scoped positive result and proposed deciding step

On a fixed dyadic/rational product grid, suppose **one of the two packets uses at most two active colours in the entire tested column system**; the other packet remains unrestricted in its number of colours and flag steps. Both packets may be active on every column. Arbitrarily interleaved separate coordinatewise down-sets and reward tables are allowed, with no global assumption about the ordering within a colour tuple. An inactive factor has the whole bin for that column: its tests do not introduce new cuts in a fictitious third frame. Then the CP121-T quadratic allowance \(L_B(d)\le C_2(B,w)\) holds for a single transport, including the feasible allocations there. This is a result on native rational rank and fixed-work modulus/reward limits (or their CP121-T ordered approximation), not a claim about a fixed physical large frame, real grade, or uniform bit cost.

**1. Exact rank-maximising first packet.** Fix the entire other packet \(F\), not a surrogate covariance or any average over its flags. In the first packet \(E\), any two complete flags over a field split on one basis with relative permutation. To see it, for each first-flag step \(i\) take the least second step \(j(i)\) for which the intersection maps nontrivially to \(E_i/E_{i-1}\), and choose a vector in that intersection not in \(E_{i-1}\). The images are nested within each one-dimensional quotient. Telescoping their dimensions shows exactly \(j\) such vectors have \(j(i)\le j\), so the vectors simultaneously adapt the flags and \(j(i)\) is a permutation. Refine the original partial bin flags to complete flags only to perform this argument; no test uses the refinement. In the resulting \(E\)-coordinate decomposition, a given actual column down-set prefix induces nested subspaces \(U_i\) and \(V_j\) of the scalar-row space tensored with \(F\), with one chain for each of the two \(E\) colours. An inactive contribution is fixed and can be included in both chains or divided out. If \(U\subset U'\), \(V\subset V'\), then
\[
 \dim(U'+V')+\dim(U+V)\le
 \dim(U'+V)+\dim(U+V'),
\]
because the sum of the two spaces on the right is \(U'+V'\), and their intersection contains \(U+V\). Apply this inequality to adjacent swaps: matching the two mass orders oppositely maximises the sum of these atom ranks. The same choice increases every geometric prefix, for any fixed \(F\); there is no selection-dependent retuning. This holds over \(\mathbb Q\) and every field. The opposed flags are actually common coordinate flags on \(E\) (one coordinate order reversed), hence unimodular over \(\mathbb Z\); we did NOT assume arbitrary original pairs of integral flags are integrally simultaneously split.

On allowed grid multiples, the proportions \(\mu_a\) of the resulting opposed \(E\)-atoms are fixed by the two grid partitions with one reflected, so their weights do not depend on dimension. This gives one actual finite unimodular \(E\) witness. Holding it fixed, each atom sees an original one-packet problem on the SAME \(F\), with an actual section of each column's ordered reward. For each geometric prefix, the full rank optimum is the sum of the \(F\)-optima in all the opposed \(E\)-atoms with weights \(\mu_a\): the inequality above shows that nothing is lost by opposing \(E\), and CP121-U simultaneous finite maximisation on \(F\) applies to the finitely many atom/prefix tests. Thus the original greedy \(d\) is the corresponding weighted sum of the original restricted paths \(d^a\) (placed back in their actual column cells); in particular \(s=\sum_a\mu_a s^a\).

**2. One transport for all actual ordered prime tests.** For every FIXED \(p\) and ordered reward \(z\), the native two-packet \(\Delta_p(z)\) is at least \(\sum_a\mu_a\Delta_p^a(z^a)\). Indeed choose the actual same integral opposed \(E\)-frame and approximate all atom prices at that prime simultaneously by ONE allowable \(F\)-frame, using the fixed-reward assertion of CP121-U. At finite size the determinant basis maximum on that coordinate \(E\)-decomposition is the direct sum of the scalar-\(F\) blocks. Optimising each atom at a different incompatible \(F\)-frame would not suffice; simultaneous finite optimisation is the necessary step. No finite untruncated determinant is used for the native upper bound.

Apply [CP120-V (1)](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c654e97c714e76ae8b737d9c098817ae8ada70e5/research/intrinsic-comparison/shift-prices.md) once to each actual one-packet restricted path, obtaining \(w^a\) independent of prime and test. The inequality for each fixed test, then the separate suprema at each prime, imply
\[
 L_B(d)\le \sum_a \mu_a L_B(d^a)
 \le \sum_a\mu_a C_2(B,w^a)
 \le C_2\left(B,\sum_a\mu_a w^a\right).
\]
The averaged transport has unit row sums, the original column totals \(s\), and correct nonzero support. Concavity of row entropy gives the last step. Sum over finite sets of primes first and then take their supremum (zero rewards make each loss nonnegative). The actual one-packet minus-column-entropy term can be kept as a nonpositive weighted local extra for a greedy path; no assertion that it equals a global minus-column-entropy term. The order-cone convex mixture argument of CP121-T §6 extends the displayed \(C_2\) to feasible allocations; use no unrelated convex power inequality. This also explains precisely where general two unrestricted packets are still missing a common rank-maximising witness.

### Exact hostile controls, including nonzero native costs

For a fixed actual dyadic grid of four bins per factor use scalar columns
\[
 (1,0),\quad (1,2),\quad (0,1),\quad (1,-1)
\]
on the four colour tuples \((0,0),(1,0),(0,1),(1,1)\). These are genuine mixed down-set columns, both colours have multiple actual steps, and the tuples compete for rank on some of the same atoms. Sort entries in decreasing order of \(h_j-u_j i-w_j k\) for the actual zero-based \((i,k)\) grid labels; \((h,u,w)\) are \((8,1,4),(7,2,4),(11,4,4),(12,5,4)\), with the exact tie order in the replay. On the normed sixteen-atom opposite witness, the greedy determinant factors are 1 on eight atoms, 2 on six, and 3 on two; the original column counts are \((9,8,8,7)\). The finite witness is a **certificate upper**, not an inferred exact local optimum from one frame. It gives \(L_B(d)\le(6\log2+2\log3)/16\) by using this one actual selection for each \(p,z\) and the native fixed-test lower bound for \(\Delta_p\). One explicit common transport has integer numerator rows \((27,2,0,19)\) and \((0,22,24,2)\) over 48. On each selected \(2\times2\) minor split the two assignments in the ratio of their absolute products; the local linear log term plus half row entropy equals the log sum of the two products, at least the log absolute determinant. Averaging these actual assignments proves that this transport pays the displayed upper without floating-point log estimates.

There is also a **native** lower check: the full unscaled lattice of this example is exactly standard at all finite sizes (unit coordinate scalar columns 1 and 3 in one-based numbering supply full unimodular frames). For the binary reward 1 on a true prefix and zero after it, \(\Delta_p\) is exactly the normalized rank of that prefix modulo \(p\): the scaled sum is the standard lattice plus the selected columns divided by \(p\). The rank maximisation argument over the corresponding field proves that this rank is the genuine native value, not just one witness's rank. The prefix of 25 entries at \(p=2\) has gap 5, and the prefix of 15 entries at \(p=3\) gap 1, each before division by 16. Thus this same interacting diagram has positive native cost at least \((5\log2+\log3)/16\), with different prime tests allowed. We do not equate this lower with the upper or use raw growing-spin index loss. A separate actual-rank replay holds a non-coordinate three-colour \(F\) fixed while opposing just \(E\), testing the wider stated scope.

**Boundary, not a counterexample to the price.** Over any field, three distinct primitive half-spaces \(E_0\oplus0,0\oplus E_0,\{(x,x)\}\) can be pairwise transverse on the same integral \(E_0\oplus E_0\) (unit transition determinants). A single common coordinate frame cannot realise all three pairwise-transverse half-cuts: three coordinate half-sets cannot be pairwise disjoint. Attach the same real half-step of \(F\) to each column and read pair ranks; these are actual product down-sets at the same native proportions. Thus the **opposite coordinate-witness step** cannot simply be extended to three colours in both unrestricted packets. This does not defeat every common transport or imply any arithmetic counterexample. In particular CP123-D’s sharp scalar estimate and the raw finite shared-frame obstruction remain distinct. The open decisive step for the unrestricted question is an actual marked bridge or a valuation bound when neither packet has an opposite-coordinate witness; no Frobenius, analytic, or real-grade consequence is inferred.

### Exact replay

Node v24.24.0, status 0. Extract the single JavaScript block to a scratch file and run `node`. Expected output:
```text
{"coordinateChecks":110592,"strictComparisons":73118,"rawChecks":3072,"priceChecks":300,"onePacketChecks":1536,"threeColourCoordinate":216,"selectedMinorCounts":[8,6,2],"selectedColumnCounts":[9,8,8,7],"wDenominator":48,"wNumerators":[[27,2,0,19],[0,22,24,2]],"binaryNativeGaps":{"p2":[5,25],"p3":[1,15]}}
```
The replay covers every relative-permutation pair of four-bin flags at the named path, and exact rational \(\mathbb Q\) and \(p=2,3\) raw tensor ranks on selected genuinely non-coordinate unimodular frames. Prime-reward comparisons in the code are exact finite competitor checks; the written argument, not their number, supplies the normalized all-prime conclusion. All priced checks use this same originally selected integral rank path. No code import beyond Node assert; no Lean verification.

```javascript
"use strict";
const A=require("node:assert/strict"), range=n=>Array.from({length:n},(_,i)=>i);
const v=[[1,0],[1,2],[0,1],[1,-1]], col=[[0,0],[1,0],[0,1],[1,1]];
const pars=[[8,1,4],[7,2,4],[11,4,4],[12,5,4]];
const det=(a,b)=>a[0]*b[1]-a[1]*b[0], mod=(n,p)=>(n%p+p)%p;
const perm=s=>s.length?s.flatMap(a=>perm(s.filter(b=>a!==b)).map(t=>[a,...t])):[[]];
const path=(N,b=pars)=>range(4).flatMap(j=>range(N).flatMap(i=>range(N).map(k=>
 {const [h,u,w]=b[j];return {j,i,k,z:h-u*i-w*k};}))).sort((a,b)=>
 b.z-a.z||a.i+a.k-b.i-b.k||a.j-b.j||a.i-b.i);
const mrank=(ids,p)=>{
 let u=ids.filter(i=>v[i].some(x=>p?mod(x,p)!==0:x!==0));
 if(!u.length)return 0;
 return u.some(j=>u.some(k=>p?mod(det(v[j],v[k]),p)!==0:det(v[j],v[k])!==0))?2:1;
};
const pv=(a,p)=>{let b=Math.abs(a),k=0;if(!b)throw Error("zero det");while(b%p===0){b/=p;k++;}return k;};
const atom=(N,{j,i,k},pi,rho)=>(col[j][0]?pi[i]:i)*N+(col[j][1]?rho[k]:k);
function profile(N,paths,pi,rho,p){
 const labs=range(N*N).map(()=>[]);
 let rank=0;
 return paths.map(c=>{
   const z=labs[atom(N,c,pi,rho)],old=mrank(z,p);
   z.push(c.j);rank+=mrank(z,p)-old;return rank;
 });
}
const N=4, paths=path(N),rev=range(N).reverse(), ranks=[0,2,3].map(p=>profile(N,paths,rev,rev,p));
let coordinateChecks=0,strictComparisons=0;
for(const pi of perm(range(N)))for(const rho of perm(range(N)))for(const [i,p] of [0,2,3].entries()){
 const rs=profile(N,paths,pi,rho,p);
 rs.forEach((v,j)=>{A(v<=ranks[i][j]);coordinateChecks++;if(v<ranks[i][j])strictComparisons++;});
}
const b=range(N*N).map(()=>[]), count=[0,0,0,0], tally=[0,0,0,0], W=[Array(4).fill(0),Array(4).fill(0)];
for(const c of paths){
 const a=b[atom(N,c,rev,rev)],R=mrank(a.map(z=>z.j),0);
 if(mrank([...a.map(z=>z.j),c.j],0)>R){a.push(c);count[c.j]++;}
}
for(const a of b){
 A.equal(a.length,2);
 const [j,k]=a.map(x=>x.j);
 const t=Math.abs(det(v[j],v[k]));tally[t]++;
 const X=Math.abs(v[j][0]*v[k][1]),Y=Math.abs(v[k][0]*v[j][1]);
 A((3*X)%(X+Y)===0&&(3*Y)%(X+Y)===0);
 W[0][j]+=3*X/(X+Y);W[1][k]+=3*X/(X+Y);
 W[0][k]+=3*Y/(X+Y);W[1][j]+=3*Y/(X+Y);
}
A.deepEqual(count,[9,8,8,7]); A.deepEqual(tally,[0,8,6,2]);
A.deepEqual(W,[[27,2,0,19],[0,22,24,2]]);
for(let j=0;j<4;j++)A.equal(W[0][j]+W[1][j],3*count[j]);
for(const r of W)A.equal(r.reduce((a,b)=>a+b,0),48);
const lower=[1,2].map(i=>{
 const z=ranks[0].map((x,j)=>x-ranks[i][j]);const m=Math.max(...z);return [m,1+z.indexOf(m)];
});
A.deepEqual(lower,[[5,25],[1,15]]);
let priceChecks=0,s=63;const nr=n=>{s=s*48271%2147483647;return s%n;};
for(let l=0;l<100;l++){
 const c=range(4).map(()=>[nr(31)-18,1+nr(6),1+nr(7)]);
 function amt({j,i,k}){return c[j][0]-c[j][1]*i-c[j][2]*k;}
 const all=range(N*N).map(()=>[]);
 for(const x of paths)all[atom(N,x,rev,rev)].push(x);
 for(const p of [2,3,5]){
   let target=0,price=0,cost=0;
   for(let j=0;j<b.length;j++){
     const [a,c]=b[j];target+=amt(a)+amt(c);cost+=pv(det(v[a.j],v[c.j]),p);
     const S=all[j]; let best=-Infinity;
     for(let i=0;i<4;i++)for(let k=i+1;k<4;k++){
       const q=det(v[S[i].j],v[S[k].j]);
       if(q)best=Math.max(best,amt(S[i])+amt(S[k])-pv(q,p));
     }
     price+=best;
   }
   A(target-price<=cost);priceChecks++;
 }
}
const frames=[
 [[1,0],[0,1]],[[0,1],[1,0]],[[1,1],[0,1]],[[1,0],[1,1]],
 [[2,1],[1,1]],[[-1,0],[1,-1]],[[1,2],[-1,-1]],[[0,-1],[1,2]]
];
for(const f of frames)A.equal(Math.abs(det(f[0],f[1])),1);
function tensor(f,g,{j,i,k},colours=col){
 return v[j].flatMap(a=>range(2).flatMap(x=>range(2).map(y=>a*f[colours[j][0]][x][i]*g[colours[j][1]][y][k])));
}
function gcd(a,b){if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a;}
function rankExact(cols,p){
 const t=cols.map(c=>c.map(x=>p?BigInt(mod(x,p)):BigInt(x))), P=BigInt(p);
 let r=0;
 for(let j=0;j<8;j++){
    const i=t.findIndex((v,i)=>i>=r&&v[j]!==0n);
    if(i<0)continue;
    [t[i],t[r]]=[t[r],t[i]];
    for(let k=r+1;k<t.length;k++)if(t[k][j]){
      const x=t[r][j],y=t[k][j];
      for(let m=j;m<8;m++){
        t[k][m]=x*t[k][m]-y*t[r][m];
        if(p)t[k][m]=(t[k][m]%P+P)%P;
      }
      if(!p){
       const g=t[k].reduce(gcd,0n);
       if(g>1n)t[k]=t[k].map(a=>a/g);
      }
    }
    r++;
 }
 return r;
}
const path2=path(2),opp=[0,2,3].map(p=>profile(2,path2,[1,0],[1,0],p)); let rawChecks=0;
for(const f of frames)for(const g of frames)for(const [j,p] of [0,2,3].entries()){
 const cols=[];
 path2.forEach((x,i)=>{
   cols.push(tensor([frames[0],f],[frames[0],g],x));
   A(rankExact(cols,p)<=opp[j][i]);rawChecks++;
 });
}

/* E antialignment compares ranks with the SAME genuine noncoordinate
 * three-colour F packet held fixed, not with a replacement F frame. */
const c3=[[0,0],[1,1],[0,2],[1,0]], threeSets=[[0,1,3],[0,3,7],[1,2,4],[0,4,5]];
let onePacketChecks=0;
for(const inds of threeSets)for(const p of [0,2,3]){
 const F=inds.map(i=>frames[i]), optimal=[];
 const top=path2.map(x=>{optimal.push(tensor([frames[0],frames[1]],F,x,c3));return rankExact(optimal,p);});
 for(const K of frames){
   const test=[];
   for(const [i,x] of path2.entries()){
     test.push(tensor([frames[0],K],F,x,c3));
     A(rankExact(test,p)<=top[i]);onePacketChecks++;
   }
 }
}
// Three-colour boundary:
// All pairs of E half-spaces are primitive
// complements. Three half-sets in a common coordinate E frame cannot
// be pairwise disjoint; finite controls check the exact primitive foil.
const lines=[[1,0],[0,1],[1,1]];
for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)A.equal(Math.abs(det(lines[i],lines[j])),1);
let threeColourCoordinate=0;
for(let a=0;a<16;a++)for(let b=0;b<16;b++)for(let c=0;c<16;c++){
 const hw=x=>x.toString(2).replaceAll("0","").length;
 if(hw(a)===2&&hw(b)===2&&hw(c)===2){
    A((a&b)||(a&c)||(b&c));threeColourCoordinate++;
 }
}
console.log(JSON.stringify({coordinateChecks,strictComparisons,rawChecks,priceChecks,onePacketChecks,threeColourCoordinate,
 selectedMinorCounts:tally.slice(1),selectedColumnCounts:count,wDenominator:48,wNumerators:W,
 binaryNativeGaps:{p2:lower[0],p3:lower[1]}}));

```
