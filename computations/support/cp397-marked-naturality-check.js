"use strict";
// Replay only the frozen CP396/397 chart at the one supplied absolute cutoff.
// Axis (d,s) is a source and (d,i,j) a target with origin s=d[0].
const perm=(a)=>a.length===0?[[]]:a.flatMap((x,i)=>perm(a.slice(0,i).concat(a.slice(i+1))).map(z=>[x,...z]));
const V=[0,1,2,3], tags=perm(V),
  key=(d,i=-1,j=-1)=>[d.join(""),i,j].join(":"),
  word=(s,i)=>(1<<s)|(i<0?0:1<<i);
const fail=(b,n)=>{if(!b)throw Error(n);};
function diagram(n){
 const named=Array.from({length:n},(_,i)=>word(i,(i+1)%n)), roster=new Set(named);
 const axes=new Map(), E=[],A=[];
 for(const d of tags){
  const s=d[0], e=key(d), g=[];axes.set(e,word(s,-1));g.push(e);
  for(const i of V)if(i!==s)for(const j of [0,1]){
   const k=key(d,i,j);axes.set(k,word(s,i));
   // Original simultaneous tie/zero choices valid on EVERY source-order tag.
   if(s<n && (i===(s+1)%n || (i===(s+n-1)%n && j===0)))g.push(k);
  }
  // Old triangle fixture kills its omitted axes and anchors the unused source.
  if(s<n)E.push(g);
 }
 fail(axes.size===168,"axes");
 for(const g of E){
  fail(g.length===4,"full source norm");
  const v=Array(n).fill(0);
  for(const k of g){const w=axes.get(k); if(roster.has(w))v[named.indexOf(w)]++;}
  fail(v.reduce((a,b)=>a+b,0)===3,"visible source norm before word summing");
  A.push(v);
 }
 return [A,E,axes];
}
const mod=(a,q)=>(a%q+q)%q;
const hash=(y,q)=>y.reduceRight((z,w)=>q*z+mod(w,q),0);
function decode(z,q,n){return Array.from({length:n},()=>{const v=z%q;z=Math.floor(z/q);return v;});}
function hull(A,q,n){
 let S=new Set([0]);
 for(const v of A){
  const T=new Set();
  for(const z of S){const y=decode(z,q,n);for(let t=0;t<q;t++)T.add(hash(y.map((a,i)=>a+t*v[i]),q));}
  S=T;
 }
 return S;
}
function res(y){return y.reduce((z,a,j)=>z+(-2)**(y.length-j-1)*a,0);}
function inverse(y){
 const den=1-(-2)**y.length, x=[res(y)];
 for(let i=1;i<y.length;i++)x.push(den*y[i-1]-2*x[i-1]);
 fail(x.every((v,i)=>2*v+x[(i+1)%x.length]===den*y[i]),"inverse");
 return [x,den];
}
const stats=[];
for(const [n,q,Y,H,quot] of [[3,9,[6,5,4],[-6,-4,-5],9],[4,5,[1,3,2,0],[1,0,2,3],5]]){
 const [A,E,axes]=diagram(n);const X=hull(A,q,n);
 fail(X.size*quot===q**n && X.has(hash(Y,q))&&!X.has(hash(H,q)),"whole raw image");
 fail(hash(Y,3)===hash(H,3),"depth-one pointed values"); 
 const [u,d]=inverse(Y),[v,e]=inverse(H);fail(d===e,"den");
 const a=u.reduce((z,j)=>z+j*j,0),b=v.reduce((z,j)=>z+j*j,0);
 fail(a===b,"full and retained original-coordinate squared norms");
 let restrictions=0;
 for(let m=0;m<(1<<n)-1;m++){
  const B=A.map(cols=>cols.filter((_,i)=>m&(1<<i)));
  fail(hull(B,q,B[0].length).size===q**B[0].length,"proper union");
  restrictions++;
 }
 stats.push({shape:n,rawAxes:axes.size,physicalDonors:E.length,modulus:q,imageSize:X.size,
   residues:[mod(res(Y),q),mod(res(H),q)],depthOne:decode(hash(Y,3),3,n),
   fullSquaredNorm:[2*a,3*d*d],visibleSquaredNorm:[a,2*d*d],properSubunions:restrictions});
}
console.log(JSON.stringify(stats));

function leafHoldout(){
 const arcs=[[0,1],[1,2],[2,0],[2,3]], named=arcs.map(([s,i])=>word(s,i)), axes=new Map(), E=[],A=[];
 for(const d of tags){
  const s=d[0], e=key(d), g=[];axes.set(e,word(s,-1));g.push(e);
  for(const i of V)if(i!==s)for(const j of [0,1]){
   const k=key(d,i,j);axes.set(k,word(s,i));
   if(s<3&&(i===(s+1)%3||(i===(s+2)%3&&j===0)))g.push(k);
   if(s===2&&i===3&&j===0)g.push(k); // same actual tied and killed quarter stages
   if(s===3&&i===2)E.push([k]); // both original FREE axes; source3 independently anchored
  }
  if(s<3)E.push(g);
 }
 fail(axes.size===168&&E.length===30,"raw leaf stage");
 for(const g of E){
  const v=Array(4).fill(0);
  for(const k of g){const w=axes.get(k),i=named.indexOf(w);if(i>=0)v[i]++;}
  A.push(v);
 }
 const Y=[-5,3,-1,-2],H=[1,-3,5,4],q=9,X=hull(A,q,4);
 fail(X.size===729&&X.has(hash(Y,q))&&!X.has(hash(H,q)),"full leaf image");
 fail(hash(Y,3)===hash(H,3),"matched leaf depth one vector");
 const [u,d]=inverse(Y.slice(0,3)),[v,e]=inverse(H.slice(0,3));
 fail(d===9&&d===e,"12 free leaf axes keep canonical residual denominator");
 const squares=x=>x.reduce((z,a)=>z+a*a,0), tY=d*Y[3]-u[2],tH=d*H[3]-v[2];
 const extra=(x,t)=>2*x[2]*x[2]+t*t;
 fail(squares(u)===squares(v)&&squares(u)===891,"fixed common three-source term");
 fail(extra(u,tY)===extra(v,tH)&&extra(u,tY)===891,"fixed leaf metric term");
 for(let mask=0;mask<15;mask++){
  const B=A.map(cols=>cols.filter((_,i)=>mask&(1<<i)));
  fail(hull(B,q,B[0].length).size*(mask===7?9:1)===q**B[0].length,"leaf restriction");
 }
 return {shape:"triangle+nontrivial typed leaf",rawAxes:axes.size,physicalDonors:E.length,
   freeLeafDonors:E.filter(g=>g.length===1).length,modulus:q,imageSize:X.size,
   depthOne:decode(hash(Y,3),3,4),residues:[mod(res(Y.slice(0,3)),q),mod(res(H.slice(0,3)),q)],
   norms:[["33","4"],["77","12"]],properSubunions:15};
}
console.log(JSON.stringify(leafHoldout()));
