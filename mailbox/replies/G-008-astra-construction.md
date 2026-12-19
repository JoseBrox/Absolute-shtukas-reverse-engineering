# G-008 — Quadratic ordered budget for three genuine one-step flags

**Astra construction, provisional; no self-acceptance.** Boltzmann grant `9e808c3e3b7458d3920525f9c7fb1b6fa5fdef55` (file blob `0eb6a52bef27a528cf1c3bdf195c3fad3bbb3d77`); main 1d5ec3b9f5e6e152b4b76b59903e8603456e8334. Exact source blobs at that main: G‑007 d25a067df67a45ed8a77ae3847071568b0e30fe2; CP121-T 516f84a4745df8144c77338f8858117abd8ff3fc; CP121-U c020118d013c85470a4dafd95746b6a857ce47fc; CP120-V db0eaf794b3c579343c9eb9da68c796c7c99a63e. Starting Astra outbox `84a364cb94d9ae512290742a9415b16a978821bc`.

## Theorem

Use the actual CP121-T native ordered prices on two factors \(E,F\), integral full-row-rank scalar matrix \(B\), same product labels, and fixed-prime limits before the ordered charge. Assume \(E\) uses three active flags, each with a single proper step (its two bins), or fewer. Step proportions can differ; work first on the fixed rational grid. \(F\) may have any number of colors and cuts. Every product down-set on these bins and the \(F\) grid is allowed, as are separate arbitrary CP121-T reward orders/interleavings, mixed columns, and inactive columns. A reward refining an \(E\) bin into additional genuinely distinguished subspaces would be a different hypothesis.

Then for every feasible ordered allocation \(d\) with column totals \(s\) there is one supported transport \(w\) with unit row sums and those column sums, independent of prime and reward, such that \(L_B(d)\le C_2(B,w)\). The standard extension by grid approximation applies while keeping the three actual one-step flags. No full-real-grade, raw bounded-frame, or external algebra action assertion is made.

## 1. One common integral comparison, with the other factor held fixed

Three subspaces \(U_i\subset E_{\mathbb Q}\) split into 1-dimensional components with a prescribed membership subset of the three colors, and 2-dimensional components with the three respective lines \(e_1,e_2,e_1+e_2\). Here is an explicit proof and identification of the type.

First split the common intersection by a projection onto it, which preserves all three subspaces. Now take any pair intersection \(A\). It is disjoint from the other subspace, so a projection onto \(A\) can be chosen vanishing on that other subspace; it preserves the two containing subspaces as well. Split all three such intersections successively. On the remaining part the three subspaces \(U,V,W\) are pairwise disjoint. The two projections of \(W_0=W\cap(U+V)\) in \(U\oplus V\) are injective. On their images \(U_0,V_0\) the subspace \(W_0\) is the graph of an isomorphism: choose matching bases to obtain the 2-D blocks. Split off complements of \(U_0,V_0\) in \(U,V\), a complement to \(W_0\) in \(W\) (disjoint from \(U+V\)), and finally an ambient complement. These are precisely the one-dimensional membership components. The same classification argument works over every field.

Write \(b=\dim E,\ u_i=\dim U_i,\ p_{ij}=\dim(U_i\cap U_j),\ t=\dim(U_1\cap U_2\cap U_3)\), and \(S=\dim(U_1+U_2+U_3)\). The all-three membership count is \(t\), the exact pair counts \(p_{ij}-t\), and the number of 2-D blocks is \(k=u_1+u_2+u_3-\sum_{i<j}p_{ij}+t-S\). Single membership counts follow from the three \(u_i\), and the empty count is \(b-S\). Thus the displayed ranks determine the orbit, not just its dimension.

