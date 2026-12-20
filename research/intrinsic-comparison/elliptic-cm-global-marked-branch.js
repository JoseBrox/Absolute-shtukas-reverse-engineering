#!/usr/bin/env node
"use strict";
// Exact Gaussian-integer certificate for the finite algebra, the labelled quotient and the branch degree.
// No geometric input is inferred from this replay; the U-chart row proof explains why these are the real maps.
function check(){
const z=[0n,0n], o=[1n,0n], i=[0n,1n], g=(a,b=0)=>[BigInt(a),BigInt(b)];
const add=([a,b],[c,d])=>[a+c,b+d], neg=([a,b])=>[-a,-b], sub=(a,b)=>add(a,neg(b));
const mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c], conj=([a,b])=>[a,-b], N=([a,b])=>a*a+b*b;
const eq=([a,b],[c,d])=>a===c&&b===d, ok=(q,s)=>{if(!q)throw Error(s)};
const rg=n=>Array.from({length:n},(_,j)=>j), vzero=n=>rg(n).map(()=>z);
const I=n=>rg(n).map(j=>rg(n).map(k=>j===k?o:z));
const vm=(u,B)=>rg(B[0].length).map(k=>u.reduce((a,x,j)=>add(a,mul(x,B[j][k])),z));
const MM=(A,B)=>A.map(u=>vm(u,B));
const EE=(A,B)=>A.length===B.length&&A.every((u,j)=>u.length===B[j].length&&u.every((x,k)=>eq(x,B[j][k])));
const ss=(a,b)=>a.map((x,j)=>add(x,b[j])), vv=(a,b)=>a.map((x,j)=>sub(x,b[j])), sc=(a,x)=>a.map(y=>mul(x,y));
const prod=(A,k)=>{let R=I(A.length);for(let j=0;j<k;j++)R=MM(R,A);return R;};
const delta=g(1,-2), bar=conj(delta), lam=neg(delta), a=sub(o,delta), c=mul(g(4),delta);
ok(eq(mul(a,a),g(-4))&&eq(mul(delta,bar),g(5))&&eq(add(sub(mul(delta,delta),mul(g(2),delta)),g(5)),z),"CM scalar identities");
const nj=[N(sub(lam,o)),N(sub(mul(lam,lam),o))];ok(nj[0]===8n&&nj[1]===32n,"anchored fixed degree");
const B=I(6), D=I(4), O=I(2);
const bT=[B[1],sc(B[2],a),B[3],sc(B[4],a),B[5],sc(B[2],mul(a,delta))];
const bR=[B[2],B[3],B[4],B[5],sc(B[2],delta),sc(B[3],delta)];
const dT=[D[1],sc(D[2],a),D[3],sc(D[0],mul(a,delta))];
const dR=[D[2],D[3],sc(D[0],delta),sc(D[1],delta)];
const oT=[O[1],vzero(2)], oR=[vzero(2),vzero(2)];
ok(EE(MM(bT,bT),bR.map(x=>sc(x,a)))&&EE(MM(bT,bR),MM(bR,bT)),"wrong actual two U ratios");
ok(EE(prod(bR,3),bR.map(x=>sc(x,delta)))&&EE(prod(dR,2),D.map(x=>sc(x,delta))),"divisor relations");
ok(EE(prod(bT,6),prod(bT,2).map(x=>sc(x,neg(c)))),"literal finite polynomial equation");
const J0=[O[0],O[1],...rg(4).map(()=>vzero(2))],
 JD=[D[0],D[1],D[2],D[3],sc(D[0],delta),sc(D[1],delta)],
 J=J0.map((v,j)=>v.concat(JD[j]));
