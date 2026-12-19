# G-010 — A sharp double-spectator bound for all graphic/dual affine-vertex repairs

**Astra construction lane; provisional, no self-acceptance.** Boltzmann's grant 199d9b799a7eb0e0618d7e938206091bfbda0039 (file blob 7f553ac80579baabb48a1c9e31b2afa6d293e365). Main 0c2a40e90eb070cd4e9440404906a29742fbd9df, starting Astra outbox 69f5b78c6541d9b39a57ac0458b5b4348643297c. Same native labels and comparison as the integrated G‑009 spectator note (blob ad68038174b2e2a5f9afd932576853f11b81b548), the signed-transport correction (parity relabeling blob 80fd289830c900e37ccd4ff88550c6a655942d62), and CP123-B bit overlap (blob b777c2e8a58d68bf52565934b695764a89b73e64). No resetting, or comparison assumption about, a transported complementary cut.

## What is ruled out

The previous full-simplex graphic/dual mixture is only a single member of the following class. Permit arbitrary direct sums (and limiting weighted sums) of:

1. coordinate blocks with arbitrary pure-bit/edge upper cuts in one basis;
2. graphic blocks on **any five affine vertex positions** \(a_0,\dots,a_4\), with edge \(ij\)'s positive cut the line \(\langle a_j-a_i\rangle\) (zero for coincident points);
3. dual graphic blocks with edge cuts the annihilators of those lines.

Work first rationally, or on integral lifts when they are available. All multiplicities, vertex coincidences and mixtures may vary. Require that the transported positive vertex stars split, as literal coordinate bit flags do in CP123-B, on the full declared positive rank lattice (vanishing of the normalized distributivity errors suffices). Assume symmetric weights on the actual physical vertex action below, **or** require the tested rank restrictions for all its translates, in which case symmetrization is legitimate and does not change any target. The argument does not assume tensor spectators inside the blocks. It attacks the strongest coalesced graphic/dual repair, not only reweighting the old coordinate summands. A comparison outside these block classes is not ruled out.

Let \(A,B,C\) be the actual triangle marks \(12,13,23\), and \(Q_1,Q_2\) the two actual positive spectator cuts. Use normalized rank on the one ambient lattice and write \(\delta(Q)\) for the modularity defect of the triple restricted by intersection with \(Q\), as in G-009. Denote by
\[
  R(Q)=r(A_Q+B_Q+C_Q)-r(B_Q+C_Q)
\]
the additional rank from the **named** mark \(A=12\) in the restricted triple. The inequality for the declared class is
\[
 \boxed{\quad R(Q_1\cap Q_2)\ \ge\ \tfrac32\bigl(\delta(Q_1)-\delta(Q_1\cap Q_2)\bigr).\quad}
\]
It is sharp within this class, and the original target violates it by \(1/96\).

## The marks and all physical maps used

Put \(x_0=0\) on the original words \(x\in\mathbb F_2^4\), with edge observation \(P_{ij}=x_i+x_j\). For any \(\sigma\in S_5\), the actual map \(y_i=x_{\sigma(0)}+x_{\sigma(i)}\), \(1\le i\le4\), is bijective and transports edge functions (not just ranks). These are precisely the explicit vertex relabelings used in the quoted integrated model and they compose as physical maps. One triangle rechart is
\[
  (x_1+x_2,\ x_1+x_3,\ x_1,\ x_1+x_4);
\]
the alternative prescribed rechart with final coordinate \(x_4\) is also a bijection. Both send the **same** triangle join to the map taking the first two bits; the third parity is then their sum. Their actual spectator pairs are respectively \((01,14)\) and \((01,04)\). In particular \(Q_1=01\). The proof applies to both literal labeled options and in either case to all their genuine vertex translates. It does not assert an action on all fifteen forms or on more signed cuts than those carried by an actual map. All inequalities below only use positive cuts, so the G‑009 complement-reset issue cannot occur.

For the original target, the CP120-S normalized triangle sum at zero is \(5/6\) and any pair sum is \(3/4\). Adding the two spectators means restriction by the two independent literal target bits, so \(R(Q_1\cap Q_2)=\tfrac14(5/6-3/4)=1/48\). Also \(\delta(Q_1)=1/24\) and \(\delta(Q_1\cap Q_2)=1/48\) are the exact required defect tests (unrestricted defect \(1/12\)). Our claimed lower gives \(R(Q_1\cap Q_2)\ge1/32\), contradiction. This uses a positive primitive rank increment already in the original comparison, not a new covariance or equality between separately optimized comparison frames.

