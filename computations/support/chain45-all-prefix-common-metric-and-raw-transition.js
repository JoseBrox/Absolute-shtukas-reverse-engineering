"use strict";
const {f,q,add,mul,neg,gcd,tr,mm,show,inverse}=require("./cp397-common-holds-for-complementary-observers");
const labels=[86,91,94,95,101,102,103,104,105,107,110,111,112];
const vec=(items)=>labels.map(i=>f(items[i]??0));
const a=vec({95:1}), b=vec({102:1}), c=vec({103:1}), x=vec({104:1,111:1,112:-1}), d=vec({105:1});
const sum=(u,v)=>u.map((e,i)=>add(e,v[i])), scale=(k,u)=>u.map(e=>mul(k,e));
const r=sum(scale(f(2),a),c);
const prefix=[vec({95:2,103:2,111:-2}),vec({102:2,103:2,104:-2}),c,b,d,
 ...[94,107,91,86,110,101].map(i=>vec({[i]:1})),x,a];
function proj(i,z){
 if(!i)return {least:z,corr:[]};
 const V=prefix.slice(0,i), H=tr(V), corr=mm(inverse(mm(V,H)),mm(V,z.map(v=>[v]))).flat();
 const dv=mm(H,corr.map(v=>[v])).flat();
 return {least:sum(z,scale(f(-1),dv)),corr};
}
const lcd=v=>v.map(t=>t[1]).reduce((d,e)=>d*e/gcd(d,e),1n), seq=z=>Array.from({length:14},(_,i)=>String(lcd(proj(i,z).corr)));
const ord=[[1,[[q(0),q(1,3)],[q(0),q(1,3)]]],[2,[[q(1,8),q(1,4)],[q(-1,4),q(1,2)]]],[3,[[q(0),q(1,2)],[q(0),q(0)]]]];
const same=(u,v)=>JSON.stringify(u)===JSON.stringify(v);
for(const [i,B] of ord){
 const T=mm([a,c].map(z=>proj(i,z).least),tr([b,x].map(z=>proj(i,z).least)));
 if(!same(T.map(x=>x.map(show)),B.map(x=>x.map(show))))throw Error("actual mixed prefix block");
}
const domains={r:seq(r),b:seq(b),d:seq(d)};
if(!same(domains.r,[1,...Array(11).fill(2),3,1].map(String))||
   !same(domains.b,[1,1,16,4,...Array(10).fill(1)].map(String))||
   !same(domains.d,Array(14).fill("1")))throw Error("true-prefix domains");
const k=vec({95:1,103:-2,111:-1}), z12=proj(12,r);
if(!same(z12.least.map(show),scale(q(2,3),vec({95:1,111:1,112:1})).map(show)))throw Error("actual ternary projection");
if(!same(sum(scale(q(1,2),prefix[0]),scale(f(-1),k)).map(show),scale(f(3),c).map(show)))throw Error("actual raw obstruction");
console.log(JSON.stringify({domains,atPrefix12:z12.corr.map(show),mixedBlocks:ord.map(([i,B])=>[i,B.map(r=>r.map(show))])}));
