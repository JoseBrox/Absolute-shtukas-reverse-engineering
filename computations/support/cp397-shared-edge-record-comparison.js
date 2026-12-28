"use strict";
const {f,q,add,mul,neg,gcd,show,tr,inverse,Frows,B5,provisional,Wsrc,mm:mulMat}=require("./cp397-common-holds-for-complementary-observers");
const eq=(a,b)=>{if(JSON.stringify(a)!==JSON.stringify(b))throw Error(JSON.stringify({got:a,expected:b}));};
const ids=[0,1,2,3],perm=a=>a.length?a.flatMap((x,i)=>perm(a.filter((_,k)=>i!==k)).map(t=>[x,...t])):[[]];
const tags=perm(ids).map(t=>t.join(""));
const zNames=["0123/2/0","0123/2/1","0132/2/0","0132/2/1"];
const pinTags=["0123","1023","2013","3012"], r=[93,110,111,117];
const shapes=[[2,1],[2,1],[2,1],[1,1]], pins=new Map(), ax=(s,t,k)=>[s,t,k].join(",");
const cycle=["01","12","23","03"], read=[[2,1,0,0],[0,2,1,0],[0,0,2,1],[1,0,0,1]];
for(let i=0;i<4;i++)for(let k=0;k<2;k++){
 const j=(i+1)%4;
 pins.set(ax(i,j,k),k<shapes[i][0]);
 pins.set(ax(j,i,k),k<shapes[i][1]);
}
const raw=[];
for(const d of tags){
 const s=+d[0];
 const w=[0,0,0,0];w[s]=1+tags.filter(t=>+t[0]===s).indexOf(d);
 raw.push({s,name:d,source:d,w,edge:-1});
 for(let t=0;t<4;t++)if(t!==s)for(let k=0;k<2;k++){
   const name=d+"/"+t+"/"+k, p=pins.get(ax(s,t,k)), mon=w.slice();mon[t]=7+2*s+k;
   raw.push({s,name,source:p===undefined?name:p?d:"",w:mon,edge:p?cycle.indexOf([s,t].sort().join("")):-1});
 }
}
eq(new Set(raw.map(x=>x.w.join(","))).size,168);
const lab=(sites,w)=>{
 if(!sites)return w.every((j,i)=>j<7||(j-7>>1)===(i+2)%4);
 return w.every((j,i)=>{
  if(!sites.includes(i))return j===0;
  if(j===0)return false;
  return j<7||sites.includes((j-7)>>1);
 });
};
const select=[null,...cycle.map(x=>x.split("").map(Number))];
let norm=f(0),lcd=1n,nz=[];
for(let col=0;col<4;col++){
 const a=read[1][col],g=read[0][col]+4*read[3][col];
 const P=[q(0),q(a,85),q(-2*a,85),q(-a,51)];
 const X=ids.map(i=>+(i===col));
 const t=Object.fromEntries(tags.map(d=>[d,d===pinTags[+d[0]]?P[+d[0]]:mul(q(1,5),add(f(X[+d[0]]),mul(f(-1),P[+d[0]])))]));
 zNames.forEach((v,j)=>t[v]=q(17*g*r[j],46759));
 let count=0,y=ids.map(()=>f(0));
 for(const row of raw){
  const u=t[row.source]||f(0);if(!u[0])continue;
  const accepted=select.flatMap((k,i)=>lab(k,row.w)?[i]:[]);
  eq(accepted,[row.edge+1]);
  if(accepted[0])y[accepted[0]-1]=add(y[accepted[0]-1],u);
  lcd=lcd*u[1]/gcd(lcd,u[1]);
  norm=add(norm,mul(u,u));count++;
 }
 eq(y.map(show),read.map(r=>show(f(r[col]))));nz.push(count);
}
eq(nz,[24,70,66,19]);
eq(show(norm),"13319008/3974515");
eq(lcd.toString(),"59617725");
eq(show(mul(norm,f(lcd*lcd))),"11910734343252000/1");
eq(read[0].map((_,j)=>4*read[0][j]-2*read[1][j]+read[2][j]-read[3][j]),[7,0,0,0]);
const A=[[1,0],[0,1],[0,-2],[0,4]], C=[[1,0],[-2,0],[0,1],[-1,0]];
const mm=(M,N)=>M.map(row=>N[0].map((_,j)=>row.reduce((s,v,i)=>s+v*N[i][j],0)));
eq(mm(read,A),[[2,1],[0,0],[0,0],[1,4]]);
eq(mm(read,C),[[0,0],[-4,1],[-1,2],[0,0]]);
console.log(JSON.stringify({axes:raw.length,nz,lcd:lcd.toString(),squaredNorm:show(norm)}));

