
"use strict";
const A=(j)=>j, E=(j)=>j+6, rc=j=>(j+6)%6, N=12;
const Z=()=>Array(N).fill(0n);
const vec=(...a)=>{const v=Z(); for(let [i,c] of a)v[i]+=BigInt(c);return v};
const add=(a,b,c=1n)=>a.map((x,j)=>x+c*b[j]);
const eq=(a,b)=>a.length===b.length&&a.every((x,j)=>x===b[j]);
const check=(x,k)=>{if(!x)throw Error(k)};
const t=[2,1,-1,-2,-1,1];
const pivot=Array.from({length:12},(_,i)=>i);
const scores=[0,0,0,0,0,0,...t];
pivot.sort((i,j)=>scores[j]-scores[i]||i-j);
const f=(i)=>i<6?vec([i,1]):vec([i,1],[i-6,1]);
const g=(i)=>i<6?vec([i,1]):vec([i,1],[rc(i-6-3),1]);
const h=(i)=>i<6?vec([i,1]):(scores[i]>0?f(i):g(i));
let face=0;
for(let k=0;k<N;k++){
 const columns=Array(N);
 for(let j=0;j<N;j++) columns[pivot[j]]=(j<k?f:g)(pivot[j]);
 let residual=f(pivot[k]), suffix=Z();
 for(let i=N-1;i>=0;i--){
  const at=residual[i];
  check(columns[i][i]===1n,"triangular face pivot");
  residual=add(residual,columns[i],-at);
  if(pivot.indexOf(i)>=k)suffix=add(suffix,columns[i],at);
 }
 check(residual.every(x=>x===0n)&&eq(suffix,h(pivot[k])),"literal face section");
 face++;
}
function toSplit(raw){
 const out=raw.slice();
 for(let j=0;j<6;j++){
  const n=rc(j-(t[j]>0?0:3));
  out[A(n)]-=raw[E(j)];
 }
 return out;
}
const oldU=j=>vec([E(j),1]),oldV=j=>vec([A(j),1],[E(rc(j+2)),1]);
const U=j=>toSplit(oldU(j)),V=j=>toSplit(oldV(j));
const P=[U(0),V(0)],C=[U(0),U(1),V(0),V(1),U(5),vec([A(5),1])];
check(eq(add(V(5),U(1),-1n),vec([A(5),1])),"C vertical");
check(P.every((u,i)=>eq(u,C[[0,2][i]])),"P/C actual inclusion");
const det=M=>M.length===0?1n:M[0].reduce((z,x,j)=>z+(j%2?-1n:1n)*x*det(M.slice(1).map(r=>r.filter((_,k)=>j!==k))),0n);
const gram=C=>C.map(x=>C.map(y=>x.reduce((s,v,j)=>s+v*y[j],0n)));
check(det(gram(P))===5n&&det(gram(C))===11n,"actual Gram determinants");
const Pbig=[0,6],Cbig=[0,1,5,6,7,11],Pq=[0,2],Cq=[0,1,2,3,5];
function count(n,p,c){let z=[0,0,0];for(let i=0;i<n;i++)for(let j=0;j<n;j++)for(let k=0;k<n;k++)z[p.includes(i)||c.includes(j)?1:p.includes(k)?2:0]++;return z;}
const counts=count(12,Pbig,Cbig),qcount=count(6,Pq,Cq),vert=counts.map((x,i)=>x-qcount[i]);
check(eq(counts,[600,1008,120])&&eq(qcount,[16,192,8])&&eq(vert,[584,816,112]),"all Smith counts");
const F0=Array.from({length:6},(_,j)=>vec([E(j),1]));
const FP=[P[0],F0[1],P[1],F0[3],F0[4],F0[5]];
const FC=[C[0],C[1],C[2],C[3],F0[4],C[4]];
const delta=(j)=>add(FP[j],F0[j],-1n),D=(j)=>add(FC[j],FP[j],-1n);
const read=(i,j)=>{const d=delta(j),e=D(j);return i===0?-d[0]-d[5]:i===2?-d[5]:i===1?-e[0]-e[1]:i===3?-e[0]:-e[5];};
const triples=Array.from({length:216},(_,i)=>[Math.floor(i/36),Math.floor(i/6)%6,i%6]);
let reads=0,local=0;
for(let x of triples){
 for(let y of triples){
  const k=y.findIndex(v=>v!==4);
  if(k<0)continue;
  const z=x.every((v,i)=>i===k||v===y[i])?read(y[k],x[k]):0n;
  check(z===(eq(x,y)?1n:0n),"reference defect left inverse");reads++;
 }
 for(let rot=0;rot<3;rot++){
  const factors=[0,1,2].map(j=>(j-rot+3)%3===1?FC:FP);
  const rotate=(a)=>[a[2],a[0],a[1]];
  const chartNext=[0,1,2].map(j=>(j-(rot+1)+6)%3===1?FC:FP);
  const carried=rotate(factors.map((s,j)=>s[x[j]])),y=rotate(x);
  check(carried.every((v,j)=>eq(v,chartNext[j][y[j]])),"literal factored cyclic carry");local++;
 }
}
const Drow=2n**120n*5n**60n*11n**50n;
const viaTensor=(5n**120n*11n**100n)*(2n**240n);
check(Drow*Drow===viaTensor,"exact orthogonal tensor covolume square");

