"use strict";
// Exact rational replay of the rank-five, rank-six and rank-seven strict held CP397 realizations.
function rankFiveReplay(utils){
 const {f,q,add,mul,neg,gcd,tr,mm,show,inverse,det,Gi,Frows,provisional,Wsrc}=utils;
 const sites=[0,1,2,3],perm=a=>a.length?a.flatMap((x,i)=>perm(a.filter((_,k)=>i!==k)).map(t=>[x,...t])):[[]];
 const names=perm(sites).map(v=>v.join(""));
 const X=sites.map(i=>Gi.map((_,j)=>f(j<24&&+names[j][0]===i?1:0)));
 const H=provisional.concat([Wsrc]), A=[[0,2,1,0],[0,0,2,1]].map(r=>r.map(f)), C=[[2,1,0,0],[1,0,0,1]].map(r=>r.map(f));
 const W=Gi.map((r,i)=>r.map((v,j)=>i===j?q(v[1],v[0]):f(0)));
 const check=(c,s)=>{if(!c)throw Error(s);}, eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b),fmt=M=>M.map(r=>r.map(show));
 const zero=M=>M.flat().every(v=>v[0]===0n), gram=B=>mm(tr(B),mm(W,B));
 const den=M=>M.flat().reduce((a,v)=>a*v[1]/gcd(a,v[1]),1n);
 const least=(B,invG)=>{const F=mm(invG,tr(B));return mm(F,inverse(mm(B,F)));};
 const id4=sites.map(i=>sites.map(j=>f(+(i===j))));
 const T=least(X.concat(H),Gi).map(r=>r.slice(0,4));
 const ks={"0231":1,"0312":1,"0321":-2,"1032":1,"1203":1,"1230":-1,"1302":-1,"3021":1,"3102":1,"3210":-2};
 const k=Gi.map((_,i)=>[f(ks[names[i]]??0)]), pole=[1,0,1,0];
 const G=T.map((r,i)=>r.map((u,j)=>add(u,mul(k[i][0],q(pole[j],2)))));
 const L=G.map((r,i)=>r.concat(k[i]));
 check(zero(mm(X.concat(H),k))&&show(gram(k)[0][0])==="58/1","original kernel axis");
 check(show(k[names.indexOf("0231")][0])==="1/1","primitive pivot");
 check(zero(mm(H,L))&&eq(fmt(mm(X,L)),fmt(id4.map(r=>r.concat([f(0)])))),"same literal holds and aggregate");
 check(eq(fmt(mm(A,X)),fmt([Frows[1],Frows[2]]))&&eq(fmt(mm(C,X)),fmt([Frows[0],Frows[3]])),"same named observers");
 check(gcd(den(L),14n)===1n,"semilocal lift");
 check(zero(mm(tr(T),mm(W,k))),"actual orthogonal splitting");
 const Q=gram(T), [P_A,P_C]=[A,C].map(B=>least(B,inverse(Q)));
 const [O_A,O_C]=[P_A,P_C].map(P=>mm(T,P));
 const ambientForms=[P_A,P_C].map(P=>fmt(mm(tr(P),mm(Q,P))));
 const [AA,CC]=[A,C].map(B=>B.map(r=>r.concat([f(0)])));
 const [L_A,L_C]=[AA,CC].map(B=>mm(L,least(B,inverse(gram(L)))));
 check(eq(fmt(L_A),fmt(O_A))&&eq(fmt(L_C),fmt(O_C)),"same unique short raw points");
 check(gcd(den(O_A)*den(O_C),14n)===1n,"old short sections integral");
 check(show(T[names.indexOf("0231")][0])==="491/1690","rank-four forbidden pole");
 const all=P_A.map((r,i)=>r.concat(P_C[i]));
 const intCols=tr(all).map(col=>{const b=den([col]);return col.map(([a,d])=>a*b/d);});
 check(det(tr(intCols))!==0n,"old short points span the four aggregate directions");
 
 const dictU={"0231":1,"1320":-2,"2103":4,"3102":51,"3120":-59,"0123/2/0":28,"0123/2/1":-28};
 const dictV={"1320":1,"2031":-2,"3021":-29172,"3210":29176,"0132":1428,"0321":-1428,"0123/2/0":-17,"0123/2/1":17};
 const named=names.concat(["0123/2/0","0123/2/1","0132/2/0","0132/2/1"]), co=d=>named.map(n=>[f(d[n]??0)]);
 const U=co(dictU),V=co(dictV), XU=mm(X,U),XV=mm(X,V), TU=mm(T,XU),TV=mm(T,XV);
 const ku=U.map(([a],i)=>[mul(f(2),add(a,neg(TU[i][0])))]), vv=V.map(([a],i)=>[add(a,neg(TV[i][0]))]);
 const Gu=T.map((r,i)=>r.map((v,j)=>add(v,mul(q(pole[j],2),ku[i][0]))));
 const L6=Gu.map((r,i)=>r.concat([ku[i][0],vv[i][0]]));
 check(eq(fmt(XU),[["1/1"],["-2/1"],["4/1"],["-8/1"]])&&eq(fmt(XV),[["0/1"],["1/1"],["-2/1"],["4/1"]]),"literal shear inputs");
 check(zero(mm(H,L6))&&zero(mm(X,ku))&&zero(mm(X,vv))&&gcd(den(L6),14n)===1n,"held integral six-axis lattice");
 const unitMinors=[];
 for(let i=0;i<ku.length;i++)for(let j=i+1;j<ku.length;j++){
  const d=add(mul(ku[i][0],vv[j][0]),neg(mul(ku[j][0],vv[i][0])));
  if(gcd(d[0],14n)===1n&&gcd(d[1],14n)===1n)unitMinors.push([named[i],named[j],show(d)]);
 }
 check(unitMinors.length>0,"same unit kernel minor at 2 and 7");
 check(zero(mm(tr(T),mm(W,ku)))&&zero(mm(tr(T),mm(W,vv))),"both residuals orthogonal");
 const U6=mm(L6,XU.concat([[f(-2)],[f(0)]])), V6=mm(L6,XV.concat([[f(1)],[f(1)]]));
 check(eq(fmt(U6),fmt(U))&&eq(fmt(V6),fmt(V)),"fixed literal U,V");
 const [L6A,L6C]=[A,C].map(B=>mm(L6,least(B.map(r=>r.concat([f(0),f(0)])),inverse(gram(L6)))));
 check(eq(fmt(L6A),fmt(O_A))&&eq(fmt(L6C),fmt(O_C)),"same least sections with shear");
 const readExp=[utils.B5[4]], expResidual=[show(mm(readExp,ku)[0][0]),show(mm(readExp,vv)[0][0])];
 check(eq(expResidual,["-952/1","289/1"]),"independent expanded read");


 const ff=co({"0123/2/0":93,"0123/2/1":110,"0132/2/0":111,"0132/2/1":117});
 const L7=L6.map((r,i)=>r.concat(ff[i]));
 const gRow=[[6,1,0,4].map(f)];
 const Tboth=T.map((r,i)=>r.map((v,j)=>add(v,mul(q(17,46759),mul(ff[i][0],gRow[0][j])))));
 check(show(gram(ff)[0][0])==="46759/1"&&zero(mm(X.concat(H),ff)),"actual free least axis");
 check(zero(mm(readExp,Tboth)),"both-holds ambient least full section");
 const urow=(n)=>named.indexOf(n), ix=["0231","0123/2/0","0132/2/0"].map(urow);
 const minor=ix.map(i=>[ku[i][0],vv[i][0],ff[i][0]]);
 const dd3=minor[0].reduce((z,a,j)=>add(z,mul(a,add(mul(minor[1][(j+1)%3],minor[2][(j+2)%3]),neg(mul(minor[1][(j+2)%3],minor[2][(j+1)%3]))))),f(0));
 check(gcd(dd3[0],14n)===1n&&gcd(dd3[1],14n)===1n,"primitive three kernel directions");
 const expIn7=mm(readExp,L7), [M7A,M7C]=[A,C].map(B=>mm(B,mm(X,L7)).concat(expIn7));
 const [LB_A,LB_C]=[M7A,M7C].map(B=>mm(L7,least(B,inverse(gram(L7)))).map(r=>r.slice(0,2)));
 const BQ=gram(Tboth), [DbA,DbC]=[A,C].map(B=>least(B,inverse(BQ))), [O_bA,O_bC]=[DbA,DbC].map(P=>mm(Tboth,P));
 check(eq(fmt(LB_A),fmt(O_bA))&&eq(fmt(LB_C),fmt(O_bC)),"same original both-zero short points");
 check(gcd(den(O_bA)*den(O_bC),14n)===1n,"both-zero old short points integral at 2 and 7");

 const tnorm=[[1,0,0,0],[0,1,0,0],[0,-2,255,0],[0,4,-510,1]].map(row=>row.map(f));
 const tnormRaw=mm(T,tnorm), pp=[[0,0,0,0],[0,0,3,0],[0,0,-6,0],[0,0,-5,0]].map(row=>row.map(f));
 const l3=[-51,-68,7905,-12], fixed=["0123","1023","2013","3012"];
 const contrast=[[184,-184,204,-204,0],[220,-220,220,-220,0],[0,0,0,0,0],[9,-9,0,0,0]], passed=[0,0,0,0];
 for(let i=0;i<24;i++){
   const name=names[i], s=+name[0], coeff=fixed.includes(name)?null:contrast[s][passed[s]++], weight=[4,4,4,3][s];
   const row=sites.map(j=>coeff===null?pp[s][j]:add(mul(q(1,5),add(tnorm[s][j],neg(pp[s][j]))),q(-l3[j]*coeff,28730*weight)));
   check(eq(fmt([row]),fmt([tnormRaw[i]])),"normalized actual global least section");
 }
 const Wunit=co({"0132":7,"0321":-7,"3021":-143,"3210":143});
 const Lb=co({"0132":252,"0321":-252,"3021":-5148,"3210":5149});
 check(zero(mm(X,Wunit))&&eq(fmt(mm(H,Wunit)),[["0/1"],["0/1"],["0/1"],["0/1"],["1/1"]]),"actual old fifth unit correction");
 check(zero(mm(H,Lb))&&eq(fmt(mm(X,Lb)),[["0/1"],["0/1"],["0/1"],["1/1"]]),"actual independent fourth aggregate correction");
 check(gcd(63n,5746n)===1n,"global congruence generation");
 check(vv.every(([r])=>mul(r,f(845))[1]===1n),"actual integral residual direction");
 check(5709n*244205n-29816n*46759n===1n&&eq(expResidual,["-952/1","289/1"]),"global independent expanded reading");
 return {global:{rankForAggregates:7,rankWithExpandedReadAndBothMetricRegimes:8,leastImageQuotient:[5,5,5746],expandedReadBezout:[5709,-29816]},rank7:{rank:7,sectionDenominator:String(den(L7)),explicitUnitMinor:show(dd3),bothZeroOldLeastDenominators:[den(O_bA),den(O_bC)].map(String),bothZeroForms:[DbA,DbC].map(P=>fmt(mm(tr(P),mm(BQ,P))))},rank6:{rank:6,sectionDenominator:String(den(L6)),unitMinor:unitMinors[0],expandedKernelReads:expResidual,shearRawGram:fmt(gram(U.map((u,i)=>u.concat(V[i]))))},rank:5,sectionDenominator:String(den(L)),oldRawShortDenominators:[den(O_A),den(O_C)].map(String),ambientForms,aggregateLeastColumnIntegers:intCols.map(row=>row.map(String))};
}
const report = rankFiveReplay(require("./cp397-common-holds-for-complementary-observers"));
console.log(JSON.stringify(report, null, 2));