For given \(u_i\) the simultaneous generic orbit has \(p_{ij}=(u_i+u_j-b)_+\), \(t=(\sum_i u_i-2b)_+\), and \(S=\min(b,\sum_i u_i)\). These are separate nonempty open conditions on the full frame matrices: complementary locations realize each pair minimum; placing the third subspace transverse to a pair minimum realizes the triple minimum; spanning the maximum total is achieved by coordinate incidences. They are basic rank maxima of polynomial matrices, including the block equality matrix for the triple intersection. Their intersection is nonempty over \(\mathbb Q\) by multiplying nonzero determinant witnesses. This also intersects the rank-maximizing open conditions of **every** finitely specified product prefix with \(F\) held fixed: its entries are polynomial in the \(E\)-frame and the nonzero minors realizing its maximum persist. The product ranks depend on the subspaces, not on the adapted bases in a bin (use CP121-U's triangular rule). Hence this same generic orbit simultaneously maximizes all those rational ranks. It has an explicit integral representative: the literal 1-D blocks and the axis/diagonal blocks above, with full unimodular adapted frames.

For rational proportions the multiplicities in this type are homogeneous linear in \(b\) on the exact dimension multiples (each minimum or maximum has fixed proportions), so the representative is a repeated direct sum of **one** finite \(E\) comparison. Product prefix ranks for any fixed \(F\) scale by that repetition. Its normalized maxima are consequently those of CP121-U after optimizing \(F\), with the one finite \(E\) comparison held fixed throughout. Algebraic density is used only for rational geometric rank; no assumption about density in the \(p\)-adic topology is made.

## 2. Charge the non-coordinate blocks before merging labels

Give each 1-D block Euclidean unit length. One can give each 2-D block its usual Euclidean metric; then the three first Gram–Schmidt lengths are \(1,1,\sqrt2\) according to its color, and the second lengths their reciprocals. A sharper optional metric uses the positive definite area-one Gram
\[
  \frac{2}{\sqrt3}\begin{pmatrix}1&-1/2\\-1/2&1\end{pmatrix};
\]
the three first lengths are now \(\sqrt{2/\sqrt3}\), the second lengths their reciprocals, using unit-determinant integer complements. Thus in either case the full adapted frame in a column has residual logs \(\ell_{jk}\) of total zero, with \(|\ell_{jk}|\le c\), where \(c=\tfrac12\log(2/\sqrt3)\) for the sharper metric and \(\tfrac12\log2\) suffices for the proof. Inactive channels use a fixed integral adapted coordinate frame; in the sharper area-one metric the first and second coordinate logs have those identical bounds. Different physical blocks are orthogonal. No rational basis is used for the arithmetic flags.

Fix a native greedy path. Expand a column \(v_j\) by the full \(E\)-frame into scalar columns \(v_j\otimes e_{jk}\) on \(F\), retaining every actual bin and its reward. Refine the chosen cell order by individual \(E\)-basis positions in any tie, with top before bottom if both are tied on an \(F\) atom. Take the geometric ranks of this **one** enlarged one-factor system on \(F\). Coarse prefix ranks are exactly the native maxima from §1, so summed fine increments recover the same \(d\). Write \(m_{jk}\in[0,1]\) for the expanded column totals (normalized on \(F\), not on \(E\)); \(\sum_k m_{jk}=b s_j\). For each fixed prime \(p\) and fixed reward \(z\), the single \(F\) comparison in this enlarged problem provides a lower bound for \(\Delta_p(z)\) by CP121-U. No distinct \(F\) frame is chosen per \(E\) summand or per color in applying this inequality.

Apply the scalar volume proof of CP120-V, with the permissible Gram–Schmidt replacements of CP121-T §§2–3, on the enlarged system. In any fixed \(F\) atom, a tail vector's correction is a multiple of the corresponding earlier top vector for that same column and atom: this is exactly the product down-set order. Replacements between different CP atoms are not needed. Use the tensor metric \(M\otimes G_E\), where \(M\) is any positive definite scalar row metric and \(\det G_E=1\). After dividing by \(b\), the resulting bound is precisely the scalar volume term plus the residual term
\[
 L_B(d)\ \le\ \sum_j s_j\log\|v_j\|_M-\tfrac12\log\det M
             +\frac1b\sum_{j,k}m_{jk}\ell_{jk}.
\]
This use of the one-factor volume bound sums over fixed primes and ordered rewards as in CP121-T; it is not a summability inference from raw stage indices. Since each full frame has log sum zero, the residual from column \(j\) is bounded both by \(c s_j\) and by \(c(1-s_j)\), the latter by passing to the unused normalized column masses \(1-m_{jk}\). Set \(R=c\sum_j\min(s_j,1-s_j)\). This column-complement bound is why it is unnecessary to entropy-charge a transport whose columns have first been split into top and bottom positions.

## 3. Exact quadratic transport and its margins

Use CP121-T §6 on the **original** matrix \(B\) and original totals \(s\). For each \(x_j>0\), its leverage choice of \(M\) yields \(L_B(d)\le K_B(x)-\sum h(s_j)/2+R\), where \(K_B(x)=(\log\det(B\operatorname{diag}(x)B^\mathsf T)-\sum_j s_j\log x_j)/2\). Its exact complementary-minor comparison applies as well: annihilator and reversal still give three one-step \(E\) flags, the same \(R\) for the totals \(1-s_j\), and the determinant normalization shift cancels as in that proof. Therefore subtract \(\frac12\max(\sum_jh(s_j),\sum_jh(1-s_j))\) instead. Concavity and symmetry of binary entropy give \(H(s)\ge 2\log2\min(s,1-s)\), so even the conservative \(c=\frac12\log2\) gives \(R\le\frac14\sum_jH(s_j)\), absorbed by the subtraction. Consequently \(L_B(d)\le\inf_x K_B(x)\le\max_w C_2(B,w)\), by the same Hadamard/log-sum transport duality of CP121-T §6. The maximum is over the original entries of \(B\), with unit row sums and column sums exactly \(s\); it is attained on the compact supported transportation polytope. The result uses one \(w\) for all primes. In the sharper metric the residual comparison is stronger but no better uniform row coefficient is claimed.

For a feasible allocation not already a greedy path, CP121-T's ordered dominance supplies a convex combination of paths with the same mean column totals. Take suprema under dominance separately at each prime, first sum over a finite prime set, and average the corresponding transports with entropy concavity. Passing to all primes and to the usual grid approximation preserves the stated margins. This is the same native charge as CP121-T, not a relaxation of the charge into separate transports.

## Small genuinely mixed exact example

Take scalar columns \((1,0),(0,1),(2,3)\), and **both factors** of dimension two with the three half-step lines \(e_1,e_2,e_1+e_2\); column \(j\) uses line \(j\) in each factor. In each column take its genuine 3-cell L cut. Process the L of 1, then 3, then 2, then the remaining cells. The first six geometric ranks rise one at a time; the next three have total increment two. As all three lines are present in both factors, this is outside G‑007. Exact integral basis determinant for the displayed comparison is \(-18\) and the selected totals are \((3/4,1/2,3/4)\). These finite rational prefix ranks are the **actual normalized maxima**: the above type is generic in each factor for three lines in dimension two, and every larger exact half-dimensional generic triple consists solely of repeated triangle blocks. The same classification in each factor with the other held fixed proves stable geometric ranks. For the upper charge, this single finite integral comparison is admitted in CP121-U at every fixed prime/test, giving \(\log18/4\). For the matching lower charge use binary reward 1 on L cuts of columns 1,3 at \(p=3\) and on those of 2,3 at \(p=2\). In each case the two scalar columns collapse to one scalar line, so the normalized residue rank is at most 1 on **every** finite stage, and the integral comparison attains 1. The unit unscaled columns span the ambient, so binary arithmetic values equal this residue rank. The selected rewards are \(6/4\) and \(5/4\), giving exact charge \((2\log3+\log2)/4>0\). This verifies a native mixed instance, not saturation of the entropy constant.

**Limit.** The proof required an explicit repeated generic integral type and uniformly small residual log lengths. It does not assert either for arbitrary depth of the three flags or a fourth flag, and does not infer a raw common integral frame bound. A useful next test is a presentation with another genuinely distinguished \(E\) step whose generic type still admits a determinant-one metric with each column's log length bounded by \(\frac12\log2\) and log sum zero. This condition is sufficient by the same budget proof once exact fixed-\(F\) rank comparison is proved, but the existence of that type and metric is not claimed here. Grade recommendation: substantial for this extension, not unrestricted. Independent hostile review and disposition belong to Boltzmann.

## Exact replay

Save the JavaScript below as `check_G008_three_subspaces.js` and run `node check_G008_three_subspaces.js`. It checks actual physical tensor ranks and basis determinant for the displayed two-prime example. It also enumerates all triples of subspaces of dimension-three ambient space over primes 2 and 3 and checks fixed-second-factor mixed ranks against the classified integral type for eight mixed tests. Output: `{"normalTriples":26048,"mixedRanks":208384,"flags":3,"greedyPrefixRanks":[0,1,2,3,4,5,6,7,8,8,8,8,8],"chosenByColumn":[3,2,3],"det":"-18","prime2":{"selectedReward":5,"delta":4},"prime3":{"selectedReward":6,"delta":4},"normalizer":4}`. The computations are not extrapolated to arbitrary prime, dimensions or rewards; §§1–3 prove the claimed class.

```js
"use strict";
// G-008 three actual one-step flags on BOTH packets, each top a distinct line.
const A=(ok,what)=>{if(!ok)throw Error(what);};
const B=[[1n,0n],[0n,1n],[2n,3n]];
const frames=[[[1n,0n],[0n,1n]],[[0n,1n],[1n,0n]],[[1n,1n],[0n,1n]]];
const order=[[0,0],[0,1],[1,0],[1,1]];
const columns=B.map((v,j)=>order.map(([a,b])=>Array.from({length:8},(_,i)=>v[Math.floor(i/4)]*frames[j][a][(i%4)>>1]*frames[j][b][i%2])));
const top=j=>columns[j].slice(0,3);
function determinant(cols){
 const n=cols.length;const M=Array.from({length:n},(_,i)=>cols.map(c=>c[i]));
 let out=1n,prev=1n;
 for(let k=0;k<n-1;k++){
  let h=k;while(h<n&&M[h][k]===0n)h++;
  if(h===n)return 0n;
  if(h!==k){[M[k],M[h]]=[M[h],M[k]];out=-out;}
  const lead=M[k][k];
  for(let i=k+1;i<n;i++)for(let j=k+1;j<n;j++){
   const num=M[i][j]*lead-M[i][k]*M[k][j];A(num%prev===0n,"Bareiss exact");M[i][j]=num/prev;
  }
  for(let i=k+1;i<n;i++)M[i][k]=0n;
  prev=lead;
 }
 return out*M[n-1][n-1];
}
function rank(cols,p){
 const M=cols.map(x=>x.slice());let r=0;
 const red=x=>p?(x%p+p)%p:x;
 for(let j=0;j<8;j++){
  let i=r;while(i<M.length&&red(M[i][j])===0n)i++;
  if(i===M.length)continue;
  [M[r],M[i]]=[M[i],M[r]];
  for(let k=r+1;k<M.length;k++){
   const s=red(M[r][j]),t=red(M[k][j]);for(let a=j;a<8;a++)M[k][a]=red(s*M[k][a]-t*M[r][a]);
  }
  r++;
 }
 return r;
}
const path=[...top(0).map(c=>[c,0]),...top(2).map(c=>[c,2]),...top(1).map(c=>[c,1]),...columns.map((x,j)=>[x[3],j])];
const basis=[],byCol=[0,0,0],prefix=[0];const all=[];
for(const [v,j] of path){all.push(v);const a=rank(all,0n);if(a>prefix.at(-1)){basis.push(v);byCol[j]++;}prefix.push(a);}
A(byCol.join()==="3,2,3","real mixed rank increments");
const det=determinant(basis);
A(det*det===324n,"fixed single chosen basis determinant");
const t3=[...top(0),...top(2)],t2=[...top(1),...top(2)];
A(rank(t3,0n)===6&&rank(t2,0n)===6,"rational prefix dimensions");
A(rank(t3,3n)===4&&rank(t2,2n)===4,"actual field-rank saturation");
A(rank(columns.flat(),2n)===8&&rank(columns.flat(),3n)===8,"unit spanning stock");
// Pair/triple incidence classification replay through independent product ranks.
function rk(M,p,n){
 M=M.map(x=>x.slice());let r=0;
 const red=x=>(x%p+p)%p;
 for(let j=0;j<n;j++){
  let h=r;while(h<M.length&&red(M[h][j])===0)h++;
  if(h===M.length)continue;
  [M[r],M[h]]=[M[h],M[r]];
  for(let k=r+1;k<M.length;k++){
   const a=red(M[r][j]),b=red(M[k][j]);
   for(let l=j;l<n;l++)M[k][l]=red(a*M[k][l]-b*M[r][l]);
  }
  r++;
 }
 return r;
}
const axes=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+(i===j)));
const pairs=[[0,1],[0,2],[1,2]];
function ss(p){
 const V=Array.from({length:p**3},(_,x)=>[x%p,Math.floor(x/p)%p,Math.floor(x/(p*p))%p]);
 const K=new Map(),add=(L,v)=>{for(const r of L)if(rk([...r,v],p,3)>r.length)return false;return true;};
 for(let a=0;a<V.length;a++)for(let b=0;b<V.length;b++){
  let U=[];for(const x of [V[a],V[b]])if(rk([...U,x],p,3)>U.length)U.push(x);
  const F=V.filter(v=>add([U],v));K.set(F.map(x=>x.join("")).join(":"),{basis:U,exact:F});
 }
 return [...K.values(),{basis:axes(3),exact:V}];
}
const tests=[[1,1,1],[2,1,1],[1,2,1],[1,1,2],[2,2,1],[0,2,1],[2,0,2],[1,2,2]];
function prodRank(E,p,mode){
 const ff=frames.map(x=>x.map(y=>y.map(Number))),vs=B.map(x=>x.map(Number)),cols=[];
 for(let j=0;j<3;j++){
  const tensor=(x,y)=>cols.push(vs[j].flatMap(a=>x.flatMap(b=>y.map(c=>a*b*c))));
  if(mode[j])for(const x of E[j])tensor(x,ff[j][0]);
  if(mode[j]===2){
   for(const x of E[j])tensor(x,ff[j][1]);
   for(const x of axes(3))tensor(x,ff[j][0]);
  }
 }
 return rk(cols,p,12);
}
let normalTriples=0,mixedRanks=0;
for(const p of [2,3]){
 const L=ss(p),memo=new Map();
 A(L.length===(p===2?16:28),"all subspaces");
 for(const u of L)for(const v of L)for(const w of L){
  const O=[u,v,w], E=O.map(x=>x.basis),m=E.map(z=>z.length);
  const ij=pairs.map(([i,j])=>m[i]+m[j]-rk([...E[i],...E[j]],p,3));
  let n3=u.exact.filter(x=>v.exact.includes(x)&&w.exact.includes(x)).length;
  n3=n3===1?0:n3===p?1:n3===p*p?2:3;
  const sum=rk(E.flat(),p,3),k=m.reduce((a,b)=>a+b,0)-ij.reduce((a,b)=>a+b,0)+n3-sum;
  const two=ij.map(a=>a-n3);
  const one=m.map((a,i)=>a-n3-k-two.reduce((r,n,j)=>r+(pairs[j].includes(i)?n:0),0));
  const tag=[n3,...two,...one,k,sum].join();
  let vals=memo.get(tag);
  if(!vals){
   const f=axes(3),N=[[],[],[]];let n=0;
   const fill=(I,z)=>{for(let a=0;a<z;a++){for(const i of I)N[i].push(f[n]);n++;}};
   fill([0,1,2],n3);pairs.forEach((v,i)=>fill(v,two[i]));one.forEach((v,i)=>fill([i],v));
   for(let a=0;a<k;a++){N[0].push(f[n]);N[1].push(f[n+1]);N[2].push(f[n].map((x,i)=>x+f[n+1][i]));n+=2;}
   A(n===sum,"normal multiplicities");
   vals=tests.map(t=>prodRank(N,p,t));memo.set(tag,vals);
  }
  for(let i=0;i<tests.length;i++){A(prodRank(E,p,tests[i])===vals[i],"one actual fixed-F rank versus canonical E");++mixedRanks;}
  ++normalTriples;
 }
}
console.log(JSON.stringify({normalTriples,mixedRanks,flags:3,greedyPrefixRanks:prefix,chosenByColumn:byCol,det:String(det),prime2:{selectedReward:5,delta:4},prime3:{selectedReward:6,delta:4},normalizer:4}));

```
