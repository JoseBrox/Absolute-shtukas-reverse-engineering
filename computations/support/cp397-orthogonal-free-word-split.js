"use strict";
const A=(q,m)=>{if(!q)throw Error(m);};
const V=[0,1,2,3],perm=a=>a.length?a.flatMap((x,i)=>perm(a.filter((_,j)=>i!==j)).map(p=>[x,...p])):[[]];
const tags=perm(V), ax=(s,i,j)=>[s,i,j].join(), mask=(s,i=s)=>(1<<s)|(1<<i);
const cyc=[[0,1],[1,2],[2,3],[3,0]], pins=new Map(), F=new Set();
for(const [e,[s,i]] of cyc.entries()) for(const j of [0,1]){
  pins.set(ax(s,i,j),1);pins.set(ax(i,s,j),+(e<3 && j===0));
}
pins.set(ax(3,1,0),1);
const axes=new Map(),source=[],wordMap=[],w=Array(4),freeAxes=[], rids=(d,i=-1,j=-1)=>[d.join(""),i,j].join(":");
const Y=[mask(0,1),mask(1,2),mask(2,3),mask(3,0),mask(3)], Hid=mask(1,3);
const shortMasks=Y.slice(0,4).map(n=>[n,0]).concat([[8,7]]);
const longMasks=shortMasks.concat([[Hid,0]]);
const observe=(word,preds)=>preds.some(([p,m])=>(word&p)===p&&!(word&m));
let tied=0,killed=0;
for(const d of tags){
  const s=d[0], k=rids(d), g=[k];axes.set(k,mask(s));
  for(const i of V)if(i!==s)for(const j of [0,1]){
    const v=rids(d,i,j), m=mask(s,i), mark=pins.get(ax(s,i,j));axes.set(v,m);
    if(mark===undefined){freeAxes.push([v]);if(m===Hid)F.add(v);}
    else if(mark){tied++;g.push(v);}
    else killed++;
  }
  if(w[s])A(w[s]===g.length,"true raw weights must agree within original tags");
  w[s]=g.length;
  source.push([s,g]);
}
A(axes.size===168&&tags.length===24&&tied===72&&killed===30&&freeAxes.length===42&&F.size===18,"original axes");
A(w.join()==="3,4,4,5","per-tag generator weight");
const words=[...new Set(axes.values())];
A(words.filter(q=>observe(q,shortMasks)).sort((a,b)=>a-b).join()===Array.from(Y).sort((a,b)=>a-b).join(),"literal short dictionary");
A(words.filter(q=>observe(q,longMasks)).length===6,"literal long dictionary");
const project=g=>g.filter(a=>!F.has(a));
const tally=(g,q)=>q.map(a=>g.filter(x=>a===axes.get(x)).length);
const R=[[2,0,0,0,0],[1,2,0,0,0],[0,1,2,0,0],[0,0,1,2,1]];
const key=a=>a.join(",");
const gf=source.map(([s,g])=>g).concat(freeAxes);
for(const [s,g] of source){
  A(key(tally(g,Y))===key(R[s]),"measured original core column");
  const long=tally(g,[...Y,Hid]);
  A(long[4]===long[5],"tied read must factor through actual singleton");
}
for(const g of gf){
  const e=tally(g,Y), f=tally(project(g),[...Y,Hid]);
  A(key(f)===key([...e,e[4]]),"same source orthogonal projection commuting integrally");
}
const zero=Array(5).fill(0);
for(const g of freeAxes)A(key(tally(g,Y))===key(zero)&&tally(g,[Hid])[0]===+F.has(g[0]),"raw primitive free port");
const mod=(a,q)=>(a%q+q)%q, vecs=(n,q)=>Array.from({length:q**n},(_,z)=>Array.from({length:n},(_,i)=>Math.floor(z/q**i)%q));
const apply=(cols,x)=>cols[0].map((_,i)=>cols.reduce((v,r,j)=>v+r[i]*x[j],0));
const longR=R.map(r=>[...r,r[4]]).concat([[0,0,0,0,0,1]]);
const first=y=>mod(y[3],2)===0&&mod(y[2]-y[4],2)===0;
const delta=y=>[mod((y[3]-2*y[4])/2,2),mod((y[2]-y[4]-2*y[1])/2,2)];
const dyad=[];
for(const q of [2,3,4,8,16]){
  const X=vecs(4,q), I=new Set(), J=new Set();
  for(const x of X){
    const y=apply(R,x); I.add(key(y.map(z=>mod(z,q))));
    for(let t=0;t<q;t++)J.add(key(apply(longR,[...x,t]).map(z=>mod(z,q))));
  }
  A(J.size===q*I.size,"raw long image has a primitive free vertical block");
  for(const v of I){
    const y=v.split(",").map(Number);
    for(let h=0;h<q;h++)A(J.has(key([...y,h])),"all H caps reflect same short tests");
  }
  dyad.push([q,I.size,J.size]);
  if(q!==4)continue;
  let admitted=0,past=0,liftChecks=0;
  const half=vecs(4,2);
  const K=half.filter(x=>apply(R,x).every(z=>z%2===0));
  A(K.length===2,"short first-cap raw kernel after tag aggregation");
  for(const x of K){
    const y=apply(R,x);
    A(mod(y[3]/2,2)===0&&mod((y[2]-y[4])/2,2)===0,"beta vanishes on carried cokernel");
  }
  for(const y of vecs(5,4)){
    const c=half.filter(x=>key(apply(R,x).map(t=>mod(t,2)))===key(y.map(t=>mod(t,2))));
    A(!!c.length===first(y),"actual labelled first cap");
    const ok=first(y)&&delta(y).every(z=>!z);
    A(ok===I.has(key(y)),"native second-cap criterion");
    admitted+=+first(y);past+=+ok;
    for(const x of c){
      const t=apply(R,x);
      A(key([mod((y[3]-t[3])/2,2),mod((y[2]-t[2]-y[4]+t[4])/2,2)])===key(delta(y)),"same divided read on every first lift");
      liftChecks++;
    }
    for(let h=0;h<q;h++)A(J.has(key([...y,h]))===ok,"full reflected ordinary image");
  }
  A(admitted===256&&past===64&&liftChecks===512,"second-cap count");
  console.log(JSON.stringify({first:admitted,second:past,liftChecks}));
}
const m=[0,1,3,2,1], n=[0,1,1,2,1];
A(first(m)&&first(n)&&key(m.map(x=>mod(x,2)))===key(n.map(x=>mod(x,2)))&&key(delta(m))==="0,0"&&key(delta(n))==="0,1","frozen held pair");
for(let h=1;h<=4;h++){
 const q=2**h, x=vecs(4,q).filter(t=>apply(R,t).slice(0,4).every(z=>z%q===0));
 A((x.every(t=>t[3]===0))===(h<4),"hidden singleton auxiliary sentinel");
}
console.log(JSON.stringify({axes:axes.size,tags:tags.length,tied,killed,free:freeAxes.length,F:F.size,w,dyad,holdout:[...m,1],comparison:[...n,1]}));