const w=[4,4,4,3], psi=[q(0),q(1,85),q(-2,85),q(-1,51)], ell=[0,2,1,0];
const g=[6,1,0,4], l=[-153,-18,21,-36];
const sum=vs=>vs.reduce(add,f(0)), sub=(x,y)=>add(x,neg(y));
const V=psi.map(v=>ell.map(x=>mul(v,f(x))));
const E=ids.map(i=>ids.map(j=>sum([
 ...ids.map(t=>mul(f(w[t]),add(mul(V[t][i],V[t][j]),
     mul(q(1,5),mul(sub(f(+(i===t)),V[t][i]),sub(f(+(j===t)),V[t][j])))))),
 q(289*g[i]*g[j],46759), q(l[i]*l[j],86190)])));
const rdet=A=>A.length===1?A[0][0]:sum(A[0].map((x,j)=>mul(j%2?neg(x):x,rdet(A.slice(1).map(r=>r.filter((_,k)=>k!==j))))));
eq(show(rdet(E)),"850466069/1460202250");
const M=read.map(r=>r.map(f)), S=mulMat(mulMat(M,inverse(E)),tr(M));
eq(show(rdet(S)),"71549910250/850466069");
function red(x,p){
 const mod=z=>Number((z%BigInt(p)+BigInt(p))%BigInt(p));
 const den=mod(x[1]),inv=ids.concat([4,5,6]).find(u=>u*den%p===1);
 if(inv===undefined)throw Error("nonintegral at "+p);
 return mod(x[0])*inv%p;
}
const mods=[2,7].map(p=>S.map(r=>r.map(v=>red(v,p))));
eq(mods,[[[1,0,0,0],[0,1,1,0],[0,1,0,1],[0,0,1,1]],[[3,6,1,1],[6,2,0,6],[1,0,6,3],[1,6,3,2]]]);
for(const [p,B] of [[2,mods[0]],[7,mods[1]]])for(const [i,j] of [[1,2],[0,3]]){
 if(!ids.some(k=>ids.some(l=>(B[i][k]*B[j][l]-B[i][l]*B[j][k])%p)))throw Error("nononto short");
}
console.log(JSON.stringify({detGram:show(rdet(E)),detDualPacket:show(rdet(S)),shortUnitMinors:true}));

const s=24939917473425n,sS=S.map(row=>row.map(x=>mul(f(s),x)));
eq(sS.every(r=>r.every(x=>x[1]===1n)),true);
const y=M.map(r=>r[0]), T=sS.map((r,i)=>r.concat([mul(f(s),y[i])]));
const Minv=inverse(M), coeff=mulMat(Minv,T);
const subsets=ids.concat([4]).map(i=>ids.concat([4]).filter(j=>j!==i));
for(const p of [2,7]){
 for(const r of coeff)for(const v of r)red(v,p);
 if(!subsets.some(Is=>red(rdet(coeff.map(r=>Is.map(j=>r[j]))),p)!==0))throw Error("augmented chart not onto");
}
const V0={"0321":1,"3021":17,"3210":-17,"0123/2/0":-6,"0123/2/1":6};
const v0raw=[...tags,...zNames].map(d=>[f(V0[d]||0)]);
eq(mulMat([...B5,...provisional,Wsrc],v0raw).flat().map(show),Array(10).fill('0/1'));
const u=raw.map(row=>V0[row.source]||0);
eq(u.reduce((a,x)=>a+x*x,0),1810);
eq(ids.map(i=>u.reduce((a,x,j)=>a+(raw[j].edge===i?x:0),0)),[2,0,0,1]);
const trace=ids.reduce((x,i)=>add(x,S[i][i]),f(0));
console.log(JSON.stringify({referenceCommonDenominator:String(s),rawAddedNormSquared:1810,dualTrace:show(trace),augmentedOntoAt2And7:true}));
