"use strict";
// Replays literal addresses and held suffixes using SD4 and the published epsilon=0.
// Does not re-create CHAIN45, actual local lattices, or a Lean build.
const assert=(x,m)=>{if(!x)throw Error(m)};
const range=(base,x)=>base<=x&&x<base+64;
const base=[85,277], E=132,H=319,E0=100,H0=287,old=0;
function sign(a,b,j){
 const off=base[j];
 if(!range(off,a)||!range(off,b))return 0;
 return ((a-off)>>5)===((b-off)>>5)?1:-1;
}
const pair=(symbol)=>symbol<0?[H,H0]:[H,H];
const negE=[E,E0], pad=[old,old];
function score(first,second,later,n,j){
 return [sign(first,second,j),...later.map(([a,b])=>sign(a,b,j))]
  .filter(x=>x!==0).slice(0,n).reduce((a,b)=>a+b,0);
}
function make(n,second,signs,ne){
 const stop=Number((4n*BigInt(n)*469n**2n+64n**2n-1n)/(64n**2n));
 const explicit=[...Array(ne).fill(negE),...signs.map(pair)];
 const later=[...explicit,...Array(stop-explicit.length).fill(pad)];
 assert(later.length===stop,"canonical L");
 return {n,second,later};
}
function live(w,D){
 const {n,second,later}=w;
 if(score(E,second,later,n,0)>=0||score(H,second,later,n,1)>=0)return false;
 if(range(base[0],second))return false;
 if(!range(base[1],second))return true;
 return D.every(k=>score(H,second,later,k,1)===score(old,second,later,k,1));
}
function observedLength(h,preserved){
 const q=2**h, rel=[4,...(preserved?[]:[2])];
 let g=q;
 function gcd(a,b){while(b)[a,b]=[b,a%b];return a}
 for(const a of rel)g=gcd(g,a);
 const image=new Set(Array.from({length:q},(_,k)=>2*k%g));
 return Math.log2(image.size);
}
const W3=[make(3,H0,[-1,1,-1],1),make(3,H0,[1,-1,-1],1),make(3,old,[-1],1),make(3,E0,[-1],1)];
const W4=[make(4,H0,[-1,-1,1,-1],4),make(4,H0,[1,-1,-1,-1],4)];
const expected=[[true,false],[false,true],[true,true],[false,false],[true,false],[false,true]];
const fixtures=[...W3,...W4].map((w,i)=>{
 const D=i<4?[[1,3],[2,3]]:[[1,4],[3,4]];
 const actual=D.map(d=>live(w,d));
 assert(actual.every((x,j)=>x===expected[i][j]),"literal observer");
 const scores=[score(E,w.second,w.later,w.n,0),score(H,w.second,w.later,w.n,1)];
 assert(scores.every(x=>x<0),"both original E and H must remain inactive");
 const lens=[1,2,3].map(h=>actual.map(s=>observedLength(h,s)));
 assert(lens.flat().every((x,j)=>x===(j<2?0:Number(expected[i][j%2]))),"cap image");
 return {n:w.n,L:w.later.length,second:w.second,scores,lengths:lens};
});
const A=W3[3];
const scoresR0=[score(100,A.second,A.later,3,0),score(E,A.second,A.later,3,0)];
assert(scoresR0.join()==="0,-2","actual receiver-0 cutoff separation");
const fixedPairMass=(a,b)=>[sign(a,b,0),sign(a,b,1)];
assert(fixedPairMass(E,E0).join()==="-1,0"&&fixedPairMass(H,H0).join()==="0,-1","physical pair addresses");
console.log(JSON.stringify({fixtures,scoresR0}));
