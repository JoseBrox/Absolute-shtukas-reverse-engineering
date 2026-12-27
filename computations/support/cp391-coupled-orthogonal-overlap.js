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
const baseline=[1,-2,-8,0,1], diff=(a,b)=>a.map((v,i)=>v-b[i]);
let samples=0,pinned=0,trans=0,Qchecks=0;
for(let d of tags.filter(d=>d[0]===2)){
 let dd=d,A=[0,1], n=0, M=mats.find(M=>mn(M,2)===0);
 for(let turn=0;turn<3;turn++){
   const p=rep(M), pp=rep(mp(M,rho)), rctx=cmp(inv(pp),cmp(rho,p));
   must(eq(mp(M0,rctx),M0),'raw internal stabilizer');
   const d2=dd.map(i=>rho[i]), nn=rho[n], AA=A.map(i=>rho[i]),M2=mp(M,rho);
   must(mn(M2,2)===nn&&AA.includes(nn)&&!AA.includes(2),'slot flags');
   for(let pos of places(2)){
     const old=olds(dd,M,pos),rawD=led(old),cur=act(old,p),w=cur[0],D=dmap(rawD,p),k=cur[1],j=pos[0],b=pos[1];
     must(eq(w,j<0?bits(2):bits(2,j)),'word');
     must(k[0]===(j<0?'src':j===n?'tgt':'co'),'source/tgt/co');
     const expected=(j<0)?[0,0,0,2,0]:j===n?(b===0?[0,-2,8,-1,0]:[0,6,8,-1,0]):A.includes(j)?[0,0,8,0,0]:[0,0,0,0,0];
     must(eq(diff(grade(w,D,k,n,A,2),baseline),expected),'literal exact grade');
     if(j===n||j<0){
       const packet=k[0]==='src'?k.slice(2):k.slice(2,-1);
       must(packet[0]===-1&&packet[2]===0&&packet[3].every(z=>z===1),'ordinary selector/minority');
       const outer=A.find(i=>i!==n),i=[2,...packet[1]].indexOf(outer);
       must(i>=0&&packet[3][i]===1,'outer fixed plus status');
     }
     let baseQ=sum(w);let sumD=inc.reduce((u,[i,j],t)=>u+(mn(M,i)===j?D[t]:0),0);
     const Q=[1,baseQ+2*sumD,4*baseQ,j<0?2:j===n?-1:0,0],
     qExpected=j<0?[1,-2,-8,2,0]:j===n?(b===0?[1,4,0,-1,0]:[1,-4,0,-1,0]):[1,-2,0,0,0];
     must(eq(Q,qExpected),'old Q literal grade');Qchecks++;
     let pos2=j<0?pos:[rho[j],b],old2=olds(d2,M2,pos2);
     must(eq(old2,act(old,rctx)),'literal conjugate raw labels');
     must(eq(act(old2,pp),act(cur,rho)),'carried literal chart marks');
     led(old2);pinned++;trans++;
   }
   dd=d2;A=AA;n=nn;M=M2;samples++;
 }
 must(eq(dd,d)&&eq(sort(A),[0,1])&&n===0&&mn(M,2)===0,'three laps');
}
function sum(a){return a.reduce((x,y)=>x+y,0)}
console.log(JSON.stringify({samples,pinned,trans,Qchecks}));

}

