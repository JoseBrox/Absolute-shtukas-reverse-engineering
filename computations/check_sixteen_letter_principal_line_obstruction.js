// Node.js exact retained-triangle closure and affine sign feasibility. No random choices.
function k6BinarySignedClosure(){
const c=(A,k)=>k===0?[[]]:A.flatMap((x,i)=>c(A.slice(i+1),k-1).map(z=>[x,...z]));
const L=Array.from({length:15},(_,j)=>j+1);
const T=c(L,3).filter(([a,b,c])=>(a^b^c)===0),I=new Map(T.map((t,i)=>[t.join(','),i]));
const masks=T.map(t=>t.reduce((s,j)=>s|(1<<(j-1)),0)),C=c(T.map((_,j)=>j),2).filter(([i,j])=>!(masks[i]&masks[j])),maskC=C.map(([i,j])=>masks[i]^masks[j]);
const gs=[];
for(const a of L)for(const b of L)if(a!==b){const D=[0,a,b,a^b];for(const c of L)if(!D.includes(c))for(const d of L)if(!D.includes(d)&&!D.includes(d^c)){
 const axes=[a,b,c,d],perm=L.map(k=>axes.reduce((u,x,i)=>u^((k&(1<<i))?x:0),0));
 gs.push(T.map(t=>1n<<BigInt(I.get(t.map(v=>perm[v-1]).sort((a,b)=>a-b).join(',')))));
}}
if(T.length!==35||C.length!==280||gs.length!==20160)throw Error('geometry inventory');
const l0=x=>31-Math.clz32(x&(-x)),pop=x=>{let s=0;for(;x;x&=x-1)s++;return s;};
const has=(B,x)=>{while(x){const k=l0(x);if(!B[k])return false;x^=B[k];}return true;};
function put(B,x){while(x){const k=l0(x);if(!B[k]){B[k]=x;return true;}x^=B[k];}return false;}
function close(seed){
 const B=[];for(const j of seed)put(B,masks[j]);
 let ch=true;
 while(ch){ch=false;for(let i=0;i<C.length;i++)if(has(B,maskC[i])&&put(B,masks[C[i][0]]))ch=true;}
 return T.map((_,j)=>j).filter(j=>has(B,masks[j]));
}
const hIndex=Array.from({length:15},()=>Array(15).fill(-1));let u=0;
for(let k=0;k<15;k++)for(let j=0;j<15;j++)if(pop((k+1)&(j+1))%2)hIndex[k][j]=u++;
if(u!==120)throw Error('incidence signs');
const rhs=1n<<BigInt(u+2*T.length);
const eqs=T.map((t,i)=>hIndex.map(H=>{
 const out=t.map((l,j)=>H[l-1]>=0?j:-1).filter(j=>j>=0);if(!out.length)return 0n;
 let row=rhs;for(const j of out){row^=1n<<BigInt(H[t[j]-1]);if(j)row^=1n<<BigInt(u+2*i+j-1);}return row;
}).filter(x=>x));
function signs(S){
 const B=new Map();for(const i of S)for(let v of eqs[i]){
  while(v){const l=v&(-v);if(l===rhs)return false;if(!B.has(l)){B.set(l,v);break;}v^=B.get(l);}
 }return true;
}
const visited=new Set(), reps=[],pruned=[],keys=T.map((_,i)=>1n<<BigInt(i));let mx=0,steps=0;
function visit(S){
 const m=S.reduce((s,i)=>s|keys[i],0n);if(visited.has(m))return;
 for(const p of gs)visited.add(S.reduce((s,i)=>s|p[i],0n));
 if(!signs(S)){pruned.push(S);return;}
 reps.push(S);mx=Math.max(mx,S.length);
 for(let i=0;i<T.length;i++)if(!(m&keys[i])){steps++;visit(close(S.concat(i)));}
}
visit([]);
const counts={};for(const S of reps)counts[S.length]=(counts[S.length]??0)+1;
return {T,C,max:mx,steps,seen:visited.size,counts,reps,pruned:pruned.length};
}
const O=k6BinarySignedClosure();
const expected={"0":1,"1":1,"2":2,"3":5,"4":12,"5":15,"6":14,"7":9,"8":5,"10":1};
if(O.max!==10||O.steps!==1935||O.seen!==152766||O.pruned!==24||JSON.stringify(O.counts)!==JSON.stringify(expected))throw Error('orbit inventory');
const best=O.reps.filter(S=>S.length===O.max).map(S=>S.map(i=>O.T[i]));
if(best.length!==1||best[0].some(t=>t.some(x=>x.toString(2).replaceAll('0','').length>2)))throw Error('maximal orbit not K5 graph');
console.log(JSON.stringify({triangles:O.T.length,complementaryPairs:O.C.length,max:O.max,steps:O.steps,coveredMasks:O.seen,feasibleByTriangleCount:O.counts,signPrunedOrbits:O.pruned,best}));

const maxB={};for(const S of O.reps){const Q=new Set(S), b=O.C.filter(([i,j])=>Q.has(i)&&Q.has(j)).length; if(8*b>19*S.length)throw Error("graded ratio");maxB[S.length]=Math.max(maxB[S.length]??0,b);} if(maxB[8]!==19)throw Error("sharp certificate"); console.log(JSON.stringify({maxB}));
