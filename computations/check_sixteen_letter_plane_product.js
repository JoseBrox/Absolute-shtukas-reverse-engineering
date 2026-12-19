"use strict";

function check() {
  
  const assert=(x,m)=>{if(!x)throw Error(m)};
  const comb=(xs,k)=>k===0?[[]]:xs.flatMap((x,i)=>comb(xs.slice(i+1),k-1).map(z=>[x,...z]));
  const labels=Array.from({length:15},(_,i)=>i+1);
  const T=comb(labels,3).filter(([a,b,c])=>(a^b^c)===0);
  const points=[0,1,2,4,8], edges=comb(points,2), E=Object.fromEntries(edges.map(([a,b])=>[a^b,[a,b]]));
  const spec=T.map(t=>comb(labels.filter(l=>!t.includes(l)),2).filter(([a,b])=>!t.includes(a^b)));
  const pairs=comb(T,2).filter(([a,b])=>a.every(x=>!b.includes(x)));
  const spread=[];for(const [a,b] of pairs){const tail=T.filter(t=>t.every(x=>!a.includes(x)&&!b.includes(x)));const tail2=comb(tail,3).find(y=>new Set(y.flat()).size===9);if(tail2){spread.push(a,b,...tail2);break;}}
  const grp=l=>spread.findIndex(t=>t.includes(l));
  const isT=t=>t.every(l=>E[l])&&new Set(t.flatMap(l=>E[l])).size===3;
  const graphRank=ls=>{const cp=Object.fromEntries(points.map(x=>[x,x]));const root=x=>cp[x]===x?x:root(cp[x]);let k=0;for(const l of ls){const [a,b]=E[l],a1=root(a),b1=root(b);if(a1!==b1){cp[a1]=b1;k++}}return k;};
  const C=(n,k)=>n<0||k<0||k>n?0:k===0?1:C(n-1,k)+C(n-1,k-1);
  const shots=(ls)=>{let cnt=Array(5).fill(0);for(const l of ls)cnt[grp(l)]++;const den=2**cnt.filter(x=>x===1).length;
  const act=ls.filter(l=>E[l]), m=act.length,r=graphRank(act), inactive=m!==ls.length;
  return [96*(cnt.some(x=>x>=2)?0:1/den), (inactive?8:16)*C(4-r,2), 12*(C(4-r,1)+(inactive?0:C(4-r,3))),96/(2**ls.length)];};
  const N=96, W=[28,126,35,9], bucket=(ys)=>{const a=[0,0,0,0];for(const y of ys)shots(y).forEach((v,j)=>a[j]+=v);const num=a.reduce((s,v,j)=>s+v*W[j],0),den=198*ys.length*N;return {a,num,den,value:num/den};};
  let ss=0,tt=0,ppS=0,ppG=0,aa=0,ai=0,ii=0;
  T.forEach((t,index)=>{const s=spread.some(g=>g===t), g=isT(t);if(s){ss++;assert(spec[index].length===48,"spec");for(const [a,b] of spec[index])if(grp(a)===grp(b))++tt;}if(g){for(const [a,b] of spec[index]){const n=+(!!E[a])+(!!E[b]);if(n===2)++aa;else if(n===1)++ai;else ++ii;}}});
  for(const [a,b] of pairs){ppS+=+(spread.includes(a)&&spread.includes(b));ppG+=+(isT(a)&&isT(b));}
  assert(ss===5&&tt===60&&ppS===10&&ppG===15&&aa===150&&ai===260&&ii===70,"profiles");
  const empty=bucket(T), joint=bucket(pairs.map(p=>p.flat()));
  assert(empty.num*1584===empty.den*269,"empty");
  assert(joint.num*12672===joint.den*205,"joint empty");
  const N0=198*504, avg=xs=>xs.reduce((s,x,i)=>s+x*W[i],0);
  assert(6*avg([72,96,72,0])===N0,"plane");
  assert(12*avg([45,56,0,0])===N0,"plane mismatch");
  assert(36*avg([18,18,0,0])===N0,"joint plane");
  assert(13*396>1056,"fixed-block obstruction");
  return {spread,triangleCount:T.length,spectatorLists:spec.length*48,complementaryPairs:pairs.length,
  empty:"269/1584",jointEmpty:"205/12672",plane:"1/6",mismatch:"1/12",jointPlane:"1/36"};
}

console.log(JSON.stringify(check()));
