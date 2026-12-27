const assert=(x,m)=>{if(!x)throw Error(m)};
const comb=(n,k)=>{if(k<0||k>n)return 0;let x=1;for(let i=1;i<=k;i++)x=x*(n-i+1)/i;return Math.round(x)};
const vp=(x,p,h)=>{if(x===0n)return h;let t=0;while(t<h&&x%p===0n){x/=p;t++}return t;};
const inv=(x,q)=>{let r=q,s=x,t=0n,u=1n;while(s){let k=r/s;[r,s]=[s,r-k*s];[t,u]=[u,t-k*u]}assert(r===1n,"not a unit");return (t%q+q)%q;};
const mod=(a,q)=>(a%q+q)%q;
const length=(rows,p,h)=>{
 if(!rows.length||!rows[0].length)return 0;
 const Q=p**BigInt(h),M=rows.map(row=>row.map(x=>mod(x,Q)));let out=0;
 for(let k=0;k<Math.min(M.length,M[0].length);k++){
  let b=h,ri=-1,ci=-1;
  for(let i=k;i<M.length&&b>0;i++)for(let j=k;j<M[0].length&&b>0;j++){let v=vp(M[i][j],p,b);if(v<b){b=v;ri=i;ci=j}}
  if(b===h)break;
  [M[ri],M[k]]=[M[k],M[ri]];
  if(ci!==k) for(let row of M)[row[k],row[ci]]=[row[ci],row[k]];
  const D=p**BigInt(b),Z=Q/D,w=inv(M[k][k]/D,Z);
  for(let i=k+1;i<M.length;i++) if(M[i][k]) {
   const c=mod((M[i][k]/D)*w,Z);
   M[i][k]=0n;
   for(let j=k+1;j<M[0].length;j++)M[i][j]=mod(M[i][j]-c*M[k][j],Q);
  }
  out+=h-b;
 }
 return out;
};


