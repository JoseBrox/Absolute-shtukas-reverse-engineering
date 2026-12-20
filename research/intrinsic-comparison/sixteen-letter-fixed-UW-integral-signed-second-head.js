"use strict";
const fs = require("node:fs"), path = require("node:path"), {createHash}=require("node:crypto");
const dir = process.argv[2] || ".";
const pins = {
  "sixteen-letter-compatible-outgoing-comparison.js": "6e60551abe5ece6be170b5b3cd3254f2b4a03231",
  "sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.js": "5bfdcda3130ace3ce3671444882e0fb5add23fe7",
  "sixteen-letter-degree-one-clean-orbit-fourth-head-unit.js": "4f8479776deb26dcb086e4b751b2b1c1ad38b71a",
  "sixteen-letter-eight-donor-small-integral-isomorphism.json": "2eb2fd3e7697220d80fe8a58e2b364be239e489c",
  "incoming-intersection-replay/scalar-panel.json": "ffc114fefcd0686bc587ba11c050fe40a253e6da",
  "relative-U-degree-two-replay/intersection-certificate.json": "a8c7a36d6a5bf65710d546579b18e57bb4f27d6c",
  "sixteen-letter-integral-incoming-U-and-W.json": "5022436fd73ff13e757d9444be7af8877f1e451c",
  "relative-U-degree-two-replay/arrows.json": "0547f4cb5734fb007127a67f42dc47d02073bb4c",
  "sixteen-letter-fixed-W-scalar-obstruction.js": "6466990b322bf5b560f12a62bab930aa28b7e556",
};
const check = (v, s) => { if (!v) throw Error(s); };
const read = f => {
  const b=fs.readFileSync(path.join(dir,f));
  check(createHash("sha1").update("blob "+b.length+"\0").update(b).digest("hex")===pins[f],"wrong pinned source "+f);
  return b.toString("utf8");
};
const base = [
  "sixteen-letter-compatible-outgoing-comparison.js",
  "sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.js",
  "sixteen-letter-degree-one-clean-orbit-fourth-head-unit.js",
  "sixteen-letter-eight-donor-small-integral-isomorphism.json",
  "incoming-intersection-replay/scalar-panel.json",
  "relative-U-degree-two-replay/intersection-certificate.json",
  "sixteen-letter-integral-incoming-U-and-W.json",
  "relative-U-degree-two-replay/arrows.json"
].map(read);
const wa = read("sixteen-letter-fixed-W-scalar-obstruction.js").replace(/^#![^\n]+\n/, "");
const extra=String.raw`
 const abs=x=>x<0n?-x:x;
 const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a;};
 const norm=v=>{const d=v.reduce(gcd,0n),h=v.find(x=>x);return d?v.map(x=>x/(h<0n?-d:d)):v;};
 const P=Array(26).fill(null), merge=(f,t,j)=>{const g=gcd(f[j],t[j]);return norm(f.map((x,k)=>t[j]/g*x-f[j]/g*t[k]));};
 for(let f of out.map(r=>r.slice(0,26))){f=norm(f);for(let j=0;j<26;j++)if(f[j]){
   if(!P[j]){P[j]=f;break;}f=merge(f,P[j],j);
 }}
 for(let j=25;j>=0;j--)if(P[j])for(let i=0;i<j;i++)if(P[i]?.[j])P[i]=merge(P[i],P[j],j);
 ck(P.every((u,j)=>!!u===(j<14)),"wrong rational pivot profile");
 const f24=[0,0,0,1,1,2,2,2,2,1,3,0], f25=[180867,194641,119632,47300,352606,321239,348657,152855,116793,322378,302565,388188];
 const B=Array.from({length:12},(_,i)=>{
   const y=Array.from({length:12},(_,j)=>BigInt(j===10?f24[i]:j===11?f25[i]:+(i===j)));
   return P.slice(0,14).map((u,j)=>{
     const x=-dot(u.slice(14),y);ck(x%u[j]===0n,"invalid free-lattice witness");return x/u[j];
   }).concat(y);
 });
 const L=Array.from({length:10},(_,i)=>[[14+i,1]]).concat([
 [[11,-329039],[12,-952124],[14,952669],[15,5772762],[16,2392327],[17,736914],[18,693987],[19,3384327],[20,-4320533],[21,-1194524],[22,842684],[23,-5540690],[24,1065326]],
 [[11,1],[14,-1157307],[15,-1245442],[16,-765485],[17,342679],[18,-1610868],[19,-764827],[20,-940263],[21,312606],[22,543354],[23,-1417449],[24,-645343]]
 ]).map(u=>dense(26,u));
 ck(blind.length===12&&blind.every(u=>u.slice(26).every(x=>!x))&&out.every(a=>B.every(y=>dot(a,y.concat(Z(6)))===0n)),"wrong blind lattice witness");
 const M=L.map(u=>B.map(v=>dot(u,v))), M0=Id(12);
 M0[10][10]=0n;M0[10][11]=1n;M0[11][10]=1n;M0[11][11]=2483881n;
 ck(EQ(M,M0),"primitive blind reading failed");
 const oldU=Panel.picked.filter((_,k)=>!retired.has(k)).map(([,k])=>Panel.occ[k].excluded).concat(Icert.extension.map(()=>[2,8]));
 ck(oldU.length===32,"wrong retile masks");
 const Eraw=Function("E",pub.slice(0,cut)+"\nreturn buildE(E);")(E), Ecost=new Map();
 for(const a of Eraw.ambient)if(a.d===1)for(const m of [a.P,a.Q]){
   const k=labels.filter(l=>!m[l].length).join();Ecost.set(k,(Ecost.get(k)??0)+24);
 }
 ck(Ecost.size===40,"wrong E inventory");
 const masks=[[2,9],[2,12],[3,7],[3,10]], budget=masks.map(m=>{
   const k=m.join(), e=Ecost.get(k)??0, u=4*oldU.filter(o=>o.join()===k).length, total=e+u+24;
   ck(e===0&&BigInt(total)*28541n<1396800n,"scalar stock exceeded");return {m,e,u,total};
 });
 ck(String(budget.map(o=>o.total))==="32,40,24,24","wrong budget receipt");
 const has=(m,l)=>!m.includes(l), dim=(m,c,h)=>+[h,...c].every(l=>has(m,l));
 const shapes=masks.map(m=>[U,W,I].map(c=>[dim(m,c,3),dim(m,c,2)]));
 ck(JSON.stringify(shapes)==="[[[1,0],[0,0],[0,0]],[[1,0],[0,0],[0,0]],[[0,1],[0,1],[0,1]],[[0,1],[0,1],[0,1]]]","wrong added cuts");
 const legal=(s,t)=>!has(s,2)&&has(t,2)&&[1,4].every(h=>has(s,h)===has(t,h))&&K.every(l=>!has(s,l)||has(t,l));
 let old=0;
 L.forEach((v,i)=>{const j=i<6?0:1,t=masks[j+2];ck(legal(masks[j],t),"illegal new cancellation arrow");v.forEach((x,k)=>{if(x){ck(legal(scal[k].omit,t),"illegal old-source read");old++;}});});
 ck(old===35,"wrong sparse census");

 return (()=>{
 const j=Q.nodes[0], a=j.a, n=N[a];
 ck(a===0&&n===44,'wrong canonical E0+ source slot');
 const v=Id(n)[30], om=[3,5], mate=[...om];
 const u=h=>v.map((x,k)=>x-dot(G[a][h][k],v)), u1=u(0),u4=u(2);
 ck(eq(u1,dense(n,[[28,-1]]))&&eq(u4,dense(n,[[4,-1],[5,-1],[6,-1],[7,-1]])),'wrong sparse companion corrections');
 const Q2=G[a][1], P1=G[a][0], P4=G[a][2];
 ck(x[a].every(w=>!dot(w,v))&&Q2.every(w=>!dot(w,v))&&marks[a][5].every(w=>!dot(w,v)),'second read is not strict and carried');
 ck(marks[a][3].every(w=>!dot(w,u4)),'fourth correction loses A3');
 const orig=Q2.concat(marks[a][5],mm(marks[a][3],ds(Id(n),P4),n));
 const dims=[orig,orig.concat(ds(Id(n),P1)),orig.concat(ds(Id(n),P4))].map(A=>n-herm(A,n).r);
 ck(dims.join()==='12,0,0','wrong local both-companion necessity');
 const ys=B.map(f=>dot(praw(row(f,oldPre,456),j),v)*-1n);
 ck(ys[3]===-683129n&&ys[7]===-2207580n&&-193109n*ys[3]+59757n*ys[7]===1n,'nonprimitive actual W read');
 const oldN=B[3].map((x,k)=>-193109n*x+59757n*B[7][k]),oldRead=L.map(l=>dot(l,oldN));
 ck(eq(oldRead,dense(12,[[3,-193109],[7,59757]])),'wrong W5 restored-I lift');
 const has=(omit,l)=>!omit.includes(l),sd=(o,X,h)=>+[h,...X].every(l=>has(o,l));
 const valid=(s,t)=>!has(s,2)&&has(t,2)&&[1,4].every(l=>has(s,l)===has(t,l))&&K.every(l=>!has(s,l)||has(t,l));
 const setup=[[[2,9],[3,7],[2,8],[3,9]],[[2,12],[3,10],[2,11],[3,12]]];
 for(const [D,T,Dp,Tp] of setup){
  ck(valid(D,T)&&valid(Dp,T)&&valid(D,Tp),'bad W5 restored-I scalar unit');
  ck(sd(Dp,I,3)&&sd(Dp,W,3)&&sd(T,I,2)&&!sd(Tp,W,2)&&sd(Tp,U,2),'wrong W5 balanced cut');
 }
 ck(sd(om,W,2)&&![U,W,I].some(X=>sd(om,X,3))&&![U,I].some(X=>sd(om,X,2)),'new scalar is not W-only target');
 ck(![U,W,I].some(X=>[2,3].some(h=>+[h,...X].every(l=>mate.includes(l)))),'true signed natural mate changes a relative cut');
 const scalar=Function('E',pub.slice(0,cut)+'\nreturn buildE(E);')(E).ambient.filter(z=>z.d===1),seen=new Map();
 for(const a of scalar)for(const m of [a.P,a.Q]){const k=labels.filter(l=>m[l].length).join();seen.set(k,(seen.get(k)??0)+24);}
 const Ecost=seen.get(labels.filter(l=>has(om,l)).join())??0,mateCost=seen.get(mate.join())??0;
 const priorOmit=Panel.picked.filter((_,k)=>!retired.has(k)).map(([,k])=>Panel.occ[k].excluded).concat(Icert.extension.map(()=>[2,8]),setup.flat());
 ck(seen.size===40&&Ecost===0&&mateCost===0&&priorOmit.every(o=>o.join()!==om.join())&&4n*28541n<1396800n,'occupied signed scalar stock');

 const m=Q.nodes[4], A=a, M=m.a, hh=[1,2,4], mf=[u1,v,u4], ksets=hh.map(h=>labels.filter(l=>!(l&h)));
 ck(M===1&&m.r===24&&m.h===36&&N[M]===n&&Q.nodes[5].a===M,'wrong actual E0- physical mates');
 for(const h of [0,2])ck(EQ(G[M][h],ds(Id(n),tr(G[A][h],n))),'frozen companion not complementary on actual mate');
 for(const l of labels)ck(marks[M][l].length===ann[A][l].length&&marks[M][l].every(w=>marks[A][l].every(z=>!dot(w,z))),'literal marks not actual annihilator mates');
 let carry=0, head=0;
 const reverse=mf.map((f,i)=>{
   const w=f.map(x=>-x), h=hh[i];
   ck(ann[M][h].every(a=>!dot(a,w))&&eq(row(w,G[M][i],n),w),'reverse misses actual head image');
   head+=ann[M][h].length;
   for(const l of ksets[i])if(mate.includes(l)){
      ck(ann[M][l].every(a=>!dot(a,w)),'reverse loses literal carry');carry+=ann[M][l].length;
   }
   ck(!eq(row(w,G[A][i],n),w),'same-sign transpose unexpectedly fixes head image');
   return w.flatMap((x,j)=>x?[[j,String(x)]]:[]);
 });
 ck(eq(reverse[0][0],[28,'1'])&&eq(reverse[1][0],[30,'-1'])&&reverse[2].length===4&&carry===40&&head===48,'missing compulsory reverse arcs');
 const x0=p[0][0],y1=p[0][17];
 ck(eq(x0,dense(n,[[1,-1],[2,1]]))&&eq(y1,dense(n,[[33,1]])),'wrong unit defect source rows');
 const ax=yraw(Q.Z[0],Q.nodes[5]), ay=yraw(Q.Z[37],m),
  rawDef=[ax[33],ay[1],ay[2]],fdef=dot(ax,y1)+dot(x0,ay);
 ck(eq(rawDef,[1n,-3n,-3n])&&fdef===1n,'wrong old literal complementary unit defect');

 const narrow=(()=>{
   const ids=[4,5,6,7], mates=[0,1,2,3], t=1,n=44,e=Id(n), pick=ii=>dense(n,ii.map(k=>[k,1]));
   const u=pick([0,1,3,5,6,8,9,11,13,14]), c=e[22], s=e[6],
     d=u.map((x,k)=>x+c[k]), f=pick([22,23]), a4=dense(n,[[2,-1],[6,1],[10,-1],[14,1]]),
     a5=dense(n,[[0,1],[8,1],[9,1],[12,-1]]);
   const mem=(t,l,z)=>ann[t][l].every(w=>!dot(w,z)), x2=z=>mem(t,2,z);
   ck(ids.every((j,k)=>Q.nodes[j].a===t&&Q.nodes[mates[k]].a===0),'wrong physical crossed copies');
   ck(mem(t,3,s)&&W.every(l=>mem(t,l,s)),'e6 is not in the literal P3 and W domain');
   ck(mem(t,4,a4)&&mem(t,5,a5)&&mem(t,5,c)&&x2(sub(u,a4))&&x2(sub(sub(u,s),a5)),'wrong mark of crossed-kernel summands');
   ck(row(d,G[t][2],n).every(x=>!x)&&d[22]===1n,'d not primitive in actual q4 kernel');
   const reads=ids.map(i=>{const j=Q.nodes[i], y=row(pad(pc[t](s),j.p),Q.Z,456);
      return mates.map(m=>dot(yraw(y,Q.nodes[m]),c));});
   const expected=[[-2,-2,-1,0],[-1,-1,0,-1],[-1,0,0,-1],[0,-1,-1,-1]].map(z=>z.map(BigInt));
   ck(EQ(reads,expected),'wrong old actual W readings');
   const alt=reads.map((z,i)=>z.map((v,j)=>v-reads[j][i]));
   ck(alt.every((z,i)=>z.every((v,j)=>v===BigInt(i===0&&j===1?-1:i===1&&j===0?1:0))),'wrong unit crossed fourth-kernel form');
   const k4=[1,2,3,8,9,10,11];
   function mode(t,F,V){
     ck(marks[t][4].every(w=>!dot(w,F))&&mem(t,4,V),'q4 hostile is not strict');
     for(const h of [0,1]){
       const P=G[t][h], vf=row(V,P,n), pf=P.map(w=>dot(w,F));
       ck(EQ(pf.map(x=>V.map(y=>x*y)),F.map(x=>vf.map(y=>x*y))),'hostile fails natural q1/e2 commutation');
     }
     let tests=0;
     for(const l of k4)for(const w of marks[t][l])for(const a of ann[t][l]){
       tests++;ck(!dot(w,F)||!dot(a,V),'hostile loses an original q4 carry');
     }
     for(const ws of [U,W,I])for(const z of [p[t],x[t]])
       ck(rel(t,z,ws).every(coeff=>!dot(row(coeff,z,n),F)),'hostile changes a fixed cut');
     return tests;
   }
   const gauge=[mode(1,f,u),mode(0,u,f.map(x=>-x))];
   ck(gauge.join()==='2886,2886'&&dot(f,d)===1n&&u[0]===1n&&dot(f,e[30])===0n,'wrong hostile signed release or shear compatibility');
   const hx=Q.nodes[3], hc=pc[0](e[37]), hy=row(pad(hc,hx.p),Q.Z,456);
   ck(dot(yraw(hy,Q.nodes[1]),u)===1n&&dot(yraw(hy,Q.nodes[2]),u)===0n&&dot(yraw(hy,Q.nodes[4]),f)===0n,'wrong hostile installed-q2 commutator');
   const tilt=Id(4).map(r=>r.map(()=>0n));tilt[0][1]=-1n;tilt[0][2]=1n;
   const C=mm(tilt,reads,4), repaired=alt.map((r,i)=>r.map((v,j)=>v+C[i][j]-C[j][i]));
   ck(EQ(C,Id(4).map((r,i)=>r.map((_,j)=>BigInt(i===0&&j===1))))&&no(repaired),'tilt does not cancel the forced crossed form');
   return {slots:ids,mates,crossReads:reads.map(r=>r.map(String)),form:alt.map(r=>r.map(String)),
           kernelRankBound:3,gauge,primitiveKernelRelease:1,tiltedForm:repaired.map(r=>r.map(String))};
 })();


 const joint=(()=>{
   const ids=[4,5,6,7,10,11],mates=[0,1,2,3,8,9],sig=[1n,1n,1n,1n,-1n,-1n],n=44,e=Id(n);
   const v0=ii=>dense(n,ii.map(k=>[k,1])),u=v0([0,1,3,5,6,8,9,11,13,14]),c=e[22],s=e[6],f=v0([22,23]);
   const a4=dense(n,[[2,-1],[6,1],[10,-1],[14,1]]),a5=dense(n,[[0,1],[8,1],[9,1],[12,-1]]);
   const addv=(a,b,k=1n)=>a.map((x,j)=>x+k*b[j]), sum=(A,ii)=>ii.reduce((v,j)=>addv(v,A[j]),Z(n));
   const mem=(t,l,z)=>ann[t][l].every(w=>!dot(w,z));
   for(const t of [1,3]){
     ck(eq(p[t][4],s)&&[4,9,12].every(l=>mem(t,l,s)),'e6 not a raw P3,W axis');
     ck(mem(t,4,a4)&&mem(t,5,a5)&&mem(t,5,c),'wrong A4/A5 carry representatives');
     ck(eq(sub(u,a4),sum(x[t],[0,1,2,3,6,7,8,9]))&&eq(sub(sub(u,s),a5),sum(x[t],[0,2,3,8,9,10])),'wrong exact X2 correction');
     ck(eq(row(u,G[t][2],n),u)&&eq(row(c,G[t][2],n),u.map(v=>t===1?-v:v)),'wrong signed fourth kernel');
     ck(EQ(G[t][2],ds(Id(n),tr(G[t-1][2],n)))&&labels.every(l=>marks[t][l].length===ann[t-1][l].length&&marks[t][l].every(v=>marks[t-1][l].every(w=>!dot(v,w)))),'wrong literal complementary raw pairing');
   }
   ck(ids.every((j,k)=>Q.nodes[j].a===(k<4?1:3)&&Q.nodes[mates[k]].a===(k<4?0:2)),'wrong six ordered physical copies');
   const fourth=blocks=>{
     const v=blocks.map((z,i)=>row(z,G[Q.nodes[ids[i]].a][2],n)), z=dot(blocks[0],f);
     v[1]=addv(v[1],u,z);v[2]=addv(v[2],u,-z);return v;
   };
   const tilt=Id(6).map(z=>z.map(()=>0n));tilt[0][1]=-1n;tilt[0][2]=1n;
   for(let i=0;i<6;i++)ck(no(fourth(ids.map((_,j)=>addv(i===j?addv(c,u,sig[i]):Z(n),u,tilt[i][j])))),'six-plane not in the actual tilted q4 kernel');
   const reads=ids.map(i=>{const j=Q.nodes[i], y=Q.Z[j.p+4];return mates.map(k=>yraw(y,Q.nodes[k])[22]);});
   const expected=[[-2,-2,-1,0,2,1],[-1,-1,0,-1,2,0],[-1,0,0,-1,2,0],[0,-1,-1,-1,1,0],[-1,-2,0,-1,2,1],[-1,0,0,-2,2,2]].map(r=>r.map(BigInt));
   ck(EQ(reads,expected),'wrong exact frozen W table');
   for(const j of [8,9]){
     const z=Q.nodes[j];ck(x[z.a].filter(w=>w[22]).length===1&&x[z.a][6][22]===1n,'raw22 is not exact target coordinate 6');
   }
   ck(Q.nodes[10].p+4===220&&Q.nodes[11].p+4===244&&Q.nodes[8].x+6===182&&Q.nodes[9].x+6===190&&Q.Z[220][190]===1n&&Q.Z[244][182]===2n,'wrong independent E1 cross-row receipt');
   const C=mm(tilt,reads,6), mixed=reads.map((r,i)=>r.map((v,j)=>sig[i]*v-sig[j]*reads[j][i])), remain=mixed.map((r,i)=>r.map((v,j)=>v+C[i][j]-C[j][i]));
   ck(remain[4][5]===1n&&C[0][4]===0n&&C[0][5]===0n,'wrong remaining E1 unit or hostile mixed correction');
   const U0=[e[0].slice(0,6),e[1].slice(0,6),e[4].slice(0,6),e[5].slice(0,6),e[2].slice(0,6),e[3].slice(0,6)];
   U0[2][1]=1n;U0[4][5]=2n;U0[5][4]=2n;U0[5][1]=2n;
   const U1=[e[0].slice(0,6),e[4].slice(0,6),e[3].slice(0,6),e[5].slice(0,6),e[1].slice(0,6),e[2].slice(0,6)];
   U1[3][0]=1n;U1[5][0]=-2n;
   const normal=(d)=>Id(6).map((r,i)=>r.map((_,j)=>i%2===0&&j===i+1?BigInt(d[i/2]):j%2===0&&i===j+1?-BigInt(d[j/2]):0n));
   ck(EQ(mm(mm(U0,mixed,6),tr(U0,6),6),normal([-1,1,4]))&&EQ(mm(mm(U1,remain,6),tr(U1,6),6),normal([1,-2,0])),'wrong integral alternating normal forms');
   return {slots:ids,mates,reads:reads.map(r=>r.map(String)),mixed:mixed.map(r=>r.map(String)),remain:remain.map(r=>r.map(String)),
           crossUnit:String(remain[4][5]),oldAlternatingFactors:[1,1,4],tiltedAlternatingFactors:[1,2,0]};
 })();


 const release=(()=>{
   const ids=joint.slots, mates=joint.mates, n=44,e=Id(n), addv=(a,b,k=1n)=>a.map((x,j)=>x+k*b[j]), unit=(ii)=>dense(n,ii.map(k=>[k,1]));
   const u=unit([0,1,3,5,6,8,9,11,13,14]),c=e[22],f=unit([22,23]),k4=[1,2,3,8,9,10,11];
   const C=Id(6).map(r=>r.map(()=>0n)),T=C.map(r=>[...r]);
   T[0][1]=-1n;T[0][2]=1n;
   C[4]=[-1,3,-2,-1,0,0].map(BigInt);C[5]=[0,-2,-1,0,1,2].map(BigInt);
   const CM=mm(C,big(joint.reads),6),z=big(joint.remain);
   ck(no(z.map((r,i)=>r.map((v,j)=>v+CM[i][j]-CM[j][i]))),'further release fails the six-plane');
   const minor=C[4][0]*C[5][2]-C[4][2]*C[5][0];
   ck(minor===1n&&u[0]===1n&&f[22]===1n&&dot(u,f)===0n,'wrong primitive rank two or self-slot annihilator');
   const arcs=(R)=>R.flatMap((r,i)=>r.flatMap((v,j)=>v?[
      {i:ids[i],j:ids[j],F:f,V:u,k:-v},{i:mates[j],j:mates[i],F:u,V:f,k:v}
    ]:[]));
   const old=arcs(T),A=arcs(C),adj=new Map(ids.flatMap((i,k)=>[[i,mates[k]],[mates[k],i]]));
   const mem=(t,l,v)=>ann[t][l].every(w=>!dot(w,v)), blocks=new Map(A.map(b=>[b.i+','+b.j,b]));
   let carry=0;
   for(const b of A){
     const t=Q.nodes[b.i].a,w=Q.nodes[b.j].a;
     ck(marks[t][4].every(a=>!dot(a,b.F))&&mem(w,4,b.V),'not strict with literal fourth image');
     const m=blocks.get(adj.get(b.j)+','+adj.get(b.i));
     ck(m&&m.k===-b.k&&eq(m.F,b.V)&&eq(m.V,b.F),'not the true opposite signed mate');
     for(const h of [0,1]){
       const pv=row(b.V,G[w][h],n),pf=G[t][h].map(v=>dot(v,b.F));
       ck(EQ(pf.map(x=>b.V.map(y=>x*y)),b.F.map(x=>pv.map(y=>x*y))),'cross block loses q1 or natural e2 commutation');
     }
     for(const l of k4)for(const v of marks[t][l])for(const a of ann[w][l]){
       carry++;ck(!dot(v,b.F)||!dot(a,b.V),'mixed physical q4 carry failure');
     }
     for(const ws of [U,W,I])for(const V of [p[t],x[t]])
       ck(rel(t,V,ws).every(a=>!dot(row(a,V,n),b.F)),'block alters a relative cut');
   }
   ck(A.length===16&&carry===46176&&blocks.get('11,11').k===-2n&&blocks.get('9,9').k===2n,'wrong self-slot, mate or carry census');
   const apply=(V,M)=>{
     const W=r(12).map(()=>Z(n));
     for(const b of M)W[b.j]=addv(W[b.j],b.V,b.k*dot(V[b.i],b.F));
     return W;
   };
   const plus=(x,y)=>x.map((v,i)=>addv(v,y[i]));
   const Q4=V=>plus(V.map((v,i)=>row(v,G[Q.nodes[i].a][2],n)),apply(V,old));
   const P4=V=>plus(Q4(V),apply(V,A));
   const one=(i,z)=>r(12).map(j=>i===j?z:Z(n));
   ck(A.every(b=>b.j!==0&&b.i!==4),'new block can hit the fixed receiver shear');
   for(let j=0;j<12;j++)for(const v of e){
     const Y=one(j,v),FY=apply(Y,A);
     ck(no(apply(FY,A))&&no(apply(Q4(Y),A))&&EQ(Q4(FY),FY),'raw strict square-zero test failed');
   }
   const ker=ids.map((i,k)=>r(12).map(j=>{
     const h=ids.indexOf(j);
     return h<0?Z(n):addv(j===i?addv(c,u,k<4?1n:-1n):Z(n),u,T[k][h]);
   }));
   const fixed=ker.map((V,i)=>V.map((w,j)=>ids.includes(j)?addv(w,u,C[i][ids.indexOf(j)]):w));
   ck(ker.every(V=>no(Q4(V)))&&fixed.every(V=>no(P4(V)))&&ker.map(V=>!no(P4(V))).join()==='false,false,false,false,true,true','actually retained an allegedly moved kernel pin');
   const s3=Q.nodes[3],gy=row(pad(pc[0](e[37]),s3.p),Q.Z,456),g=r(12).map(i=>yraw(gy,Q.nodes[i]));
   ck(no(apply(one(3,e[37]),old.concat(A)))&&eq(apply(g,old.concat(A))[0],f.map(v=>-v)),'hostile installed-q2 commutator went missing');
   const b=blocks.get('10,4'),bm=blocks.get('0,8');
   ck(b.k===1n&&bm.k===-1n&&dot(e[22],b.F)*dot(e[0],b.V)===1n,'wrong antiadjoint-sign hostile unit');
   return {C:C.map(r=>r.map(String)),CM:CM.map(r=>r.map(String)),primitiveMinor:String(minor),testedRank:2,fullSignedRank:4,
           rawStrictChecks:528,signedArcs:16,carry,negativeSelf:String(blocks.get('11,11').k),positiveSelfMate:String(blocks.get('9,9').k),
           hostileOldQ2Slot0:'-(e22+e23)',sixPlaneZero:true};
 })();


 const repairedSecond=(()=>{
 const pm=[4,5,6,7,0,1,2,3,10,11,8,9,13,12,15,14], R=Q.nodes;
 const KB=G.map((g,t)=>basis(ds(Id(N[t]),g[1]),N[t])), KC=KB.map((b,t)=>coords(b,N[t]));
 const off=R.map((_,i)=>R.slice(0,i).reduce((a,j)=>a+KB[j.a].length,0));
 const types=R.map(j=>j.a), SIX=joint.slots, M0=big(release.C);
 M0[0][1]=-1n;M0[0][2]=1n;
 const u=dense(44,[0,1,3,5,6,8,9,11,13,14].map(k=>[k,1])), f=dense(44,[[22,1],[23,1]]);
 for(const [i,j] of R.entries()){
   const t=j.a,b=R[pm[i]].a;
   for(const h of [0,1,2])ck(EQ(G[b][h],ds(Id(N[t]),tr(G[t][h],N[t]))),'wrong physical complement');
   for(const l of labels)ck(marks[t][l].length+marks[b][l].length===N[t]&&marks[t][l].every(v=>marks[b][l].every(w=>!dot(v,w))),'paired mark not its annihilator');
 }
 const desc=(t,w)=>KC[t](sub(w,row(w,G[t][1],N[t])));
 const naturalRead=(i,w)=>R.map((j,b)=>KB[j.a].map(v=>b===pm[i]?-dot(row(w,G[types[i]][1],N[types[i]]),v):0n));
 const readCut=(S)=>R.map((j,i)=>rel(j.a,p[j.a],S).map(c=>{
   const w=row(c,p[j.a],N[j.a]), y=row(pad(c,j.p),Q.Z,456), nr=naturalRead(i,w);
   return {b:desc(j.a,w), ys:R.map((r,b)=>{const z=yraw(y,R[pm[b]]);return KB[r.a].map((v,k)=>dot(z,v)+nr[b][k]);})};
 }));
 const wl=readCut(W),ul=readCut(U);
 const group=(ids)=>{
   const loc=ids.map((_,i)=>ids.slice(0,i).reduce((s,j)=>s+KB[types[j]].length,0)), n=ids.reduce((s,j)=>s+KB[types[j]].length,0);
   const fit=(i,v)=>Z(loc[i]).concat(v,Z(n-loc[i]-v.length));
   const flat=ids.flatMap((i,k)=>KB[types[i]].map((v,l)=>{
     const t=types[i], p1=fit(k,KC[t](row(v,G[t][0],N[t]))),p4=fit(k,KC[t](row(v,G[t][2],N[t]))), b=fit(k,Id(KB[t].length)[l]);
     if(SIX.includes(i))for(const [a,j] of ids.entries())if(SIX.includes(j)){
       const h=M0[SIX.indexOf(i)][SIX.indexOf(j)];
       if(h) add(p4,fit(a,KC[types[j]](u)),-h*dot(v,f));
     }
     if(joint.mates.includes(i))ck(!dot(v,u)&&eq(row(f,G[t][1],N[t]),f),'new positive correction not invisible on second quotient');
     return {i,l,b,p1,p4};
   }));
   return {ids,n,flat,marks:K.map(l=>ids.flatMap((i,k)=>marks[types[i]][l].map(w=>fit(k,desc(types[i],w))))),
     frozenU:ids.flatMap((i,k)=>ul[i].map(w=>({v:fit(k,w.b),ys:w.ys}))),
     frozen:ids.flatMap((i,k)=>wl[i].map(w=>({v:fit(k,w.b),ys:w.ys})))};
 };
 const groups=[SIX,...[0,1,2,3,8,9,12,14,15].map(i=>[i])].map(group);
 const val=(v)=>v.flatMap((x,i)=>x?[[i,x]]:[]);
 const unique=V=>{const out=[],seen=new Set();for(const v of V){
   let a=val(v);if(!a.length)continue;if(a[0][1]<0n)a=a.map(([j,x])=>[j,-x]);const s=a.flat().join();
   if(!seen.has(s)){seen.add(s);out.push(a);}
 }return out;};
 const alg=(L,R)=>{
   const same=L===R, width=R.n, index=(i,j)=>i*width+j;
   const P=new Map(), E=[],stats={W:0,mark:0,first:0,fourth:0};
   let hold=[];
   function occupy(A,b){
     for(const [k,row] of P)if(A.has(k)){
       const c=A.get(k);b-=c*row.b;
       for(const [j,z] of row.A){const h=(A.get(j)??0n)-c*z;if(h)A.set(j,h);else A.delete(j);}
     }
     if(!A.size){ck(!b,'inconsistent rational equation');return;}
     const k=[...A].find(([_,z])=>z===1n||z===-1n);
     if(!k){hold.push({A,b});return;}
     if(k[1]<0n){for(const [j,z] of A)A.set(j,-z);b=-b;}
     P.set(k[0],{A,b});
   }
   function ins(v,w,b,kind){
     stats[kind]++;
     const A=new Map();
     for(const [i,x] of v)for(const [j,y] of w){
       if(same&&i===j)continue;
       const k=same&&i>j?index(j,i):index(i,j), z=(A.get(k)??0n)+(same&&i>j?-x*y:x*y);
       if(z)A.set(k,z);else A.delete(k);
     }
     if(A.size||b){E.push({A:new Map(A),b});occupy(A,b);}
   }
   for(const o of L.frozen)for(const [j,k] of R.flat.entries())ins(val(o.v),[[j,1n]],o.ys[k.i][k.l],'W');
   if(!same)for(const o of R.frozen)for(const [i,k] of L.flat.entries())ins([[i,1n]],val(o.v),-o.ys[k.i][k.l],'W');
   const between=(A,B,kind)=>A.forEach((v,i)=>(same?B.slice(i+1):B).forEach(w=>ins(v,w,0n,kind)));
   for(const [l,M] of L.marks.entries()){const z=unique(M);between(z,same?z:unique(R.marks[l]),'mark');}
   for(const [h,kind] of [['p4','fourth'],['p1','first']])for(const pos of [0,1]){
     const es=(S)=>unique(S.flat.map(v=>pos?v[h]:sub(v.b,v[h]))), a=es(L);
     between(a,same?a:es(R),kind);
   }
   for(let j=0;j<8&&hold.length;j++){const a=hold,k=P.size;hold=[];for(const {A,b} of a)occupy(A,b);if(P.size===k)break;}
   const q=Z(L.n*R.n);
   if(hold.length){
     const vars=[...new Set(hold.flatMap(o=>[...o.A.keys()]))].sort((a,b)=>a-b);
     const A=vars.map(k=>hold.map(o=>o.A.get(k)??0n)), rhs=hold.map(o=>o.b), h=herm(A,hold.length,true), coeff=Z(vars.length);
     for(const [i,j] of h.P.entries()){
       const v=h.B[i][j];ck(rhs[j]%v===0n,'residual RHS outside integral column lattice');
       const a=rhs[j]/v;add(rhs,h.B[i],-a);add(coeff,h.up[i],a);
     }
     ck(no([rhs]),'residual W system inconsistent');vars.forEach((k,i)=>q[k]=coeff[i]);
   }
   for(const [k,o] of [...P].reverse()){q[k]=o.b;for(const [j,a] of o.A)if(j!==k)q[k]-=a*q[j];}
   for(const {A,b} of E)ck([...A].reduce((z,[k,s])=>z+s*q[k],0n)===b,'independent exact sparse equation replay failed');
   return {q,stats,rank:P.size,remaining:hold.length};
 };
 const beta=Id(456).map(r=>r.map(()=>0n)), pos=k=>off[k.i]+k.l;
 let active=0, equations=0, nonzero=0,peak=0;
 for(const [i,L] of groups.entries())for(let j=i;j<groups.length;j++){
   const R=groups[j], differs=(a,b)=>a.frozen.some(x=>b.flat.some(y=>x.ys[y.i][y.l]));
   if(!differs(L,R)&&!differs(R,L))continue;
   ++active;const {q,stats}=alg(L,R);equations+=Object.values(stats).reduce((a,b)=>a+b,0);
   for(const [k,v] of q.entries())if(v){
     ++nonzero;peak=Math.max(peak,Math.abs(Number(v)));
     const a=pos(L.flat[Math.floor(k/R.n)]),b=pos(R.flat[k%R.n]);
     ck(a!==b&&!beta[a][b]&&!beta[b][a],'wrong alternating placement');
     beta[a][b]=v;beta[b][a]=-v;
   }
 }
 ck(active===44&&equations===214894,'wrong marked solve census');


 const delta=Id(456).map(r=>r.map(()=>0n)), j15=groups.length-1, r15=groups[j15];
 const freeze=g=>({...g,frozen:g.frozen.concat(g.frozenU)});
 const r15a=freeze(r15);
 let replacedBlocks=0,replacementRows=0,replacementNZ=0,changedUpper=0,maxChange=0,replacementRank=0;
 for(const [i,l] of groups.entries()){
   const L=i===j15?r15a:freeze(l), {q,stats,rank,remaining}=alg(L,r15a);
   ck(remaining===0&&rank===(i===j15?L.n*(L.n-1)/2:L.n*r15a.n),'slot15 replacement not unit-full-rank');
   replacementRank+=rank;replacedBlocks++;replacementRows+=Object.values(stats).reduce((a,b)=>a+b,0);
   for(const [k,v] of q.entries()){
     const row=Math.floor(k/r15a.n),col=k%r15a.n;if(i===j15&&row>=col){ck(!v,'bad diagonal packing');continue;}
     const a=pos(L.flat[row]),b=pos(r15a.flat[col]),d=v-beta[a][b];
     if(v)replacementNZ++;
     if(d){changedUpper++;maxChange=Math.max(maxChange,Math.abs(Number(d)));delta[a][b]=d;delta[b][a]=-d;if(!beta[a][b]&&v)nonzero++;else if(beta[a][b]&&!v)nonzero--;}
     beta[a][b]=v;beta[b][a]=-v;
   }
 }
 ck(replacedBlocks===10&&replacementRows===64986&&replacementRank===10644&&replacementNZ===1060&&changedUpper===466&&maxChange===2&&nonzero===7026,'wrong localized integral U repair census');

 const dual=R.map((j,i)=>{
   const X=x[R[pm[i]].a], B=X.map(v=>KB[j.a].map(w=>dot(v,w))), a=coords(B,B.length);
   Id(B.length).forEach(a);return a;
 });
 function Q2(V){
   const X=V.map((v,i)=>row(v,G[types[i]][1],N[types[i]])), b=row(V.flatMap((v,i)=>KC[types[i]](sub(v,X[i]))),beta,456);
   for(let j=0;j<R.length;j++){
     const i=pm[j];add(X[i],row(dual[j](b.slice(off[j],off[j]+KB[types[j]].length)),x[types[i]],N[types[i]]));
   }
   return X;
 }
 const one=(j,v)=>R.map((r,i)=>i===j?v:Z(N[r.a])), pack=V=>V.flatMap((v,i)=>xc[types[i]](v));
 const A=R.flatMap((j,i)=>p[j.a].map(v=>pack(Q2(one(i,v)))));
 function mismatch(mark){
   let rows=0,diff=0,first=null;
   for(const [i,j] of R.entries())for(const z of rel(j.a,p[j.a],mark)){
     const w=pad(z,j.p);rows++;
     if(!eq(row(w,A,456),row(w,Q.Z,456))){diff++;if(!first)first={slot:i,raw:val(row(z,p[j.a],N[j.a])).map(([k,x])=>[k,String(x)])};}
   }
   return {rows,diff,first};
 }
 const cuts={W:mismatch(W),I:mismatch(I),U:mismatch(U)};
 ck(cuts.W.rows===162&&!cuts.W.diff&&cuts.I.rows===40&&!cuts.I.diff&&cuts.U.rows===90&&!cuts.U.diff,'wrong exact raw restriction results');
 const Q4=V=>{
   const Z=V.map((v,i)=>row(v,G[types[i]][2],N[types[i]]));
   for(const [a,i] of SIX.entries())for(const [b,j] of SIX.entries())if(M0[a][b]){
     add(Z[j],u,-M0[a][b]*dot(V[i],f));add(Z[pm[i]],f,M0[a][b]*dot(V[pm[j]],u));
   }
   return Z;
 };
 const ex=one(3,Id(44)[37]);ck(EQ(Q2(Q4(ex)),Q4(Q2(ex))),'old hostile row still fails');

 const Q1=V=>V.map((w,i)=>row(w,G[types[i]][0],N[types[i]]));
 function D(V){
   const b=Z(456),Y=R.map(j=>Z(N[j.a]));
   for(const [i,w] of V.entries())if(w.some(Boolean)){
     const c=KC[types[i]](sub(w,row(w,G[types[i]][1],N[types[i]])));
     add(b,row(c,delta.slice(off[i],off[i]+c.length),456));
   }
   for(const [j,t] of R.entries()){
     const d=b.slice(off[j],off[j]+KB[t.a].length), i=pm[j];if(d.some(Boolean))Y[i]=row(dual[j](d),x[types[i]],N[types[i]]);
   }
   return Y;
 }
 let rawBasisChecks=0;
 for(const [i,j] of R.entries())for(const w of Id(N[j.a])){
   const X=one(i,w), D0=D(X);rawBasisChecks++;
   ck(D0.every((z,k)=>i===15?k!==14||!z.some(Boolean):k===14||!z.some(Boolean)),'raw delta leaks outside J source or its true mate');
   ck(EQ(D(Q1(X)),Q1(D0))&&EQ(D(Q4(X)),Q4(D0)),'exact raw delta loses the actual first/fourth head');
 }
 ck(rawBasisChecks===912,'wrong raw basis check count');

 const er=Id(44)[30],rev=one(4,er);
 ck(EQ(Q2(rev),rev)&&x[0].every(w=>!dot(w,er)),'wrong signed receiver lift');
 const ncoef=B[3].map((x,k)=>-193109n*x+59757n*B[7][k]);
 const oldN=row(ncoef,oldPre,456).map(x=>-x);
 ck(praw(oldN,R[0])[30]===1n,'named restored-I old component lost receiver reading');
 function rank(A,p){
   A=A.map(v=>v.map(x=>(Number(x)%p+p)%p));let r=0;
   for(let j=0;j<A[0].length&&r<A.length;j++){
     const i=A.findIndex((v,i)=>i>=r&&v[j]);if(i<0)continue;[A[i],A[r]]=[A[r],A[i]];
     let q=1;while(q*A[r][j]%p!==1)q++;
     for(let i=r+1;i<A.length;i++)if(A[i][j]){
       const k=q*A[i][j]%p;for(let l=j;l<A[0].length;l++)A[i][l]=(A[i][l]-k*A[r][l]+p*p)%p;
     }r++;
   }return r;
 }
 const ranked=[rank(A,2),rank(A,3)];ck(ranked.join()==='446,446','wrong determinant hostile check');

 const pivots=new Map();
 const gcd0=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a;};
 const primitive=v=>{let g=0n;for(const x of v){if(x===1n||x===-1n)return v;g=gcd0(g,x);}return g>1n?v.map(x=>x/g):v;};
 for(let v of A)for(let j=0;j<v.length;j++)if(v[j]){
   if(!pivots.has(j)){pivots.set(j,v);break;}
   const w=pivots.get(j),g=gcd0(w[j],v[j]),s=w[j]/g,t=v[j]/g;
   v=primitive(v.map((x,k)=>k<=j?0n:s*x-t*w[k]));
 }
 ck(pivots.size===446,'wrong rational rank');
 const j0=R[0],j4=R[4], Arecv=A.map((w,i)=>w.concat(i>=j0.p&&i<j0.p+j0.r?p[0][i-j0.p][30]:0n)).concat([pad(xc[1](er).map(y=>-y),j4.x).concat(0n)]);
 const receiverRanked=[rank(Arecv,2),rank(Arecv,3)];ck(receiverRanked.join()==='446,448','wrong actual paired receiver comparison ranks');


 const deltaUnit=Id(456).map(r=>r.map(()=>0n)), additions=[];
 const atUnit=(i,j,a,b,z)=>additions.push([i,j,a,b,z]);
 const fUnit=[[0,-1],[1,1],[2,1],[3,-1],[6,1],[10,1],[11,1],[12,1],[13,1],[14,1],[15,1]];
 for(const [a,z] of fUnit){atUnit(0,1,a,33,z);atUnit(1,2,a,33,z);}
 for(const a of [24,25,26,27]){
   atUnit(0,14,a,33,1);atUnit(8,14,a,28,1);atUnit(8,14,a,29,1);
 }
 const rows08={
   0:[[6,-1],[7,-1],[13,-1]],1:[[7,1]],2:[[7,1]],3:[[6,1],[8,-1],[13,1]],6:[[6,-1],[7,1],[13,-1]],
   7:[[6,-1],[13,-1]],8:[[6,1],[13,1]],9:[[6,2],[13,2]],10:[[6,-1],[8,1],[13,-1]],
   11:[[6,1],[8,1],[13,1]],12:[[8,1]],13:[[7,1]],14:[[7,1]],15:[[7,1]]
 };
 for(const [a,bb] of Object.entries(rows08))for(const [b,z] of bb)atUnit(0,8,Number(a),b,z);
 const gUnit=[[0,2],[2,-2],[9,-2],[11,-2],[12,-1],[13,-1],[15,-1]];
 for(const a of [24,25,27,32,33,35])atUnit(1,2,a,14,-1);
 for(const a of [26,34])for(const [b,z] of gUnit)atUnit(1,2,a,b,-z);
 for(const a of [32,33,34,35])atUnit(1,2,a,25,-1);
 for(const [i,j,a,b,z] of additions){
   ck(a<KB[R[i].a].length&&b<KB[R[j].a].length,'unit edit exceeds actual quotient');
   const h=off[i]+a,k=off[j]+b;ck(h<k&&!deltaUnit[h][k],'repeated upper unit edit');
   deltaUnit[h][k]=BigInt(z);deltaUnit[k][h]=-BigInt(z);
 }
 ck(additions.length===85,'wrong sparse unit edit count');
 function newPart(V){
   const b=row(V.flatMap((w,i)=>desc(types[i],w)),deltaUnit,456),Y=R.map(r=>Z(N[r.a]));
   for(const [j,t] of R.entries()){
     const d=b.slice(off[j],off[j]+KB[t.a].length), i=pm[j];if(d.some(Boolean))Y[i]=row(dual[j](d),x[types[i]],N[types[i]]);
   }
   return Y;
 }
 function Q2new(V){const X=Q2(V);for(const [i,y] of newPart(V).entries())add(X[i],y);return X;}
 const Mfull=R.map((j,i)=>Id(N[j.a]).map(w=>Q2new(one(i,w))));
 function appUnit(V){const Y=R.map(j=>Z(N[j.a]));for(const [i,z] of V.entries())for(const [k,c] of z.entries())if(c)for(const [j,w] of Mfull[i][k].entries())add(Y[j],w,c);return Y;}
 let rawUnit=0, pairUnit=0, carryUnit=0,peakUnit=0;
 for(const [i,j] of R.entries())for(const [k,w]of Id(N[j.a]).entries()){
   const S0=one(i,w), A0=Mfull[i][k];rawUnit++;
   for(const v of A0)for(const z of v)peakUnit=Math.max(peakUnit,Math.abs(Number(z)));
   ck(EQ(appUnit(Q1(S0)),Q1(A0))&&EQ(appUnit(Q4(S0)),Q4(A0)),'new full raw 1/4 fails');
   ck(EQ(appUnit(A0),A0)&&EQ(appUnit(one(i,G[types[i]][1][k])),one(i,G[types[i]][1][k])),'new literal image/retraction fails');
   for(const [h,r] of R.entries())for(let l=0;l<N[r.a];l++){
     ck(A0[pm[h]][l]+Mfull[h][l][pm[i]][k]===BigInt(+(h===pm[i]&&k===l)),'new physical sign mate fails');pairUnit++;
   }
 }
 for(const l of K)for(const [i,j] of R.entries())for(const w of marks[j.a][l]){
   const Y=appUnit(one(i,w));for(const [h,r] of R.entries())for(const f of ann[r.a][l]){ck(!dot(Y[h],f),'new raw marked carry fails');carryUnit++;}
 }
 ck(rawUnit===912&&pairUnit===831744&&carryUnit===1455552&&peakUnit===8,'wrong literal raw census');
 const C=R.flatMap((j,i)=>p[j.a].map(v=>pack(appUnit(one(i,v)))));
 const unitNamed=[U,W,I].map(S=>{
   let count=0;for(const [i,j] of R.entries())for(const v of rel(j.a,p[j.a],S)){
     const w=pad(v,j.p);ck(eq(row(w,C,456),row(w,Q.Z,456)),'named literal row changed');count++;
   }
   return count;
 });
 ck(unitNamed.join()==='90,162,40','wrong named unit census');
 ck(EQ(appUnit(one(4,er)),one(4,er))&&x[0].every(w=>!dot(w,er))&&praw(oldN,R[0])[30]===1n,'source receiver or mate changed');
 function unit20(A,n=A.length){
   const M=A.map(r=>r.slice()), dim=M.length;let det=1n,k=0;
   function eg(x,y){let s=1n,t=0n,u=0n,v=1n;while(y){const q=x/y;[x,y]=[y,x-q*y];[s,u]=[u,s-q*u];[t,v]=[v,t-q*v]}return x<0n?[-s,-t]:[s,t];}
   for(;k<n;k++){
     const nr=Array(n).fill(0), nc=nr.slice();for(let i=k;i<n;i++)for(let j=k;j<n;j++)if(M[i][j]){nr[i]++;nc[j]++;}
     let a=-1,b=-1,best=Infinity;
     search:for(let i=k;i<n;i++)if(nr[i])for(let j=k;j<n;j++)if(nc[j]){const q=(nr[i]-1)*(nc[j]-1);if(q<best&&(M[i][j]===1n||M[i][j]===-1n)){a=i;b=j;best=q;if(!q)break search;}}
     if(a<0){let z=null,score=Infinity;
       for(let i=k;i<n;i++)if(nr[i])for(let j=k;j<n;j++)if(M[i][j])for(let l=j+1;l<n;l++)if(M[i][l]&&nc[j]+nc[l]<score&&gcd0(M[i][j],M[i][l])===1n){z=[0,i,j,l];score=nc[j]+nc[l];}
       for(let i=k;i<n;i++)if(nc[i])for(let j=k;j<n;j++)if(M[j][i])for(let l=j+1;l<n;l++)if(M[l][i]&&nr[j]+nr[l]<score&&gcd0(M[j][i],M[l][i])===1n){z=[1,i,j,l];score=nr[j]+nr[l];}
       if(!z)break;const [h,i,j,l]=z;
       if(!h){const x=M[i][j],y=M[i][l],[s,t]=eg(x,y);for(const r of M){const p=r[j],q=r[l];r[j]=s*p+t*q;r[l]=-y*p+x*q;}a=i;b=j;}
       else{const x=M[j][i],y=M[l][i],[s,t]=eg(x,y),p=M[j],q=M[l];M[j]=p.map((v,k)=>s*v+t*q[k]);M[l]=p.map((v,k)=>-y*v+x*q[k]);a=j;b=i;}
     }
     if(a!==k){[M[a],M[k]]=[M[k],M[a]];det=-det;}if(b!==k){for(const r of M)[r[b],r[k]]=[r[k],r[b]];det=-det;}
     const d=M[k][k];ck(d===1n||d===-1n,'nonunit step');det*=d;const cols=[];for(let j=k+1;j<dim;j++)if(M[k][j])cols.push(j);
     for(let i=k+1;i<dim;i++)if(M[i][k]){const v=M[i][k]*d;for(const j of cols)M[i][j]-=v*M[k][j];M[i][k]=0n;}for(const j of cols)M[k][j]=0n;
   }
   return {k,det,tail:M.slice(k).map(r=>r.slice(k))};
 }

 function primitiveImage(F,n){
   const dim=Math.max(F.length,n);
   if(dim===0)return 0;
   const square=Array.from({length:dim},(_,i)=>Array.from({length:dim},(_,j)=>F[i]?.[j]??0n));
   const u=unit20(square);
   ck(u.tail.every(r=>r.every(z=>z===0n)),'nonprimitive block in literal intersection census');
   return u.k;
 }
 const sourceIntersection=G.map((_,t)=>{
   ck(primitiveImage(p[t],N[t])===p[t].length&&primitiveImage(x[t],N[t])===x[t].length,'nonprimitive literal P3 or X2 basis');
   const F=p[t].map(v=>desc(t,v));
   return p[t].length-primitiveImage(F,KB[t].length);
 });
 ck(sourceIntersection.join()==='4,20,4,20,0,72,0,60','wrong typewise literal intersection');
 const borderIntersection=R.reduce((a,j)=>a+sourceIntersection[j.a],0);
 ck(borderIntersection===276&&(457-borderIntersection)%2===1,'wrong bordered parity census');
 const unit=unit20(C);ck(unit.k===456&&unit.det===1n&&!unit.tail.length,'old paired core is not an oriented integral unit');
 const Crecv=C.map((w,i)=>w.concat(i>=j0.p&&i<j0.p+j0.r?p[0][i-j0.p][30]:0n)).concat([pad(xc[1](er).map(y=>-y),j4.x).concat(0n)]);
 const border=unit20(Crecv,456);ck(border.k===456&&border.det===1n&&border.tail.length===1&&border.tail[0].length===1&&border.tail[0][0]===0n,'wrong actual primitive bordered profile');

 const tr22=[2,5,7], masks22=[om,labels.filter(l=>!om.includes(l)),labels.filter(l=>!tr22.includes(l)),tr22];
 const n22=R.map(j=>N[j.a]).concat([1,1,1,1]), j22=R.length;
 const put22=(i,w)=>n22.map((n,j)=>i===j?w:Z(n));
 function app22(k,V,sgn=-1n){
   const Y=[Q1,appUnit,Q4][k](V.slice(0,j22)), [tp,tm,sp,sm]=V.slice(j22).map(w=>w[0]);
   for(const [j,z] of reverse[k])Y[4][j]+=BigInt(z)*tp;
   return Y.concat([[0n],[tm+dot(V[0],mf[k])+(k===1?sgn*sp:0n)],[k===1?0n:sp],[k===1?sm+tp:0n]]);
 }
 const P22=R.flatMap((j,i)=>p[j.a].map(v=>put22(i,v))).concat([put22(j22,[1n]),put22(j22+2,[1n])]);
 const C22=P22.map(V=>{const Y=app22(1,V);return pack(Y.slice(0,j22)).concat([Y[j22+1][0],Y[j22+3][0]]);});
 const u22=unit20(C22,456),v22=unit20(C22);
 ck(EQ(C22.slice(0,457).map(r=>r.slice(0,457)),Crecv)&&C22.slice(0,456).every(r=>!r[457]),'old literal rows/projected border');
 ck(u22.k===456&&EQ(u22.tail,[[0n,1n],[-1n,0n]])&&v22.k===458&&v22.det===1n,'new integral ordered 458 unit');
 const lit22=(i,l,dual=false)=>i<j22?(dual?ann:marks)[R[i].a][l]:(masks22[i-j22].includes(l)!==dual)?[[1n]]:[];
 const cuts22=[U,W,I].map(S=>[p,x].map((M,k)=>R.reduce((a,j)=>a+rel(j.a,M[j.a],S).length,0)+masks22.filter(t=>[[3,2][k],...S].every(l=>t.includes(l))).length));
 ck(JSON.stringify(cuts22)==='[[90,128],[163,169],[40,66]]','literal changed cut counts');
 const heads22=[1,2,4],m22=pm.concat([17,16,19,18]), M22=heads22.map((_,k)=>n22.map((n,i)=>Id(n).map(w=>app22(k,put22(i,w)))));
 let raw22=0, comm22=0,pairs22=0;const carry22=[0,0,0];
 ck(n22.reduce((s,n)=>s+n,0)===916&&borderIntersection===276,'wrong extended geometry');
 for(const [k,h] of heads22.entries())for(const [i,n] of n22.entries()){
   for(const w of lit22(i,h))ck(EQ(app22(k,put22(i,w)),put22(i,w)),'new head image fixation');
   for(let j=0;j<n;j++){
     const out=M22[k][i][j];raw22++;
     ck(EQ(app22(k,out),out),'extended idempotence');
     for(let l=k+1;l<3;l++){ck(EQ(app22(l,out),app22(k,M22[l][i][j])),'extended commutator');comm22++;}
     for(const [a,na] of n22.entries()){
       ck(lit22(a,h,true).every(v=>!dot(out[a],v)),'output not in the literal head image');
       for(let b=0;b<na;b++){
         ck(out[m22[a]][b]+M22[k][a][b][m22[i]][j]===BigInt(+(a===m22[i]&&b===j)),'extended physical signed equation');pairs22++;
       }
     }
   }
   for(const l of labels)if(!(l&h))for(const w of lit22(i,l)){
     const out=app22(k,put22(i,w));
     for(const [a] of n22.entries())for(const v of lit22(a,l,true)){
       ck(!dot(out[a],v),'extended marked carry');carry22[k]++;
     }
   }
 }
 ck(raw22===2748&&comm22===2748&&pairs22===2517168&&carry22.join()==='1468348,1468348,1468348','extended literal check census');
 ck(app22(1,put22(18,[1n]),1n)[17][0]+app22(1,put22(16,[1n]),1n)[19][0]===2n,'wrong same-sign cross test');
 const extraPairCore={sourceIntersection:borderIntersection,determinant:String(v22.det),unitPivots:v22.k,cuts22,raw22,comm22,pairs22,carry22,oldBorder:'projected'};
 const primitiveCore={extraPairCore,sourceIntersection,borderIntersection,borderSmith:{units:border.k,zeros:1},determinant:String(unit.det),unitPivots:unit.k,rawUnit,pairUnit,carryUnit,peakUnit,unitNamed,upperEdits:additions.length,receiverRead:'1'};
 return {active,equations,nonzero,peak,cuts,ranked,rationalRank:pivots.size,receiverRanked,primitiveCore,replacedBlocks,replacementRows,replacementRank,replacementNZ,changedUpper,maxChange,rawBasisChecks,receiverRead:'1',hostileE37Commutes:true};
 })();

 return {repairedSecond,release,joint,narrow,forward:mf.map(f=>f.flatMap((x,j)=>x?[[j,String(x)]]:[])),reverse,headChecks:head,carryChecks:carry,
   physicalMate:4,oldUnitDefect:String(fdef),oldRaw:rawDef.map(String),oldPairingOnP3:[String(dot(ax,y1)),String(dot(x0,ay))],
   hostileWrongSignAtSecond:String(2n*v[30]),stock:{Ecost,mateCost},U:[164,164],I:[78,78],W:[212,181],primitive:'1'};
 })();`;
check(wa.includes("return {fixedSource:") && wa.includes('if(typeof process!=='),"wrong scalar obstruction replay pin");
const result=new Function(wa.slice(0,wa.indexOf('if(typeof process!==')).replace("return {fixedSource:",extra+"\nreturn {fixedSource:")+"\nreturn audit;")()(...base.slice(0,3),...base.slice(3).map(JSON.parse));
console.log(JSON.stringify(result,null,2));
