"use strict";
// Node.js — exact integer interval checks for the native retained-right sign theorem.
const S=10n**36n, Z=[0n,0n], O=[S,S];
function fd(a,b){if(b<0n)return fd(-a,-b);return a>=0n?a/b:-((-a+b-1n)/b);}
const cd=(a,b)=>-fd(-a,b),i=(a,b=a)=>[a,b], r=(a,b=1)=>i(fd(BigInt(a)*S,BigInt(b)),cd(BigInt(a)*S,BigInt(b)));
const neg=a=>[-a[1],-a[0]], add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>add(a,neg(b));
function mul(a,b){const k=a.flatMap(x=>b.map(y=>x*y));return i(fd(k.reduce((a,b)=>a<b?a:b),S),cd(k.reduce((a,b)=>a>b?a:b),S));}
function div(a,b){if(b[0]<=0n)throw Error('nonpositive denominator');const k=a.flatMap(x=>b.map(y=>[fd(x*S,y),cd(x*S,y)]));return i(k.map(z=>z[0]).reduce((a,b)=>a<b?a:b),k.map(z=>z[1]).reduce((a,b)=>a>b?a:b));}
const isq=a=>{if(a<2n)return a;let s=1n<<BigInt(1+Math.ceil(a.toString(2).length/2));for(;;){let x=(s+a/s)/2n;if(x>=s)return s;s=x;}};
const root=a=>{const x=isq(a[0]*S),y=isq(a[1]*S);return i(x,y*y===a[1]*S?y:y+1n);};
function atan(q){const a=r(1,q),z=mul(a,a);let v=a,t=Z;
 for(let j=0;j<20;j++){const u=div(v,r(2*j+1));t=j%2?sub(t,u):add(t,u);v=mul(v,z);}
 return add(t,i(0n,div(v,r(41))[1]));
}
const Pi=sub(mul(r(16),atan(5)),mul(r(4),atan(239))), rtPi=root(Pi),C=div(O,root(mul(r(2),Pi)));
function expm(a){if(a[0]<0n||a[1]>2n*S)throw Error("exp domain");let t=O,x=Z;for(let j=0;j<26;j++){x=j%2?sub(x,t):add(x,t);t=div(mul(t,a),r(j+1));}return add(x,i(0n,t[1]));}
function prim(x,c){const z=mul(mul(x,x),c);if(x[0]<0n||z[1]>2n*S)throw Error("CDF domain");let t=x,a=Z;
 for(let j=0;j<26;j++){const u=div(t,r(2*j+1));a=j%2?sub(a,u):add(a,u);t=div(mul(t,z),r(j+1));}
 return add(a,i(0n,div(t,r(53))[1]));
}
const phi=x=>mul(C,expm(div(mul(x,x),r(2))));
const T=x=>sub(r(1,2),mul(C,prim(x,r(1,2))));
const q=x=>sub(O,mul(r(2),T(x)));
const less=(a,b,label)=>{if(a[1]>=b[0])throw Error(label); out.push([label,Number(a[1])/Number(S),Number(b[0])/Number(S)]);};
function product(L){return L.reduce(mul,O);}
const out=[],a=r(69,100),alp=r(125,386),bet=r(159,193),d=root(add(O,mul(bet,bet))),Ha=r(374,1000);
less(add(T(alp),r(1,10000)),Ha,"low h envelope");
less(div(T(add(alp,mul(bet,a))),q(a)),Ha,"right seam envelope");
less(r(31,100),phi(a),"qQ lower slope");
less(div(mul(r(4),add(r(6),r(1,6))),r(5*100000)),r(1,10000),"small left exterior conditional mass");
let power=1n;for(let j=0;j<7;j++)power*=18n;
if(power<=100000n*5040n)throw Error("exponential 18 lower Taylor coefficient");
const L0=sub(div(prim(a,O),Pi),mul(q(a),phi(a)));
const I1=sub(mul(phi(a),T(add(alp,mul(bet,a)))),
 product([div(bet,d),phi(div(alp,d)),T(add(mul(a,d),div(mul(alp,bet),d)))]));
