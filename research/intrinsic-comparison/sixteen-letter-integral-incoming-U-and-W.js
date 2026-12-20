// Usage node script.js E44.js clean540.js odd-determinant-driver.js zero-U-natural-OR-output.json W-quotient.json
"use strict";
const fs=require("fs"),[EText,DText,seedText,resText,quotientText]=process.argv.slice(2).map(p=>fs.readFileSync(p,"utf8"));
const assert=(x,s)=>{if(!x)throw Error(s)};

const I=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>BigInt(i===j))), zero=(n,m=n)=>Array.from({length:n},()=>Array(m).fill(0n)),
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
const end=seedText.lastIndexOf("const fs=require('fs');const args=");
const engine=new Function("Esource","Dsource",seedText.slice(0,end)+"\nreturn intTypes(Esource,Dsource).T;")(EText,DText);
const pin=JSON.parse(resText).find(z=>z[0]===3&&z[1]===0),AQ=JSON.parse(quotientText),F0=[8,9,2,4],WW=[4,9,12];
const A=H4.map(h=>natural(F0,h,0)), Ms=Object.fromEntries(V.map(l=>[l,bor(F0,l,0)])), Cs=Object.fromEntries(V.map(l=>[l,bor(F0,l,1)]));
for(const [i,h]of H4.entries()){
 const R=A[i];
 assert(EQ(mm(R,R),R)&&EQ(mm(Ms[h],R),Ms[h]),"bad literal source natural retraction");
 for(let j=0;j<i;j++)assert(EQ(mm(R,A[j]),mm(A[j],R)),"wrong source natural commutation");
 for(const u of R)assert(Cs[h].every(w=>!dot(u,w)),"source natural head image escaped mark");
 for(const l of V.filter(l=>!(l&h)))for(const u of Ms[l])assert(Cs[l].every(w=>!dot(mul(u,R),w)),"source old mark carry");
}

function certifyFullColumnUnits(rows,n){
 const R=rows.map(u=>[...u]);
 for(let k=0;k<n;k++){
  let a=-1,b=-1;
  for(let j=k;j<n&&b<0;j++)for(let i=k;i<R.length;i++)if(R[i][j]===1n||R[i][j]===-1n){a=i;b=j;break;}
  if(b<0)return false;
  [R[k],R[a]]=[R[a],R[k]];
  for(const u of R)[u[k],u[b]]=[u[b],u[k]];
  for(let i=k+1;i<R.length;i++){const c=R[i][k]*R[k][k];if(c)for(let j=k;j<n;j++)R[i][j]-=c*R[k][j];}
 }
 return true;
}
assert(certifyFullColumnUnits([3,...UW].flatMap(l=>Cs[l]),64),"W-only source U not proven zero at all depths");
assert(rat([3,...UW].flatMap(l=>Cs[l]))===64,"W-only donor has a nonzero actual U source");
const infos=[];
for(const [j,g]of pin[3].entries()){
 const T=engine[2*j+1],w=g.witness,N=w.raw.map(r=>{const v=Array(44).fill(0n);for(const [k,x]of r)v[k]=BigInt(x);return v;});
 const Q=T.Q.map(A=>A.map(u=>u.map(BigInt))), C=Object.fromEntries(V.map(l=>[l,T.A[l].map(u=>u.map(BigInt))]));
 assert(w.F.join()===F0.join()&&N.length===64&&N.every(u=>u.length===44),"incorrect normalized OR arrow");
 assert(mm(A[1],N).every(v=>v.every(x=>!x))&&EQ(mm(N,Q[1]),N),"wrong original strict head direction");
 for(const h of [0,2])assert(EQ(mm(A[h],N),mm(N,Q[h])),"wrong original natural-to-frozen companion intertwiner");
 let nc=0;
 for(const l of K)for(const u of Ms[l])for(const x of C[l]){
  assert(!dot(mul(u,N),x),"original raw OR→E− carried mark violation");nc++;
 }
 const S=w.source.map(r=>{const v=Array(64).fill(0n);for(const [k,x]of r)v[k]=BigInt(x);return v;});
 const ret=S.map(v=>{
  for(const l of [3,...WW])assert(Cs[l].every(w=>!dot(v,w)),"not actual OR source relative word");
  const u=mul(v,N);
  for(const l of [2,...WW])assert(C[l].every(w=>!dot(u,w)),"not actual E− target relative word");
  return String(u[9]);
 });
 assert(ret.join()==="0,-1","OR raw9 return is not an actual integer unit");
 infos.push({target:j,rows:N.map((v,i)=>[i,v.flatMap((x,j)=>x?[[j,String(x)]]:[])]).filter(z=>z[1].length),carryPairings:nc,raw9:ret,
  witnessSource:S[1].flatMap((x,i)=>x?[[i,String(x)]]:[]),witnessTarget:mul(S[1],N).flatMap((x,i)=>x?[[i,String(x)]]:[])});
}
const visible=AQ.WQuotient.map((A,i)=>[i,A.flatMap((u,j)=>u.some(x=>x!=="0")?[j]:[])])
 .filter(z=>z[1].length);
