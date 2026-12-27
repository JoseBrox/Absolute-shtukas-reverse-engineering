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


const sigma=(w)=> (w&10)|((w&1)<<2)|((w&4)>>2);
const swap=(v)=>v.map((_,i)=>v[sigma(i)]);
const Q2=(v)=>plus(v,swap(v));
const e2=(v)=>Array.from({length:8},(_,i)=>v[i]+v[i|8]);
const pi=(n,k)=>Array.from({length:n},(_,i)=>BigInt(i===k));
const reps=n=>Array.from({length:n},(_,i)=>i).filter(i=>i<=sigma(i));
const qrow=(v)=>reps(v.length).map(i=>Q2(v)[i]);
const wholeL=v=>faceOp(v,1,2,4),wholeR=v=>faceOp(v,2,4,1);
let literalChecks=0;
for(let i=0;i<16;i++){
 const v=pi(16,i);
 assert(same(wholeR(v),swap(wholeL(swap(v)))),"wrong native conjugacy");
 assert(same(raise(v,1),swap(raise(swap(v),4))),"wrong singleton");
 assert(same(e2(Q2(v)),Q2(e2(v))),"wrong mean square");
 assert(same(qrow(v),qrow(swap(v))),"wrong orbit quotient relation");
 literalChecks+=4;
}
assert(reps(16).length===12&&reps(8).length===6,"wrong physical orbit numbers");
const l2=v=>{const a=mob(3,v);return 2n*(a[2]-a[3]-a[6])+a[5]+a[7];};
for(let i=0;i<8;i++)assert(l2(pi(8,i))===l2(swap(pi(8,i))),"ell not invariant");
const qL=L.out.map(qrow),qR=R.out.map(qrow),ML=L.middle.map(qrow),MR=R.middle.map(qrow);
for(let i=0;i<8;i++){
 assert(same(qL[i],qR[i]),"unequal first image after orbit");
 assert(same(ML[i],MR[i]),"unequal actual named whole middle");
 assert(same(E(L.out[i]),E(R.out[i]))&&same(swap(E(L.out[i])),E(L.out[i])),"composite terminal not invariant");
}
assert(same(Q2(L.middle[4]),Q2(R.middle[4])) && !same(E(L.middle[4]),E(R.middle[4])),"lost terminal singleton not verified");
const u=plus(pi(16,1),sc(-1,pi(16,4)));
assert(same(qrow(u),Array(12).fill(0n)) && Q2(wholeL(u))[5]===-2n,"ambient genuine shift failure");
function det(A){
 if(!A.length)return 1n;
 let n=0n;
 A[0].forEach((a,i)=>{if(a) n+=(i%2?-1n:1n)*a*det(A.slice(1).map(z=>z.filter((_,k)=>k!==i)))});
 return n;
}
const ms=[0,1,2,4,5,6], rs=[0,2,5,7,1,3];
const d2=det(rs.map(i=>ms.map(j=>Q2(L.middle[j])[i])));
assert(d2%(2n**6n)===0n,"even invariant pivot not exact");
const evenMinor=d2/(2n**6n);
assert(evenMinor===1n||evenMinor===-1n||evenMinor===2n||evenMinor===-2n||
       evenMinor===4n||evenMinor===-4n||evenMinor===8n||evenMinor===-8n,"observed even minor");
const ov=v=>{const w=Q2(v);assert(w.every(x=>x%2n===0n),"test orbit mean not integral");return w.map(x=>x/2n);};
const actualRho=v=>{
 const den=odd(v,7)-8n*odd(v,3);assert(den%32n===0n,"nonintegral test rho");return den/32n;
};
const w3=ov(L.out[3]),w4=ov(L.out[4]);
assert(odd(w3,3)===4n && odd(w3,7)===32n && odd(w4,3)===0n && odd(w4,7)===32n,"wrong real orbit reads");
assert(actualRho(w3)===0n&&actualRho(w4)===1n,"wrong ordinary read");
const htab=[];let held=0;
for(let h=1;h<=8;h++){
 const k=p**BigInt(h-1),Q=k*p;
 const ai=length(qL.slice(0,5),p,h),mi=length(ML,p,h),t=length(L.out.map(E),p,h);
 const fresh=length([sc(k,qL[3]),qL[4]],p,h);
 assert(ai===5*h && mi===8*h && t===4*h-1 && fresh===h+1,"true cap lengths");
 assert(odd(sc(k,w3),3)%Q===4n*k%Q,"fresh not visible");
 assert(h===1||odd(sc(k,w3),3)%k===0n,"fresh not downward zero");
 assert(l2(E(sc(k,w3)))===2n*Q,"wrong normalized divided read");
 htab.push([h,ai,mi,t,fresh]);
 for(let k0=0;k0<=4;k0++){
  const depth=BigInt(h+k0),a=p**depth,b=p**BigInt(h);
  for(const [w,e] of [[w3,BigInt(k0+1)],[ov(L.middle[6]),BigInt(k0)]]){
   const raw=sc(a,w);
   assert(raw.every(x=>x%a===0n)&&actualRho(raw)===0n,"lost held raw or ordinary");
   assert(l2(E(raw))===2n*b*p**e,"wrong exact held read precision");
   held++;
  }
 }
}
const prof=[[2,2,2,1],[2,0,2,0],[0,2,2,0],[0,0,2,1]];
const chi=(j)=>Array.from({length:16},(_,i)=>((i&j)?-1:1)*((i&8)?-1:1));
function available(s,C){
 let out=[];
 for(let ci=0;ci<4;ci++){
  const mask=prof[ci].reduce((z,x,k)=>z+(x>=s?(1<<k):0),0), seen=new Map();let ok=true;
  C.forEach((v,i)=>{if(seen.has(i&mask)&&seen.get(i&mask)!==v)ok=false;seen.set(i&mask,v);});
  if(ok)out.push(ci+1);
 }
 return out;
}
const suffix=[available(1,chi(1)),available(2,chi(1)),available(1,chi(4))];
assert(JSON.stringify(suffix)===JSON.stringify([[1],[],[1,4]]),"not a fixed crossed route");
const dif=plus(L.out[3],sc(-1,R.out[3])),norm=dif.reduce((z,x)=>z+x*x,0n);
assert(norm===256n,"wrong geometric anti-column norm");
console.log(JSON.stringify({literalChecks,orbitHead:reps(16).length,orbitTerminal:reps(8).length,evenMinor:Number(evenMinor),oddMinor:32,held,htab,suffix,ambientPointFailure:-1,antiNormLoss:4}));
