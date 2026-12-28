"use strict";
const {f,q,add,mul,neg,gcd,show,mm,Frows,B5,provisional,Wsrc}=require("./cp397-common-holds-for-complementary-observers");
const eq=(a,b)=>{if(JSON.stringify(a)!==JSON.stringify(b))throw Error(JSON.stringify({got:a,expected:b}));};
const ids=[0,1,2,3],perm=a=>a.length?a.flatMap((x,i)=>perm(a.filter((_,k)=>i!==k)).map(t=>[x,...t])):[[]];
const tags=perm(ids).map(t=>t.join(""));
const z=["0123/2/0","0123/2/1","0132/2/0","0132/2/1"];
const pin=["0123","1023","2013","3012"],w=[4,4,4,3];
const r=[[184,-184,204,-204,0],[220,-220,220,-220,0],[0,0,0,0,0],[9,-9,0,0,0]];
const qrow=[-153,-18,21,-36], gr=[6,1,0,4], rz=[93,110,111,117];
const sub=(x,y)=>add(x,neg(y)),sum=a=>a.reduce(add,f(0)),dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
const rs={};ids.forEach(i=>tags.filter(t=>+t[0]===i&&t!==pin[i]).forEach((t,j)=>rs[t]=r[i][j]));
const raw=(X,both)=>{
 const a=2*X[1]+X[2], P=[f(0),q(a,85),q(-2*a,85),q(-a,51)];
 return tags.map(t=>{
   const i=+t[0];
   if(t===pin[i])return P[i];
   const u=mul(q(1,5),sub(f(X[i]),P[i]));
   return both?sub(u,q(dot(qrow,X)*rs[t],86190*w[i])):u;
 }).concat(rz.map(r=>q(17*r*dot(gr,X),46759)),Array(44).fill(f(0)));
};
const weights=tags.map(t=>w[+t[0]]).concat(Array(48).fill(1));
const inner=(x,y)=>sum(x.map((v,i)=>mul(f(weights[i]),mul(v,y[i]))));
const rays=[[1,0,0,0],[1,-2,4,-8],[1,-2,4,-1]];
const v=rays.map(x=>raw(x,false));
eq(v.map(x=>show(inner(x,x))),[show(add(q(4,5),q(10404,46759))),show(add(q(276,5),q(226576,46759))),"87/5"]);
eq(show(inner(v[1],v[2])),"108/5");
let lcd=1n;
for(const i of ids)for(const [,d] of raw(ids.map(j=>+(i===j)),true))lcd=lcd*d/gcd(lcd,d);
eq(String(lcd),"20150791050");
const corrections=[[0,0,-1,-1,2],[-1,-1,1,1,0],[0,0,0,0,0],[-1,-1,0,0,2]];
const rc={};ids.forEach(i=>tags.filter(t=>+t[0]===i&&t!==pin[i]).forEach((t,j)=>rc[t]=corrections[i][j]));
const d=tags.map(t=>q(rc[t]||0,2)).concat(Array(48).fill(f(0)));
const hrows=[...B5,...provisional,Wsrc];
const normExpected=["131368768948462258702","6172031699420529084202","1766347152839241899077"];
const tagHalf=["0231","0312","1032","1203","1230","1302","3021","3102"];
for(const [i,X] of rays.entries())for(const n of [1,3,5,15,19,41]){
 const m0=lcd/2n*BigInt(n),u=raw(X,true).map(x=>mul(x,f(m0)));
 eq(u.flatMap((v,i)=>v[1]===2n?[tags[i]]:[]),tagHalf);
 const k=u.map((x,j)=>add(x,d[j]));
 eq(k.every(x=>x[1]===1n),true);
 eq(mm(hrows,k.slice(0,28).map(x=>[x])).flat().map(show),Array(10).fill("0/1"));
 eq(mm(Frows,k.slice(0,28).map(x=>[x])).flat().map(show),
    [2*X[0]+X[1],2*X[1]+X[2],2*X[2]+X[3],X[3]+X[0]].map(y=>show(f(BigInt(y)*m0))));
 eq(show(sub(inner(k,k),inner(u,u))),"29/2");
 if(n===1)eq(show(inner(k,k)),normExpected[i]+"/1");
}
const enumerate=(i)=>{
 const pairs=[];const d=corrections[i];
 function rec(v,s,n){
  if(v.length===5){if(!s)pairs.push([dot(r[i],v),n]);return;}
  for(let k=-4;k<=4;k++)if((k-d[v.length])%2===0&&n+w[i]*k*k<=58)rec([...v,k],s+k,n+w[i]*k*k);
 }
 rec([],0,0);return pairs;
};
const [A,B,C]=[0,1,3].map(enumerate);
eq([A.length,B.length,C.length],[38,22,52]);
let min=Infinity,triples=0;
for(const [r0,c0] of A)for(const [r1,c1] of B)for(const [r2,c2] of C)if(r0+r1+r2===0){triples++;min=Math.min(min,c0+c1+c2);}
eq([triples,min],[192,58]);
console.log(JSON.stringify({rawAxes:72,physicalAxes:168,leastDenominator:String(lcd),floorTwiceCorrection:min,squaredDebit:"29/2",sharpRayChecks:18}));
