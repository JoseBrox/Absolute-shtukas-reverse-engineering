"use strict";
const A=(x,s)=>{if(!x)throw Error(s)};
const mod=(a,q)=>(a%q+q)%q;
const same=(a,b)=>a.join()===b.join();
const eg=[[0,1],[0,2],[1,2]];
const cols=[];
for(const [i,j] of eg)for(let s=0;s<16;s++){
 const a=(s>>i)&1,b=(s>>j)&1;
 if(a&&b)cols.push({i,j,s,t:s,rows:[s]});
 if(a!==b){const t=s^((1<<i)|(1<<j));if(s<t)cols.push({i,j,s,t,rows:[s,t]});}
}
A(cols.length===24,"24 actual source generators");
const zeros=n=>Array(n).fill(0);
const k1=b=>[1,2,4].map(u=>u+8*b);
const k2=b=>[3,5,6].map(u=>u+8*b);
const crit=b=>cols.map((c,i)=>k1(b).includes(c.s)?i:-1).filter(i=>i>=0);
for(const b of [0,1])A(crit(b).length===3&&same(crit(b).map(i=>cols[i].s-8*b),[1,1,2])&&same(crit(b).map(i=>cols[i].t-8*b),[2,4,4]),"literal critical marks");
const unitIndex=(s,i,j)=>cols.findIndex(c=>c.i===i&&c.j===j&&c.s===s&&c.t===s);
function alpha(x,q){
 const y=zeros(16);cols.forEach((c,i)=>c.rows.forEach(j=>{y[j]=mod(y[j]+x[i],q)}));return y;
}
function gamma(x,q){return {u:alpha(x,q),s:[0,1].map(b=>mod(crit(b).reduce((a,i)=>a+x[i],0),q))};}
function good(E,q){
 return [0,1].every(b=>E.u[8*b]===0&&mod(2*E.s[b]-k1(b).reduce((a,j)=>a+E.u[j],0),q)===0);
}
function lift(E,q){
 A(good(E,q),"intrinsic condition");
 const x=zeros(24);
 for(const b of [0,1]){
  const names=crit(b),ys=k1(b).map(i=>E.u[i]);
  for(let j=0;j<3;j++)x[names[j]]=mod(E.s[b]-ys[2-j],q);
  k2(b).forEach((w,i)=>{const a=unitIndex(w,...eg[i]);A(a>=0,"actual singleton");x[a]=E.u[w]});
  const u=unitIndex(7+8*b,0,1);A(u>=0,"actual fixed edge12 singleton");x[u]=E.u[7+8*b];
 }
 return x;
}
const esame=(a,b)=>same(a.u,b.u)&&same(a.s,b.s);
const ered=(a,q)=>({u:a.u.map(x=>mod(x,q)),s:a.s.map(x=>mod(x,q))});
const phi=(x,q)=>{const E=gamma(x,q),L=lift(E,q);return [E,x.map((v,i)=>mod(v-L[i],q))];};
const fseed=x=>((1664525*x+1013904223)|0)>>>0;
let seed=20261227, decompositionChecks=0, capChecks=0, basisChecks=0;
for(const q of [2,3,4,5,7,8,9,16,25,32,49]){
 const p=q%2===0?2:q%3===0?3:q%5===0?5:7;
 for(let test=0;test<24+1500;test++){
  const x=Array.from({length:24},(_,i)=>test<24?Number(i===test):(seed=fseed(seed))%q);
  const [E,k]=phi(x,q),L=lift(E,q);
  A(esame(gamma(L,q),E),"primal right inverse every read");
  A(same(L.map((v,i)=>mod(v+k[i],q)),x),"source factor bijection");
  A(same(alpha(k,q),zeros(16))&&same(k.filter((_,i)=>crit(0).includes(i)||crit(1).includes(i)),zeros(6)),"stable integral kernel off critical");
  decompositionChecks++;if(test<24)basisChecks++;
  if(q!==p){
    const l=q/p,[E0,k0]=phi(x.map(v=>mod(v,l)),l);
    A(esame(ered(E,l),E0)&&same(k.map(v=>mod(v,l)),k0),"exact independent ordinary transitions");
    capChecks++;
  }
 }
}
let liftsChecked=0, pooledFailures=0;
const fourClass=[];
for(const q of [2,4,8,16,32,64]){
 const seen=new Set(),marks=[];
 for(let mask=0;mask<4;mask++){
  const x=zeros(24);
  for(const b of [0,1])if((mask>>b)&1)crit(b).forEach((i,j)=>{x[i]=mod((j===2?-1:1)*q/2,2*q);});
  const U=gamma(x,2*q);
  const u=zeros(16);for(const b of [0,1])if((mask>>b)&1)u[1+8*b]=q;
  A(same(U.u,u),"literal actual upstairs target marks");
  for(let alt=0;alt<4;alt++){
   const t=x.slice();
   for(const b of [0,1])if((alt>>b)&1)crit(b).forEach(i=>{t[i]=mod(t[i]+q,2*q)});
   A(same(alpha(t,2*q),u),"complete upper critical fibre reps");
   const E=gamma(t.map(v=>mod(v,q)),q);
   A(same(E.u,zeros(16))&&same(E.s,[mask&1?q/2:0,mask&2?q/2:0]),"forced two intrinsic carries in exact divisor cap");
   if(alt===0){seen.add(E.s.join());marks.push(E.s);}
   liftsChecked++;
  }
 }
 A(seen.size===4,"four forced lower classes above ambient 0");
 A(!same(marks[1],marks[2])&&mod(marks[1][0]+marks[1][1],q)===mod(marks[2][0]+marks[2][1],q),"pooled read false");
 pooledFailures++;
 fourClass.push({q,classes:marks});
}
console.log(JSON.stringify({axes:16,rawGenerators:cols.length,basisChecks,decompositionChecks,capChecks,liftsChecked,pooledFailures,fourClass}));
