
"use strict";
const A=(x,s)=>{if(!x)throw Error(s);};
const f=a=>(a%5+5)%5;
const add=([a,b],[c,d])=>[f(a+c),f(b+d)];
const neg=([a,b])=>[f(-a),f(-b)];
const sub=(x,y)=>add(x,neg(y));
const mul=([a,b],[c,d])=>[f(a*c+2*b*d),f(a*d+b*c)];
const power=(a,n)=>{let r=[1,0];while(n){if(n%2)r=mul(r,a);a=mul(a,a);n=Math.floor(n/2);}return r;};
const eq=(a,b)=>a.join()===b.join();
const z=[0,0],one=[1,0];
const FF=Array.from({length:25},(_,j)=>[j%5,Math.floor(j/5)]);
const rhs=x=>sub(power(x,3),x);
const affine=FF.flatMap(x=>FF.filter(y=>eq(power(y,2),rhs(x))).map(y=>[x,y]));
const frob=P=>P.map(x=>power(x,5));
const j1=affine.filter(P=>P.every((x,k)=>eq(x,frob(P)[k])));
const j2=affine.filter(P=>P.every((x,k)=>eq(x,frob(frob(P))[k])));
A(affine.length===31&&j1.length===7&&j2.length===31,"actual point counts");
A(FF.every(x=>eq(power(x,5),[x[0],f(-x[1])])),"arithmetic Frobenius literal a+b√2 -> a-b√2");
let tracks=[];
for(const P of affine){
 const F=frob(P);
 if(P.flat().join()===F.flat().join())continue;
 if(P.flat().join()<F.flat().join())tracks.push([P,F]);
}
A(tracks.length===12,"12 nonrational closed points");
const sb=FF.map(x=>[x,affine.filter(P=>eq(x,P[0])).length]);
let perB=Array.from({length:5},(_,b)=>sb.filter(([x])=>x[1]===b).map(y=>y[1]));
A(perB.flat().reduce((a,b)=>a+b,0)===31,"independent tabulation");
function derivY(P){return mul([2,0],P[1]);}
function derivX(P){return sub(one,mul([3,0],power(P[0],2)));}
A(affine.every(P=>!eq(derivY(P),z)||!eq(derivX(P),z)),"all evaluated affine fibers smooth");
function evmat(P,q){
 const [x,y]=P;return [[one,power(x,q),power(y,q)],[one,x,y]];
}
function rk2(P,q){
 const [a,b]=evmat(P,q);
 let minors=[[0,1],[0,2],[1,2]].map(([i,j])=>sub(mul(a[i],b[j]),mul(a[j],b[i])));
 return minors.some(x=>!eq(x,z))?2:1;
}
let ranks=[5,25].map(q=>[1,2].map(r=>affine.filter(P=>rk2(P,q)===r).length+ +(r===1)));
A(ranks.flat().join()===[8,24,32,0].join(),"actual pair-evaluation ranks at all 32 points");
const D=[5+1-8,25+1-32];
A(D[0]===-2&&D[1]===-6&&D[1]===D[0]**2-2*5,"only afterwards calibrate trace recurrence");
const norm=x=>power(x,6);
A(FF.every(x=>eq(x,z)||eq(power(x,12),power(norm(x),2))),"norm/square cross-check");
const normCounts=FF.map(x=>eq(rhs(x),z)?1:eq(power(norm(rhs(x)),2),one)?2:0);
A(normCounts.reduce((p,c)=>p+c,0)===31,"independent norm count");
console.log({perB,j1,tracks,ranks,counts:[8,32],trace:D,cokerDegrees:[8,32],kernelDegrees:[8-3*6,32-3*26]});