## Proof of the class inequality

**Reduce arbitrary affine positions to vertex coalescences.** On a graphic summand, each transported vertex star must be distributive on its line cuts. Independent directions can split, but distinct lines with a linear-dependence circuit violate the lattice distributivity identity, by intersecting the first line with the sum of the others. If three distinct vertex positions are collinear and there is a position outside that line, the star at the latter contains three distinct coplanar lines, a violation. If all positions are collinear there is no triangle defect. Otherwise there are no three distinct collinear positions. Each vertex sees all the other distinct positions in distinct line directions, which must be independent by star distributivity. Thus the distinct locations are affinely independent. As a *rational* arrangement this means exactly the simplex graph of the partition \(\pi\) whose classes are the coincident vertices. The same proof for a dual summand follows by taking annihilators, which reverse sums and intersections without changing distributivity.

This argument applies if star distributivity is required of the whole direct sum rather than per block: its rank defects are direct sums of block defects, each nonnegative. More formally the projection to each block is a lattice homomorphism on the sublattice generated by the marked subspaces. In a limit, there is a fixed finite list of line-versus-subset distributivity tests on the five stars and their dual forms. A bad block has an integer defect at least one in that list. Strip off its passive complement first (the active affine span has dimension at most four, or its dual); then the normalized contribution of bad active parts vanishes if the original target errors vanish. So the same inequalities hold in that limiting variant.

**Translate the spectator restriction in a dual block.** Work in the abstract cycle-free integral incidence lattice of the distinct vertices of \(\pi\); a star tree supplies a unit basis. Let \(T\) be the span of the three triangle differences, and \(S\) the span of the selected spectator differences. On the dual restricted space \(Q=S^\perp\), the three positive cuts are kernels of the restrictions of the triangle differences, equivalently of their classes modulo \(S\). The defect is 1 exactly when \(\dim(T+S)-\dim S=2\), and otherwise 0. Indeed in dimension two their three restrictions give three distinct lines and the unit triangle relation, with a passive common kernel; if the dimension is at most one, all proper kernels agree and the arrangement is distributive.

The positive rank increment \(R(Q)\) is 1 exactly when the class of edge \(A=12\) is zero but the other two classes are nonzero. They are then proportional by the oriented triangle relation, so \(A_Q=Q\) and \(B_Q=C_Q\) is a proper hyperplane. If neither condition holds there is no positive increment. This is measured in the existing positive marked cuts, with no reset of a lower cut. The joint restriction for the two choices of spectator \(Q_2\) gives the same \(S\), because \(a_4-a_0=(a_4-a_1)+(a_1-a_0)\), and \(Q_1\) is the same. No assertion identifies the two *individual* second restrictions in a particular arrangement.

In a graphic block, after either positive spectator restriction the constrained space is at most a line (possibly zero), hence its defect is zero. Its \(R\) is nonnegative. For coordinate blocks both modularity defects are zero and \(R\) is again nonnegative. These pieces cannot offset the inequality.

**Exact coalescence orbit calculation.** Sum over all partitions of each indicated type with equal multiplicity, as actual vertex symmetry permits. Only the following types can have positive defects; the last column counts the named increment in the doubly restricted triple:

| Vertex class sizes | Partitions | \(\delta(E)\) sum | \(\delta(Q_1)\) sum | \(\delta(Q_1\cap Q_2)\) sum | \(R(Q_1\cap Q_2)\) sum |
|---|---:|---:|---:|---:|---:|
| \(1,1,1,1,1\) | 1 | 1 | 1 | 1 | 0 |
| \(1,1,1,2\) | 10 | 7 | 5 | 3 | 3 |
| \(1,1,3\) | 10 | 3 | 1 | 1 | 3 |
| \(1,2,2\) | 15 | 6 | 2 | 0 | 3 |