const gcd=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a;};
const R=(a,b=1n)=>{const d=gcd(a,b);return[a/d,b/d];};
const addR=(x,y)=>R(x[0]*y[1]+x[1]*y[0],x[1]*y[1]);
const mulR=(x,y)=>R(x[0]*y[0],x[1]*y[1]);
const powR=(x,n)=>{let r=R(1n);for(let i=0;i<n;i++)r=mulR(r,x);return r;};
const negr=x=>R(-x[0],x[1]);
const normLinear=(a,b,sum,prod)=>addR(addR(mulR(a,a),mulR(mulR(a,b),sum)),mulR(mulR(b,b),prod));
// For C compression roots ν_±: ν²=(15ν−5)/11, sum=15/11, product=5/11.
const sn=R(15n,11n),pn=R(5n,11n);
const n1=normLinear(R(1n),R(-1n),sn,pn);
const n2=normLinear(R(10n,11n),R(-8n,11n),sn,pn);
const n3=normLinear(R(1n),R(-1n,5n),sn,pn);
const n4=normLinear(R(54n,55n),R(-30n,55n),sn,pn);
check(eq(n1,R(1n,11n))&&eq(n2,R(20n,121n))&&eq(n3,R(41n,55n))&&eq(n4,R(1116n,3025n)),"spectral norm factors");
const d=mulR(mulR(mulR(mulR(R(176n,5n**12n),powR(n1,16)),powR(n2,8)),powR(n3,2)),n4);
check(eq(d,R(2n**22n*9n*31n*41n**2n,5n**8n*11n**35n)),"coarea pseudodeterminant");
const kv=mulR(R(Drow*Drow,2n**16n),d);
check(eq(kv,R(2n**246n*5n**112n*11n**65n*123n**2n*31n)),"vertical square");

check(71n**2n>2n*50n**2n&&7n**2n<2n*5n**2n&&2n*7n**2n>5n**2n,"sqrt cutoff signs");
// P needs t>=51/50; C needs t>=14/25, where next positive t=1/sqrt(2).
check(51n**2n<2n*50n**2n&&2n*51n**2n>50n**2n&&2n*14n**2n<25n**2n,"fixed cut phases");
const P11=[6,8],C11=[5,6,7,8,10];
const p5=[0,2],c5=[0,1,2,4];
const counts11=count(11,P11,C11),q11=count(5,p5,c5),v11=counts11.map((x,i)=>x-q11[i]);
check(eq(counts11,[486,737,108])&&eq(q11,[9,110,6])&&eq(v11,[477,627,102]),"same raw row on extra face");
const Cprime=[C[0],C[1],C[2],C[4],C[5]];
check(det(gram(Cprime))===6n,"actual C' Gram");
const plusRestriction=[0,0,0],minusRestriction=[0,0,0],plusProjected=[0,0,0],minusProjected=[0,0,0];
// a/F_C' physical vectors: first leg u0 is excluded from +; v0 remains P.
// pi_+ sends u0 to -a0, so projected first P has two active axes a0 and v0.
let exactRestrictions=0;
for(let j=0;j<11;j++)for(let k=0;k<11;k++){
 const w=C11.includes(j)?1:P11.includes(k)?2:0;
 minusRestriction[w]++; minusProjected[1]++;
 for(let i=0;i<10;i++){plusRestriction[i===0?1:w]++;plusProjected[i<=1?1:w]++;}
 exactRestrictions++;
}
check(eq(minusRestriction,[54,55,12])&&eq(minusProjected,[0,121,0]),"literal negative restriction vs projection");
check(eq(plusRestriction,[486,616,108])&&eq(plusProjected,[432,682,96]),"literal positive restriction vs projection");
check(eq(add(U(0),vec([A(0),1])),vec([E(0),1])),"b0=u0+a0");
const raw11sq=2n**216n*5n**108n*6n**81n;
const signedMinussq=2n**24n*5n**6n*6n**9n;
check(raw11sq*signedMinussq===2n**240n*5n**114n*6n**90n,"signed exact raw and negative real squares");
console.log({counts11,q11,v11,minusRestriction,minusProjected,plusRestriction,plusProjected,exactRestrictions,raw11CovolumeSquared:"2^216*5^108*6^81",lowerRestrictionCovolumeSquared:"2^24*5^6*6^9",face,counts,qcount,vert,referenceReadChecks:reads,factoredCarriedColumns:local,gramP:5,gramC:11,rawCovolume:"2^120*5^60*11^50",qCovolume:"2^8",verticalCovolumeSquared:"2^246*5^112*11^65*123^2*31"});
