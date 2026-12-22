"use strict";
function ap26mVerify() {
 const N=n=>Array.from({length:n},(_,i)=>i), q=14n;
 const W=["LL","HL","LK","HK","MH","KH","MM","KM"];
 const τ={L:"M",M:"L",H:"K",K:"H"};
 const flip=i=>W.indexOf([...W[i]].map(x=>τ[x]).join(""));
 const L=(z,s)=>({L:[1n,0n],M:[0n,1n],H:[7n,2n],K:[2n,s?-31087n:7n]})[z];
 const tp=(v,w)=>v.flatMap(a=>w.map(b=>a*b));
 const local=(w,s)=>{const [a,b]=W[w];return s?tp(L(b,0),L(a,1)):tp(L(a,0),L(b,1));};
 const num=([a,c,d,e],s)=>s?[a-28n*c-14n*d,98n*c,28n*d,14n*e]:[14n*a,14n*c-4n*e,14n*d-7n*e,14n*e];
 const low=i=>[...W[i]].filter(i=>i==="L"||i==="M").length;
 const vp=(x,p)=>{if(!x)return Infinity;let n=0;while(x%p===0n){x/=p;n++;}return n;};
 const mod=(a,p)=>(a%p+p)%p;
 const need=(c,m)=>{if(!c)throw Error(m);};
 const rank=(A,p)=>{A=A.map(x=>x.slice());let r=0;
   for(let j=0;j<A[0].length;j++){
     const i=A.findIndex((a,k)=>k>=r&&a[j]);if(i<0)continue;
     [A[i],A[r]]=[A[r],A[i]];
     for(let k=r+1;k<A.length;k++)if(A[k][j]){
       const u=A[r][j],v=A[k][j];
       for(let l=j;l<A[0].length;l++)A[k][l]=mod(u*A[k][l]-v*A[r][l],p);
     }
     r++;
   }return r;
 };
 const chart=[],native=[];
 for(const p of [2n,7n]) {
   const row=[];
   for(const s of N(2)){
     const all=W.map((_,w)=>{const raw=num(local(w,s),s), m=Math.min(...raw.map(x=>vp(x,p)));
       return {w,raw:raw.map(x=>mod(x/p**BigInt(m),p)),d:low(w)+m-2};
     });
     const pp=all.filter(o=>all[flip(o.w)].d===o.d+1),mm=all.filter(o=>all[flip(o.w)].d===o.d-1),zz=all.filter(o=>o.d===0);
     const badzero=zz.filter(o=>mm.includes(o));
     need(pp.length===4&&mm.length===4,"local delta change");
     need(rank(pp.map(o=>o.raw),p)===2,"bad plus raw rank");
     need(zz.length===4&&rank(zz.map(o=>o.raw),p)===4,"zero-grade raw basis");
     need(rank(zz.map(o=>local(o.w,s).map(x=>mod(x,p))),p)===4,"normalized ambient basis");
     need(badzero.length===2&&badzero.map(o=>low(o.w)).sort().join(",")==="0,1","wrong bad zero-grade sizes");
     chart.push({p:String(p),band:s,plus:pp.map(o=>W[o.w]),badZero:badzero.map(o=>W[o.w]),
       originalExponents:zz.map(o=>low(o.w)).sort(),
       commonExponents:zz.map(o=>low(o.w)+Number(mm.includes(o))).sort()});
     row.push(all);
   }
   native.push(row);
 }
 const χ=N(512).map(n=>[n&7,(n>>3)&7,n>>6]), bit=(s,j)=>(s>>j)&1;
 const ranks=[];
 for(const [i,p] of [2n,7n].entries())for(const s of N(8))for(const j of N(3)){
   const all=[];
   for(const ws of χ){
     const x=ws.map((w,k)=>native[i][bit(s,k)][w]), D=x.reduce((a,b)=>a+b.d,0);
     const refl=D-x[j].d+native[i][bit(s,j)][flip(x[j].w)].d;
     // Smallest simultaneous raw coefficient multiplier has p-valuation max(0,-D,-refl).
     if(Math.max(0,-D,-refl)+D===0){
       all.push(x.reduce((a,b)=>tp(a,b.raw).map(v=>mod(v,p)),[1n]));
     }
   }
   const r=rank(all,p);
   need(r===32,"N3 independently scaled union rank");
   ranks.push({p:String(p),pattern:s,reletteredFactor:j,rank:r});
 }
 const raw=(ws,s)=>ws.reduce((a,w,j)=>tp(a,num(local(w,bit(s,j)),bit(s,j))),[1n]);
 const old=[3,3,0], changed=[flip(old[0]),old[1],old[2]], s=1;
 const qk=q**BigInt(old.reduce((a,b)=>a+low(b),0)), b=q**6n;
 const prev=raw(old,s).map(x=>x*qk),next=raw(changed,s).map(x=>x*qk);
 need(prev.every(x=>x%b===0n)&&next[4]*14n===-86975541675n*b,"fixed AP26J hostile control");
 need(86975541675n%2n!==0n&&86975541675n%7n!==0n,"denominator not genuine");
 const depths=[1,2,3,4,5,6];
 const clipped=depths.map(h=>{
    let total=0;
    for(const a of [0,1,1,2])for(const b of [0,1,1,2])for(const c of [0,1]){
      const k=a+b+c;total+=Math.min(h,k+1)-Math.min(h,k);
    }
    return total;
 });
 need(clipped.join(",")==="1,6,16,26,31,32","wrong clipped cost");
 return {chart,distinctN3RankTests:ranks.length,allN3RelativeUnionRanks:32,
   n3OrdinaryDepths:depths,logLossAtEachPrimePerPattern:clipped,
   literalWitness:{nameAddress:27,pattern:s,coeff:1,coordinate:4,
     originalName:old.map(x=>W[x]),changedReading:changed.map(x=>W[x]),
     reletteredRawValue:"-86975541675/14"}};
}
console.log(JSON.stringify(ap26mVerify(),null,2));