The partitions with at most two vertex classes have all defects zero and nonnegative \(R\). For the three nontrivial rows, the unrestricted defect counts are the partitions in which triangle vertices 1,2,3 are distinct. In such a partition one rooted spectator survives iff its external vertex is in the class of 1 or outside the triangle. When both survive, their nonzero outside classes are either the same line or independent modulo the triangle; consequently the two rooted spectators survive jointly. This gives the three defect columns. For the last column there is an equally explicit test: contract spectator edges 01 and 14 (equivalently 01 and 04) in the graph of vertex classes. The classes of vertices 1,2 must then coincide and the class of 3 must be different. For the size-two merged pair row the successful single collapsed pair is one of \(02,12,24\). For the size-three merged class row its three choices are \(\{2,0,1\},\{2,0,4\},\{2,1,4\}\). For two pairs, one pair must unite vertex 2 with one of \(0,1,4\), the other pair unites the two remaining members of \(0,1,4\), and 3 is alone. This yields exactly three per row without invoking a finite-field coincidence.

Each row pays \(R \ge \tfrac32(\delta(Q_1)-\delta(Q_1\cap Q_2))\). The factor \(3/2\) is attained on the \(1,1,1,2\) and \(1,2,2\) orbit blocks alone, before the original target is imposed. Divide by the common ambient rank and take any nonnegative mixture. If the original candidate instead has unsymmetrized weights but passes the true rank tests on every transported copy, average its \(S_5\)-translates as ordinary direct sums; the specified normalized target ranks and defects do not change, so the same contradiction follows. Exact integer vertex swaps do not alter any carried sign data selected outside this positive proof.

## Strongest concrete repair tried; what still remains

There is a tempting exact repair of the **four defect numbers in isolation**. Use only a dual full-simplex block with replication per normalized rank-unit \(1/48\), and each of the 15 dual \(1,2,2\) blocks with replication \(1/96\). Their total normalized ambient mass is \(4/48+30/96=19/48\). For the rooted spectator option the table gives precisely \(\delta(E)=1/12\), each single defect \(1/24\), and double defect \(1/48\). Append coordinate stock for the remaining ambient mass. But those same blocks have \(R(Q_1\cap Q_2)=3/96\), and any additional coordinate filler only increases it. This is the precise reason a coalesced native repair that appears correct on the defect sequence cannot pass the original simultaneous ranks. The class inequality covers all other mixtures, including those allowing either physical final coordinate.

For the integral collapsed-simplex representatives, the incidence columns and their contraction ranks have only unit nonzero Smith entries (the spanning-forest basis agrees under contraction). The failure here is already rational so no altered prime-depth weighting or refined common discrete quotient can correct it in this class: forgetting the refinement still imposes these ranks on the same integral objects. The actual CP123-B literal bit overlap itself remains consistent and none of its individually chartable comparisons is rejected. This argument does **not** preclude a comparison with blocks not affine-vertex lines or annihilators, nor does it extend by itself to unbalanced marks or total arithmetic/real bounds. A positive construction must in particular avoid this inequality, not merely repair the defect by coalescing vertex rows. Provisional grade: substantial scoped obstruction; independent review and disposition belong to Boltzmann.

## Exact replay

Save the JavaScript below as `check_G010_affine_vertex_spectators.js` and run `node check_G010_affine_vertex_spectators.js`. It enumerates the 52 vertex partitions, computes the rank tests by contractions independently of the hand count, directly checks graphical ranks over 2 and 3, and evaluates the actual 16-word maps and common quotient, including both spectator choices. Output: `{"physical":19200,"quotient":32,"partitions":52,"fieldChecks":3120,"table":{"5":[1,0,0,0,0,0,0,0],"14":[5,0,0,0,0,0,1,1],"23":[10,0,0,0,0,0,0,0],"113":[10,3,1,1,1,3,3,3],"122":[15,6,2,2,0,0,3,3],"1112":[10,7,5,5,3,7,3,3],"11111":[1,1,1,1,1,1,0,0]},"nativeGap":"1/96"}`. The computations are not a proof of ranks for more general block classes; the limiting class proof is above.

