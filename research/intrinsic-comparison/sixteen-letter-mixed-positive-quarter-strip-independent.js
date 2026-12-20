#!/usr/bin/env node
"use strict";
// Independent binary fixed-point outward Gaussian and bin verification.
function replay(){
const F=1n<<120n, I=(lo,hi=lo)=>[lo,hi], Z=I(0n), O=I(F), ck=(c,s)=>{if(!c)throw Error(s)};
function fl(a,b){ck(b>0n,"denominator");return a>=0n?a/b:-((-a+b-1n)/b);}
const cl=(a,b)=>-fl(-a,b), R=(a,b=1)=>I(fl(BigInt(a)*F,BigInt(b)),cl(BigInt(a)*F,BigInt(b)));
const lo=A=>A[0],hi=A=>A[1],min=A=>A.reduce((r,x)=>x<r?x:r),max=A=>A.reduce((r,x)=>x>r?x:r);
const add=(A,B)=>I(lo(A)+lo(B),hi(A)+hi(B)),neg=A=>I(-hi(A),-lo(A)),sub=(A,B)=>add(A,neg(B));
const mul=(A,B)=>{const a=A.flatMap(x=>B.map(y=>x*y));return I(fl(min(a),F),cl(max(a),F));};
const div=(A,B)=>{ck(lo(B)>0n,"division interval contains zero");const c=A.flatMap(x=>B.map(y=>I(fl(x*F,y),cl(x*F,y))));return I(min(c.map(lo)),max(c.map(hi)));};
const prod=(...A)=>A.reduce(mul,O);
function isq(x){if(x===0n)return 0n;let l=0n,h=1n;while(h*h<=x)h*=2n;while(h-l>1n){let m=(l+h)>>1n;if(m*m<=x)l=m;else h=m;}return l;}
const sq=A=>{ck(lo(A)>=0n,"sqrt negative");let b=isq(hi(A)*F);return I(isq(lo(A)*F),b*b===hi(A)*F?b:b+1n);};
function atan(q){
 const z=R(1,q*q);let v=R(1,q),s=Z;
 for(let j=0;j<34;j++){const a=div(v,R(2*j+1));s=add(s,j%2?neg(a):a);v=mul(v,z);}
 return add(s,I(0n,hi(div(v,R(69)))));
}
const PI=sub(mul(R(16),atan(5)),mul(R(4),atan(239))), c=div(O,sq(mul(R(2),PI)));
function exPos(x){
 ck(x>=0n,"exPos negative");const X=I(x);let t=O,y=O;
 for(let k=1;k<=86;k++){t=div(mul(t,X),R(k));y=add(y,t);}
 const q=div(X,R(87));ck(hi(q)<F,"exponential remainder nongeometric");
 return add(y,I(0n,hi(div(mul(t,q),sub(O,q)))));
}
function exPoint(x){return x>=0n?exPos(x):div(O,exPos(-x));}
const exp=A=>I(lo(exPoint(lo(A))),hi(exPoint(hi(A))));
function integ(A,c){
 ck(lo(A)>=0n,"Gaussian integral negative argument");
 const x=prod(A,A,c);let v=O,y=Z;
 ck(hi(x)<89n*F,"alternating tail not yet decreasing");
 for(let j=0;j<88;j++){const a=div(v,R(2*j+1));y=add(y,j%2?neg(a):a);v=div(mul(v,x),R(j+1));}
 return mul(A,add(y,I(0n,hi(div(v,R(177))))));
}
const phi=A=>mul(c,exp(neg(div(mul(A,A),R(2))))), tail=A=>sub(R(1,2),mul(c,integ(A,R(1,2)))),
 q=A=>mul(R(2),tail(A)), Q=A=>sub(O,q(A));
function log(a){
 const z=R(a-1,a+1),t=mul(z,z);let p=z,v=Z;
 for(let j=0;j<70;j++){v=add(v,div(p,R(2*j+1)));p=mul(p,t);}
 return mul(R(2),add(v,I(0n,hi(div(p,mul(R(141),sub(O,t)))))));
}
let passes=0;const strict=(A,B,s)=>{ck(hi(A)<lo(B),s);passes++;}, num=x=>Number(x)/Number(F);
const tau=sq(div(mul(R(3),log(3)),mul(R(8),log(2)))), rho=sq(sub(O,mul(tau,tau))), k=div(rho,tau);
const tl=R(770,1000),th=R(772,1000),rl=R(636,1000),rh=R(638,1000),kl=R(823,1000),kh=R(829,1000);
[[tl,tau],[tau,th],[rl,rho],[rho,rh],[kl,k],[k,kh],[c,R(2,5)]].forEach(([a,b],j)=>strict(a,b,"standard native parameters "+j));

const R0=R(171,50), cap=R(16,5), mfrac=R(999996,1000000), A0=R(553,500), a=R(69,100), al=div(R(1,4),th), be=div(rl,th);
strict(div(R(8),R(936,1000)),prod(R(7,10),sq(mul(R(2),PI)),kl,R(5),div(O,th)),"forced positive-native tail versus b");
strict(div(c,sub(R(1,2),mul(R(4,100),c))),div(mul(rl,R(5)),mul(th,th)),"forced negative-native tail decreases");
strict(O,mul(R(1112,1000),mfrac),"old central leftover coefficient");
strict(div(R(2228,1000),tl),cap,"old Gaussian branch on u≤0");
strict(cap,prod(R(1112,1000),sq(mul(R(2),PI)),kl,R0,div(O,th)),"cap branch on retained right core");
strict(mul(cap,tail(R0)),R(1,100),"retained right core survival");
strict(div(mul(R(4,3),add(O,mul(cap,R(314621,1000000)))),mul(mfrac,cap)),R(8365,10000),"retained right marginal ratio on core");
strict(div(O,R(1516,1000)),R(8365,10000),"retained right marginal ratio on tail");
const low=prod(mfrac,R(32,100),tail(R(292,100)),phi(R(352,100)));
strict(mul(kh,R(352,100)),R(292,100),"band B lower argument");
strict(R(4,10000000),low,"uniform retained right threshold mass");
strict(mul(R(32,100),div(phi(R(6)),R(6))),R(4,10000000000),"retained left total mass");
const L0=sub(div(integ(a,O),PI),mul(Q(a),phi(a))),d=sq(add(O,mul(be,be))),
 I1=sub(mul(phi(a),tail(add(al,mul(be,a)))),prod(div(be,d),phi(div(al,d)),tail(add(mul(d,a),div(mul(al,be),d))))) ,
 baseline=prod(div(R(8),sq(PI)),add(mul(R(374,1000),L0),I1));
const tm=prod(add(R(6),R(1,6)),phi(R(6)));
strict(R(31,100),phi(a),"baseline Q column slope");
strict(add(tail(al),mul(R(2),tm)),R(374,1000),"baseline left conditional envelope");
strict(div(tail(add(al,mul(be,a))),Q(a)),R(366,1000),"baseline seam");
strict(baseline,R(1625,10000),"baseline retained-right averaged Q reserve");

const t=R(1,6),cs=mul(A0,mfrac);
strict(A0,prod(cap,tl,tail(mul(kh,t)),exp(div(prod(kl,t,kl,t),R(2)))),"central Q template lower on u≤1/6");
strict(exp(div(prod(rh,t,R(7,100)),mul(tl,tl))),mul(cs,q(R(7,100))),"small-x zero central remainder");
strict(R(9,100),phi(R(17,10)),"early Q column slope");
strict(mul(R(6),tm),R(1,1000000),"whole eligible Q low exterior");
strict(div(tail(div(sub(mul(rl,R(17,10)),t),th)),Q(R(17,10))),R(131,1000),"native Q tail at x≥1.7");

function series(A){
 let u=I(hi(A)>0n?hi(A):0n);ck(hi(u)<F,"positive-part integral series argument");
 let p=u,v=Z;
 for(let j=2;j<=57;j++){p=mul(p,u);v=add(v,div(p,R(j*(j-1))));}
 return add(v,I(0n,hi(div(mul(p,u),mul(R(58*57),sub(O,u))))));
}
const step=R(1,200),M=div(O,sub(O,div(prod(rh,t,step),mul(tl,tl))));
let worst={j:0,m:0n};
for(let j=14;j<340;j++){
 const l=R(j,200),h=R(j+1,200), z=mul(kl,l),
 E=exp(sub(div(prod(kh,l,t),tl),div(mul(z,z),R(2)))),D=div(mul(cs,q(h)),M),
 b=add(div(prod(R(2,5),M,E,series(sub(O,div(D,E)))),mul(z,Q(l))),R(1,1000000));
 strict(b,R(16,100),"uniform central x bin "+j);
 if(hi(b)>worst.m)worst={j,m:hi(b)};
}
return {checks:passes, independentXBins:326, baselineUpper:num(hi(baseline)), pointwiseUpper:num(worst.m), worstLeft:worst.j/200,
 marginalMassAtRLower:num(lo(low)), positiveDifference:R0.map(num),
 details:"Binary fixed-point math with independent tighter grid; functions use integers throughout."};
}
if(typeof process!=="undefined"&&process.argv[1]&&require.main===module)console.log(JSON.stringify(replay(),null,2));
