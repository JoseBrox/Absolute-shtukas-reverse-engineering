"use strict";
const A=(ok,m)=>{if(!ok)throw Error(m);};
const V=[0,1,2,3], per=v=>v.length?v.flatMap((x,i)=>per(v.filter((_,k)=>k!==i)).map(w=>[x,...w])):[[]];
const tags=per(V), word=(s,j=s)=>(1<<s)|(1<<j);
const masks=V.map(s=>word(s,(s+1)%4)), Aidx=[0,1,2], Bidx=[0,2,3], Uidx=[0,2];
const key=x=>x.join(), mod=(a,q)=>(a%q+q)%q, axes=[], rows=[], stock=[];
const cut=(x,I)=>I.map(i=>x[i]);
let tied=0,free=0,killed=0;
for(const d of tags){
 const s=d[0], k=[d.join(""),"S",word(s)], g=[k];axes.push(k);
 for(const j of V)if(j!==s)for(const e of [0,1]){
  const t=[d.join(""),[j,e].join(),word(s,j)];axes.push(t);
  if(j===(s+1)%4 || j===(s+3)%4 && e===0){g.push(t);tied++;}
  else if(j===(s+3)%4){killed++;}
  else{free++;stock.push([t]);}
 }
 const col=masks.map(m=>g.filter(t=>t[2]===m).length);stock.push(g);
 if(rows[s]) A(key(col)===key(rows[s]),"six physical tags disagree");
 rows[s]=col;A(g.length===4,"original CP397 raw generator weight");
}
A(axes.length===168&&tags.length===24&&tied===72&&free===48&&killed===24,"original raw axis stock");
const rawWords=[...new Set(axes.map(x=>x[2]))];
for(const I of [Aidx,Bidx,Uidx,V]){
 const filt=rawWords.filter(w=>I.some(i=>(w&masks[i])===masks[i]));
 A(filt.length===I.length&&I.every(i=>filt.includes(masks[i])),"literal union should be exact named pair words");
}
for(const g of stock)if(g.length===1)A(g.every(x=>!masks.includes(x[2])),"hidden diagonal free axes do not enter");
const full=x=>V.map((_,i)=>rows.reduce((z,r,j)=>z+r[i]*x[j],0));
A(key(full([1,0,1,0]))==="2,1,2,1"&&key(full([1,-2,-1,2]))==="0,-5,0,5","pre-frozen actual raw marks");
const inv=(a,q)=>{for(let x=0;x<q;x++)if(mod(a*x,q)===1)return x;throw Error("nonunit");};
const v=(n,q)=>Array.from({length:q**n},(_,z)=>Array.from({length:n},(_,i)=>Math.floor(z/q**i)%q));
const checks=[];
for(const q of [3,9,27]){
 const I=new Set(), M=new Set(), N=new Set(), U=new Set(), i5=inv(5,q), i17=inv(17,q);
 for(const x of v(4,q)){
  const y=full(x).map(a=>mod(a,q));
  I.add(key(y)); M.add(key(cut(y,Aidx))); N.add(key(cut(y,Bidx))); U.add(key(cut(y,Uidx)));
 }
 A(M.size===q**3&&N.size===q**3&&U.size===q**2,"full original patch images");
 for(const y of v(4,q)){
  const c=mod(2*(y[0]+y[2])*i5,q), u=y[1]-c, w=y[3]-c;
  A(I.has(key(y))===(mod(4*u+w,3)===0),"true gluing fibre");
 }
 for(const [a,b] of v(2,q)) for(let r=0;r<q;r++){
  const c=mod(2*(a+b)*i5,q);
  const x0=[2*a*i5,a*i5,2*b*i5,b*i5], yu=full(x0).map(t=>mod(t,q));
  const Anew=[a,mod(c+r,q),b,mod(c-8*i17*r,q)];
  const Bnew=[a,mod(c-8*i17*r,q),b,mod(c+r,q)];
  const lattA=[-4,8,1,-2].map((t,j)=>t*r*i17+x0[j]);
  const lattB=[1,-2,-4,8].map((t,j)=>t*r*i17+x0[j]);
  A(key(full(lattA).map(t=>mod(t,q)))===key(Anew)&&I.has(key(Anew)),"A local metric section");
  A(key(full(lattB).map(t=>mod(t,q)))===key(Bnew)&&I.has(key(Bnew)),"B local metric section");
  if(r===0) A(key(yu)===key(Anew)&&key(yu)===key(Bnew),"same local section on literal U");
 }
 const hostile=[2,1,2,2].map(t=>mod(t,q));
 A(M.has(key(cut(hostile,Aidx)))&&N.has(key(cut(hostile,Bidx)))&&!I.has(key(hostile)),"pre-frozen hostile merged target");
 checks.push({q,physicalSourceStates:q**4,shared:U.size,A:M.size,B:N.size,joint:I.size,sameMapSectionChecks:2*q**3});
}
// Compute true raw energy via the original directed recurrence, without a Gram inversion.
const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a;};
const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);const g=gcd(a,b);return[a/g,b/g];};
const fadd=([a,b],[c,d])=>Q(a*d+b*c,b*d), fsub=([a,b],[c,d])=>Q(a*d-b*c,b*d);
const fdiv=([a,b],[c,d])=>Q(a*d,b*c), fs=([a,b])=>b===1n?a.toString():String(a)+"/"+String(b);
function trueEnergy(Y){
 const [a,u,b,v]=Y.map(BigInt);
 const X0=8n*a-4n*u+2n*b-v, X1=15n*a-2n*X0, X2=15n*u-2n*X1, X3=15n*b-2n*X2;
 return Q(2n*(X0**2n+X1**2n+X2**2n+X3**2n),675n);
}
const holds=[[2,1,2,1],[0,-5,0,5]].map(Y=>{
 const [a,u,b,v]=Y.map(BigInt), c5=2n*(a+b), ru=5n*u-c5, rv=5n*v-c5;
 const qu=Q(2n*(a*a+b*b),15n), marginal=Q(10n*(ru*ru+rv*rv),1275n);
 const e=trueEnergy(Y), cond=fsub(e,qu), sum=fadd(qu,marginal);
 A(fs(cond)===fs(Q(2n*(17n*ru*ru+16n*ru*rv+17n*rv*rv),3375n)),"joint energy from original recurrence");
 return {Y,full:fs(e),additive:fs(sum),gap:fs(fsub(e,sum)),conditionalRatio:fs(fdiv(cond,marginal))};
});
A(holds[0].gap==="32/255"&&holds[0].conditionalRatio==="17/9"&&holds[1].conditionalRatio==="17/25","pre-frozen endpoints");
console.log(JSON.stringify({axes:axes.length,tags:tags.length,tied,free,killed,checks,holds}));
