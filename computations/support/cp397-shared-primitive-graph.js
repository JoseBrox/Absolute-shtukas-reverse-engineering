"use strict";
const {f,q,add,mul,neg,gcd,tr,mm,show,inverse,det,Gi,Frows,provisional,Wsrc}
  = require("./cp397-common-holds-for-complementary-observers");
const names=[];
for (let i=0;i<4;i++) for (let j=0;j<4;j++) for (let k=0;k<4;k++) for (let l=0;l<4;l++)
  if(new Set([i,j,k,l]).size===4) names.push([i,j,k,l].join(""));
const X=[0,1,2,3].map(i=>Gi.map((_,j)=>f(j<24 && Number(names[j][0])===i?1:0)));
const H=provisional.concat([Wsrc]), A=[[0,2,1,0],[0,0,2,1]].map(r=>r.map(f)),
  C=[[2,1,0,0],[1,0,0,1]].map(r=>r.map(f));
const W=Gi.map((r,i)=>r.map((v,j)=>i===j?q(v[1],v[0]):f(0)));
const I=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>f(+(i===j))));
const fmt=M=>M.map(r=>r.map(show));
const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
function check(ok,label){if(!ok)throw Error(label);}
function den(M){return M.flat().map(x=>x[1]).reduce((a,b)=>a*b/gcd(a,b),1n);}
function least(B,invG){const G=mm(invG,tr(B));return mm(G,inverse(mm(B,G)));}
const T=least(X.concat(H),Gi).map(r=>r.slice(0,4));
const kvalues={ "0231":1,"0312":1,"0321":-2,"1032":1,"1203":1,"1230":-1,"1302":-1,
  "3021":1,"3102":1,"3210":-2 };
const k=Gi.map((_,i)=>[f(kvalues[names[i]]??0)]);
const lambda=[[273649,141706,-272357,411852].map(v=>q(v,273649))];
const gap=mm(k,lambda).map(r=>r.map(x=>mul(x,q(1,2))));
const S=T.map((r,i)=>r.map((v,j)=>add(v,gap[i][j])));
const gram=B=>mm(tr(B),mm(W,B));
const zero=M=>M.flat().every(v=>v[0]===0n);
check(zero(mm(X.concat(H),k)) && show(gram(k)[0][0])==="58/1","original held kernel");
check(eq(fmt(mm(X,S)),fmt(I(4))) && zero(mm(H,S)),"split literal marks");
check(den(S)===3468501075n && gcd(den(S),14n)===1n,"semilocal graph");
check(eq(fmt(mm(A,X)),fmt([Frows[1],Frows[2]])) && eq(fmt(mm(C,X)),fmt([Frows[0],Frows[3]])),"no changed read");
const tagIndex=names.indexOf("0231");
check(show(T[tagIndex][0])==="491/1690","genuine e0 pole");
const GT=gram(T),GS=gram(S),Delta=mm(tr(lambda),lambda).map(r=>r.map(x=>mul(x,q(29,2))));
check(eq(fmt(GS),fmt(GT.map((r,i)=>r.map((x,j)=>add(x,Delta[i][j]))))),"inherited graph Gram");
const [DA0,DC0]=[A,C].map(B=>least(B,inverse(GT)));
const [DA,DC]=[A,C].map(B=>least(B,inverse(GS)));
check(zero(mm(lambda,DA0)) && show(mm(lambda,DC0)[0][0])==="0/1","three least columns");
const intColumns=[[-153,14860,1883,-3766],[0,-3,6,5],[2560,2539,22,-2560],[828,-1656,82,5497]];
const ds=[31603,17,7659,6325];
check(eq(fmt(tr(intColumns.map((r,i)=>r.map(x=>q(x,ds[i]))))),fmt(DA0.map((r,i)=>r.concat(DC0[i])))),"least column certificate");
check(show(q(det(tr(intColumns)),ds.reduce((a,b)=>a*BigInt(b),1n)))==="5441954/106574985","two short planes span");
const gA=fmt(mm(tr(DA),mm(GS,DA))),gC=fmt(mm(tr(DC),mm(GS,DC)));
check(eq(gA,[["145062/790075","-1/17"],["-1/17","3/17"]]),"A short metric");
check(eq(gC,[["1996/7659","-4/23"],["-4/23","61426278551286766/42528298078179675"]]),"C short metric");
const da=den(mm(S,DA)),dc=den(mm(S,DC));
check(da===2370225n && dc===4720641086677943925n && gcd(da*dc,14n)===1n && dc%23n===0n,"raw least section places");
const subI=B=>B.map((r,i)=>r.map((v,j)=>add(f(+(i===j)),neg(v))));
const pA=subI(mm(mm(A,DC),mm(C,DA))),pC=subI(mm(mm(C,DA),mm(A,DC)));
function mod([a,b],p){const d=(b%p+p)%p;for(let s=1n;s<p;s++)
  if(d*s%p===1n)return Number((a*s%p+p)%p);
  throw Error("not regular at p");}
const reduce=(B,p)=>B.map(r=>r.map(v=>mod(v,p)));
function det2(B){return add(mul(B[0][0],B[1][1]),neg(mul(B[0][1],B[1][0])));}
for(const B of [pA,pC]){
  check(eq(reduce(B,2n),[[1,0],[0,1]]),"no spurious dyadic defect");
  const x=det2(B);
  check(show(x)==="83899953527390567/6231246234414885981"&&x[0]%49n===0n&&x[0]%343n!==0n&&x[1]%7n!==0n,"cyclic order at 7");
}
check(eq(reduce(pA,7n),[[5,2],[3,4]]) && eq(reduce(pC,7n),[[0,4],[0,2]]),"original hidden lines");
check(eq(reduce(mm(A,DC),7n),[[4,4],[4,2]]),"literal transfer between hidden lines");
console.log(JSON.stringify({gA,gC,graphDen:String(den(S)),leastDen:[String(da),String(dc)],defectsAt7:[reduce(pA,7n),reduce(pC,7n)]}));