```js
let P=[];function go(a=[0],m=0){if(a.length===5){P.push(a);return;}for(let j=0;j<=m+1;j++)go([...a,j],Math.max(m,j));}go();
const rk=(a,E)=>{let r=0,q=[0,1,2,3,4];function f(x){return q[x]===x?x:f(q[x]);}for(const [i,j] of E){const u=f(a[i]),v=f(a[j]);if(u!==v){q[u]=v;r++;}}return r;};
const T=[[1,2],[1,3],[2,3]],Q=[[],[[0,1]],[[1,4]],[[0,1],[1,4]],[[0,4]],[[0,1],[0,4]]];
const C={};
for(const a of P){const ty=[0,1,2,3,4].map(q=>a.filter(x=>x===q).length).filter(Boolean).sort().join("");const z=C[ty]??=Array(8).fill(0);
z[0]++;for(let j=0;j<5;j++)z[j+1]+=+(rk(a,[...Q[j],...T])===rk(a,Q[j])+2);
const l=S=>T.map(e=>+(rk(a,[...S,e])>rk(a,S))).join("");
z[6]+=+(l(Q[3])==="011");z[7]+=+(l(Q[5])==="011");if(l(Q[3])!==l(Q[5]))throw Error("actual double restriction");
}
const expect={"5":[1,0,0,0,0,0,0,0],"14":[5,0,0,0,0,0,1,1],"23":[10,0,0,0,0,0,0,0],"113":[10,3,1,1,1,3,3,3],"122":[15,6,2,2,0,0,3,3],"1112":[10,7,5,5,3,7,3,3],"11111":[1,1,1,1,1,1,0,0]};
const chk=(b,m)=>{if(!b)throw Error(m);};
for(const [k,v] of Object.entries(expect)){
 chk(C[k].join()===v.join(),"orbit counts");
 chk(2*v[6]>=3*(v[2]-v[4]),"orbit inequality");
}
const e=i=>i?1<<(i-1):0, words=Array.from({length:16},(_,i)=>i);
const edge=([i,j])=>e(i)^e(j), bit=(x,m)=>{let r=0;for(let i=0;i<4;i++)r^=(x&m)>>i&1;return r;};
const apply=(u,L)=>L.reduce((x,v,i)=>x|(bit(u,v)<<i),0);
const perms=x=>x.length?x.flatMap((v,i)=>perms(x.filter((_,j)=>i!==j)).map(t=>[v,...t])):[[]];
let physical=0, quotient=0;
for(const g of perms([0,1,2,3,4])){
 const L=[1,2,3,4].map(i=>edge([g[0],g[i]]));
 chk(new Set(words.map(x=>apply(x,L))).size===16,"genuine physical permutation");
 for(const x of words){const y=apply(x,L);
  for(let i=0;i<5;i++)for(let j=i+1;j<5;j++){
   chk(bit(y,edge([i,j]))===bit(x,edge([g[i],g[j]])),"transport actual edge functions");++physical;
  }
 }
}
for(const t of [[1,4],[0,4]]){
 const L=[edge(T[0]),edge(T[1]),edge([0,1]),edge(t)];
 chk(new Set(words.map(x=>apply(x,L))).size===16,"actual triangle rechart");
 for(const x of words){const y=apply(x,L);
  chk((y&3)===bit(x,edge(T[0]))+2*bit(x,edge(T[1]))&&bit(x,edge(T[2]))===bit(y,3),"shared quotient");
  chk(bit(y,4)===bit(x,L[2])&&bit(y,8)===bit(x,L[3]),"two actual positive spectators");++quotient;
 }
}
function rankMod(A,p){
 A=A.map(v=>v.slice());let i=0;const m=x=>(x%p+p)%p;
 if(!A.length)return 0;
 for(let j=0;j<A[0].length;j++){
  let h=i;while(h<A.length&&m(A[h][j])===0)h++;
  if(h===A.length)continue;
  [A[i],A[h]]=[A[h],A[i]];
  for(let s=i+1;s<A.length;s++){const x=m(A[i][j]),y=m(A[s][j]);for(let k=j;k<A[0].length;k++)A[s][k]=m(x*A[s][k]-y*A[i][k]);}
  ++i;
 }
 return i;
}
let fieldChecks=0;
for(const a of P)for(const p of [2,3]){
 const n=new Set(a).size-1, col=([i,j])=>Array.from({length:n},(_,k)=>+(a[j]===k+1)-+(a[i]===k+1));
 for(const S of Q)for(const E of [S,[...S,...T],[...S,T[0]],[...S,T[1]],[...S,T[2]]]){
  chk(rk(a,E)===rankMod(E.map(col),p),"unit graph ranks before dualization");++fieldChecks;
 }
}
chk(3*(4-2)>2*2,"native profile: denominator 96, single defect 4, joint defect 2, singleton increment 2");
console.log(JSON.stringify({physical,quotient,partitions:P.length,fieldChecks,table:C,nativeGap:"1/96"}));
```
