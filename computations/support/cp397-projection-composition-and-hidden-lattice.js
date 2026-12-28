"use strict";
const {f,q,add,mul,neg,gcd,tr,mm,show,inverse,det,Gi,Frows,B5,provisional,Wsrc}=require("./cp397-common-holds-for-complementary-observers");
const val=(n,p)=>{let v=0;while(n%p===0n){n/=p;v++;}return v;};
const det2=M=>add(mul(M[0][0],M[1][1]),neg(mul(M[0][1],M[1][0])));
const mod=(n,p)=>(n%p+p)%p;
function rmod([n,d],p){for(let i=1n;i<p;i++)if(mod(d*i,p)===1n)return Number(mod(n*i,p));throw Error("nonunit");}
const output=[];
for(const [name,B] of [["expanded",B5],["sourceTags",provisional.concat([Wsrc])]]){
 const section=ids=>{const L=ids.map(i=>Frows[i]).concat(B);
   const F=mm(Gi,tr(L)), K=inverse(mm(L,F));return {D:mm(F,K).map(r=>r.slice(0,2)),K:K.slice(0,2).map(r=>r.slice(0,2))};};
 const A=section([1,2]),C=section([0,3]);
 const P=mm([Frows[1],Frows[2]],C.D),Q=mm([Frows[0],Frows[3]],A.D);
 const S=mm(Q,P).map((r,i)=>r.map((v,j)=>add(f(+(i===j)),neg(v))));
 const d=det2(S), dG=det2(C.K);
 const KH=mul(q(49),mul(dG,q(d[1],d[0])));
 output.push({name,P:P.map(r=>r.map(show)),Q:Q.map(r=>r.map(show)),detS:show(d),
  mod2:S.map(r=>r.map(s=>rmod(s,2n))),mod7:S.map(r=>r.map(s=>rmod(s,7n))),
  detVal:[val(d[0],2n)-val(d[1],2n),val(d[0],7n)-val(d[1],7n)],
  detMetricC:show(dG),detMetricHidden:show(KH)});
}
console.log(JSON.stringify(output));
