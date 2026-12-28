"use strict";
const requireThat=(p,s)=>{if(!p)throw Error(s);};
const gcd=(a,b)=>b?gcd(b,a%b):(a<0n?-a:a);
const q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(!b)throw Error("zero divisor");if(b<0n){a=-a;b=-b;}const g=gcd(a,b);return [a/g,b/g];};
const f=x=>q(x), add=(x,y)=>q(x[0]*y[1]+y[0]*x[1],x[1]*y[1]),
mul=(x,y)=>q(x[0]*y[0],x[1]*y[1]),neg=x=>q(-x[0],x[1]),inv=x=>q(x[1],x[0]);
const show=x=>x.map(String).join("/"), tr=A=>A[0].map((_,j)=>A.map(r=>r[j]));
const dot=(r,c)=>r.reduce((s,x,i)=>add(s,mul(x,c[i])),f(0)),mm=(A,B)=>A.map(r=>tr(B).map(c=>dot(r,c)));
function inverse(M){
 const n=M.length;
 const Q=M.map((r,i)=>r.concat(M.map((_,j)=>f(+(i===j)))));
 for(let i=0;i<n;i++){
  const j=Q.findIndex((r,k)=>k>=i&&r[i][0]!==0n);requireThat(j>=0,"singular");
  [Q[i],Q[j]]=[Q[j],Q[i]];
  const u=inv(Q[i][i]);Q[i]=Q[i].map(x=>mul(x,u));
  for(let k=0;k<n;k++)if(k!==i){const c=Q[k][i];Q[k]=Q[k].map((x,l)=>add(x,neg(mul(c,Q[i][l]))));}
 }
 return Q.map(r=>r.slice(n));
}
const sites=[0,1,2,3], weights=[4,4,4,3], tags=[];
for(const i of sites)for(const j of sites)for(const k of sites)for(const l of sites)
 if(new Set([i,j,k,l]).size===4)tags.push([i,j,k,l].join(""));
const basis=["0123","1023","2013","3012"].map(name=>tags.map(t=>f(+(t===name))));
const X=sites.map(i=>tags.map(t=>f(+(Number(t[0])===i))));
const Y=[[2,1,0,0],[0,2,1,0],[0,0,2,1],[1,0,0,1]].map(r=>r.map(f));
const rows=mm(Y,X), sum=(a,b)=>a.map((x,j)=>add(x,b[j]));
const Ginv=tags.map((t,i)=>tags.map((_,j)=>i===j?q(1,weights[Number(t[0])]):f(0)));
function report(B){
 return [[1,2],[0,3]].map(ids=>{
  const L=ids.map(i=>rows[i]).concat(B);
  const F=mm(Ginv,tr(L)), K=inverse(mm(L,F)), D=mm(F,K);
  const check=mm(L,D);
  check.forEach((r,i)=>r.forEach((x,j)=>requireThat(show(x)===show(f(+(i===j))),"right inverse")));
  const leastDen=D.flat().map(x=>x[1]).reduce((a,b)=>a*b/gcd(a,b),1n);
  requireThat(gcd(leastDen,14n)===1n,"not semilocal");
  return {rows:ids.map(i=>["01","12","23","30"][i]),rawDenominator:String(leastDen),shortCross:show(K[0][1])};
 });
}
const three=report([basis[0],sum(basis[1],basis[2]),basis[3]]),four=report(basis);

