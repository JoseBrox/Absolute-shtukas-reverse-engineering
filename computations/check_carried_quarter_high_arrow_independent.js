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
console.log({samples,pinned,trans,Qchecks});

}

{

function must(b,m){if(!b)throw Error(m)}
const pp=[[2,1],[2,2],[2,3],[2,4],[2,5],[2,6],[3,1],[3,2],[3,3],[3,4],[5,1],[5,2],[7,1],[7,2],[11,1],[13,1],[17,1]];
const det=A=>A[0][0]*(A[1][1]*A[2][2]-A[1][2]*A[2][1])-A[0][1]*(A[1][0]*A[2][2]-A[1][2]*A[2][0])+A[0][2]*(A[1][0]*A[2][1]-A[1][1]*A[2][0]);
const F=[[0,-1,-1],[-1,0,-1],[-1,-1,0]], R=[...F,[1,1,1]];
must(det(F)===-2 && F[0][0]*F[1][1]-F[0][1]*F[1][0]===-1,'Smith explicit');
for(let i=0;i<3;i++)must(Math.abs(det(R.filter((_,k)=>k!==i)))===1,'augmented unit minor');
let checked=0,cases=[],highFibers=0;
for(let [p,h] of pp){
 const q=p**h,g=p===2?2:1,idx=(a,b,c)=>(a*q+b)*q+c, m=x=>((x%q)+q)%q;
 const old=new Uint8Array(q**3), joint=new Uint8Array(q**3);let oldCount=0,oldKer=[],jointKer=0;
 for(let a=0;a<q;a++)for(let b=0;b<q;b++)for(let c=0;c<q;c++){
  const t=[a,b,c],x=m(a+b+c),f=t.map(v=>m(v-x));
  // direct forms read high and native target/source rows of the physical graph
  const w=[x,x,0,0,a,b,c],y=[m(w[4]-w[0]),m(w[5]-w[0]),m(w[6]-w[0])],kp=w[1];
  must(f.every((v,i)=>y[i]===v)&&m(y[0]+y[1]+y[2]+2*kp)===0,'physical F/high graph');
  must(y.every((v,i)=>m(v+kp)===t[i]),'exact inverse');
  let i=idx(...y),j=idx(y[0],y[1],kp);
  if(!old[i]){old[i]=1;oldCount++}
  must(!joint[j],'primitive pair+high representation');
  joint[j]=1;
  if(y.every(v=>v===0)){oldKer.push([a,b,c,kp]);if(kp===0)jointKer++;}
  checked++;
 }
 must(oldCount===q**3/g && oldKer.length===g && jointKer===1,'native image/kernel');
 must(oldKer.every(([a,b,c,k])=>a===b&&b===c&&m(2*a)===0&&k===a),'dyadic high kernel read');
 must(joint.every(v=>v===1),'all pair+high slots');
 // independently check native parity test at every candidate f value and recover augmented constrained coordinate.
 for(let a=0;a<q;a++)for(let b=0;b<q;b++)for(let c=0;c<q;c++){
  must(old[idx(a,b,c)]===Number((a+b+c)%g===0),'native admissible tuple');
  must(m(a+b+(-a-b-2*c)+2*c)===0,'fourth coordinate constraint');
 }
 if(p===2)for(let cap=0;cap<h;cap++){
   // With all F components known modulo q, the two preimages differ by q/2 in h and look identical at cap<h.
   let [r0,r1]=oldKer;
   must((r0[3]-r1[3])%(2**cap)===0,'no shallow read detects top digit');highFibers++;
 }
 cases.push({p,h,q,oldCount,augmented:q**3,oldKernel:g});
}
function gcd(a,b){return b?gcd(b,a%b):Math.abs(a)}
for(let k=-13;k<=13;k++){
 const M=[...F,[k,k,k]];
 const m=M.map((_,i)=>Math.abs(det(M.filter((_,j)=>i!==j)))).reduce(gcd,0);
 must(m===gcd(2,k),'linear combination parity');
}
console.log({checked,highFibers,cases});

}