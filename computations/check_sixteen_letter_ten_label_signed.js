"use strict";

const assert=(x,m)=>{if(!x)throw Error(m)};
const range=n=>Array.from({length:n},(_,i)=>i);
const choose=(A,k)=>k===0?[[]]:A.flatMap((x,i)=>choose(A.slice(i+1),k-1).map(z=>[x,...z]));
const V=[0,1,2,3,4], E=choose(V,2), T=choose(V,3), p=[0,1,2,4,8];
const form=([x,y])=>p[x]^p[y], forms=E.map(form);
const pairs=choose(T,2).filter(([A,B])=>A.filter(x=>B.includes(x)).length<=1);
const N=[[[0,1,2],[0,1,4],[0,2,3]],[[0,1,4],[0,2,4],[0,3,4],[1,2,3]]];
const C=choose(V.slice(1),2);
const pp=Q=>Q.join("");
const cyc=([i,j,k])=>C.map(([a,b])=>+((a===i&&b===j)||(a===j&&b===k))-+(a===i&&b===k));
const free3=[[1,3],[2,4],[3,4]],free4=[[1,2],[2,3]];
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
function normal(R,v){
 return R===0?free3.map(e=>v[C.findIndex(c=>pp(c)===pp(e))]):
 free4.map(e=>v[C.findIndex(c=>pp(c)===pp(e))]+v[C.findIndex(c=>pp(c)==="13")]);
}
const data=N.map((S,i)=>{
 const map=Object.fromEntries(T.map(t=>[pp(t),normal(i,cyc(t))]));
 const present=t=>S.some(v=>pp(t)===pp(v));
 for(const t of T){const v=map[pp(t)];assert(v.reduce(gcd,0)===(present(t)?0:1),"retained closure & primitivity");}
 let both=0,broken=0;
 for(const [A,B] of pairs){
  if(present(A)&&present(B))both++;
  if(!present(A)&&!present(B)){
   broken++;const a=map[pp(A)],b=map[pp(B)];const ds=choose(range(a.length),2).map(([i,j])=>a[i]*b[j]-a[j]*b[i]);
   assert(ds.reduce(gcd,0)===1,"primitive two-cycle lift");
  }
 }
 return{triangleRetained:S.length,both,broken,residuals:map};
});
assert(data[0].both===1&&data[1].both===3&&pairs.length===15,"weights");
function indep(A){
 let S=new Set([0]);for(const x of A){if(S.has(x))return false;for(const y of [...S])S.add(y^x);}return true;
}
let frames=0, signed=0;
for(const F of choose(forms,4).filter(indep)){
 frames++;
 for(let i=0;i<4;i++){
  const h=range(16).find(v=>F.every((x,j)=>((x&v).toString(2).split("1").length-1)%2===+(i===j)));
  const f=x=>((p[x]&h).toString(2).split("1").length-1)%2;
  for(const [a,b] of E){
   const k=((form([a,b])&h).toString(2).split("1").length-1)%2;
   assert(Math.abs(f(b)-f(a))===k,"actual h_K oriented unit");
   signed++;
  }
 }
}
assert(frames===125,"independent graph bases");
console.log(JSON.stringify({retainedData:data,complementaryPairs:pairs.length,frames,signed},null,2));