const bound=mul(div(r(8),rtPi),add(mul(Ha,L0),I1));
less(bound,r(1625,10000),"conditional quarter complement");
less(div(r(8),r(936,1000)),mul(r(7,10),product([r(5,2),r(823,1000),r(5),r(1000,772)])),"native high mix versus forced Gaussian");
less(r(1,100),div(r(3),r(13)),"forced high/low coefficient positivity");
less(r(9,10),div(r(636*5,1000),mul(r(772,1000),r(772,1000))),"decreasing positive-Y forced low native ratio");
less(O,mul(r(1112,1000),r(999996,1000000)),"central Gaussian branch leftover bound");
less(mul(r(32,10),div(r(4,10),r(3*50))),r(1,100),"A_R cap");
let E45=r(1), z45=r(1);for(let j=1;j<=6;j++){z45=div(mul(z45,r(9,2)),r(j));E45=add(E45,z45);}less(r(50),E45,"exp 4.5 lower");
less(div(mul(r(2),r(1114,1000)),r(770,1000)),r(32,10),"template Gaussian branch below zero");
less(r(32,10),product([r(1112,1000),r(5,2),r(823,1000),r(171,50),r(1000,772)]),"template capped branch on R");
less(div(product([r(4,3), add(O,mul(r(32,10),r(314621,1000000)))]),product([r(32,10),r(999996,1000000)])),r(8365,10000),"central retained marginal divided by m-infinity");
less(div(r(4),mul(r(4),r(1516,1000))),r(8365,10000),"exterior retained marginal divided by m-infinity");
const L=r(292,100),Y=r(88,25);
less(mul(r(829,1000),Y),L,"tail lower Mills argument");
let E105=O,z105=O;
for(let j=1;j<=51;j++){z105=div(mul(z105,r(21,2)),r(j));E105=add(E105,z105);}
const tail105=div(mul(z105,div(r(21,2),r(52))),sub(O,div(r(21,2),r(52))));
less(add(E105,tail105),r(37000),"exp10.5 upper");
const exponent=div(add(mul(L,L),mul(Y,Y)),r(2));
less(exponent,r(21,2),"m-infinity band exponential");
const bLower=div(product([r(999996,1000000),r(32,100),L]),
                    product([add(O,mul(L,L)),r(2),Pi,r(37000)]));
less(r(4,10000000),bLower,"m-infinity band lower bound");
let E18=O,z18=O;
for(let j=1;j<=37;j++){z18=div(mul(z18,r(18)),r(j));E18=add(E18,z18);}
less(r(60000000),E18,"exp18 lower");
less(div(product([r(32,100),r(4,10)]),r(6*60000000)),r(4,10000000000),"retained negative tagging probability");

const tp=r(1,6),Ahat=r(553,500),cstar=mul(Ahat,r(999996,1000000)),klo=r(823,1000),khi=r(829,1000),rhoHi=r(638,1000),tauLo=r(770,1000);
const ept=x=>x>=0n?div(O,expm(i(x))):expm(i(-x));
const eup=a=>i(ept(a[1])[1]),elow=a=>i(ept(a[0])[0]),hi=a=>i(a[1]);
const rate=div(mul(rhoHi,tp),mul(tauLo,tauLo)), invshift=s=>div(O,sub(O,mul(rate,s)));
const cbranch=product([r(32,10),tauLo,T(mul(khi,tp)),elow(div(mul(mul(klo,tp),mul(klo,tp)),r(2)))]);
less(Ahat,cbranch,"actual template lower on u≤1/6");
less(Ahat,r(1112,1000),"actual template Gaussian lower");
less(invshift(r(7,100)),mul(cstar,mul(r(2),T(r(7,100)))),"zero central Q lower mass at x≤.07");
less(r(9,100),phi(r(17,10)),"early qQ slope");
const eps=r(1,1000000);
less(div(product([r(6),r(4,10),add(r(6),r(1,6))]),r(60000000)),eps,"entire Q left exterior mass at x≤1.70");
less(div(T(div(sub(mul(r(636,1000),r(17,10)),tp),r(772,1000))),q(r(17,10))),r(131,1000),"native right x≥1.70 cap");
function powerEnvelope(t){
 const U=i(t[1]>0n?t[1]:0n);if(U[1]>=S)throw Error("positive-part series outside [0,1)");
 let p=U,a=Z;
 for(let j=2;j<=24;j++){p=mul(p,U);a=add(a,div(p,r(j*(j-1))));}
 return add(a,div(mul(p,U),mul(r(25*24),sub(O,U))));
}
let worst=[-1,0];
for(let j=7;j<170;j++){
 const l=r(j,100),h=r(j+1,100),M=hi(invshift(sub(h,l))),z=mul(klo,l);
 const E=eup(sub(div(mul(mul(khi,l),tp),tauLo),div(mul(z,z),r(2))));
 const D=div(mul(cstar,mul(r(2),T(h))),M);
 const v=powerEnvelope(sub(O,div(D,E)));
 const cap=add(div(product([M,E,r(4,10),v]),mul(z,q(l))),eps);
 if(cap[1]>=r(1625,10000)[0])throw Error("x-bin failure "+j);
 if(worst[0]<0||BigInt(worst[1])<cap[1])worst=[j,String(cap[1])];
}
if(BigInt(worst[1])>=r(16,100)[0])throw Error('uniform pointwise bound misses .160');
less(div(T(r(205,193)),q(r(17,10))),r(16,100),"linear positive-quarter frontier cap");
console.log(JSON.stringify({checks:out,pointwiseCells:163,worst:[worst[0],Number(worst[1])/Number(S)]}));
