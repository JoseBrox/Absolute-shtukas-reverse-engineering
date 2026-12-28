"use strict";
const {f, Frows, B5, Wsrc, mm, show}=require("./cp397-common-holds-for-complementary-observers");
const req=(a,b)=>{if(JSON.stringify(a)!==JSON.stringify(b))throw Error(JSON.stringify({got:a,expected:b}));};
const ids=[0,1,2,3],perm=a=>a.length?a.flatMap((x,i)=>perm(a.filter((_,k)=>i!==k)).map(t=>[x,...t])):[[]];
const tags=perm(ids).map(t=>t.join(""));
const z=["0123/2/0","0123/2/1","0132/2/0","0132/2/1"];
const pn=["0123","1023","2013","3012"],left=["0321","1320","2031","3210"];
const names=[...tags,...z];
function read(a,rows){return mm(rows,names.map(k=>[f(a[k]||0)])).map(r=>{const [v,d]=r[0];if(d!==1n)throw Error("nonintegral read");return Number(v);});}
function lift([tau,x0,b,c,B1,B2,B3,B4,B5e,B5s]){
 const a=255*tau-B4-85*B3;
 const P=[B1,3*tau-B3,B2-6*tau+2*B3,2*B3-5*tau], X=[x0,c-2*x0,0,0];
 X[2]=a-2*X[1];X[3]=b-2*X[2];
 const vec={};
 const add=(k,n)=>vec[k]=(vec[k]||0)+n;
 for(const i of ids){add(pn[i],P[i]);add(left[i],X[i]-P[i]);}
 const strict=B5s-read(vec,[Wsrc])[0];
 for(const [k,n] of [["0132",7],["0321",-7],["3021",-143],["3210",143]])add(k,strict*n);
 const expand=B5e-read(vec,[B5[4]])[0];add(z[2],expand);add(z[1],-expand);
 return vec;
}
function chart(vec){
 const [c,a,b,d]=read(vec,Frows), H=read(vec,[...B5,Wsrc]);
 const V=a+H[3]+85*H[2], P=4*c-2*a+b-d;
 if(V%255||P%7)throw Error("literal image conditions");
 return [V/255,P/7,b,c,...H];
}
for(let j=0;j<10;j++){const v=Array.from({length:10},(_,i)=>+(i===j));req(chart(lift(v)),v);}
const c=[7,-510,0,0,0,0,0,0,0,0],vec=lift(c);
req(read(vec,Frows),[0,1785,0,0]);req(read(vec,[...B5,Wsrc]),Array(6).fill(0));
let notes=[];
for(const p of [3,5,17]){
 const pv=Object.fromEntries(Object.entries(vec).map(([k,x])=>[k,x*p]));
 req(read(pv,[...Frows,...B5,Wsrc]).map(v=>v%(p*p)),Array(10).fill(0));
 const tau=chart(pv)[0];if(tau%(p*p)===0)throw Error("missing second intrinsic digit");
 notes.push({p,tau});
}
console.log(JSON.stringify({basisLifts:10,heldOut:notes}));