// Exact weighted projection identities on the true primitive Q-sum, coordinates t0,t1,t3,h0,h1,h3.
{
const yes=(b,m)=>{if(!b)throw Error(m);};
const key=x=>x.join(), same=(a,b)=>key(a)===key(b), mod=(a,q)=>(a%q+q)%q;
const add=(a,b)=>a.map((x,i)=>x+b[i]), sc=(n,a)=>a.map(x=>n*x), dot=(a,b)=>a.reduce((z,x,i)=>z+x*b[i],0);
const e=Array.from({length:6},(_,i)=>Array.from({length:6},(_,j)=>+(i===j)));
const S=y=>y[0]+y[1]+y[2], lam=(y,i)=>y[i+3]-S(y), tr=y=>[y[2],y[0],y[1],y[5],y[3],y[4]];
const gram=(a,b)=>dot(a,b)+S(a)*S(b);
function one(y,i){
 const z=lam(y,i);
 return y.map((x,k)=>k<3?7*x+z:k===i+3?7*x-4*z:7*x);
}
function common(y){
 const a=lam(y,0),b=lam(y,1),z=a+b;
 return y.map((x,k)=>k<3?10*x+z:k===3?10*x-7*a+3*b:k===4?10*x+3*a-7*b:10*x);
}
for(const a of e)for(const b of e){
 for(const i of [0,1]){
  yes(lam(one(a,i),i)===0&&same(one(one(a,i),i),sc(7,one(a,i))),"individual projector");
  yes(gram(one(a,i),b)===gram(a,one(b,i)),"individual self-adjointness");
 }
 yes(same(tr(one(a,0)),one(tr(a),1)),"actual cyclic conjugacy on the coefficient rows");
 yes(lam(common(a),0)===0&&lam(common(a),1)===0&&same(common(common(a)),sc(10,common(a))),"overlap projector");
 yes(gram(common(a),b)===gram(a,common(b)),"common self-adjointness");
}
const hostile=e[4], positive=[1,0,0,1,1,0];
yes(same(common(hostile),[1,1,1,3,3,0]),"frozen H1 exact numerator");
yes(gram(common(hostile),common(hostile))===30,"frozen overlap norm numerator 30/100");
yes(same(common(positive),sc(10,positive)),"frozen integer overlap mark");
yes(lam(one(one(hostile,0),1),0)!==0&&lam(hostile,0)===0,"separate projectors cannot be composed");
let ic=0;
for(let n=0;n<5**6;n++){
 const y=Array.from({length:6},(_,i)=>Math.floor(n/5**i)%5-2), z=lam(y,0)+lam(y,1);
 yes(common(y).every(v=>v%10===0)===(z%10===0),"exact integer obstruction");
 yes(common(y).every(v=>v%5===0)===(z%5===0),"5-local obstruction");
 ic++;
}
const F=y=>y.slice(0,3).map(u=>u-S(y)), obs=y=>[...F(y),...y.slice(3)];
const inv=(a,q)=>{for(let k=0;k<q;k++)if(mod(a*k,q)===1)return k;throw Error("nonunit");};
const checks=[];
for(const q of [2,3,4,5,8,9]){
 const i7=inv(7,q), N=q**6, G0=new Set(),G1=new Set(),cap=new Set(), obs0=new Set(),obs1=new Set(),obs01=new Set();
 const cv=y=>y.map(v=>mod(v,q));
 for(let n=0;n<N;n++){
  const y=Array.from({length:6},(_,i)=>Math.floor(n/q**i)%q);
  const a=cv(sc(i7,one(y,0))),b=cv(sc(i7,one(y,1)));
  yes(mod(lam(a,0),q)===0&&mod(lam(b,1),q)===0,"true individual cap image");
  G0.add(key(a));G1.add(key(b));
  if(mod(lam(y,0),q)===0&&mod(lam(y,1),q)===0){cap.add(key(y));obs01.add(key(cv(obs(y))));}
  obs0.add(key(cv(obs(a))));obs1.add(key(cv(obs(b))));
 }
 const overlap=[...G0].filter(x=>G1.has(x));
 yes(G0.size===q**5&&G1.size===q**5&&overlap.length===q**4&&overlap.every(x=>cap.has(x)),"raw primitive cap overlap");
 const marked=[...obs0].filter(x=>obs1.has(x));
 yes(obs01.size===q**4,"actual common marked image");
 if(q%2)yes(marked.length===obs01.size&&marked.every(x=>obs01.has(x)),"actual marked product on tested 5-local type cap");
 checks.push({cap:q,individual:G0.size,rawCommon:cap.size,firstProjectorStates:N,observedCommon:obs01.size,intersectedSeparateImages:marked.length});
}
for(const q of [5,25,125]){
 const i7=inv(7,q);
 yes(mod(lam(sc(i7,one(hostile,0)),0),q)===0&&mod(lam(sc(i7,one(hostile,1)),1),q)===0,"both local cap maps exist");
 yes(mod(common(hostile)[0],5)!==0&&Array.from({length:q},(_,x)=>x).every(x=>mod(10*x,q)!==1),"forced H1 overlap numerator has no such integral cap lift");
}
console.log(JSON.stringify({exactIntegralTests:ic,checks,held:{e1OverlapNumerator:common(hostile),denominator:10,heldSquaredNorm:"3/10",primitiveFixedMark:positive}}));
}