assert(visible.map(z=>z[0]).join()==="4,5,6,7,10,11"&&visible.every(z=>z[1].join()==="3"),"missing quotient selectors not literal E− raw9");
assert(visible.every(([i])=>JSON.stringify(AQ.WT[i][3])==='[[9,"1"]]'),"not actual W raw9 quotient selectors");
const isos=[...new Set(visible.flatMap(([i])=>AQ.WQuotient[i][3].flatMap((x,j)=>x==="1"?[j]:[])))];
assert(isos.length===6&&visible.every(([i])=>AQ.WQuotient[i][3].filter(x=>x!=="0").join()==="1"),"remaining quotient is not a unit permutation");
const triples=[];for(const a of H)for(const b of H)if(b!==a)for(const c of H)if(![a,b,a^b].includes(c))triples.push([a,b,c]);
const ordered=[], Uordered=[];
for(const G of triples)for(let t=0;t<8;t++){
 const B=G.concat([8|t]),F=F0.map(x=>gp(B,x));
 const T=[marked(8|t,0)[0]];
 for(const y of H){
  const z=H.find(z=>H.every(x=>bt(z,gp(G,x))===bt(y,x)));
  assert(z,"wrong inverse dual vertex transform");T.push(e[z].map(x=>bt(z,t)?-x:x));
 }
 for(const ell of V){
  const u=marked(gp(F0,ell),0),v=marked(gp(F,ell),0),A=marked(gp(F,ell),1);
  assert(u.length===v.length&&u.every(w=>A.every(a=>!dot(mul(w,T),a))),"template stabilizer changes a literal mark");
 }
 for(const h of H4){
  const canonical=er(gp(F0,h),V.find(k=>V.every(l=>bt(k,gp(F0,l))===+!!(l&h)))),
      actual=er(gp(F,h),V.find(k=>V.every(l=>bt(k,gp(F,l))===+!!(l&h))));
  assert(EQ(mm(canonical,T),mm(T,actual)),"actual natural head not transported by comb integral map");
 }
 ordered.push(F);Uordered.push([1,2,8,12].map(x=>gp(B,x)));
}
assert(triples.length===168&&new Set(ordered.map(F=>F.join())).size===1344,"wrong natural OR geometry stock");
const quantity=56n*19520n,den=998935n;
assert(quantity>den&&new Set(ordered.concat(Uordered).map(F=>F.join())).size===2688&&ordered.length===24*56,"insufficient original same-normal OR rank mass");
console.log(JSON.stringify({infos,allSixPerQuarter:visible,WPerQuarter:6,WGlobalRank:24,unchangedUGlobalRank:152,
 nativeStocks:[triples.length,ordered.length,24,56],rankMassInB:[String(quantity),String(den)],fractionUsed:[String(den),String(quantity)]},null,2));