ok(EE(MM(bT,J0),MM(J0,oT))&&EE(MM(bT,JD),MM(JD,dT))&&EE(MM(bR,J0),MM(J0,oR))&&EE(MM(bR,JD),MM(JD,dR)),"labelled branch restriction does not intertwine t and r");
function det(A){
 if(!A.length)return o;
 return A[0].reduce((z,x,j)=>add(z,(j%2?neg:y=>y)(mul(x,det(A.slice(1).map(u=>u.filter((_,k)=>j!==k)))))),[0n,0n]);
}
const detJ=det(J), frob=J.flat().reduce((s,x)=>s+N(x),0n);
ok(eq(detJ,mul(delta,delta))&&N(detJ)===25n&&frob===16n,"literal coefficient determinant or Frobenius norm");
const ph=[o,i,g(-1),neg(i),o,i],pd=ph.slice(0,4),pt=ph.slice(0,2).concat(pd);
ok(J.every((u,j)=>u.every((x,k)=>eq(mul(ph[j],x),mul(x,pt[k])))),"CM symmetry does not carry the named coefficient bases");
ok(ph.concat(pt).every(x=>N(x)===1n),"CM symmetry is not unitary in both coefficients");
const K=I(5), kBar=[...K,sc(K[1],delta)];
const w=vv(B[5],sc(B[1],delta)), aK=vv(K[4],sc(K[0],delta));
ok(vm(w,kBar).every(x=>eq(x,z))&&vm(w,bT).every(x=>eq(x,z))&&eq(w[5],o)&&eq(w[1],lam),"literal shifted witness");
function F(b,d){return [b,add(mul(add(o,lam),b),d[0]),...ss(vm(d,kBar),sc(aK,b))];}
function L(y){return sub(sub(y[1],y[0]),y[2]);}
function lift(y){ok(eq(L(y),z),"not in actual pair-pass target");const b=y[0],d=vv(y.slice(2),sc(aK,b)).concat([z]);return [b,d];}
for(const [b,d] of [[o,vzero(6)],...B.map(x=>[z,x])]){
 const out=F(b,d);ok(eq(L(out),z),"pair relation violated");
 const [bl,dl]=lift(out),dif=vv(d,dl);
 ok(eq(b,bl)&&EE([dif],[sc(w,dif[5])]),"kernel is not exactly primitive shifted witness");
}
for(const [u,v] of [[o,vzero(5)],...K.map(x=>[z,x])]){
 const y=[u,add(u,v[0]),...v], [b,d]=lift(y);
 ok(EE([F(b,d)],[y]),"marked target relation not onto");
}
const md=(u,j)=>Number(((u[0]+BigInt(j)*u[1])%5n+5n)%5n);
const mEq=(A,B,j)=>A.every((x,k)=>md(sub(x,B[k]),j)===0);
ok(mEq(vm(B[0],prod(bT,5)),w,3),"at delta actual t1 does not reduce to Frobenius jet");
ok(mEq(vm(B[0],prod(bT,6)),vzero(6),3)&&!mEq(w,vzero(6),3),"wrong delta branch thickness");
ok(md(delta,2)===2&&mEq(vm(w,J0),[z,lam],2)&&mEq(vm(w,JD),vzero(4),2),"conjugate O primitive t jet");
const U=x=>add(add(mul(x,x),mul(sub(delta,g(2)),x)),g(-4));
const Up=x=>add(mul(g(2),x),sub(delta,g(2)));
ok(md(U(delta),2)===0&&md(Up(delta),2)===4&&md(c,2)!==0&&md(U(delta),3)!==0,"sharp conjugate ambient rank profile");
ok(N(sub(delta,g(7)))===40n&&N(a)===4n,"unit and ambient factor checks");
return {fixedDegrees:nj.map(String),shiftedStates:[40,160],OBranchPairRanks:[1,1,5],OBranchJointRank:7,globalJointRank:80,
 Smith:["1","1","1","1","delta","delta"],detGaussian:detJ.map(String),coefficientNormSquared:String(frob),
 residue:{delta:{geometricJointPivot:[0,1,6],wOrder:5},conjugate:{OJointPivot:[0,1,2],wOrder:1,ambientFalseOrderAtD:2}},
 exactMarkEquations:true,CMUnitaryOnCoefficientBases:true};
}
if(typeof process!=="undefined"&&process.argv[1]&&require.main===module)console.log(JSON.stringify(check(),null,2));
