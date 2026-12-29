"use strict";
const eq=(a,b)=>{if(String(a)!==String(b))throw Error(`${a} != ${b}`);};
const gcd=(a,b)=>b?gcd(b,a%b):(a<0n?-a:a);
const mod=(a,p)=>(a%p+p)%p;
function inv(a,m){let x=1n,y=0n,b=m;
 for(;b;){const q=a/b;[a,b]=[b,a-q*b];[x,y]=[y,x-q*y];}eq(a,1n);return mod(x,m);
}
function val(x,p){if(!x)return 100;let v=0;for(;x%p===0n;x/=p)v++;return v;}
// Six-site majority fixture. Remove the all-e0 coordinate, inside U^⊗6.
const coefficients=Array.from({length:63},(_,i)=>4n**BigInt((i+1).toString(2).replaceAll("0","").length));
eq(coefficients.reduce(gcd,0n),4n);
if(!(16n*9n**9n<10n**10n&&2n*9n**6n>10n**6n))throw Error("exact pair/majority comparison");
const asym=(5n**326n)*(81n**810n)*(19n**190n)*(99n**495n)>100n**1500n;
eq(asym,true);
const t=(a,b)=>a.flatMap(x=>b.map(y=>x*y));
const unit=(n,i)=>Array.from({length:n},(_,j)=>BigInt(+(j===i)));
const U1=[unit(3,0),unit(3,2)],V1=[[1n,2n,0n]],M1=[0,1,2].map(i=>unit(3,i));
const U2=[unit(4,0),unit(4,2),unit(4,3)],V2=[[1n,2n,0n,0n]],M2=[0,1,2,3].map(i=>unit(4,i));
const tensor=(A,B)=>A.flatMap(a=>B.map(b=>t(a,b))), M=tensor(M1,M2);
const rows=[tensor(U1,U2),tensor(V1,M2),tensor(M1,V2),M];
const cols=[[1n,1n,1n,0n],[1n,2n,3n,0n]];
function raw(p){
 let digits=28, P=p**BigInt(digits);
 const pivots=[];
 function reduce(v){v=v.map(x=>mod(x,P));for(const [i,w] of pivots){const a=v[i];if(a)v=v.map((b,k)=>mod(b-a*w[k],P));}return v;}
 function step(xs){
   const out=[];
   for(;;){
    xs=xs.map(reduce);
    let at=-1, pt=-1, v=100;
    xs.forEach((a,i)=>a.forEach((x,j)=>{const k=val(x,p);if(k<v){v=k;at=i;pt=j;}}));
    if(at<0)break;
    digits-=v;if(digits<8)throw Error("precision exhausted");P=p**BigInt(digits);
    const d=p**BigInt(v), u=xs[at].map(x=>mod(x/d,P)),q=inv(u[pt],P);
    pivots.push([pt,u.map(x=>mod(x*q,P))]);out.push(v);xs.splice(at,1);
   }
   return out.sort((a,b)=>a-b);
 }
 const lift=(v,c)=>c.flatMap(k=>v.map(x=>k*x));
 const init=step(rows.flatMap((aa,i)=>aa.map(a=>lift(a,unit(4,i)))));
 eq(init.length,25);
 const out=cols.map(c=>step(M.map(a=>lift(a,c))));
 eq(pivots.length,48);return out;
}
const p2=raw(2n),p3=raw(3n),p7=raw(7n);
eq(p2[0],[...Array(11).fill(0),1]);eq(p2[1],[...Array(7).fill(0),1,2,2,2]);
eq(p3.flat().reduce((a,b)=>a+b),0);eq(p7.flat().reduce((a,b)=>a+b),0);
const first=p2[0].reduce((a,b)=>a+b), second=p2[1].reduce((a,b)=>a+b);
eq([first,second],[1,7]);
eq(p2[1].reduce((a,b)=>a+Math.min(b,1),0),4);
// Compare normalized log2 numerators over denominator 144.
eq((first+second)*12-36,67-7);
console.log(JSON.stringify({majorityPrimitiveFactor:4,smallRawValuation:[first,second],smallSplitUnitsOfLog2:3,smallDenominator:12,signedCreditNumeratorsOver144:[67,7,60]}));
