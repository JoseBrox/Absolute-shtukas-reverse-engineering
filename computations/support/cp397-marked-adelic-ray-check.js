"use strict";
const report = (() => {
const M=[[2,1,0],[0,2,1],[1,0,2]], U=[[1,0,0],[0,1,0],[4,-2,1]], V=[[0,0,1],[1,0,-2],[-2,1,4]];
const y=[4,5,6], z=[6,5,4], mm=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,t,k)=>s+t*B[k][j],0))), mv=(A,b)=>mm(A,b.map(x=>[x])).flat();
const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b); const check=(b,s)=>{if(!b)throw Error(s);};
const det=A=>A[0].reduce((s,a,j)=>s+((-1)**j)*a*(A[1][(j+1)%3]*A[2][(j+2)%3]-A[1][(j+2)%3]*A[2][(j+1)%3])*((-1)**j),0);
check(det(U)===1&&det(V)===1&&eq(mm(mm(U,M),V),[[1,0,0],[0,1,0],[0,0,9]]),"fixed Smith diagram");
check(eq(mv(U,y),[4,5,12])&&eq(mv(U,z),[6,5,18]),"fixed matrix marks");
const X=[4,4,7], Z=[6,6,3];
check(eq(mv(M,X),y.map(a=>3*a))&&eq(mv(M,Z),z.map(a=>3*a))&&X.reduce((s,x)=>s+x*x,0)===81&&Z.reduce((s,x)=>s+x*x,0)===81,"native norms");
const report=[];
let last=null;
for(let h=1;h<=3;h++){
  let q=3**h, mod=v=>((v%q)+q)%q, enc=a=>mod(a[0])+q*(mod(a[1])+q*mod(a[2])), dec=i=>[i%q,Math.floor(i/q)%q,Math.floor(i/q/q)];
  let O=new Set();
  for(let i=0;i<q;i++)for(let j=0;j<q;j++)for(let k=0;k<q;k++)O.add(enc(mv(M,[i,j,k])));
  const extend=v=>{let S=new Set(); for (const w of O) {const t=dec(w); for(let j=0;j<q;j++) S.add(enc(t.map((a,i)=>a+j*v[i])));} return S;};
  let A=extend(y), B=extend(z);
  check(O.size===q**3/(3**Math.min(h,2))&&A.size===q**3/3&&B.size===O.size,"image sizes");
  check(O.has(enc(z))&&O.has(enc(y))===(h===1),"native marked membership");
  if(last){let pred=S=>new Set([...S].map(w=>last.enc(dec(w)))); const agree=(S,T)=>S.size===T.size&&[...S].every(x=>T.has(x)); check(agree(pred(O),last.O)&&agree(pred(A),last.A)&&agree(pred(B),last.B),"actual cap compatibility");}
  report.push({h,q,sizes:[O.size,A.size,B.size],residues:[12%9,18%9],yInBase:O.has(enc(y)),zInBase:O.has(enc(z))});
  last={enc,O,A,B};
}
return {report,fullSquared:6,visibleSquared:"9/2"};
})();
console.log(JSON.stringify(report));
