#!/usr/bin/env node
"use strict";
const fs=require("node:fs"), {createHash}=require("node:crypto");
const pins=["e380ea3657c0bc222ce618f17cbbd76a4b5b0ba4","dfbe80c573a644af2c185ce8eb7a427c40172530","5bfdcda3130ace3ce3671444882e0fb5add23fe7","4f8479776deb26dcb086e4b751b2b1c1ad38b71a","e25c02053d367d50ae02205775ebdf8050a992aa"];
const ok=(b,msg)=>{if(!b)throw Error(msg);};
function quarter(C,S,E,D,W){
 let s=C.replace(/^#![^\n]*\n/,"").replace('const fs=require("node:fs");','').split('if(typeof require')[0];
 const anchor='return {trail, checks, live, peak:String(peak), quarters:labels.quarters.length, seedIndices:data.J.length};';
 ok(s.split(anchor).length===2,"bad replay anchor");
 const hook=String.raw`
 const ro=[],co=[]; let rr=0,cc=0;
 for(const [i,I]of nodes.entries()){ro[i]=rr;co[i]=cc;rr+=I.r;cc+=I.h;}
 if(rr!==456||cc!==456||peak!==11n||checks!==664574||live!==166||labels.quarters.length!==4)throw Error("wrong max11 quarter");
 const F=Array.from({length:rr},()=>Array(cc).fill(0n));
 for(const {i,j,M}of H.values()){
  const I=nodes[i],J=nodes[j];
  const B=M.map((r,p)=>r.map((v,q)=>v+(i===j?Gr[I.a][1][p][q]:0n)));
  const Z=bmm(big(T[I.a].M[3]),B).map(coordinates[J.a]);
  for(let p=0;p<I.r;p++)for(let q=0;q<J.h;q++)F[ro[i]+p][co[j]+q]=Z[p][q];
 }
 return {F,P:nodes.map(o=>T[o.a].M[3]),X:nodes.map(o=>T[o.a].M[2]),shape:nodes.map(o=>[o.a,T[o.a].n,o.r,o.h]),trail,checks,live,peak:String(peak)};
 `;
 return Function("S","E","D","W",s.replace(anchor,hook)+"\nreturn check(S,E,D,JSON.parse(W));")(S,E,D,W);
}
const mod=(x,p)=>(x%=p)<0?x+p:x;
function invP(x,p){let r=1;for(let e=p-2;e;e>>=1,x=x*x%p)if(e&1)r=r*x%p;return r;}
function exactInverse(F){
 const n=F.length, Z=F.map(()=>Array(n).fill(0n)), primes=[65521,65519,65497,65479,65449];
 let P=1n;
 for(const p of primes){
  const b=BigInt(p), J=invP(Number(P%b),p);
  const A=F.map((u,i)=>Int32Array.from([...u.map(x=>mod(Number(x%b),p)),...Array.from({length:n},(_,j)=>+(i===j))]));
  for(let k=0;k<n;k++){
   let j=k;while(j<n&&!A[j][k])j++;ok(j<n,"singular mod "+p);
   [A[k],A[j]]=[A[j],A[k]];
   const r=A[k], ip=invP(r[k],p);for(let t=k;t<2*n;t++)r[t]=r[t]*ip%p;
   for(let i=0;i<n;i++)if(i!==k){const s=A[i],v=s[k];if(!v)continue;s[k]=0;for(let t=k+1;t<2*n;t++)s[t]=mod(s[t]-v*r[t],p);}
  }
  for(let i=0;i<n;i++)for(let j=0;j<n;j++)Z[i][j]+=BigInt(mod(A[i][n+j]-Number(Z[i][j]%b),p)*J%p)*P;
  P*=b;
 }
 const I=Z.map(u=>u.map(x=>x>P/2n?x-P:x));
 const rows=F.map(u=>u.flatMap((v,k)=>v?[[k,v]]:[]));
 const cols=F[0].map((_,j)=>F.flatMap((u,k)=>u[j]?[[k,u[j]]]:[]));
 for(let i=0;i<n;i++)for(let j=0;j<n;j++){
  const d=BigInt(i===j);
  ok(rows[i].reduce((s,[k,x])=>s+x*I[k][j],0n)===d,"left inverse failure");
  ok(cols[j].reduce((s,[k,x])=>s+I[i][k]*x,0n)===d,"right inverse failure");
 }
 return I;
}
const sum=u=>u.reduce((a,x)=>a+x,0n);
const dot=(u,v)=>sum(u.map((x,j)=>x*v[j]));
const minor=(G,i,j)=>G.filter((_,k)=>k!==i).map(r=>r.filter((_,k)=>k!==j));
const sg=i=>i%2?-1n:1n;
function det(G){return G.length?sum(G[0].map((x,j)=>sg(j)*x*det(minor(G,0,j)))):1n;}
function groups(bases,shape){
 const out=[];let off=0;
 for(const [h,B] of bases.entries()){
  const [k,n]=shape[h], sign=(k%2?-1:1), lanes=new Map();
  const key=j=>n===44&&j>=16?-j:j>>2;
  for(const [i,row] of B.entries()){
   const supp=row.flatMap((x,j)=>x?[j]:[]),t=key(supp[0]);ok(supp.length&&supp.every(j=>key(j)===t),"nonlocal basis row");
   if(!lanes.has(t))lanes.set(t,[]);lanes.get(t).push([off+i,row.map(BigInt)]);
  }
  for(const [t,C] of lanes){
   const eps=t<0?0:sign;
   const H=C.map(([,u])=>C.map(([,v])=>5n*dot(u,v)+(eps===1?5n:eps===-1?-1n:0n)*sum(u)*sum(v)));
   const d=det(H),adj=H.map((r,i)=>r.map((_,j)=>sg(i+j)*det(minor(H,j,i))));
   ok(d>0n&&adj.every((r,i)=>r.every((_,j)=>sum(r.map((x,k)=>x*H[k][j]))===(i===j?d:0n))),"wrong Gram adjugate");
   out.push({ix:C.map(x=>x[0]),H,eps,d,adj});
  }
  off+=B.length;
 }
 ok(off===456,"wrong endpoint rank");return out;
}
function gcd(a,b){if(a<0n)a=-a;while(b)[a,b]=[b,a%b];return a;}
function Q(a,b){const g=gcd(a,b);return [a/g,b/g];}
const add=([a,b],[c,d])=>Q(a*d+b*c,b*d),mul=([a,b],[c,d])=>Q(a*c,b*d);
const poly=()=>Array.from({length:5},()=>[0n,1n]);
function receipt(M,S,T,w){
 const HS=poly(), lower=poly();
 let wt=0, cnt=0;
 for(const U of S)for(const V of T){
  const A=U.ix.map(i=>V.ix.map(j=>M[i][j]));
  if(!A.some(r=>r.some(Boolean)))continue;
  const K=A.map(r=>A.map(s=>sum(r.map((u,h)=>u*dot(V.H[h],s)))));
  const v=sum(U.adj.map((r,i)=>dot(r,K[i]))), k=2+V.eps-U.eps;
  ok(v>0n,"negative nonzero trace contribution"); cnt++;
  HS[k]=add(HS[k],Q(v,U.d));
  const i=U.ix.indexOf(w);
  if(i>=0){ok(U.eps===0&&U.H[i][i]===5n,"wrong scalar witness");wt++;lower[k]=add(lower[k],Q(K[i][i],5n));}
 }
 ok(wt>0,"empty witness");return {HS,lower,cnt};
}
const l=6309n,h=6310n,d=10000n;
function posPow(a,b,k){return k>=0?[a**BigInt(k),b**BigInt(k)]:[b**BigInt(-k),a**BigInt(-k)];}
function forwardCertificate(M,S,T,upper,lower,rat=null){
 const n=M.length,[p,q]=rat??[630957344n,1000000000n],p1=p+1n,f100=100n;
 if(!rat)ok(10n*p**5n<q**5n&&q**5n<10n*p1**5n,"bad fine scale enclosure");
 const B=M.map(r=>r.map(BigInt));
 const rows=B.map(r=>r.flatMap((x,j)=>x?[[j,x]]:[]));
 const cols=B[0].map((_,j)=>B.flatMap((r,i)=>r[j]?[[i,r[j]]]:[]));
 function metric(G){
  let row=Array.from({length:n},()=>[]), C=Array.from({length:n},()=>Array(n).fill(0n));
  for(const z of G){
   const f=z.eps===1?p*p:z.eps===-1?q*q:p*q;
   for(const [i,t] of z.ix.entries()){
    for(const [j,s] of z.ix.entries())if(z.H[i][j]){
     let x=f*z.H[i][j]; C[t][s]=x; row[t].push([s,x]);
    }
   }
  }
  return {row,C};
 }
 const S0=metric(S),T0=metric(T), den=5n*p*q*f100*f100;
 const BCT=rows.map(r=>{
  let w=Array(n).fill(0n);
  for(const [k,v] of r)for(const [i,x] of T0.row[k])w[i]+=v*x;
  return w;
 });
 const Qn=Array.from({length:n},(_,i)=>Array.from({length:i+1},(_,j)=>
    upper*upper*S0.C[i][j]-f100*f100*sum(rows[j].map(([k,x])=>x*BCT[i][k]))));
 // Floating point constructs a candidate only; the two residuals below are exact.
 const L=Array.from({length:n},(_,i)=>new Float64Array(i+1));
 for(let i=0;i<n;i++)for(let j=0;j<=i;j++){
  let v=Number(Qn[i][j])/Number(den);
  for(let k=0;k<j;k++)v-=L[i][k]*L[j][k];
  if(i===j){ok(v>0&&Number.isFinite(v),"candidate Cholesky failed");L[i][i]=Math.sqrt(v);}
  else L[i][j]=v/L[j][j];
 }
 const W=Array.from({length:n},(_,i)=>new Float64Array(i+1));
 for(let i=0;i<n;i++)for(let j=0;j<=i;j++){
   let v=+(i===j);for(let k=j;k<i;k++)v-=L[i][k]*W[k][j];
   W[i][j]=v/L[i][i];
 }
 const Z=2n**30n, Z2=Z*Z, Z4=Z2*Z2, round=(r)=>Array.from(r,x=>BigInt(Math.round(x*Number(Z))));
 const U=L.map(round), V=W.map(round), abs=x=>x<0n?-x:x;
 const err=Array(n).fill(0n);let inv=0n,kerr=0n;
 for(let i=0;i<n;i++)for(let j=0;j<=i;j++){
   let prod=0n,rev=0n;
   for(let k=0;k<=j;k++)prod+=U[i][k]*U[j][k];
   for(let k=j;k<=i;k++)rev+=V[i][k]*U[k][j];
   const e=abs(Qn[i][j]*Z2-den*prod), r=rev-BigInt(i===j)*Z2;
   err[i]+=e;if(i!==j)err[j]+=e;
   kerr+=r*r; inv+=V[i][j]*V[i][j];
 }
 const delta=err.reduce((a,b)=>a>b?a:b,0n);
 ok(10000n*kerr<Z4,"inverse residual exceeds 1/100 in Frobenius norm");
 ok(10000n*delta*inv<9801n*den*Z4,"strict positivity not certified");
 if(rat)return {scale:Q(p,q),upper:Q(upper,100n),gramResidual:Q(delta,den*Z2),inverseResidualSq:Q(kerr,Z4),approxInverseHSSq:Q(inv,Z2)};
 // Guess a near-extremal vector; the final quotient is exact.
 const sv=(v,M)=>{let r=Array(n).fill(0);for(let j=0;j<n;j++)if(v[j])for(const [i,x] of M[j])r[i]+=v[j]*Number(x);return r;};
 const ga=(v,G,i)=>{const a=Array(n).fill(0);for(const z of G)for(const [j,t] of z.ix.entries())for(const [k,u] of z.ix.entries())
     a[u]+=v[t]*Number(i?z.adj[j][k]:z.H[j][k])*Math.pow(Number(p)/Number(q),i?-z.eps:z.eps)/(i?Number(z.d):1);
     return a;};
 let v=Array.from({length:n},(_,i)=>(17*i+31)%97-48);
 for(let k=0;k<160;k++){
  v=ga(sv(ga(sv(v,rows),T,false),cols),S,true);
  const a=Math.max(...v.map(Math.abs));v=v.map(x=>x/a);
 }
 const vx=v.map(x=>BigInt(Math.round(20000*x))), wx=B[0].map((_,j)=>sum(cols[j].map(([k,x])=>vx[k]*x)));
 const quad=(r,G)=>sum(r.map((x,j)=>x*sum(G.row[j].map(([k,y])=>y*r[k]))));
 const x=quad(vx,S0),y=quad(wx,T0);
 ok(x>0n&&10000n*p*p*y>lower*lower*p1*p1*x,"strict lower norm not certified");
 ok(upper*p1<(upper+1n)*p,"upper transfer bracket");
 return {testScale:[String(p),String(q)],proofThreshold:String(upper),operatorInterval:[String(lower),String(upper+1n),"denominator 100"],rayleighAtTestScale:Q(y,x),certificate:{gramResidual:Q(delta,den*Z2),inverseResidualSq:Q(kerr,Z4),approxInverseHSSq:Q(inv,Z2)}};
}

function smallScaleLimit(F,F1,I,I1,S,T,hs0,hs1,r=376){
 const pick=(G,k)=>G.filter(z=>z.eps===k);
 const pp=pick(S,1),pm=pick(S,-1),xp=pick(T,1),xm=pick(T,-1);
 const ix=G=>G.flatMap(z=>z.ix), extract=(M,U,V)=>ix(U).map(i=>ix(V).map(j=>M[i][j]));
 const norm1=(u,G)=>sum(G.map(z=>{const x=z.ix.map(i=>u[i]);return sum(x.map((c,j)=>c*dot(z.H[j],x)));}));
 const abs=x=>x<0n?-x:x;
 function rank(A){let B=A.map(u=>u.slice()),h=0;for(let j=0;j<A[0].length&&h<B.length;j++){
  let b=h;while(b<B.length&&!B[b][j])b++;if(b===B.length)continue;
  [B[h],B[b]]=[B[b],B[h]];
  for(let i=h+1;i<B.length;i++)if(B[i][j]){
   const u=B[h][j],v=B[i][j],d=gcd(abs(u),abs(v));
   for(let k=j;k<B[i].length;k++)B[i][k]=(u/d)*B[i][k]-(v/d)*B[h][k];
   const g=B[i].reduce((w,x)=>gcd(w,abs(x)),0n);
   if(g>1n)for(let k=j+1;k<B[i].length;k++)B[i][k]/=g;
  }
  h++;
 }return h;}
 const C=extract(F,pp,xm),C1=extract(F1,pp,xm);
 ok(C.length===78&&C[0].length===240&&C.every((u,i)=>u.every((x,j)=>x===C1[i][j]))&&rank(C)===64,"wrong common forward cone");
 const led=(A,hs)=>{
  const X=extract(A,xp,pm);
  ok(X.length===48&&X[0].length===210&&X.filter(u=>u.some(Boolean)).length===30&&rank(X)===30,"wrong inverse cone");
  const e=ix(xp);ok(e.includes(r),"not a primal target seed");
  const v=Array(A.length).fill(0n);
  for(const z of pm)for(const [i,t] of z.ix.entries())v[t]=sum(z.ix.map((s,j)=>A[r][s]*z.H[j][i]));
  const y=A.map(u=>dot(u,v)),D=xp.reduce((p,b)=>p*b.d/gcd(p,b.d),1n), x=Array(A.length).fill(0n);
  for(const z of xp)for(const [j,i] of z.ix.entries())x[i]=sum(z.ix.map((k,h)=>y[k]*z.adj[h][j]))*(D/z.d);
  const xA=A[0].map((_,j)=>sum(x.map((v,k)=>v*A[k][j])));
  const low=Q(norm1(xA,pm),norm1(x,xp));
  const [a,b]=hs,[c,d]=low, gap=a*d-b*c;
  ok(gap>=0n&&gap*10n**38n<a*d,"unexpected spectral-HS gap");
  return {lower:low,upper:hs,rank:30,witnessSupport:x.filter(Boolean).length};
 };
 const old=led(I,hs0),rpd=led(I1,hs1);
 const frac=([a,b],[c,d])=>Q(a*d,b*c), lo=frac(rpd.lower,old.upper),hi=frac(rpd.upper,old.lower);
 const l=9347331926706295n,h=9347331926706296n,d=10n**16n;
 ok(lo[0]*d*d>lo[1]*l*l&&hi[0]*d*d<hi[1]*h*h,"bad leading condition ratio bracket");
 return {forward:{dimensions:[78,240],rank:64},old,repaired:rpd,ratio:['0.9347331926706295','0.9347331926706296'],seed:r,ratioSq:[lo,hi]};
}

function metricInterval(F,F1,I,S,T,g1,x,form){
 const anchors=[[45,5920],[50,5590],[60,5120],[70,4810],[90,4440],[180,4430],[200,4540]];
 const witness=[45,55,60,90,140,190];
 const cert=anchors.map(([p,U])=>forwardCertificate(F1,S,T,BigInt(U),0n,[BigInt(p),100n]));
 const opRows=M=>M.map(u=>u.flatMap((v,j)=>v?[[j,Number(v)]]:[]));
 const Frows=opRows(F), FtRows=opRows(F[0].map((_,j)=>F.map(u=>u[j])));
 const n=F.length;
 const prep=(G,a)=>G.map(z=>({...z,
  B:z.H.map(r=>r.map(v=>Number(v)*a**z.eps/5)),
  Bi:z.adj.map(r=>r.map(v=>Number(v)*a**(-z.eps)*5/Number(z.d)))}));
 const cg=(v,G,i)=>{const w=Array(n).fill(0);for(const z of G)for(const [j,t] of z.ix.entries())
     for(const [k,s] of z.ix.entries())w[s]+=v[t]*z[i?"Bi":"B"][j][k];return w;};
 const sv=(v,M)=>{const w=Array(n).fill(0);for(let j=0;j<n;j++)if(v[j])for(const [k,c] of M[j])w[k]+=v[j]*c;return w;};
 function sample(p){
  const A=prep(S,p/100),B=prep(T,p/100);let z=Array.from({length:n},(_,i)=>(i*31+17)%103-51);
  for(let i=0;i<220;i++){z=cg(sv(cg(sv(z,Frows),B,false),FtRows),A,true);const d=Math.max(...z.map(Math.abs));z=z.map(v=>v/d);}
  return z.map(v=>BigInt(Math.round(v*20000)));
 }
 const apply=(v,M)=>M[0].map((_,j)=>sum(v.map((u,k)=>u*M[k][j])));
 const coefficients=(v,G)=>form(v,G).slice(1,4).map(([z,d])=>{ok(d===1n&&z>=0n,"wrong positive norm polynomial");return z;});
 const nI=coefficients(apply(x,I),S),dI=coefficients(x,T);
 function times(a,b){const r=Array(a.length+b.length-1).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)r[i+j]+=a[i]*b[j];return r;}
 const L=g1.HS.reduce((a,[v,b])=>{ok(v>=0n&&b>0n,"wrong HS polynomial");return a*b/gcd(a,b);},1n);
 const H=g1.HS.map(([v,b])=>v*(L/b)), sub=512n, D=100n*sub;
 const eval8=(A,x)=>sum(A.map((v,k)=>v*x**BigInt(k)*D**BigInt(8-k)));
 let least=null;
 for(let i=0;i<witness.length;i++){
  const [a,u]=anchors[i],[b,v]=anchors[i+1],U=BigInt(Math.max(u,v)),z=sample(witness[i]);
  const nF=coefficients(apply(z,F),T),dF=coefficients(z,S);
  const A=[0n,0n,...times(nF,nI).map(v=>99n**2n*L*v)],B=times(times(dF,dI),H).map(v=>U**2n*v);
  for(let j=0n;j<sub;j++){
    const l=BigInt(a)*sub+j*BigInt(b-a),r=l+BigInt(b-a),lo=eval8(A,l),hi=eval8(B,r);
    ok(lo>hi,"closed mixed endpoint failure");
    if(!least||hi*least[0]>least[1]*lo)least=[lo,hi];
  }
 }
 return {interval:["9/20","2"],ratioUpper:"99/100",anchorCertificate:cert,forwardWitnessScales:witness.map(p=>Q(BigInt(p),100n)),subcells:3072,worstMixedEndpointRatio:Q(least[1],least[0])};
}

