
"use strict";
const A=(c,m)=>{if(!c)throw Error(m)};
const zo=[0n], one=[1n], x=[0n,1n], C=n=>[BigInt(n)];
const trim=w=>{while(w.length>1&&w[w.length-1]===0n)w.pop();return w;};
const pa=(u,v,k=1n)=>trim(Array.from({length:Math.max(u.length,v.length)},(_,i)=>(u[i]??0n)+k*(v[i]??0n)));
const pm=(u,v)=>{const w=Array(u.length+v.length-1).fill(0n);for(let i=0;i<u.length;i++)for(let j=0;j<v.length;j++)w[i+j]+=u[i]*v[j];return trim(w);};
const f=(n,d=one)=>[typeof n==='number'?C(n):n,typeof d==='number'?C(d):d];
const add=([a,b],[c,d],k=1n)=>[pa(pm(a,d),pm(c,b),k),pm(b,d)];
const mul=([a,b],[c,d])=>[pm(a,c),pm(b,d)];
const Eq=(u,v)=>add(u,v,-1n)[0].every(e=>e===0n);
const mult=(...vals)=>vals.reduce(mul,f(1));
const plus=(...vals)=>vals.reduce((u,v)=>add(u,v),f(0));
const diff=(a,b)=>add(a,b,-1n);
const entropy=x=>f(x,48);
const z=x=>x.map(BigInt);
const keys=new Map();
const can=xs=>{let m=new Map();return xs.map(t=>{if(!m.has(t))m.set(t,m.size);return m.get(t)}).join(',');};
function ps(n){
 const o=[];function go(w){if(w.length===n){o.push(w.slice());return}for(let j=0;j<=1+Math.max(...w);j++)go(w.concat(j))}
 go([0]);return o;
}
const cs=t=>typeof t==='string'?t.split(',').map(Number):t;
const cells=t=>{let a=Array.from({length:Math.max(...t)+1},()=>[]);t.forEach((v,i)=>a[v].push(i));return a;};
const bit=(t,i)=>(t>>i)&1, box=(t,i,j)=>2*bit(t,i)+bit(t,j);
const dseq=(i,j)=>Array.from({length:16},(_,t)=>box(t,i,j));
function hz(xs){
 const N=xs.length;A(N===4||N===16,"size");
 const ns=Array.from(new Set(xs)).map(t=>xs.filter(q=>q===t).length);
 let v=[48*(N===4?2:4),0];
 for(let n of ns){let a=0,b=0,m=n;while(m%2===0){m/=2;a++}while(m%3===0){m/=3;b++}A(m===1,"other prime size");
   v[0]-=48/N*n*a+16/N*n*8*b;
   v[1]+=16/N*n*4*b;
 }
 return v;
}
const add2=(u,v,k=1)=>u.map((e,j)=>e+k*v[j]), eq=(a,b)=>a.length===b.length&&a.every((e,j)=>e===b[j]);
const join=(u,v)=>u.map((x,j)=>x+':'+v[j]);
const info=(u,v)=>add2(add2(hz(u),hz(v)),hz(join(u,v)),-1);
const [TR,DI,L,U,H]=["triv","disc","L","U","C"];
const PS=ps(4).map((w,id)=>{
 const t=cells(w),sizes=t.map(c=>c.length).sort(),typ={"4":TR,"1,1,1,1":DI,"2,2":L,"1,3":U,"1,1,2":H}[sizes.join(',')];
 const sing=t.filter(c=>c.length===1).map(c=>c[0]),merged=t.find(c=>c.length===2);
 let line=typ===L?can(w):typ===H?can(w.map((_,j)=>Number(merged.includes(j)))):null;
 return {id,w,typ,sing,merged,line,hz:hz(w),amp:typ===L?f(1):typ===H?f(1,2):f(0)};
});
A(PS.length===15,"Bell four");
const R=diff(f(x),mult(f(1,2),f(x),f(x)));
const core=(a,b)=>{
 let parts=[mult(f(1,2),entropy(z(a.hz)),entropy(z(b.hz)))];
 if(a.line&&b.line)parts.push(mult(f(a.line===b.line?1:-1,2),a.amp,b.amp));
 const common=a.sing.filter(j=>b.sing.includes(j)).length; // DI has singleton labels but no residual: guard all cases.
 if(a.typ===U&&b.typ===U&&common)parts.push(R);
 if((a.typ===U&&b.typ===H||a.typ===H&&b.typ===U)&&common)parts.push(f(x,4));
 if(a.typ===H&&b.typ===H&&common)parts.push(mult(f(common,16),f(x),f(x),[R[1],R[0]]));
 if(a.id===b.id&&a.typ===H)parts.push(diff(f(1,4),mult(f(1,8),f(x),f(x),[R[1],R[0]])));
 return plus(...parts);
};
const kinds=["U,U","U,L","U,C merged","C,C opposite","C,C crossing"];
const gap=(k)=>[
 mult(f(1,2),diff(f(1),f(x)),diff(f(3),f(x))),
 mult(f(1,2),diff(f(1),f(x))),
 diff(f(1,2),f(x,4)),
 f(1,4),
 mult(f(1,16),f(x),f(x),[R[1],R[0]])
][k];
const table=PS.map(()=>Array(15).fill(null)), counts=Array(5).fill(0);let numEq=0;
for(let a of PS)for(let b of PS){
 let k=-1;
 if(a.id!==b.id){
 if(a.typ===U&&b.typ===U)k=0;
 if(a.typ===U&&b.typ===L||a.typ===L&&b.typ===U)k=1;
 if(a.typ===U&&b.typ===H&&b.merged.includes(a.sing[0])||a.typ===H&&b.typ===U&&a.merged.includes(b.sing[0]))k=2;
 if(a.typ===H&&b.typ===H)k=a.merged.some(z=>b.merged.includes(z))?4:3;
 }
 let pi=core(a,b), iv=info(a.w,b.w); const dd=diff(pi,entropy(z(iv)));
 A(Eq(dd,k>=0?gap(k):f(0)),"exact symbolic entry "+a.id+","+b.id+" "+k);
 table[a.id][b.id]={pi,iv,k};
 if(k>=0)counts[k]++;else numEq++;
}
A(eq(counts,[12,24,24,6,24])&&numEq===135,"ordered one-factor census");
const frames=[[[0,1],[2,3]],[[0,2],[1,3]],[[0,3],[1,2]]], ch=[];
for(let fr of frames){
 const m=new Map();
 for(let a of PS)for(let b of PS){const z=can(join(dseq(...fr[0]).map(j=>a.w[j]), dseq(...fr[1]).map(j=>b.w[j])));m.set(z,[a.id,b.id]);}
 A(m.size===225,"product names");ch.push(m);
}
const maskSet=new Set(Array.from({length:16},(_,m)=>can(Array.from({length:16},(_,t)=>t&m))));
A(maskSet.size===16,"mask names");
for(let j=0;j<3;j++)for(let k=j+1;k<3;k++){
 const meet=[...ch[j].keys()].filter(p=>ch[k].has(p));
 A(meet.length===16&&meet.every(p=>maskSet.has(p)),"exact original chart intersection");
}
const allPairs=new Map(), exc=new Map(), each=[];
for(let j=0;j<3;j++){
 let n=0;const chs=[...ch[j]];
 for(let a=0;a<chs.length;a++)for(let b=a+1;b<chs.length;b++){
 const [u,[i,k]]=chs[a], [v,[l,m]]=chs[b];
 const key=u<v?u+'|'+v:v+'|'+u;
 const pa=table[i][l], pb=table[k][m];
 const direct=info(cs(u),cs(v));
 A(eq(direct,add2(pa.iv,pb.iv)),"direct 16-word information vs independence");
 const excess=pa.k>=0||pb.k>=0;
 if(excess){n++;exc.set(key,(exc.get(key)??0)+1);}
 const old=allPairs.get(key);
 A(!old||old.excess===excess,"actual overlap conflict");
 if(!old)allPairs.set(key,{excess}); 
 }
 each.push(n);
}
A(eq(each,[16200,16200,16200])&&exc.size===48600&&allPairs.size===75360,"full charts census");
A([...exc.values()].every(n=>n===1),"none of excess repeated");
const words=Array.from({length:16},(_,a)=>a), i=a=>bit(a,0), j=a=>bit(a,1), k=a=>bit(a,2), l=a=>bit(a,3);
const Ev=a=>Number(i(a)===1&&k(a)===1), p=a=>i(a)?0:1+j(a), q=a=>k(a)?0:1+l(a), parity=a=>1-(i(a)^k(a));
const swaps=(a,s,t)=>a^((bit(a,s)^bit(a,t))*((1<<s)|(1<<t)));
const xP=a=>i(a)?swaps(a,1,2):a, xQ=a=>k(a)?swaps(a,0,3):a;
A(words.every(a=>xP(xP(a))===a&&xQ(xQ(a))===a&&p(xP(a))===p(a)&&q(xQ(a))===q(a)),"actual physical carry");
A(words.every(a=>Ev(xP(a))===i(a)*j(a)&&Ev(xQ(a))===k(a)*l(a)),"actual merged-side U translation");
const countsFor=(a,b)=>{const out=Array.from({length:2},()=>Array(1+Math.max(...words.map(b))).fill(0));
for(let w of words)out[a(w)][b(w)]++;return out;};
A(JSON.stringify(countsFor(Ev,p))==="[[4,4,4],[4,0,0]]"&&JSON.stringify(countsFor(Ev,q))==="[[4,4,4],[4,0,0]]","literal three-class readings");
const t=countsFor(Ev,i);
A([k,parity].every(z=>JSON.stringify(countsFor(Ev,z))===JSON.stringify(t))&&JSON.stringify(t)==="[[8,4],[0,4]]","literal three bit/parity readings");
const pTot=Array.from({length:3},()=>Array(3).fill(0));for(let w of words)pTot[p(w)][q(w)]++;
A(eq(pTot.flat(),[4,2,2,2,1,1,2,1,1]),"actual P,Q product");
A(new Set(words.filter(w=>Ev(w)===1).map(w=>p(w)+','+q(w))).size===1&&words.filter(w=>p(w)===0&&q(w)===0).every(w=>Ev(w)===1),"actual joint refinement");
const out={local:kinds.map((k,j)=>[k,counts[j]/2]),orderedNonexcess:numEq,each,excess:exc.size,total:allPairs.size,
 ratio:exc.size+"/"+allPairs.size,physicalC:countsFor(Ev,p),physicalBits:t};
console.log(JSON.stringify(out,null,2));