const basisA=[[0,8,1,-2],[0,-3,6,5]],basisC=[[8,7,0,-8],[3,-6,0,20]];
const kerA=[[1,0,0,0],[0,1,-2,4]],kerC=[[1,-2,0,-1],[0,0,1,0]];
function det(M){
 const A=M.map(r=>r.map(BigInt));let sign=1n,old=1n,n=A.length;
 for(let i=0;i<n-1;i++){
  const k=A.findIndex((r,j)=>j>=i&&r[i]!==0n);if(k<0)return 0n;
  if(k!==i){[A[k],A[i]]=[A[i],A[k]];sign=-sign;}
  const a=A[i][i];
  for(let d=i+1;d<n;d++)for(let e=i+1;e<n;e++){
   const v=a*A[d][e]-A[d][i]*A[i][e];requireThat(v%old===0n,"Bareiss exact division");A[d][e]=v/old;
  }
  old=a;
 }
 return sign*A[n-1][n-1];
}
const pair=[[0,0],[1,1],[2,2],[3,3],[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]];
const v=(x,y)=>pair.map(([i,j])=>x[i]*y[j]+(i===j?0:x[j]*y[i]));
const d1=det(tr(basisA.concat(basisC))), d2=det([...basisA.flatMap(a=>kerA.map(k=>v(a,k))),...basisC.flatMap(c=>kerC.map(k=>v(c,k))),v(...basisA),v(...basisC)]);
requireThat(d1===8211n&&d2===-2711460724560n,"aggregate rigidity determinants");

const Frows=rows.map(r=>r.concat([0,0,0,0].map(f))), P=basis.map(r=>r.concat([0,0,0,0].map(f)));
const free=Array.from({length:4},(_,j)=>Array.from({length:28},(_,i)=>f(+(i===24+j))));
const scale=(k,r)=>r.map(x=>mul(f(k),x));
const negRow=r=>scale(-1,r);
const provisional=[P[0],sum(P[2],scale(2,P[1])),sum(scale(5,P[1]),scale(3,P[3])),sum(scale(85,P[1]),negRow(Frows[1]))];
const g=sum(Frows[0],scale(4,Frows[3])), z1=sum(free[2],negRow(free[1])),
 z2=sum(free[0],scale(-93,z1)), z3=sum(free[1],scale(-110,z1)), z4=sum(free[3],scale(-117,z1));
const B8=provisional.concat([sum(scale(46759,z1),scale(-17,g)),z2,z3,z4]);
const Gi=Array.from({length:28},(_,i)=>Array.from({length:28},(_,j)=>i===j?q(1,i<24?weights[Number(tags[i][0])]:1):f(0)));
function upper(B){
 return [[1,2],[0,3]].map(ids=>{
  const L=ids.map(i=>Frows[i]).concat(B);
  const F=mm(Gi,tr(L)), K=inverse(mm(L,F)), D=mm(F,K);
  mm(L,D).forEach((r,i)=>r.forEach((v,j)=>requireThat(show(v)===show(f(+(i===j))),"upper right inverse")));
  const leastDen=D.flat().map(x=>x[1]).reduce((a,b)=>a*b/gcd(a,b),1n);
  requireThat(gcd(leastDen,14n)===1n,"upper not semilocal");
  return {rawDenominator:String(leastDen),shortCross:show(K[0][1]),shortDiags:[show(K[0][0]),show(K[1][1])]};
 });
}
const tagsOnly=upper(provisional), upper8=upper(B8);
requireThat(upper8[0].shortCross==="-1/17"&&upper8[1].shortCross==="-4/23","upper cross");

const W=free.map((z,i)=>scale([93,110,111,117][i],z)).reduce(sum);
const B5=provisional.concat([sum(W,scale(-17,g))]);
const upper5=upper(B5);
requireThat(upper5[0].shortCross==="-1/17"&&upper5[1].shortCross==="-4/23","upper 5 cross");

const contrast=[[184,-184,204,-204,0],[220,-220,220,-220,0],[0,0,0,0,0],[9,-9,0,0,0]];
const q9=[-153,-18,21,-36], past=[0,0,0,0], pinNames=["0123","1023","2013","3012"];
const Wsrc=tags.map(name=>{const s=Number(name[0]);return f(q9[s]+(pinNames.includes(name)?0:contrast[s][past[s]++]));}).concat([0,0,0,0].map(f));
const strict5=upper(provisional.concat([Wsrc]));
requireThat(strict5[0].shortCross==="-1/17"&&strict5[1].shortCross==="-4/23","strict upper 5 cross");
if (require.main === module) console.log(JSON.stringify({three,four,aggregateBasisDet:String(d1),rigidityDet:String(d2),tagsOnly,upper8,upper5,strict5}));
module.exports={f,q,add,mul,neg,gcd,tr,mm,show,inverse,det,Gi,Frows,B5,provisional,Wsrc};

