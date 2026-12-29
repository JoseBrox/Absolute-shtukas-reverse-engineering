"use strict";
const {f,q,add,mul,neg,gcd,tr,mm,show,inverse,Gi,Frows,B5,provisional,Wsrc}
 =require("./cp397-common-holds-for-complementary-observers");
const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
function check(ok,label){if(!ok)throw Error(label);}
const fmt=M=>M.map(r=>r.map(show)), zero=M=>M.flat().every(v=>v[0]===0n);
const den=M=>M.flat().map(x=>x[1]).reduce((a,b)=>a*b/gcd(a,b),1n);
const ids=[0,1,2,3],perm=a=>a.length?a.flatMap((x,i)=>perm(a.filter((_,k)=>k!==i)).map(r=>[x,...r])):[[]];
const tags=perm(ids).map(t=>t.join(""));
const core=["0123/2/0","0123/2/1","0132/2/0","0132/2/1"];
const ports=["0213/2/0","0213/2/1","0231/2/0","3012/1/0","3021/1/0"];
const free=tags.flatMap(t=>[0,1].map(k=>[t,(Number(t[0])+2)%4,k].join("/")));
check(new Set(free).size===48&&new Set(ports).size===5&&ports.every(k=>free.includes(k)&&!core.includes(k)),"literal original opposite-site units");
const names=[...tags,...core,...free.filter(k=>!core.includes(k))];
const X=ids.map(i=>names.map((p,j)=>f(j<24&&Number(p[0])===i?1:0)));
const pad=r=>r.concat(names.slice(28).map(()=>f(0)));
const H=provisional.concat([Wsrc]).map(pad), A=[Frows[1],Frows[2]].map(pad), C=[Frows[0],Frows[3]].map(pad);
const W=names.map((_,i)=>names.map((_,j)=>i===j?f(i<24?[4,4,4,3][Number(names[i][0])]:1):f(0)));
function least(B,invG){const Z=mm(invG,tr(B));return mm(Z,inverse(mm(B,Z)));}
const Araw=least([Frows[1],Frows[2],...provisional,Wsrc],Gi).map(r=>r.slice(0,2)).concat(names.slice(28).map(()=>[f(0),f(0)]));
const U={"0231":1,"1320":-2,"2103":4,"3102":51,"3120":-59,[core[0]]:28,[core[1]]:-28};
const V={"1320":1,"2031":-2,"3021":-29172,"3210":29176,"0132":1428,"0321":-1428,[core[0]]:-17,[core[1]]:17};
const B=Araw.map((r,i)=>[...r,f(U[names[i]]??0),f(V[names[i]]??0)]);
const d=1776259310165279811021665n,n=645841915366711674675640058695468n;
const s=[2n,198n,33281671518221347462818139474n,6285941140220154378359929656n];
check(s.reduce((a,b)=>a+b*b,0n)===n*d&&gcd(d,14n)===1n,"paid four-square addition");
B[names.indexOf(ports[0])][0]=f(10000);
for(let i=0;i<4;i++)B[names.indexOf(ports[i+1])][1]=q(s[i],d);
check(gcd(den(B),14n)===1n&&zero(mm(H,B)),"strict held integral columns");
const AB=mm(A,B),CB=mm(C,B),XB=mm(X,B);
check(eq(fmt(AB),[["1/1","0/1","0/1","0/1"],["0/1","1/1","0/1","0/1"]]),"named A");
check(eq(fmt(CB),[["14554/31603","-3/17","0/1","1/1"],["-3919/31603","5/17","-7/1","4/1"]]),"named C");
check(eq(fmt(XB).map(r=>r.slice(2)),[["1/1","0/1"],["-2/1","1/1"],["4/1","-2/1"],["-8/1","4/1"]]),"original actor aggregate");
check(eq(fmt(B).map(r=>r.slice(2)),names.map(k=>[show(f(U[k]??0)),show(f(V[k]??0))])),"old raw actor fixed");
check(eq(fmt(mm([pad(B5[4])],B)),[["102/169","-17/1","0/1","0/1"]]),"expanded fifth only on actor plane");
const S=mm(B,inverse(XB));
check(den(S)===49530990863958827530339128525n&&gcd(den(S),14n)===1n,"one semilocal aggregate section");
const G=mm(tr(B),mm(W,B));const fm=fmt(G);
check(fm[0][1]==="-1/17"&&fm[2][2]==="19898/1"&&fm[2][3]==="-960/1"&&fm[3][3]==="5123047750/1"&&
 fm.slice(0,2).every(r=>r.slice(2).every(x=>x==="0/1")),"one inherited graph Gram");
const DA=least(AB,inverse(G)),DC=least(CB,inverse(G)),GC=fmt(mm(tr(DC),mm(G,DC)));
check(eq(GC,[["861122554962660247646856855906194/2068146707720341772453627","-4/23"],
 ["-4/23","258270400399931474115276292205298/636006889473328577342629760839"]]),"C least metric");
const dC=tr(DC).map(r=>String(den([r]))),dCraw=tr(mm(B,DC)).map(r=>String(den([r])));
check(eq(dC,["2068146707720341772453627","636006889473328577342629760839"])&&
 eq(dCraw,["105475482093737430395134977","32436351363139757444474117802789"])&&gcd(den(mm(B,DC)),14n)===1n,
 "literal least C section integral");
const subI=B=>B.map((r,i)=>r.map((v,j)=>add(f(+(i===j)),neg(v))));
const DAdef=subI(mm(mm(AB,DC),mm(CB,DA))),DCdef=subI(mm(mm(CB,DA),mm(AB,DC)));
const reduce=(B,p)=>B.map(r=>r.map(([a,b])=>{
  for(let s=1n;s<p;s++){if((b%p+p)*s%p===1n)return Number((a*s%p+p)%p);}
  throw Error("not regular");
}));
function det2(B){return add(mul(B[0][0],B[1][1]),neg(mul(B[0][1],B[1][0])));}
for(const B of [DAdef,DCdef]){
  check(eq(reduce(B,2n),[[1,0],[0,1]]),"no spurious dyadic defect");
  const x=det2(B);
  check(show(x)==="4648041725785173727328792608499324971308000534530701/57189371937031295287656091390944434903908981618613611" &&
    x[0]%49n===0n&&x[0]%343n!==0n&&x[1]%7n!==0n,"cyclic order at 7");
}
check(eq(reduce(DAdef,7n),[[4,2],[1,4]])&&eq(reduce(DCdef,7n),[[3,3],[5,5]]),"original hidden lines");
console.log(JSON.stringify({gC:GC,rawCDen:dCraw,defectsAt7:[reduce(DAdef,7n),reduce(DCdef,7n)]}));
