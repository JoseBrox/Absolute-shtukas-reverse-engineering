
"use strict";
const eq=(a,b)=>a.length===b.length&&a.every((x,j)=>x===b[j]);
const chk=(x,k)=>{if(!x)throw Error(k)};
let P=[[[0,6,1],[0,0,-1]],[[1,8,1],[0,0,1],[0,5,-1]]];
let C=[...P,[[0,7,1],[0,1,-1]],[[0,11,1],[0,5,-1]],[[1,9,1],[0,1,1],[0,0,-1]],[[0,5,1]]];
let rootCount=3;
const build=(keys)=>{
 const n=keys.length, k=new Map(keys.map((x,j)=>[x,j])), out=[];
 for(let leg=0;leg<3;leg++){
  const scal=(leg===2?2n:1n),cols=leg===1?C:P;
  for(let i=0;i<n;i++)for(let j=0;j<n;j++)for(const c of cols){
   const col=new Map();
   for(const [s,r,c0] of c){
    if(!k.has(r))continue;
    const w=Array(3);w[leg]=k.get(r);w[(leg+1)%3]=i;w[(leg+2)%3]=j;
    const a=(((s*n+w[0])*n+w[1])*n+w[2]); 
    col.set(a,(col.get(a)??0n)+scal*BigInt(c0));
   }
   for(const [i,t] of col)if(t===0n)col.delete(i);
   if(col.size>0)out.push(col);
  }
 }
 return [rootCount*n**3,out];
};
const gcd=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a;};
function splitOnes(matrix){
 let [n,cols]=matrix,z=0;
 const row=Array.from({length:n},()=>new Set());
 for(let j=0;j<cols.length;j++)for(const i of cols[j].keys())row[i].add(j);
 const active=new Set(cols.map((_,j)=>j));
 while(true){
  let candidate=null,cost=Infinity;
  for(const j of active){
   for(const [i,c] of cols[j])if(c===1n||c===-1n){
    const est=(cols[j].size-1)*(row[i].size-1);
    if(est<cost){candidate=[i,j,c];cost=est;}
   }
   if(cost===0)break;
  }
  if(!candidate)break;
  const [i,j,c]=candidate,column=cols[j];
  active.delete(j);z++;
  for(const [u] of column)row[u].delete(j);
  for(const k of [...row[i]]){
   const q=cols[k].get(i)/c;
   for(const [u,d] of column){
    const t=(cols[k].get(u)??0n)-q*d;
    if(t){cols[k].set(u,t);row[u].add(k);}
    else{cols[k].delete(u);row[u].delete(k);}
   }
   if(cols[k].size===0)active.delete(k);
  }
  chk(row[i].size===0,"clear pivot row");
 }
 let residual=[...active].map(j=>cols[j]);
 let g=0n;for(const col of residual)for(const d of col.values())g=gcd(g,d);
 return {ones:z,g,residual,n};
}
function smith(keys){
 const first=splitOnes(build(keys)),N=first.n;
 if(!first.residual.length)return [first.ones,0,N-first.ones];
 chk(first.g===2n,"residual common divisor is 2");
 const second=splitOnes([N,first.residual.map(col=>new Map([...col].map(([u,d])=>[u,d/2n])))]);
 chk(second.residual.length===0,"only units and twos");
 return [first.ones,second.ones,N-first.ones-second.ones];
}

function vertical(retained){
 const allKeys=Array.from({length:12},(_,i)=>i),keep=new Set(retained);
 const [n,cols]=build(allKeys);
 const visible=(i)=>{i=i%1728;return keep.has(Math.floor(i/144))&&keep.has(Math.floor(i/12)%12)&&keep.has(i%12);};
 const row=Array.from({length:n},()=>new Set());
 for(let j=0;j<cols.length;j++)for(const i of cols[j].keys())if(visible(i))row[i].add(j);
 const active=new Set(cols.map((_,j)=>j));
 while(true){
  let candidate=null,abs=null,cost=Infinity;
  for(const j of active){
   for(const [i,c] of cols[j])if(visible(i)){
    const a=c<0n?-c:c, est=(cols[j].size-1)*(row[i].size-1);
    if(abs===null||a<abs||a===abs&&est<cost){candidate=[i,j,c];abs=a;cost=est;}
   }
   if(abs===1n&&cost===0)break;
  }
  if(!candidate)break;
  const [i,j,c]=candidate,column=cols[j];
  active.delete(j);
  for(const [u] of column)if(visible(u))row[u].delete(j);
  for(const k of [...row[i]]){
   chk(cols[k].get(i)%c===0n,"divisible visible pivot");
   const q=cols[k].get(i)/c;
   for(const [u,d] of column){
    const t=(cols[k].get(u)??0n)-q*d;
    if(t){cols[k].set(u,t);if(visible(u))row[u].add(k);}
    else{cols[k].delete(u);if(visible(u))row[u].delete(k);}
   }
   if(cols[k].size===0)active.delete(k);
  }
  chk(row[i].size===0,"clear visible row");
 }
 const kerCols=[...active].map(j=>cols[j]);
 const first=splitOnes([n,kerCols]),N=n-rootCount*retained.length**3;
 if(!first.residual.length)return [first.ones,0,N-first.ones];
 chk(first.g===2n,"vertical residual common divisor is 2");
 const second=splitOnes([n,first.residual.map(col=>new Map([...col].map(([u,d])=>[u,d/2n])))]);
 chk(second.residual.length===0,"vertical only units and twos");
 return [first.ones,second.ones,N-first.ones-second.ones];
}

function phase(AH,BH){
 const a=AH?1:0,b=BH?1:0;
 // root indices 0=positive low, 1=positive high, 2=negative.
 P=[[[1,6,1],[a,0,-1]],[[0,8,1],[a,0,1],[a,5,-1]]];
 C=[...P,[[b,7,1],[a,1,-1]],[[b,11,1],[a,5,-1]],[[2,9,1],[a,1,1],[a,0,-1]],[[a,5,1]]];
 const raw=smith([0,1,2,3,4,5,6,7,8,9,10,11]),q6=smith([6,7,8,9,10,11]),q8=smith([0,1,6,7,8,9,10,11]),q9=smith([0,1,5,6,7,8,9,10,11]);
 const v8=vertical([0,1,6,7,8,9,10,11]),v9=vertical([0,1,5,6,7,8,9,10,11]);
 return {raw,q6,q8,q9,v8,v9};
}
console.log({lowerBand:phase(true,true),middleBand:phase(false,true),upperBand:phase(false,false)});
