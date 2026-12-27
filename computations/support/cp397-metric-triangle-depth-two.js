"use strict";
const report = (() => {
const check=(ok,msg)=>{if(!ok)throw Error(msg);};
const mod=(a,q)=>((a%q)+q)%q;
const key=(a,q)=>a.map(x=>mod(x,q)).join(",");
const all=(n,q)=>Array.from({length:q**n},(_,z)=>Array.from({length:n},(_,i)=>Math.floor(z/q**i)%q));
const inv=(a,q)=>{for(let i=0;i<q;i++)if(mod(i*a,q)===1)return i; throw Error("not a unit");};
const M=[[2,1,0],[0,2,1],[1,0,2]], cols=M[0].map((_,j)=>M.map(r=>r[j])), A=M.slice(0,2);
const mv=(B,x)=>B.map(row=>row.reduce((s,a,j)=>s+a*x[j],0));
const gens=cols.flatMap(c=>Array(6).fill(c));
const image=(g,n,q)=>{
 let S=new Map([[key(Array(n).fill(0),q),Array(n).fill(0)]]);
 for(const c of g){ const N=new Map();
  for(const z of S.values())for(let j=0;j<q;j++){const v=z.map((a,i)=>mod(a+j*c[i],q));N.set(key(v,q),v);}
  S=N;
 }
 return S;
};
const phi=y=>[...y,2*(y[0]+y[1])]; // last coordinate alone has denominator 7
const data=[];
for(const q of [3,9]){
 const whole=image(gens,3,q), short=image(gens.map(c=>c.slice(0,2)),2,q);
 let adjoint=0,reverseInteger=0;
 for(const y of all(2,q)){
  const [a,b,tNum]=phi(y), t=mod(tNum*inv(7,q),q), guess=[a,b,t];
  const baseline=all(3,q).some(x=>key(mv(M,x),q)===key(guess,q));
  check(whole.has(key(guess,q))===baseline,"raw/direct adjoint");
  check(baseline===(q===3||mod(a-b,3)===0),"adjoint cap law");
  check(whole.has(key([a,b,-4*a+2*b],q)),"integral nonmetric right inverse");
  adjoint+=+baseline; reverseInteger++;
 }
 check(short.size===q*q,"short projection onto complete mod-q target");
 data.push({q,short:short.size,whole:whole.size,adjoint,reverseInteger});
}
// Evaluate true real-fibre energy from solving Mx=(a,b,t) directly, no Gram inversion in replay.
const frac=(n,d=1n)=>{let a=n<0n?-n:n,b=d<0n?-d:d; while(b){[a,b]=[b,a%b];}
 return [n/a,d/a];};
const fsub=([a,b],[c,d])=>frac(a*d-c*b,b*d), fs=([a,b])=>b===1n?a.toString():String(a)+"/"+String(b);
const energy=(u,v,t,d)=>{
 const b0=t-2n*v*d+4n*u*d, b1=9n*u*d-2n*b0, b2=9n*(v-2n*u)*d+4n*b0;
 return frac(2n*(b0*b0+b1*b1+b2*b2),243n*d*d);
};
const controls=[[6,5],[2,0],[1,2],[0,1]].map(([u,v])=>{
 const a=BigInt(u),b=BigInt(v),s=2n*(a+b);
 const Q=energy(a,b,s,7n);
 check(fs(Q)===fs(frac(2n*(5n*(a*a+b*b)-4n*a*b),63n)),"independent original real quotient");
 const lifted=[3,9].map(q=>{
  const c=mod(-4*u+2*v,q), center=Number(s)/7;
  const k=Math.floor((center-c)/q), pair=[c+k*q,c+(k+1)*q];
  const ranks=pair.map(t=>[t,fsub(energy(a,b,BigInt(t),1n),Q)]);
  const [t,E]=ranks.reduce((x,y)=>x[1][0]*y[1][1]<=y[1][0]*x[1][1]?x:y);
  return {q,hidden:t,excess:fs(E)};
 });
 return {short:[u,v],realHidden:fs(frac(s,7n)),minimum:fs(Q),delta:mod(u-v,3),lifted};
});
check(controls[0].lifted[1].hidden===4&&controls[0].lifted[1].excess==="8/63","published holdout");
check(fs(fsub(frac(32n,63n),frac(2n,7n)))==="2/9","depth increment in unit source control");
return {data,controls,sameTaggedGenerators:gens.length};
})();
console.log(JSON.stringify(report, null, 2));
