const main=(()=>{
const vals=[-3,-1,1,3], W=[-1,1], rows=[];
for(const a of vals)for(const b of vals)rows.push({a,b,q:+(a>0&&b>0),y:a+b});
const assert=x=>{if(!x)throw Error('assertion');};
const gcd=(a,b)=>b?gcd(b,a%b):a, lcm=(a,b)=>a/gcd(a,b)*b;
const group=(z,key)=>{const m=new Map();for(const e of z){const k=key(e);m.set(k,(m.get(k)??0)+1);}return [...m].sort((a,b)=>a[0]-b[0]);};
const hs=[];
for(let q=0;q<2;q++){
 const physical=rows.filter(r=>r.q===q), ref=physical.flatMap(r=>W.map(w=>[4*r.y+15*w,r.y]));
 const yLaw=group(physical,r=>r.y), uLaw=group(ref,r=>r[0]);
 const xy=new Map(); for(const [x,y] of ref){let k=x+','+y;xy.set(k,(xy.get(k)??0)+1);}
 const B=yLaw.reduce((z,[y,m])=>uLaw.reduce((q,[x,g])=>lcm(q,m*g),z),1);
 let observed=new Map(), transitions=0;
 for(const [x,g] of uLaw){
  const wanted=group(ref.filter(r=>r[0]===x),r=>r[1]);
  let sourceLeft=0;
  for(const [y,m] of yLaw){
   let targetLeft=0, produced=0;
   for(const [yp,k] of wanted){
    const lower=Math.max(sourceLeft*g,targetLeft*physical.length);
    const upper=Math.min((sourceLeft+m)*g,(targetLeft+k)*physical.length);
    const count=Math.max(0,upper-lower)*B/(m*g);
    assert(Number.isInteger(count)); produced+=count;
    let key=x+','+yp; observed.set(key,(observed.get(key)??0)+m*g*count);
    transitions+=+(count>0);targetLeft+=k;
   }
   assert(produced===B);sourceLeft+=m;
  }
 }
 for(const [key,n] of xy)assert(observed.get(key)===n*B*physical.length);
 const X=uLaw.map(a=>a[0]),Y=yLaw.map(a=>a[0]);
 let tests=0,strict=0; const witnesses=[];
 for(const t of X)for(const d of Y){
  const M=ref.filter(([u,y])=>u>t&&y>d).length;
  const U=ref.filter(([u])=>u>t).length,V=physical.filter(r=>r.y>d).length;
  assert(M*physical.length>=U*V);tests++;strict+=+(M*physical.length>U*V);
  if(t===23&&d===2)witnesses.push([M,U,V,physical.length,ref.length, M*physical.length-U*V]);
 }
 hs.push({q,B,transitions,tests,strict,witnesses,yLaw,uLaw});
}
const words=[];for(const a of vals)for(const b of vals)for(const c of vals)for(const d of vals)words.push([a,b,c,d]);
let maps=0;
for(const [i,j,k] of [[0,1,2],[1,0,2]])for(const x of words){
 const y=x.slice(), r=[3,7,11,13], rp=r.slice();
 if(x[i]>0)[y[j],y[k]]=[y[k],y[j]];[rp[j],rp[k]]=[rp[k],rp[j]];
 assert(+(x[i]>0&&x[j]>0)===+(y[i]>0&&y[k]>0));
 assert(x[i]+x[j]===y[i]+(y[i]>0?y[k]:y[j]));
 assert(r[i]+r[j]===rp[i]+rp[k]); maps++;
}
return {hs,maps};
})();
const fine=(()=>{
const vals=[-3,-1,1,3], W=[-1,1], rows=[];
for(const a of vals)for(const b of vals)rows.push({a,b,q:+(a>0&&b>0),y:a+b});
const assert=x=>{if(!x)throw Error('assertion');};
const gcd=(a,b)=>b?gcd(b,a%b):a, lcm=(a,b)=>a/gcd(a,b)*b;
const group=(z,key)=>{const m=new Map();for(const e of z){const k=key(e);m.set(k,(m.get(k)??0)+1);}return [...m].sort((a,b)=>a[0]-b[0]);};
const hs=[];
for(let q=0;q<2;q++){
 const physical=rows.filter(r=>r.q===q), ref=physical.flatMap(r=>W.map(w=>[4*r.y+15*w,r.y]));
 const yLaw=group(physical,r=>r.y), uLaw=group(ref,r=>r[0]);
 const xy=new Map(); for(const [x,y] of ref){let k=x+','+y;xy.set(k,(xy.get(k)??0)+1);}
 const finer=[]; const B=yLaw.reduce((z,[y,m])=>uLaw.reduce((q,[x,g])=>lcm(q,m*g),z),1);
 let observed=new Map(), transitions=0; const kernel=new Map();
 for(const [x,g] of uLaw){
  const wanted=group(ref.filter(r=>r[0]===x),r=>r[1]);
  let sourceLeft=0;
  for(const [y,m] of yLaw){
   let targetLeft=0, produced=0;
   for(const [yp,k] of wanted){
    const lower=Math.max(sourceLeft*g,targetLeft*physical.length);
    const upper=Math.min((sourceLeft+m)*g,(targetLeft+k)*physical.length);
    const count=Math.max(0,upper-lower)*B/(m*g);
    assert(Number.isInteger(count)); produced+=count;
    kernel.set([x,y,yp].join(','),count); let key=x+','+yp; observed.set(key,(observed.get(key)??0)+m*g*count);
    transitions+=+(count>0);targetLeft+=k;
   }
   assert(produced===B);sourceLeft+=m;
  }
 }
 for(const [key,n] of xy)assert(observed.get(key)===n*B*physical.length);
 const X=uLaw.map(a=>a[0]),Y=yLaw.map(a=>a[0]);
 let tests=0,strict=0; const witnesses=[];
 for(const t of X)for(const d of Y){
  const M=ref.filter(([u,y])=>u>t&&y>d).length;
  const U=ref.filter(([u])=>u>t).length,V=physical.filter(r=>r.y>d).length;
  assert(M*physical.length>=U*V);tests++;strict+=+(M*physical.length>U*V);
  if(t===23&&d===2)witnesses.push([M,U,V,physical.length,ref.length, M*physical.length-U*V]);
 }
 for(const a of vals)for(const d of Y)for(const t of X){
  const cell=physical.filter(r=>r.a===a); if(!cell.length)continue;
  const target=cell.reduce((acc,r)=>acc+uLaw.filter(([x])=>x>t).reduce((sum,[x,g])=>sum+g*Y.filter(y=>y>d).reduce((k,yp)=>k+(kernel.get([x,r.y,yp].join(','))??0),0),0),0);
  const original=cell.filter(r=>r.y>d).length*B*uLaw.filter(([x])=>x>t).reduce((sum,[x,g])=>sum+g,0);
  if(target!==original)finer.push({a,d,t,target,original,den:cell.length*B*ref.length});
 }
 hs.push({q,B,transitions,tests,strict,witnesses,yLaw,uLaw,
 negative:finer.find(x=>x.target<x.original),positive:finer.find(x=>x.target>x.original)});
}
const words=[];for(const a of vals)for(const b of vals)for(const c of vals)for(const d of vals)words.push([a,b,c,d]);
let maps=0;
for(const [i,j,k] of [[0,1,2],[1,0,2]])for(const x of words){
 const y=x.slice(), r=[3,7,11,13], rp=r.slice();
 if(x[i]>0)[y[j],y[k]]=[y[k],y[j]];[rp[j],rp[k]]=[rp[k],rp[j]];
 assert(+(x[i]>0&&x[j]>0)===+(y[i]>0&&y[k]>0));
 assert(x[i]+x[j]===y[i]+(y[i]>0?y[k]:y[j]));
 assert(r[i]+r[j]===rp[i]+rp[k]); maps++;
}
return {hs,maps};
})();
console.log(JSON.stringify({main,fine},null,2));
