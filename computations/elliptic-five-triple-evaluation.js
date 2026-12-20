
"use strict";
const A=(x,s)=>{if(!x)throw Error(s);};
const f=a=>(a%5+5)%5, num=a=>f(a), ff=Array.from({length:25},(_,i)=>i);
const fa=(a,b)=>f(a%5+b%5)+5*f((a/5|0)+(b/5|0));
const fn=a=>f(-a%5)+5*f(-(a/5|0)), fs=(a,b)=>fa(a,fn(b));
const fm=(a,b)=>f((a%5)*(b%5)+2*(a/5|0)*(b/5|0))+5*f((a%5)*(b/5|0)+(a/5|0)*(b%5));
function fp(a,n){let r=1;while(n){if(n%2)r=fm(r,a);a=fm(a,a);n=Math.floor(n/2);}return r;}
const fi=a=>{A(a!==0,"unit inverse");return fp(a,23);};
const Q=27, rn=n=>Array.from({length:n},(_,i)=>i), arr=()=>Array(Q).fill(0);
const k=a=>{let u=arr();u[0]=a;return u;};const t=arr();t[1]=1;
const add=(a,b)=>a.map((x,j)=>fa(x,b[j])), neg=a=>a.map(fn), sub=(a,b)=>add(a,neg(b));
function mul(a,b){let u=arr();for(let i=0;i<Q;i++)if(a[i])for(let j=0;j<Q-i;j++)if(b[j])u[i+j]=fa(u[i+j],fm(a[i],b[j]));return u;}
const sq=a=>mul(a,a), cu=a=>mul(sq(a),a);
const Fro=(a,q)=>{let b=arr();for(let i=0;i*q<Q;i++)b[i*q]=fp(a[i],q);return b;};
const zero=a=>a.every(x=>x===0), val=a=>a.findIndex(x=>x!==0)<0?Infinity:a.findIndex(x=>x!==0);
function solve(poly,a,d){
 let v=k(a);A(poly(v)[0]===0,"constant on curve");
 for(let j=1;j<Q;j++)v[j]=fm(fn(poly(v)[j]),fi(d));
 A(zero(poly(v)),"entire truncated local equation");return v;
}
const all=(n,k,x=0)=>!k?[[]]:Array.from({length:n-x-k+1},(_,j)=>j+x).flatMap(i=>all(n,k-1,i+1).map(z=>[i,...z]));
function det(M){
 if(!M.length)return k(1);let s=k(0);
 for(let j=0;j<M.length;j++)s=add(s,mul(j%2?neg(M[0][j]):M[0][j],det(M.slice(1).map(row=>row.filter((_,k)=>k!==j)))));
 return s;
}
function smith(M){
 let prev=0,out=[],n=M.length,m=M[0].length;
 for(let h=1;h<=n;h++){
  let v=Infinity;
  for(const I of all(n,h))for(const J of all(m,h))v=Math.min(v,val(det(I.map(i=>J.map(j=>M[i][j])))));
  A(Number.isFinite(v),"adequate precision for nonzero minor");out.push(v-prev);prev=v;
 }
 return out;
}
const pts=ff.flatMap(x=>ff.filter(y=>fm(y,y)===fs(fp(x,3),x)).map(y=>[x,y])).concat(["O"]);
const equals=(a,b)=>a.join()===b.join();const checks={}, witnesses=[], groups={};
for(const P of pts){
 let base,sectionBase,orbit=P==="O"?1:P.every(x=>fp(x,5)===x)?1:2;
 if(P==="O"){
  const z=solve(z=>sub(sub(z,cu(z)),sq(t)),0,1);
  base=[sq(z),z,t,k(1)];sectionBase="infinity";
 }else if(P[1]!==0){
  const x=add(k(P[0]),t), side=sub(cu(x),x);
  const y=solve(y=>sub(sq(y),side),P[1],fm(2,P[1]));
  base=[k(1),x,y,sq(x)];sectionBase="x-parameter";
 }else{
  const side=sq(t);
  const x=solve(x=>sub(sub(cu(x),x),side),P[0],fs(fm(3,fm(P[0],P[0])),1));
  base=[k(1),x,t,sq(x)];sectionBase="y-parameter";
 }
 const rows=[1,5,25].map(q=>base.map(s=>Fro(s,q)));const S=smith(rows);
 const anchor1=[rows[0],rows[1]],anchor2=[rows[0],rows[2]],tail=[rows[1],rows[2]];
 const Ps=[anchor1,anchor2,tail].map(smith);
 A(equals(S,orbit===1?[0,1,6]:[0,0,1]),"actual triple Smith");
 const e=orbit===1?[[0,1],[0,1],[0,5]]:[[0,0],[0,1],[0,0]];
 A(Ps.every((p,i)=>equals(p,e[i])),"all 3 pair Smith");
 const key=sectionBase+":"+orbit;groups[key]=(groups[key]||0)+1;
 const bucket=checks[orbit]||{N:0,triple:0,pairs:[0,0,0]};bucket.N++;
 bucket.triple+=S.reduce((a,b)=>a+b,0);Ps.forEach((s,i)=>bucket.pairs[i]+=s.reduce((a,b)=>a+b,0));checks[orbit]=bucket;
 if(orbit===1){
  const w=[arr(),arr(),Fro(t,5)];
  const big=rows.map((r,j)=>r.concat([w[j]]));
  A(equals(smith(big),[0,1,5]),"actual witness not in joint image");
  for(const I of [[0,1],[0,2],[1,2]])A(equals(smith(I.map(i=>rows[i])),smith(I.map(i=>big[i]))),"actual witness passes all pairs");
  witnesses.push(P);
 }
}
A(checks[1].N===8&&checks[2].N===24&&checks[1].triple+checks[2].triple===80,"total triple length");
const totalPairs=rn(3).map(i=>checks[1].pairs[i]+checks[2].pairs[i]);A(equals(totalPairs,[8,32,40]),"total pair lengths");
const defects=rn(8).map(i=>Math.min(6,i+1)-Math.min(5,i+1));A(equals(defects,[0,0,0,0,0,1,1,1]),"first triple gap exactly depth 6");
console.log({precision:Q,charts:groups,checks,totalPairs,totalTriple:80,witnessLocations:witnesses,defects});
