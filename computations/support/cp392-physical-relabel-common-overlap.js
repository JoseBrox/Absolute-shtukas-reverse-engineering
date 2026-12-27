{

const sites=[0,1,2,3], xsrc=[-1,-1], get=(o)=>JSON.stringify(o),eq=(a,b)=>get(a)===get(b),must=(b,m)=>{if(!b)throw Error(m)};
const perms=a=>a.length?a.flatMap((v,i)=>perms(a.filter((_,k)=>i!==k)).map(x=>[v,...x])):[[]];
const tags=perms(sites), pairs=[[0,1],[2,3]], mate=i=>i^1, iPair=i=>pairs.find(A=>A.includes(i)),
sort=a=>[...a].sort((a,b)=>a-b),norm=A=>A.map(sort).sort((a,b)=>a[0]-b[0]),M0=norm(pairs),
mp=(M,p)=>norm(M.map(A=>A.map(i=>p[i]))), inv=p=>sites.map(i=>p.indexOf(i)), cmp=(a,b)=>b.map(i=>a[i]),rho=[1,3,2,0],
mats=[...new Map(tags.map(pi=>[get(mp(M0,pi)),mp(M0,pi)])).values()],rep=M=>tags.find(pi=>eq(mp(M0,pi),M)),
mn=(M,s)=>M.find(A=>A.includes(s)).find(i=>i!==s),
bits=(...xs)=>sites.map(i=>xs.includes(i)?1:-1),inc=sites.flatMap(i=>sites.filter(j=>i!==j).map(j=>[i,j])),
wmap=(w,p)=>inv(p).map(i=>w[i]),dmap=(D,p)=>inc.map(([i,j])=>D[inc.findIndex(([a,b])=>a===inv(p)[i]&&b===inv(p)[j])]),
sel=[1,1,1], selectorOpts=[-1,1].flatMap(a=>[-1,1].flatMap(b=>[-1,1].map(c=>[a,b,c]))),
mk=(m,outs,k,z,kind,side=0)=>[kind==='src'?bits(mate(m)):bits(m,mate(m)),[kind,kind==='src'?iPair(m):m,-1,outs,k,z,...(kind==='tgt'?[side]:[]) ]],
oldC=(s,n,b)=>[bits(s,n),['co',n,-1],b],
source=(u,ord,i)=>[...mk(u,ord,0,sel,'src'),i],
target=(u,ord,i,b)=>[...mk(u,ord,0,sel,'tgt',b===0?-1:1),i],
skin=(d)=>{
 const [s,m,j,k]=d,n=mate(s);
 return m===n?{u:n,ord:[j,k],copy:0}:{u:n,ord:[m,mate(m)],copy:j===n?1:2};
},
sourceOld=d=>{const {u,ord,copy}=skin(d);return source(u,ord,copy)},
targetOld=(d,n,b)=>{
 const [s,m,j,k]=d,u=mate(s),{ord,copy}=skin(d);
 if(n===u)return target(u,ord,copy,b);
 const rank=perms([n,u,mate(n)]).findIndex(p=>eq(p,[m,j,k]));
 must(rank>=0,'foreign rank');return oldC(s,n,2*rank+b)
};
let ledger=new Map;
for(let u of sites){
 const others=sites.filter(j=>!iPair(u).includes(j));
 for(let ord of perms(others))for(let k of [0,1,2])for(let z of selectorOpts){
  const pos=inc.map(([i,j])=>i===u?2*(j===[mate(u),...ord][k]?-1:1):0);
  ledger.set(get(mk(u,ord,k,z,'src')),[16,inc.map(()=>0)]);
  for(let side of [-1,1])ledger.set(get(mk(u,ord,k,z,'tgt',side)),[16,pos.map(v=>side*v)]);
 }
}
for(let i of pairs[0])for(let j of pairs[1])for(let n of sites)for(let sig of [-1,1])ledger.set(get([bits(i,j),['co',n,sig]]),[468,inc.map(([k,l])=>sig*(k===n))]);
const led=row=>{let v=ledger.get(get(row.slice(0,2)));must(!!v&&row[2]<v[0],'real ledger existence '+get(row));return v[1]};
const keymap=(k,p)=>{
 if(k[0]==='co')return ['co',p[k[1]],k[2]];
 let [m,C,s,ord,j,z,...side]=k;
 return [m,m==='src'?sort(C.map(i=>p[i])):p[C],s,ord.map(i=>p[i]),j,z,...side];
};
const act=(row,p)=>[wmap(row[0],p),keymap(row[1],p),row[2]],
olds=(d,M,pos)=>{
 const p=rep(M),x=d.map(i=>inv(p)[i]);
 return pos[0]<0?sourceOld(x):targetOld(x,inv(p)[pos[0]],pos[1]);
},
places=s=>[xsrc,...sites.filter(i=>i!==s).flatMap(i=>[[i,0],[i,1]])];
// Strict grade signs use rational facts p>2/5 from 3^5<2^8, .11<a<.12, 0<q<.004.
function grade(w,D,k,n,E,c){
 const edgeSum=inc.reduce((a,[i,j],t)=>a+((E.includes(i)&&E.includes(j))?D[t]:0),0),
 bs=E.reduce((z,i)=>z+w[i],0), amplitude=(k[0]==='src'?2:k[0]==='tgt'?-1:0)*Number(E.includes(n));
 // coefficient vector [f,p,q,a,constant]; source baseline f-2p-8q+1.
 return [1,bs+2*edgeSum,4*bs,amplitude,w[c]];
}
const sigma=[0,2,1,3], floor=[1,0,0,0,-1];
const delta=(a,b)=>a.map((v,i)=>v-b[i]);
// Original rational guard: p>2/5, .11<a<.12, 0<q<.004.
function passes(c){
 const [f,p,q,a,t]=c;must(f===0,"common absolute cutoff");
 const lo=1000*t+(p>=0?400*p:-Infinity)+q*(q>=0?0:4)+a*(a>=0?110:120);
 const hi=1000*t+(p<=0?400*p:Infinity)+q*(q>=0?4:0)+a*(a>=0?120:110);
 must(lo>=0||hi<0,"uncertified grade");return lo>=0;
}
const keep=pos=>pos[0]<0||pos[0]===1||pos[0]===2;
let entireRaw=0,heldGrades=0,metricAddresses=0;
for(const d of tags)for(const M of mats){
 const dup=d.map(i=>sigma[i]), M2=mp(M,sigma),p=rep(M),p2=rep(M2);
 const r=cmp(inv(p2),cmp(sigma,p));
 must(eq(mp(M0,r),M0),"actual change of chart in old D8");
 for(const pos of places(d[0])){
  const j=pos[0], b=pos[1], pos2=j<0?pos:[sigma[j],b];
  const old=olds(d,M,pos), old2=olds(dup,M2,pos2), raw=act(old,p), raw2=act(old2,p2);
  led(old);led(old2);
  must(eq(old2,act(old,r))&&eq(raw2,act(raw,sigma)),"same original signed row and carry");
  entireRaw++;
  if(d[0]!==0||!keep(pos))continue;
  const n=mn(M,0),n2=mn(M2,0),E=[0,1],E2=[0,2],c=2,c2=1;
  const g=delta(grade(raw[0],dmap(led(old),p),raw[1],n,E,c),floor);
  const g2=delta(grade(raw2[0],dmap(led(old2),p2),raw2[1],n2,E2,c2),floor);
  must(eq(g,g2),"same closed grade under true carried mark");
  const want=j<0?[0,0,0,n===1?2:0,0]:
    j===1&&n===1?[0,b===0?6:-2,8,-1,0]:
    j===1?[0,0,8,0,0]:[0,0,0,0,2];
  must(eq(g,want),"exact literal held grade");
  must(passes(g)===(j!==1||n!==1||b!==1),"only native old L1 absent before the shear");
  if(j<0||j===n){
    const packet=raw[1][0]==='src'?raw[1].slice(2):raw[1].slice(2,-1);
    must(packet[0]===-1&&packet[2]===0&&packet[3].every(z=>z===1),"original ordinary selector");
  }
  must(raw[0][0]===1&&raw[0][3]===-1&&raw2[0][0]===1&&raw2[0][3]===-1,"literal support fixed");
  heldGrades++;metricAddresses++;
 }
}
must(entireRaw===504&&heldGrades===90&&metricAddresses===90,"complete fixed carrier pass");
const dims=Array.from;
const vec=(n,q)=>dims({length:q**n},(_,z)=>dims({length:n},(_,i)=>Math.floor(z/q**i)%q));
const m=(x,q)=>(x%q+q)%q, normal=(x,q)=>x.map(v=>m(v,q));
const Q=a=>a.reduce((z,x)=>z+x*x,0);
const transportRaw=([x,h,l,j,k])=>[x,j,k,h,l];
const observe=([x,h,l,j,k])=>[l-x,k-x,-x,h,j], transportY=([f,g,z,h,j])=>[g,f,z,j,h];
const key=x=>x.join(",");
const held=[2,1,2,3,2], control=[1,1,1,3,3];
must(key(observe(held))==="0,0,-2,1,3"&&key(observe(transportRaw(held)))==="0,0,-2,3,1"&&Q(held)===22&&Q(transportRaw(held))===22,"frozen common mark");
must(key(observe(transportRaw(control)))==="2,0,-1,3,1","frozen fixed-name control");
const all=[];
for(const q of [2,3,4,5,8,9,16]){
 let G1=new Set(),G2=new Set(),G12=new Set(),image1=new Set(),image2=new Set(),image12=new Set();
 for(const [x,h1,h2,t] of vec(4,q)){
  const a=[x,h1,x,h2,t],b=transportRaw(a),u=normal(observe(a),q),v=normal(observe(b),q);
  must(key(v)===key(transportY(u))&&Q(a)===Q(b),"same capped comparison and raw metric");
  G1.add(key(a));G2.add(key(b));image1.add(key(u));image2.add(key(v));
  if(t===x){G12.add(key(a));image12.add(key(u));must(m(observe(b)[2],q)===u[2],"shared third mark");}
 }
 must([...G1].filter(a=>G2.has(a)).length===G12.size&&G12.size===q**3,"actual shared source not just projected overlap");
 must(image1.size===q**4&&image2.size===q**4&&image12.size===q**3,"primitive capped images");
 const host=key(normal(observe(transportRaw(control)),q));
 must(image2.has(host)&&image1.has(host)===(q===2),"old name passes first dyadic cap only");
 all.push({cap:q,one:image1.size,transported:image2.size,common:image12.size});
}
const oldD=[2,1,3,1,2], newD=transportY(oldD);
const cap=(a,d)=>a.map((x,i)=>m(x,2**d[i]));
let asymmetric=0;
for(const [x,h1,h2,t] of vec(4,8)){
 const r=[x,h1,x,h2,t];
 must(key(cap(observe(transportRaw(r)),newD))===key(transportY(cap(observe(r),oldD))),"depth labels must follow their actual high/compensation arrows");
 asymmetric++;
}
const oldH=[2,1,2,3,2],oldHplus=[2,3,2,3,2];
must(key(cap(observe(oldH),oldD))===key(cap(observe(oldHplus),oldD))&&
     key(cap(observe(transportRaw(oldH)),oldD))!==key(cap(observe(transportRaw(oldHplus)),oldD)),"untransported depth profile loses map");
let pointwise=0;
for(const [x,h1,h2,t] of vec(4,7).map(a=>a.map(v=>v-3))){
 const a=[x,h1,x,h2,t], f=observe(a), z=f[2];
 must(Q(a)===z*z+(f[0]-z)**2+(f[1]-z)**2+h1*h1+h2*h2,"inherited physical form reproduced from marked read");
 if(h1===0&&h2===0)must(Q(a)>=2*z*z&&Q([x,0,x,0,0])===2*z*z&&Q([x,0,x,0,x])===3*z*z,"true overlap least energy");
 pointwise++;
}
console.log(JSON.stringify({entireRaw,heldGrades,all,asymmetric,pointwise,held:{old:observe(held),new:observe(transportRaw(held)),energy:Q(held)},fixedControl:observe(transportRaw(control))}));
}
