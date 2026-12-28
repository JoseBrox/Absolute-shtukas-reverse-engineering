"use strict";
const {f,q,add,mul,neg,gcd,tr,mm,show,inverse,det,Gi,Frows,B5}=require("./cp397-common-holds-for-complementary-observers");
const F=mm(Gi,tr(B5)),T=mm(B5,F),D=mm(F,inverse(T)),I=mm(B5,D);
I.forEach((r,i)=>r.forEach((v,j)=>{if(show(v)!==show(f(+(i===j))))throw Error("B-only right inverse");}));
const lcd=D.flat().map(x=>x[1]).reduce((a,b)=>a*b/gcd(a,b),1n);
const V=T.map(r=>r.map(x=>mul(f(12),x)));
if(lcd!==72202797375n||V.flat().some(x=>x[1]!==1n))throw Error("B-only certificate");
const detMod7=Number((det(V.map(r=>r.map(x=>x[0])))%7n+7n)%7n);
if(detMod7!==1)throw Error("7-unit certificate");

const M=inverse(T).map(r=>r.map(x=>mul(x,q(1,4)))), d=[1530,0,4335,4335,561108].map(f), w=[0,0,0,0,1].map(f);
const col=x=>x.map(y=>[y]);
const actual=mm(Frows,mm(D,col(d))).flat();
if(actual.some(x=>x[0]!==0n))throw Error("actual invisibility");
const g=[mm([d],mm(M,col(d)))[0][0],mm([d],mm(M,col(w)))[0][0],mm([w],mm(M,col(w)))[0][0]];
const expected=["6172650/1","3/1","209/56629645"];
if(g.some((x,i)=>show(x)!==expected[i]))throw Error("J Gram");
console.log(JSON.stringify({rawBOnlyDenominator:String(lcd),detCovarianceTimes12Mod7:detMod7,scaledCovariance:V.map(r=>r.map(x=>Number(x[0]))),JScaledPairings:g.map(show),dActualNamedOutput:actual.map(show)}));
