"use strict";
const eq=(a,b)=>{if(String(a)!==String(b))throw Error(`${a} != ${b}`);};
const gcd=(a,b)=>b?gcd(b,a%b):(a<0n?-a:a);
const mod=(a,p)=>(a%p+p)%p;
function inv(a,m){let x=1n,y=0n,b=m;
 for(;b;){const q=a/b;[a,b]=[b,a-q*b];[x,y]=[y,x-q*y];}eq(a,1n);return mod(x,m);
}
function val(x,p){if(!x)return 100;let v=0;for(;x%p===0n;x/=p)v++;return v;}

const t=(a,b)=>a.flatMap(x=>b.map(y=>x*y));
const unit=(n,i)=>Array.from({length:n},(_,j)=>BigInt(+(j===i)));
function replay(n,twist,p){
 const all=Array.from({length:n},(_,i)=>unit(n,i));
 const iv=unit(n,0), ev=unit(n,1);ev[2]=BigInt(twist);
 const cuts=[[iv,unit(n,1)],[iv,ev],all];
 const product=(A,B)=>A.flatMap(a=>B.map(b=>t(a,b))), M=product(all,all);
 const rows=[...cuts.map(a=>product(a,all)),...cuts.flatMap(a=>cuts.map(b=>product(a,b))),[]];
 const d=rows.length;
 const v1=unit(d,0);v1[7]=1n; // U on site 0 versus V on site 0, V on site 1.
 const v2=unit(d,4);v2[6]=1n; // opposite routed middle branches at the two sites.
 const cols=[v1,v2,...Array.from({length:d},(_,i)=>unit(d,i))];
 let digits=15,P=p**BigInt(digits);
 const pivots=[];
 function reduce(v){v=v.map(x=>mod(x,P));for(const [i,w] of pivots){const a=v[i];if(a)v=v.map((b,k)=>mod(b-a*w[k],P));}return v;}
 function step(xs){
   const out=[];
   for(;;){
    xs=xs.map(reduce);
    let at=-1,pt=-1,v=100;
    xs.forEach((a,i)=>a.forEach((x,j)=>{const k=val(x,p);if(k<v){v=k;at=i;pt=j;}}));
    if(at<0)break;
    digits-=v;if(digits<4)throw Error("precision exhausted");P=p**BigInt(digits);
    const d=p**BigInt(v), u=xs[at].map(x=>mod(x/d,P)),q=inv(u[pt],P);
    pivots.push([pt,u.map(x=>mod(x*q,P))]);out.push(v);xs.splice(at,1);
   }
   return out;
 }
 const lift=(v,c)=>c.flatMap(k=>v.map(x=>k*x));
 const init=step(rows.flatMap((aa,i)=>aa.map(a=>lift(a,unit(d,i)))));
 const lens=cols.map(c=>step(M.map(a=>lift(a,c))).reduce((a,b)=>a+b,0));
 eq(pivots.length,d*n*n);
 return {n,twist,initialRank:init.length,lens,d};
}
const a=replay(4,3,3n),b=replay(5,4,2n);
eq([a.initialRank,b.initialRank],[96,126]);eq(a.lens.slice(0,2),[2,3]);eq(b.lens.slice(0,2),[4,6]);
eq([...a.lens.slice(2),...b.lens.slice(2)].every(x=>x===0),true);
console.log(JSON.stringify([a,b]));