function endpoint(A,upper){
 return A.reduce((s,x,i)=>add(s,mul(x,posPow((i>=2)===upper?h:l,d,i-2))),[0n,1n]);
}
function main(files,modified=false){
 ok(10n*l**5n<d**5n&&10n*h**5n>d**5n,"invalid bracket");
 const R=quarter(...files), F=R.F,I=exactInverse(F), S=groups(R.P,R.shape),T=groups(R.X,R.shape);
 ok(R.P[0][7].every((x,k)=>x===+(k===17))&&R.X[6][23].every((x,k)=>x===+(k===31)),"wrong witness raw axes");
 const f=receipt(F,S,T,7),g=receipt(I,T,S,127);
 const out={certificate:{trail:R.trail,checks:R.checks,live:R.live,peak:R.peak},scaleBounds:["6309/10000","6310/10000"],forward:f,inverse:g};
 for(const [z,HSlo,HShi,OpLo] of [[f,164n,165n,26n],[g,816n*10n**20n,817n*10n**20n,25n*10n**21n]]){
  z.HSSqBounds=[endpoint(z.HS,false),endpoint(z.HS,true)];
  z.witnessSqLower=endpoint(z.lower,false);
  const [[a,b],[c,d]]=z.HSSqBounds,[x,y]=z.witnessSqLower;
  ok(a>HSlo**2n*b&&c<HShi**2n*d&&x>OpLo**2n*y,"incorrect asserted norm bounds");
 }
 if(modified){
  const data=JSON.parse(files[4]), step=data.steps[1];
  ok(step.i===0&&JSON.stringify(step.sourceF)==='[[41,"1"]]','wrong source covector');
  const update=[[1,-2],[3,2],[4,1]].map(([i,c])=>[step.target[i][0],String(c),step.target[i][2]]);
  data.steps.push({before:'1',after:'1',multiply:'1',i:step.i,sourceF:step.sourceF,target:update});
  const R1=quarter(...files.slice(0,4),JSON.stringify(data));
  ok(['P','X','shape'].every(k=>JSON.stringify(R[k])===JSON.stringify(R1[k])),'endpoint bases changed');
  ok(R1.trail.at(-1).join()===R.trail.at(-1).join(),'sector determinants changed');
  let changed=0;
  for(let i=0;i<456;i++)for(let j=0;j<456;j++){
    const delta=R1.F[i][j]-F[i][j];
    ok(delta>=-2n&&delta<=2n,'update too large'); if(delta)changed++;
  }
  ok(changed===35,'wrong primitive-coordinate update count');
  const I1=exactInverse(R1.F),g1=receipt(I1,T,S,127), b=g.lower, c=g1.lower;
  for(const i of [1,2,3])ok(8n*c[i][0]*b[i][1]<7n*b[i][0]*c[i][1],'uniform witness reduction failed');
  const bl=endpoint(b,false),bh=endpoint(b,true),cl=endpoint(c,false),ch=endpoint(c,true);
  ok(1000n*cl[0]*bh[1]>725n*bh[0]*cl[1]&&1000n*ch[0]*bl[1]<726n*bl[0]*ch[1],'balanced witness bracket failed');
  out.modified={trail:R1.trail,changed,checks:R1.checks,live:R1.live,peak:R1.peak,oldWitnessSq:b,newWitnessSq:c,ratioSq:['725/1000','726/1000']};
  const gramAtOne=(input,groups)=>{
    const output=Array(input.length).fill(0n);
    for(const z of groups)for(const [i,t] of z.ix.entries())
      output[t]=sum(z.ix.map((s,j)=>input[s]*z.H[j][i]));
    return output;
  };
  const seed=gramAtOne(I[127],S), y=I.map(row=>dot(row,seed));
  const D=T.reduce((p,b)=>p*b.d/gcd(p,b.d),1n), x=Array(456).fill(0n);
  for(const z of T)for(const [j,t] of z.ix.entries())
    x[t]=sum(z.ix.map((k,i)=>y[k]*z.adj[i][j]))*(D/z.d);
  const inverseImage=input=>I[0].map((_,j)=>sum(input.map((v,k)=>v*I[k][j])));
  const form=(input,groups)=>{
    const a=poly();
    for(const z of groups){
      const q=z.ix.map(i=>input[i]), k=sum(q.map((w,j)=>w*dot(z.H[j],q)));
      ok(k>=0n,'negative Gram block');
      a[z.eps+2][0]+=k;
    }
    return a;
  };
  const [p,q]=endpoint(form(inverseImage(x),S),false);
  const [r,s]=endpoint(form(x,T),true), [u,v]=endpoint(g1.HS,true);
  ok(r>0n&&p*s>(740n*10n**20n)**2n*q*r&&u<(668n*10n**20n)**2n*v,'operator separation failed');
  const sparse=Array(456).fill(0n);
  for(const [k,n] of [[54,2],[55,2],[90,1],[122,-1],[123,1],[124,-1],[127,2],[156,-1],
                      [159,1],[160,1],[163,-2],[212,-1],[215,2],[244,1],[246,-1],[247,-2]])
    sparse[k]=BigInt(n);
  const [j,k]=endpoint(form(inverseImage(sparse),S),false);
  const [l,m]=endpoint(form(sparse,T),true);
  ok(l>0n&&j*m>(688n*10n**20n)**2n*k*l,'sparse witness separation failed');
  out.modified.forwardNorms=[forwardCertificate(F,S,T,4992n,4991n),forwardCertificate(R1.F,S,T,4998n,4997n)];
  out.modified.operatorSeparation={
    oldInverseLower:'7.4e22',newInverseUpper:'6.68e22',
    oldQuotientLower:Q(p*s,q*r),newHSSqUpper:[u,v],sparseQuotientLower:Q(j*m,k*l)
  };
  out.modified.metricInterval=metricInterval(F,R1.F,I,S,T,g1,x,form);
  out.modified.smallScale=[smallScaleLimit(F,R1.F,I,I1,S,T,g.HS[0],g1.HS[0]),smallScaleLimit(F,R1.F,I,I1,S,T,g.HS[0],g1.HS[0],360)];
 }
 return out;
}
if(require.main===module){
 const paths=process.argv.slice(2), modified=paths[0]==='--paired-witness-step';
 if(modified)paths.shift();
 ok(paths.length===pins.length,"usage: node this.js complementary.js integral.js exceptional.js clean.js complementary.json");
 const files=paths.map((path,i)=>{
  const raw=fs.readFileSync(path), hash=createHash("sha1").update("blob "+raw.length+"\0").update(raw).digest("hex");
  ok(hash===pins[i],"incorrect pinned blob "+path);return raw.toString("utf8");
 });
 console.log(JSON.stringify(main(files,modified),(_,x)=>typeof x==="bigint"?String(x):x,2));
}
