// Usage: node this.js [prior five-K source core] [original grade-one clean540.js]
//                      [OR5 25-unit raw JSON] [matched K raw v1 JSON] [matched K raw v2 JSON]
//                      [matched projected JSON].
"use strict";
const fs=require("node:fs"),[M,D,O,V1,V2,P]=process.argv.slice(2).map(p=>fs.readFileSync(p,"utf8"));
const k=M.indexOf('const fs=require("node:fs")');if(k<0)throw Error('wrong original source anchor');
const boot=M.slice(0,k),body=String.raw`
const ov=(()=>{const I=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>BigInt(i===j))), zero=(n,m=n)=>Array.from({length:n},()=>Array(m).fill(0n)),
 e=I(8),V=Array.from({length:15},(_,j)=>j+1),H=V.slice(0,7),
 gp=(F,l)=>F.reduce((s,x,i)=>s^((l>>i)&1?x:0),0),bt=(a,b)=>{let r=0;for(let t=a&b;t;t&=t-1)r^=1;return r;};
const comp=A=>I(A.length).map((v,i)=>v.map((x,j)=>x-A[j][i]));
function marked(l,s){
 if(l<8)return (s?[0,...H.filter(x=>!bt(x,l))]:H.filter(x=>bt(x,l))).map(i=>e[i]);
 const q=e[0].map((x,i)=>i?-BigInt(bt(l^8,i)):x);
 return s?H.map(i=>e[i].map((x,j)=>j?x:BigInt(bt(l^8,i)))):[q];
}
function er(x,k){
 if(x<8){const y0=k&7,s=(k&8)?-1n:1n;
 return [(k&8)?Array.from({length:8},(_,i)=>BigInt(bt(i,x))):zero(1,8)[0]].concat(H.map(y=>bt(y,x)?e[y]:e[y^y0].map(t=>-s*t)));}
 const a=marked(x,0)[0],y0=k&7;
 return [!y0||k&8?a:zero(1,8)[0]].concat(H.map(y=>y===y0?a.map(t=>t*((k&8)?1n:-1n)):zero(1,8)[0]));
}
const mul=(v,A)=>v.reduce((w,x,j)=>x?w.map((y,i)=>y+x*A[j][i]):w,Array(A[0].length).fill(0n));
const dot=(a,b)=>a.reduce((z,x,i)=>z+x*b[i],0n);
const gcd=(x,y)=>{if(x<0n)x=-x;if(y<0n)y=-y;while(y)[x,y]=[y,x%y];return x;};
function rat(A){const T=[];for(let a of A){a=[...a];for(let j=0;j<a.length;j++)if(a[j]){
 if(!T[j]){T[j]=a;break;}const U=T[j],d=gcd(a[j],U[j]);a=a.map((x,k)=>x*(U[j]/d)-U[k]*(a[j]/d));let c=a.reduce((s,x)=>gcd(s,x),0n);if(c>1n)a=a.map(x=>x/c);
 }}return T.filter(Boolean).length;}
function chart(m){let z=1;const a=V.find(x=>(x&m)===x);return [1,2,4,8].map(x=>{const t=x&m?8:0;if(x===a)return t;const u=z;z*=2;return u|t;});}

const ulabels=[3,1,5,13], cup=(A,B)=>A.flatMap(u=>B.map(v=>u.flatMap(x=>v.map(y=>x*y)))),
 cp=A=>I(A.length).map((u,i)=>u.map((x,j)=>x-A[i][j]));
function bor(F,l,s){
 const p=marked(gp(F,l),0),q=marked(gp(F,l),1);
 return s?cup(q,q):cup(p,e).concat(cup(e,p));
}
function natural(F,h,s){
 const r=er(gp(F,h),V.find(k=>V.every(l=>bt(k,gp(F,l))===+!!(l&h)))),c=cup(cp(r),cp(r));
 return s?c[0].map((_,i)=>c.map(v=>v[i])):cp(c);
}

const transpose=A=>A[0].map((_,j)=>A.map(v=>v[j])), mm=(A,B)=>A.map(u=>mul(u,B)), eq=(a,b)=>a.length===b.length&&a.every((x,j)=>x===b[j]), EQ=(A,B)=>A.length===B.length&&A.every((u,i)=>eq(u,B[i])),
 K=[1,4,5,8,9,12,13], UW=[1,5,13], H4=[1,2,4];


const ids=[];for(let i=0;i<8;i++)for(let j=i+1;j<8;j++)for(let k=j+1;k<8;k++)ids.push([i,j,k]);
const det=(a,b,c,i,j,k)=>a[i]*(b[j]*c[k]-b[k]*c[j])+a[j]*(b[k]*c[i]-b[i]*c[k])+a[k]*(b[i]*c[j]-b[j]*c[i]);
const wedge=(a,b,c)=>ids.map(([i,j,k])=>det(a,b,c,i,j,k));
const pairs=A=>A.flatMap((u,i)=>A.slice(i+1).map(w=>[u,w]));
function qmark(F,l,s){
 const p=gp(F,l),r=s?(p<8?2:3):(p<8?2:1),g=marked(p,s);
 const H0=r===1?g.flatMap(u=>pairs(e).map(([v,w])=>wedge(u,v,w))):
          r===2?pairs(g).flatMap(([u,v])=>e.map(w=>wedge(u,v,w))):
          g.flatMap((u,i)=>pairs(g.slice(i+1)).map(([v,w])=>wedge(u,v,w)));
 const h=hermiteRows(H0.filter(w=>w.some(Boolean)),56,false);return h.R.slice(0,h.d);
}
function qnat(F,h,s){
 const a=gp(F,h),k=V.find(k=>V.every(l=>bt(k,gp(F,l))===+!!(l&h))),c=er(a,k),b=cp(c),r=a<8?2:1;
 const P=ids.map(tt=>{
  let w=Array(56).fill(0n);
  for(let m=0;m<8;m++){
   const flag=[m&1,m&2,m&4];if(flag.filter(Boolean).length<r)continue;
   const us=tt.map((i,j)=>(flag[j]?c:b)[i]),z=wedge(...us);
   w=w.map((x,k)=>x+z[k]);
  }
  return w;
 });
 return s?comp(P):P;
}
function cm(F,l,s){return marked(gp(F,l),s);}
function cn(F,h,s){
 const a=gp(F,h),k=V.find(k=>V.every(l=>bt(k,gp(F,l))===+!!(l&h))),P=er(a,k);
 return s?comp(P):P;
}

const nameG=[0,1,2,4,8],gI=I(4),gP=[Array(4).fill(0n),...gI];
const rootsG=new Map();
for(let i=0;i<5;i++)for(let j=i+1;j<5;j++){
 const u=gP[j].map((x,z)=>x-gP[i][z]),b=u.findIndex(x=>x);
 rootsG.set(nameG[i]^nameG[j],[u,gI.flatMap((w,k)=>k===b?[]:[w.map((x,z)=>x-u[k]*u[b]*gI[b][z])])]);
}
const idsG=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]], eG=I(6);
const wG=(u,v)=>idsG.map(([i,j])=>u[i]*v[j]-u[j]*v[i]);
const gfull=l=>[13,14,15].includes(l);
function Gmark(F,l,s){
 const p=gp(F,l),R=rootsG.get(p);
 if(!R)return gfull(p)!==!!s?eG:[];
 if(s) return pairs(R[1]).map(([a,b])=>wG(a,b));
 const h=hermiteRows(gI.map(u=>wG(R[0],u)),6,false);return h.R.slice(0,h.d);
}
function Gnat(F,h,s){
 const p=gp(F,h),R=rootsG.get(p);
 if(!R)return gfull(p)!==!!s?eG:zero(6);
 const k=l=>V.find(v=>gp(F,v)===l);
 const a=[1,2,4,8].map(l=>BigInt(!!(k(l)&h))), u=R[0],d=dot(a,u);
 if(d!==1n&&d!==-1n)throw Error('wrong graph active flag');
 const pG=a.map(x=>u.map(z=>x*z*d)),C=cp(pG), LC=idsG.map(([i,j])=>wG(C[i],C[j]));
 return s?transpose(LC):cp(LC);
}
return {bor,natural,qmark,qnat,cm,cn,Gmark,Gnat};})();


function orout(F,s=0,kind='OR',fullDef=false){
 const dot=(u,v)=>u.reduce((s,x,i)=>s+x*v[i],0n);
 const H=[1,2,4],Ls=[1,4,5,8,9,12,13], all=Array.from({length:15},(_,j)=>j+1);
 const [n,nat,mark]=kind==='G2'?[6,ov.Gnat,ov.Gmark]:kind==='Q'?[56,ov.qnat,ov.qmark]:kind==='C'?[8,ov.cn,ov.cm]:[64,ov.natural,ov.bor];
 const O={n,Q:H.map(h=>nat(F,h,s)),M:all.reduce((a,l)=>(a[l]=mark(F,l,s),a),{}),A:all.reduce((a,l)=>(a[l]=mark(F,l,1-s),a),{})};
 const projector=(C,i,s)=>s?C.Q[i]:bId(C.n).map((r,j)=>minus(r,C.Q[i][j],1n));
 const hm=(A,m)=>{const a=hermiteRows(A,m,false);return a.R.slice(0,a.d);};
 const apply=(X,Y)=>!X.length?[]:!Y.length?X.map(()=>[]):bmm(X,Y);
 const Q=O.Q[1],X=hm(Q,O.n),P=hm(O.M[3],O.n),x=X.length;
 const W=[1,5,13], WAnn0= W.flatMap(l=>O.A[l]);
 const d0=fullDef?hm(apply(P,O.Q[1]),O.n):[];
 const WAnn=fullDef?(d0.length?hermiteRows(tr(d0),d0.length,true).U.slice(d0.length):bId(O.n)):WAnn0;
 const rawU=WAnn.length?apply(X,tr(WAnn)):X.map(()=>[]);
 const WProj=hermiteRows(rawU.length?tr(rawU):[],x,true);
 const Udim=x-WProj.d;
 // coker cut coordinates: coordinates in X mapped using a basis of full, integral annihilator of its intersection with marks.
 const WX=hermiteRows(rawU,WAnn.length,true),Wu=WX.d?tr(hermiteRows(transN(WX.U.slice(WX.d),x),WX.U.length-WX.d,true).U.slice(WX.U.length-WX.d)):Array.from({length:x},()=>[]);
 function transN(A,n){return A.length?tr(A):Array.from({length:n},()=>[]);}
 if((Wu[0]?.length??0)!==WProj.d)throw Error('wrong integral cut rank');
 const Xf=X.length?icoords(X,O.n):()=>[];

 const cut=u=>apply([Xf(u)],Wu)[0];
 const dimP=(Ls)=>P.length-hermiteRows(apply(P,tr(Ls.flatMap(l=>O.A[l]))),Ls.flatMap(l=>O.A[l]).length,false).d;
 function prep(S){
  const k=4;
  S={...S,Q:S.Q.map(big),M:Object.fromEntries(all.map(l=>[l,big(S.M[l])]))};
  const HJ=[];
  for(let a=0;a<2;a++)for(let b=0;b<2;b++){
   const H=bmm(bmm(projector(S,1,0),projector(S,0,a)),projector(S,2,b));
   const V=bmm(bmm(projector(O,1,1),projector(O,0,a)),projector(O,2,b));
   HJ.push([hm(tr(H),S.n),hm(V,O.n)]);
  }
  const offsets=[0],terms=[];
  for(const [F,V]of HJ){for(const f of F)for(const v of V)terms.push([f,v]);offsets.push(terms.length);}
  const rows=new Map();
  for(const l of Ls){
   const f=S.M[l].map(row=>HJ.map(([F,_])=>F.flatMap((a,k)=>{const u=dot(a,row);return u?[[k,u]]:[]})));
   const v=O.A[l].map(row=>HJ.map(([_,V])=>V.flatMap((a,k)=>{const u=dot(a,row);return u?[[k,u]]:[]})));
   for(const a of f)for(const b of v){
    let out=[];
    for(let k=0;k<4;k++)for(const [x,u]of a[k])for(const[y,w]of b[k])out.push([offsets[k]+x*HJ[k][1].length+y,u*w]);
    if(out.length){
     if(out[0][1]<0)out=out.map(([j,x])=>[j,-x]);const key=out.flat().join();
     if(!rows.has(key))rows.set(key,out);
    }
   }
  }
  const sys={nd:terms.length,rows:[...rows.values()]},K=components(sys).flatMap(part=>exactKernelPart(part).B);
  const cTerms=terms.map(([f,v])=>[S.M[3].map(row=>dot(f,row)),cut(v)]);
  return {sys,K,terms,cTerms};
 }
 return {O,X,P,Wu,Udim,prep,cut,dimP,d0};
}


const gcd=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a;};
const norm=u=>{let z=0n;for(const x of u){z=gcd(z,x);if(z===1n)return u;}return z?u.map(x=>x/z):u;};
function exactBasis(n){
 const T=Array(n);let r=0;
 return {add(w){let v=w;for(let i=0;i<n;i++)if(v[i]){if(!T[i]){T[i]=norm(v);r++;return true;}const w=T[i],g=gcd(w[i],v[i]),a=w[i]/g,b=v[i]/g;v=norm(v.map((x,j)=>j>i?x*a-w[j]*b:0n));}return false;},get rank(){return r},T};
}
const absv=x=>x<0n?-x:x;
function outgoingRows(m){
 const T=m.term.map(a=>a.map(v=>v.map(BigInt))),d=T[0]?.[0].length??0,k=T[0]?.[1].length??0;
 return m.basis.map(b=>{
 const out=Array.from({length:k},()=>Array(d).fill(0n));
 for(const [j,c]of b){const [f,v]=T[j],a=BigInt(c);for(let l=0;l<v.length;l++)if(v[l])for(let i=0;i<f.length;i++)if(f[i])out[l][i]+=a*f[i]*v[l];}
 return out;
 });
}
function inspect(prep,blind,tdim,write){
 let j=0;const wi=[4,4,2,2,1,1,1,1],slots=wi.flatMap((w,i)=>Array.from({length:w},()=>i)).map((i,k)=>{const a=j;j+=tdim[i][1];return {i,k,a,d:tdim[i][1]};});
 const B=blind.map(r=>r.map(BigInt));
 const all=exactBasis(B.length);const report=[];
 for(const T of prep){
  const each=exactBasis(B.length), hit=[];
  const S=T.out.map(outgoingRows);
  for(const {i,k,a,d}of slots){
   const R=exactBasis(B.length),w=[],Rraw=exactBasis(d);
   for(const [h,O]of S[i].entries())for(const [l,f]of O.entries())if(f.some(Boolean)){
    const v=B.map(u=>f.reduce((z,x,j)=>x?z+x*u[a+j]:z,0n));
    if(v.some(Boolean)&&R.add(v))w.push([h,l]);
    if(v.some(Boolean)&&each.add(v))hit.push([k,h,l]);
    Rraw.add(f);all.add(v);
   }
   write([T.F,k,i,R.rank,Rraw.rank,w]);
  }
  report.push({F:T.F,rank:each.rank,rankTotal:all.rank,hit});
 }
 return report;
}



const [raw]=readAdditionalClean(D,[[1,7,8,2]]),S=getRaw(raw,0),T=getRaw(raw,1),B=orout(F,0,'OR',true),O=B.O;
const assert=(x,m)=>{if(!x)throw Error(m)};
const P0=big(S.M[3]), P1=big(T.M[3]), Xor=icoords(B.X,O.n), XP=Xor;
const ON=Array.from({length:96},()=>Array(64).fill(0n));
for(const [i,j,z] of OR.raw)ON[i][j]=BigInt(z);
const KN=KV.map(a=>{let b=Array(96).fill(0n);for(const [i,z]of a)b[i]=BigInt(z);return b;});
const M0=S.Q.map(big), bits=[1,4,5,8,9,12,13], d=(u,v)=>u.reduce((z,x,j)=>z+x*v[j],0n),
 eq=(a,b)=>a.length===b.length&&a.every((u,i)=>u.every((x,j)=>x===b[i][j])), zz=A=>A.every(u=>u.every(x=>x===0n));
function checks(N,Qcap,AM){
 if(!zz(bmm(M0[1],N))||!eq(bmm(N,Qcap[1]),N)||![0,2].every(j=>eq(bmm(M0[j],N),bmm(N,Qcap[j]))))throw Error('wrong literal strict or companion');
 let n=0;
 for(const l of bits)if(AM[l].length){
 const P=bmm(big(S.M[l]),N);
 if(!P.every(u=>AM[l].every(v=>d(u,v)===0n)))throw Error('wrong literal carried mark');
 n+=P.length*AM[l].length;}
 return n;
}
const oldOR=bmm(B.P,O.Q[1]), oldK=P1, nO=checks(ON,O.Q,O.A), nK=checks(KN,T.Q.map(big),Object.fromEntries(Object.entries(T.A).map(([l,A])=>[l,big(A)])));

const CO=bmm(P0,ON).map(B.cut), CK=bmm(P0,KN).map(u=>P0.map(v=>d(u,v)));
const correction=Array.from({length:96},()=>Array(96).fill(0n));
for(const [i,j,z] of FIX.raw)correction[i][j]=BigInt(z);
const addCarried=checks(correction,T.Q.map(big),Object.fromEntries(Object.entries(T.A).map(([l,A])=>[l,big(A)])));
const Kfix=KN.map((u,i)=>u.map((v,j)=>v+correction[i][j]));const nKF=checks(Kfix,T.Q.map(big),Object.fromEntries(Object.entries(T.A).map(([l,A])=>[l,big(A)])));
const CKfix=bmm(P0,Kfix).map(u=>P0.map(v=>d(u,v)));
const Jfix=CO.map((u,i)=>u.concat(CKfix[i]));
const f=P0.map(u=>u[65]),L=f.map(x=>[x]),H=hermiteRows(L,1,true), fKer=H.U.slice(H.d);
assert(H.d===1&&H.R[0][0]===1n,"not a primitive fixed raw slot functional");
assert(eq(bmm(fKer,CK),bmm(fKer,CKfix)),"old 31 directions not fixed literally");

assert(CK.every((r,i)=>r.every((x,j)=>String(x)===KP.projected[i][j])),"pin different actual K quotient");
function sat(M,n){
 const H=hermiteRows(M,n,false), r=H.d, B=H.R.slice(0,r);
 if(!r)return {r,units:0};
 for(let j=r-1;j>0;j--){
  const p=H.piv[j],d=B[j][p];for(let i=0;i<j;i++)if(B[i][p])B[i]=minus(B[i],B[j],B[i][p]/d);
 }
 const J=hermiteRows(tr(B),r,false), a=J.piv.map((i,k)=>String(J.R[k][i]));
 return {r,units:a.filter(x=>x==='1').length,non:a.filter(x=>x!=='1')};
}
const CKI=sat(CK,CK[0].length), COI=sat(CO,CO[0].length), CC=CO.map((u,i)=>u.concat(CK[i])), JI=sat(CC,CC[0].length);
const R1=hermiteRows(CO,CO[0].length,true), R2=hermiteRows(CK,CK[0].length,true);
const H1=R1.U.slice(R1.d),H2=R2.U.slice(R2.d);
const KOnMissed=sat(bmm(H1,CK),CK[0].length), OOnMissed=sat(bmm(H2,CO),CO[0].length);
const CQ=icoords(P0,96), Q4=bmm(P0,M0[2]).map(CQ), Q40=bId(32).map((u,i)=>minus(u,Q4[i],1n));
const eig=[Q40,Q4].map(B=>[sat(B,32).r,sat(bmm(B,CO),CO[0].length).r,sat(bmm(B,CK),CK[0].length).r,sat(bmm(B,CC),CC[0].length).r]);
const PK=new Function("AA", "return AA;")(P1);
assert(zz(bmm(P0,tr(PK))),"old K− span was not the actual annihilator");
assert(sat(PK,96).r===64&&sat(PK,96).units===64,"old K− primitive target image changed");
const U=[];for(const z of oldK)U.push(z.concat(Array(48).fill(0n)));
for(const z of oldOR.map(XP))U.push(Array(96).fill(0n).concat(z));
for(const [i,a]of bmm(P0,KN).entries())U.push(a.concat(bmm([P0[i]],ON).map(XP)[0]));

const Ufix=U.slice(0,79);
for(const [i,a]of bmm(P0,Kfix).entries())Ufix.push(a.concat(bmm([P0[i]],ON).map(XP)[0]));
const full=sat(U,144), fullFix=sat(Ufix,144), fixed31=sat(bmm(fKer,CC),65), jointFix=sat(Jfix,65), KfixR=sat(CKfix,32), KfixOnMiss=sat(bmm(H1,CKfix),32);
assert(fullFix.r===111&&fullFix.units===111&&jointFix.r===32&&jointFix.units===32&&KfixR.r===12&&KfixR.units===12&&fixed31.r===31&&fixed31.units===31,"unit combined improvement failed");

return {nO,nK,nKF,addCarried,f: f.flatMap((x,i)=>x?[[i,String(x)]]:[]),fixed31,jointFix,KfixR,KfixOnMiss,fullFix,COr:COI,CKr:CKI,joined:JI,overlap:COI.r+CKI.r-JI.r,KOnMissed,OOnMissed,eig,
 full,rawSource:96,relative:[S.M[3].length,P1.length,B.P.length],relativeCharges:[17,19,10],rawUnitChange:FIX.raw};

`;

const F=[8,1,10,4], OR=JSON.parse(O), kv=JSON.parse(V1).rows0_47.concat(JSON.parse(V2).rows48_95), KP=JSON.parse(P),
fix={raw:[[65,35,-1],[65,39,-1],[65,40,1],[65,42,1],[65,44,1],[65,46,1]]};
const result=new Function("D","F","OR","KV","KP","FIX",boot+body)(D,F,OR,kv,KP,fix);
if(result.overlap!==5||result.joined.r!==32||result.joined.units!==31||result.joined.non.join()!=="9"||
   result.nO!==5856||result.nK!==4416||result.addCarried!==4416||result.f.length!==1||result.f[0].join()!=="21,1")
 throw Error("wrong original overlap or source coefficient");
console.log(JSON.stringify(result,null,2));