const Z=()=>Array(16).fill(0n), O=()=>Array(16).fill(1n);
const plus=(...vs)=>vs[0].map((_,i)=>vs.reduce((s,v)=>s+v[i],0n));
const sc=(k,v)=>v.map(x=>BigInt(k)*x);
const same=(a,b)=>a.length===b.length&&a.every((x,i)=>x===b[i]);
const raise=(v,k)=>{
 const o=Z();for(let i=0;i<16;i++)if(!(i&k))o[i|k]+=v[i];return o;
};
function faceOp(v,a,b,c){
 const o=plus(raise(v,a),raise(v,b),raise(v,a|b));
 for(const outer of [0,c]){
  let s=0n,k=[0,a,b,a|b], weights=[4n,-3n,-3n,2n];
  k.forEach((v0,i)=>s+=weights[i]*(v[outer|v0]+v[outer|v0|8]));
  o[outer|a|b]+=s;o[outer|a|b|8]-=s;
 }
 return o;
}
const E=v=>Array.from({length:8},(_,i)=>(v[i]+v[i|8])/2n);
const mon=(m,r=false)=>Array.from({length:16},(_,i)=>BigInt((i&m)===m)*(r&&(i&8)?-1n:1n));
const odd=(v,m)=>(v[m]-v[m|8])/2n;
const terminalL=v=>v[2]-v[3]-v[6]+(v[5]+v[7])/2n; // only applied after Möbius expansion over Z_(3)
function mob(n,v){
 let a=[...v];
 for(let k=0;k<n;k++)for(let i=0;i<a.length;i++)if(i&(1<<k))a[i]-=a[i^(1<<k)];return a;
}
function branch(a,b,c){
 const top=v=>faceOp(v,a,b,c), sing=v=>raise(v,c);
 const out=[O()];
 for(let i=1;i<8;i++){const u=out.at(-1),v=sing(u);out.push(plus(top(u),v,top(v)));}
 const middle=[];
 for(let e=0;e<2;e++)for(let i=0;i<4;i++){let b=e?sing(O()):O();for(let k=0;k<i;k++)b=top(b);middle.push(b);}
 return {out,middle};
}
const L=branch(1,2,4),R=branch(2,4,1),p=3n,H=[0,1,2,4],x7=mon(7),r7=mon(7,true);
for(let j of H)assert(same(L.out[j],R.out[j]),"wrong ordinary shared column");
assert(same(L.out[3],plus(sc(6,x7),sc(8,mon(3,true)),sc(24,r7))),"left middle mismatch");
assert(same(R.out[3],plus(sc(6,x7),sc(8,mon(6,true)),sc(24,r7))),"right middle mismatch");
assert(same(L.out[4],sc(32,r7)),"ordinary column");
for(let j=0;j<8;j++){
 assert(same(E(L.out[j]),E(R.out[j])),"fixed terminal mismatch");
 if(j>=5)assert(same(L.out[j],Z())&&same(R.out[j],Z()),"wrong old kernel");
}
const A=L.out.slice(0,5),B=R.out.slice(0,5),depths=[];
const rho=(v,pair)=>{
 const a=mob(3,Array.from({length:8},(_,m)=>odd(v,m)));
 assert((a[7]-3n*a[pair])%32n===0n,"nonintegral test ordinary read");
 return (a[7]-3n*a[pair])/32n;
};
assert(same(L.middle[6],sc(2,x7))&&same(R.middle[6],sc(2,x7)),"a²b common physical witness not literal");
for(let j of [0,1,2,3,4])assert(rho(A[j],3)===BigInt(j===4)&&rho(B[j],6)===BigInt(j===4),"named ordinary read mismatch");
for(let h=1;h<=8;h++){
 const k=p**BigInt(h-1),Q=k*p;
 const fl=[sc(k,A[3]),A[4]],fr=[sc(k,B[3]),B[4]];
 const ai=length(A,p,h),bi=length(B,p,h),ab=length([...A,...B],p,h);
 const ma=length(L.middle,p,h),mb=length(R.middle,p,h),mt=length([...L.middle,...R.middle],p,h);
 const xf=length(fl,p,h)+length(fr,p,h)-length([...fl,...fr],p,h);
 assert(ai===5*h&&bi===5*h&&ab===6*h&&ai+bi-ab===4*h,"incorrect true image intersection");
 assert(ma===8*h&&mb===8*h&&mt===11*h,"incorrect whole middle control");
 assert(xf===h&&length(H.map(i=>A[i]),p,h)===4*h,"incorrect ordinary intersection");
 const l=fl[0],r=fr[0];
 assert(same(E(l),E(r))&&E(l).every(x=>x%Q===0n),"not a divided equal endpoint");
 assert(odd(l,3)===8n*k&&odd(r,3)===0n&&odd(l,6)===0n&&odd(r,6)===8n*k,"named one-layer read");
 assert(terminalL(mob(3,E(l).map(x=>x/Q)))===1n,"incorrect divided read");
 const fullCommon=sc(Q,L.middle[6]);
 assert(same(fullCommon,sc(Q,R.middle[6])) && rho(fullCommon,3)===0n && rho(fullCommon,6)===0n,"full middle held control");
 assert(terminalL(mob(3,E(fullCommon).map(x=>x/Q)))===1n,"common ambient divided read");
 for(let q=0;q<=h+3;q++){
  const depth=BigInt(Math.max(q,h-1)),t=p**depth, rawQ=p**BigInt(q), commonOrd=sc(5,A[4]);
  const x=plus(sc(t,A[3]),commonOrd),y=plus(sc(t,B[3]),commonOrd);
  assert(x.every((z,i)=>(z-y[i])%rawQ===0n),"wrong attaining common raw cap");
  assert(same(E(x),E(y)) && rho(x,3)===5n && rho(y,6)===5n,"wrong held complete terminal or ordinary read");
  assert(terminalL(mob(3,E(x).map(z=>z/Q)))===p**(depth-BigInt(h)+1n),"wrong attaining shared divided exponent");
 }
 depths.push({h,firstIntersection:ai+bi-ab,zeroTerminalIntersection:xf,wholeIntersection:ma+mb-mt});
}
// Actual level-1 and level-2 label fibres on the unchanged first suffix letter.
const profiles=[[2,2,2,1],[2,0,2,0],[0,2,2,0],[0,0,2,1]];
const chi=Array.from({length:16},(_,i)=>((i&1)?-1:1)*((i&8)?-1:1));
const available=[];
for(let s of [1,2]){
 let cols=[];
 for(let i=0;i<4;i++){
  const m=profiles[i].reduce((z,x,k)=>z+(x>=s?(1<<k):0),0), seen=new Map();let ok=true;
  chi.forEach((x,k)=>{if(seen.has(k&m)&&seen.get(k&m)!==x)ok=false;seen.set(k&m,x);});
  if(ok)cols.push(i+1);
 }
 available.push(cols);
}
assert(JSON.stringify(available)===JSON.stringify([[1],[]]),"held mode label mismatch");
let exhaustive=0;
for(let h=1;h<=3;h++)for(let q=0;q<=3;q++){
 const a=p**BigInt(h),b=p**BigInt(q),M=Number(a>b?a:b);
 // Only cubic coefficients affect the two fixed physical witnesses.
 // Catalogue them using the physical point differences, not an indexed Smith coordinate.
 let vals=new Set(),cl=L.out[3],cr=R.out[3];
 for(let i=0;i<M;i++)for(let j=0;j<M;j++){
  const u=sc(i,cl),v=sc(j,cr);
  const x=E(u),y=E(v);
  if(!x.every(t=>t%a===0n)||!y.every(t=>t%a===0n))continue;
  if((odd(u,3)-odd(v,3))%b!==0n||(odd(u,6)-odd(v,6))%b!==0n)continue;
  const w=x[7]/a/2n;
  if(x[7]===y[7])vals.add(Number(w));
  exhaustive++;
 }
 const exp=q>=h?1:3;
 assert(vals.size===exp,"wrong exact-cap common digit catalogue");
}
console.log(JSON.stringify({depths,suffixAvailable:available,exhaustive,heldDifference:"8(1-2r)(xy-yz)"}));
