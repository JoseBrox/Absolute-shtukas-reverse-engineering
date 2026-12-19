const columns = (()=>{
const vs=Array.from({length:8},(_,i)=>i), ab=vs.map(i=>1<<i), P=Array.from({length:15},(_,j)=>j+1);
const bt=Array.from({length:256},()=>0);for(let n=1;n<256;n++)bt[n]=bt[n>>1]+(n&1);
const dot=(x,y)=>bt[x&y]&1, rank1=F=>{
 const V=Array(8).fill(0);
 for(let v of F)while(v){const i=31-Math.clz32(v);if(!V[i]){V[i]=v;break;}v^=V[i];}
 for(let i=0;i<8;i++)if(V[i])for(let j=i+1;j<8;j++)if(V[j]&ab[i])V[j]^=V[i];
 return V.filter(Boolean);
};
const key=V=>V.join(","), ortMemo=new Map(),interMemo=new Map();
const ort=V=>{
 const k=key(V);if(!ortMemo.has(k))ortMemo.set(k,rank1(Array.from({length:256},(_,j)=>j).filter(x=>V.every(v=>!dot(x,v)))));
 return ortMemo.get(k);
};
const inter=(A,B)=>{
 const k=[key(A),key(B)].sort().join(";");
 if(!interMemo.has(k))interMemo.set(k,ort(rank1(ort(A).concat(ort(B)))));
 return interMemo.get(k);
};
const mark=l=>l>=8?[vs.reduce((q,y)=>q|(y===0||dot(l&7,y)?ab[y]:0),0)]:vs.filter(y=>dot(l,y)).map(i=>ab[i]);
const Tswap=l=>(l&3)|((l&4)<<1)|((l&8)>>1);
const mats=[P.map(mark),P.map(l=>mark(Tswap(l)))];
const R=[...new Set(P.flatMap((x,i)=>P.slice(i+1).map(y=>[x,y,x^y].sort((a,b)=>a-b).join(","))))].map(x=>x.split(",").map(Number));
const span=A=>[...new Set(A.reduce((S,x)=>S.concat(S.map(b=>b^x)),[0]))];
const spectators=R.map(T=>P.flatMap((x,i)=>P.slice(i+1).filter(y=>span(T.concat([x,y])).length===16).map(y=>[x,y])));
const complements=R.flatMap((T,i)=>R.slice(i+1).flatMap(U=>span(T.concat(U)).length===16?[[T,U]]:[]));
if(R.length!==35||spectators.some(x=>x.length!==48)||complements.length!==280)throw "physical test census incorrect";
const I=ab;
function obs(T,M){
 const [A,B,C]=T.map(l=>M[l-1]),AB=inter(A,B),AC=inter(A,C),BC=inter(B,C);
 return [I,A,B,C,AB,AC,BC,inter(AB,C),rank1(A.concat(B,C))];
}
function inv(y){
 const [w,a,b,c,ab,ac,bc,f,u]=y;
 const d0=ab-f,d1=ac-f,d2=bc-f,p=a+b+c-u-d0-d1-d2-2*f;
 const s0=a-d0-d1-f-p,s1=b-d0-d2-f-p,s2=c-d1-d2-f-p;
 return [w-s0-s1-s2-d0-d1-d2-f-2*p,s0,s1,d0,s2,d1,d2,f,p];
}
const Tp=Array.from({length:9},(_,i)=>i), typeDim=t=>t===8?2:1, type=t=>t===8?4:bt[t], td=t=>t===8?8:7^t;
const getI=(X,S)=>X.map(A=>inter(A,S).length);
function TS(T,S,M){ // [spectator mask][triangle microtype]
 const A=obs(T,M),[X,Y]=S.map(l=>M[l-1]);
 const one=inv(A.map(a=>a.length)),x=inv(getI(A,X)),y=inv(getI(A,Y)),xy=inv(getI(A,inter(X,Y)));
 const w=[one.map((z,j)=>z-x[j]-y[j]+xy[j]),x.map((z,j)=>z-xy[j]),y.map((z,j)=>z-xy[j]),xy];
 if(w.flat().some(t=>t<0)||w.flat().reduce((z,x,j)=>z+x*typeDim(j%9),0)!==8)throw "invalid triangle and spectators";
 return w;
}
function TT(T,U,M){
 const A=obs(T,M),B=obs(U,M),d=A.map(a=>B.map(b=>inter(a,b).length)),v=d.map(inv),w=Tp.map(j=>inv(Tp.map(i=>v[i][j])));
 const C=Tp.map(i=>Tp.map(j=>w[j][i]));
 if(C.flat().some(t=>t<0)||C.flat().reduce((z,x,j)=>z+x*typeDim(j%9)*typeDim(Math.floor(j/9)),0)!==8)throw "invalid complementary triangles";
 return C;
}
function product(t,s){
 if(t===8&&s===8)return [[3,1],[5,1],[6,1],[7,1]];
 if(t!==8&&s!==8)return [[t|s,1]];
 const m=t===8?s:t;
 if(!m)return [[8,1]];
 if(m===7)return [[7,2]];
 if(bt[m]===2)return [[m,1],[7,1]];
 return ab.slice(0,3).filter(i=>!(m&i)).map(i=>[i|m,1]);
}
const prod=Tp.map(t=>Tp.map(s=>product(t,s))), combos=Array.from({length:5},(_,i)=>Array.from({length:5-i},(_,j)=>[i,i+j])).flat();
const order=(t,u)=>combos.findIndex(([i,j])=>i===Math.min(t,u)&&j===Math.max(t,u));

const framesL=new Map([[8,[1,2,4,8]],[4,[1,2,8,4]],[2,[1,8,2,4]],[1,[8,1,2,4]],[12,[1,2,8,12]],[10,[1,8,2,12]],[6,[1,8,12,2]],[9,[8,1,2,12]],[5,[8,1,12,2]],[3,[8,12,1,2]],[14,[1,8,10,12]],[13,[8,1,10,12]],[11,[8,10,1,12]],[7,[8,10,12,1]],[15,[8,9,10,12]]]), rel=(m,l)=>framesL.get(m).reduce((z,x,j)=>z^(l>>j&1?x:0),0);
const MM=new Map([...framesL].map(([m])=>[m,P.map(l=>mark(rel(m,l)))]));
function tr(t,T,drop){
 const b=drop?T.indexOf(8):-1;
 if(b<0)return [[t,1]];
 if(t!==8)return [[t&~(1<<b),1]];
 return [0,1,2].filter(j=>j!==b).map(j=>[1<<j,1]);
}
const Hs=[];
for(const m of [3,2,1])for(const n of [7,6,5,4]){
 const M0=MM.get(m),M1=MM.get(n);
 function hist(drop){
  const s=Array(15).fill(0), c=Array(15).fill(0);
  const tuple=(st,t,k)=>{s[type(t)*3+bt[st]]+=k*typeDim(t);s[type(td(t))*3+bt[3^st]]+=k*typeDim(t);};
  const pair=(t,u,k)=>{c[order(type(t),type(u))]+=k*typeDim(t)*typeDim(u);c[order(type(td(t)),type(td(u)))]+=k*typeDim(t)*typeDim(u);};
  for(let j=0;j<R.length;j++)for(const a of spectators[j]){
   const X=TS(R[j],a,M0),Y=TS(R[j],a,M1),b=drop?a.indexOf(8):-1;
   for(let f=0;f<4;f++)for(let g=0;g<4;g++)for(const t of Tp)if(X[f][t])for(const u of Tp)if(Y[g][u]){
    const st=b<0?f|g:(f|g)&~(1<<b),k=X[f][t]*Y[g][u];
    for(const [v,r] of prod[t][u])for(const [v2,rr] of tr(v,R[j],drop))tuple(st,v2,k*r*rr);
   }
  }
  for(const [T,U] of complements){
   const A=TT(T,U,M0),B=TT(T,U,M1);
   for(const t of Tp)for(const u of Tp)if(A[t][u])for(const a of Tp)for(const b of Tp)if(B[a][b]){
    const k=A[t][u]*B[a][b];
    for(const [p,x] of prod[t][a])for(const [q,y] of prod[u][b])for(const [pp,xx] of tr(p,T,drop))for(const [qq,yy] of tr(q,U,drop))pair(pp,qq,k*x*y*xx*yy);
   }
  }
  if(s.reduce((z,x)=>z+x,0)!==215040||c.reduce((z,x)=>z+x,0)!==35840)throw "normalized weights not total 1";
  const den=22579200;
  return s.map(x=>den*x/215040).concat(c.map(x=>den*x/35840));
 }
 Hs.push({m,n,old:hist(false),aux:hist(true)});
}
return Hs;})();
const direct = (()=>{
const vs=Array.from({length:8},(_,i)=>i), ab=vs.map(i=>1<<i), P=Array.from({length:15},(_,j)=>j+1);
const bt=Array.from({length:256},()=>0);for(let n=1;n<256;n++)bt[n]=bt[n>>1]+(n&1);
const dot=(x,y)=>bt[x&y]&1, rank1=F=>{
 const V=Array(8).fill(0);
 for(let v of F)while(v){const i=31-Math.clz32(v);if(!V[i]){V[i]=v;break;}v^=V[i];}
 for(let i=0;i<8;i++)if(V[i])for(let j=i+1;j<8;j++)if(V[j]&ab[i])V[j]^=V[i];
 return V.filter(Boolean);
};
const key=V=>V.join(","), ortMemo=new Map(),interMemo=new Map();
const ort=V=>{
 const k=key(V);if(!ortMemo.has(k))ortMemo.set(k,rank1(Array.from({length:256},(_,j)=>j).filter(x=>V.every(v=>!dot(x,v)))));
 return ortMemo.get(k);
};
const inter=(A,B)=>{
 const k=[key(A),key(B)].sort().join(";");
 if(!interMemo.has(k))interMemo.set(k,ort(rank1(ort(A).concat(ort(B)))));
 return interMemo.get(k);
};
const mark=l=>l>=8?[vs.reduce((q,y)=>q|(y===0||dot(l&7,y)?ab[y]:0),0)]:vs.filter(y=>dot(l,y)).map(i=>ab[i]);
const Tswap=l=>(l&3)|((l&4)<<1)|((l&8)>>1);
const mats=[[8,12,1,2],[8,10,12,1]].map(F=>P.map(l=>mark(F.reduce((q,x,j)=>q^(l>>j&1?x:0),0))));
const R=[...new Set(P.flatMap((x,i)=>P.slice(i+1).map(y=>[x,y,x^y].sort((a,b)=>a-b).join(","))))].map(x=>x.split(",").map(Number));
const span=A=>[...new Set(A.reduce((S,x)=>S.concat(S.map(b=>b^x)),[0]))];
const spectators=R.map(T=>P.flatMap((x,i)=>P.slice(i+1).filter(y=>span(T.concat([x,y])).length===16).map(y=>[x,y])));
const complements=R.flatMap((T,i)=>R.slice(i+1).flatMap(U=>span(T.concat(U)).length===16?[[T,U]]:[]));
if(R.length!==35||spectators.some(x=>x.length!==48)||complements.length!==280)throw "physical test census incorrect";
const I=ab;
function obs(T,M){
 const [A,B,C]=T.map(l=>M[l-1]),AB=inter(A,B),AC=inter(A,C),BC=inter(B,C);
 return [I,A,B,C,AB,AC,BC,inter(AB,C),rank1(A.concat(B,C))];
}
function inv(y){
 const [w,a,b,c,ab,ac,bc,f,u]=y;
 const d0=ab-f,d1=ac-f,d2=bc-f,p=a+b+c-u-d0-d1-d2-2*f;
 const s0=a-d0-d1-f-p,s1=b-d0-d2-f-p,s2=c-d1-d2-f-p;
 return [w-s0-s1-s2-d0-d1-d2-f-2*p,s0,s1,d0,s2,d1,d2,f,p];
}
const Tp=Array.from({length:9},(_,i)=>i), typeDim=t=>t===8?2:1, type=t=>t===8?4:bt[t], td=t=>t===8?8:7^t;
const getI=(X,S)=>X.map(A=>inter(A,S).length);
function TS(T,S,M){ // [spectator mask][triangle microtype]
 const A=obs(T,M),[X,Y]=S.map(l=>M[l-1]);
 const one=inv(A.map(a=>a.length)),x=inv(getI(A,X)),y=inv(getI(A,Y)),xy=inv(getI(A,inter(X,Y)));
 const w=[one.map((z,j)=>z-x[j]-y[j]+xy[j]),x.map((z,j)=>z-xy[j]),y.map((z,j)=>z-xy[j]),xy];
 if(w.flat().some(t=>t<0)||w.flat().reduce((z,x,j)=>z+x*typeDim(j%9),0)!==8)throw "invalid triangle and spectators";
 return w;
}
function TT(T,U,M){
 const A=obs(T,M),B=obs(U,M),d=A.map(a=>B.map(b=>inter(a,b).length)),v=d.map(inv),w=Tp.map(j=>inv(Tp.map(i=>v[i][j])));
 const C=Tp.map(i=>Tp.map(j=>w[j][i]));
 if(C.flat().some(t=>t<0)||C.flat().reduce((z,x,j)=>z+x*typeDim(j%9)*typeDim(Math.floor(j/9)),0)!==8)throw "invalid complementary triangles";
 return C;
}
function product(t,s){
 if(t===8&&s===8)return [[3,1],[5,1],[6,1],[7,1]];
 if(t!==8&&s!==8)return [[t|s,1]];
 const m=t===8?s:t;
 if(!m)return [[8,1]];
 if(m===7)return [[7,2]];
 if(bt[m]===2)return [[m,1],[7,1]];
 return ab.slice(0,3).filter(i=>!(m&i)).map(i=>[i|m,1]);
}
const prod=Tp.map(t=>Tp.map(s=>product(t,s))), combos=Array.from({length:5},(_,i)=>Array.from({length:5-i},(_,j)=>[i,i+j])).flat();
const order=(t,u)=>combos.findIndex(([i,j])=>i===Math.min(t,u)&&j===Math.max(t,u));
function hist(cross){
 const s=Array(15).fill(0), c=Array(15).fill(0),M0=mats[0],M1=mats[cross?1:0];
 const tuple=(st,t,k)=>{s[type(t)*3+bt[st]]+=k*typeDim(t);s[type(td(t))*3+bt[3^st]]+=k*typeDim(t);};
 const pair=(t,u,k)=>{c[order(type(t),type(u))]+=k*typeDim(t)*typeDim(u);c[order(type(td(t)),type(td(u)))]+=k*typeDim(t)*typeDim(u);};
 for(let j=0;j<R.length;j++)for(const a of spectators[j]){
  const X=TS(R[j],a,M0),Y=TS(R[j],a,M1);
  for(let f=0;f<4;f++)for(let g=0;g<4;g++)for(let t of Tp)if(X[f][t])for(let u of Tp)if(Y[g][u]){
   const k=X[f][t]*Y[g][u];for(const [v,r] of prod[t][u])tuple(f|g,v,k*r);
  }
 }
 for(const [T,U] of complements){
  const A=TT(T,U,M0),B=TT(T,U,M1);
  for(let t of Tp)for(let u of Tp)if(A[t][u])for(let a of Tp)for(let b of Tp)if(B[a][b]){
   const k=A[t][u]*B[a][b];for(const [p,x] of prod[t][a])for(const [q,y] of prod[u][b])pair(p,q,k*x*y);
  }
 }
 if(s.reduce((z,x)=>z+x,0)!==215040||c.reduce((z,x)=>z+x,0)!==35840)throw "normalized weights not total 1";
 const den=22579200, nums=s.map(x=>den*x/215040).concat(c.map(x=>den*x/35840));
 return {spect:s,comp:c,den,nums};
}

const abb=Array.from({length:64},(_,i)=>1n<<BigInt(i));
function bb(a){let d=0;while(a){a&=a-1n;d^=1;}return d;}
function bigrank(F){
 const V=Array(64).fill(0n);
 for(let v of F)while(v){const j=v.toString(2).length-1;if(!V[j]){V[j]=v;break;}v^=V[j];}
 for(let i=0;i<64;i++)if(V[i])for(let j=i+1;j<64;j++)if(V[j]&abb[i])V[j]^=V[i];
 return V.filter(Boolean);
}
const ok=new Map(),ik=new Map(),kB=X=>X.map(x=>x.toString(16)).join(",");
function Ort64(X){
 const k=kB(X);if(ok.has(k))return ok.get(k);
 const B=Array(64).fill(0n);
 for(const v of X)B[v.toString(2).length-1]=v;
 const R=[];
 for(let i=0;i<64;i++)if(!B[i]){
  let x=abb[i];
  for(let j=0;j<64;j++)if(B[j]&&bb(x&B[j]))x^=abb[j];
  R.push(x);
 }
 const Z=bigrank(R);ok.set(k,Z);return Z;
}
function ino(X,Y){
 const k=[kB(X),kB(Y)].sort().join(";");
 if(!ik.has(k))ik.set(k,Ort64(bigrank(Ort64(X).concat(Ort64(Y)))));
 return ik.get(k);
}
function ten(a,b){
 let u=0n;for(let i=0;i<8;i++)if(a&ab[i])u|=BigInt(b)<<BigInt(8*i);
 return u;
}
const BB=P.map((l,j)=>l===8?[]:bigrank(mats[0][j].flatMap(a=>ab.map(e=>ten(a,e))).concat(mats[1][j].flatMap(b=>ab.map(e=>ten(e,b)))))), obsMemo=new Map();
function obn(T){
 const k=T.join(",");
 if(!obsMemo.has(k)){
  const [A,B,C]=T.map(l=>BB[l-1]),AB=ino(A,B),AC=ino(A,C),BC=ino(B,C);
  obsMemo.set(k,[abb,A,B,C,AB,AC,BC,ino(AB,C),bigrank(A.concat(B,C))]);
 }
 return obsMemo.get(k);
}
function spectatorDirect(T,S){
 const A=obn(T),[X,Y]=S.map(l=>BB[l-1]),XY=ino(X,Y);
 const one=inv(A.map(a=>a.length)),x=inv(A.map(a=>ino(a,X).length)),y=inv(A.map(a=>ino(a,Y).length)),xy=inv(A.map(a=>ino(a,XY).length));
 return [one.map((z,j)=>z-x[j]-y[j]+xy[j]),x.map((z,j)=>z-xy[j]),y.map((z,j)=>z-xy[j]),xy];
}
function complementaryDirect(T,U){
 const X=obn(T),Y=obn(U),z=X.map(a=>inv(Y.map(b=>ino(a,b).length))),V=Tp.map(j=>inv(Tp.map(i=>z[i][j])));
 return Tp.map(i=>Tp.map(j=>V[j][i]));
}

function tr(t,T){
 const b=T.indexOf(8);
 if(b<0)return [[t,1]];
 if(t!==8)return [[t&~(1<<b),1]];
 return [0,1,2].filter(j=>j!==b).map(j=>[1<<j,1]);
}
let n1=0,n2=0;
for(let j=0;j<R.length;j++)for(const a of spectators[j]){
 const T=R[j],X=TS(T,a,mats[0]),Y=TS(T,a,mats[1]),Z=Array.from({length:4},()=>Array(9).fill(0));
 const z=a.indexOf(8),sm=f=>z<0?f:f&~(1<<z);
 for(let f=0;f<4;f++)for(let g=0;g<4;g++)for(const t of Tp)if(X[f][t])for(const u of Tp)if(Y[g][u]){
  const k=X[f][t]*Y[g][u];for(const [v,r] of prod[t][u])for(const [vv,rr] of tr(v,T))Z[sm(f|g)][vv]+=k*r*rr;
 }
 if(JSON.stringify(Z)!==JSON.stringify(spectatorDirect(T,a)))throw ["direct OR spectator substitution disagrees",T,a];
 n1++;
}
for(const [T,U] of complements){
 const A=TT(T,U,mats[0]),B=TT(T,U,mats[1]),Z=Tp.map(()=>Tp.map(()=>0));
 for(const t of Tp)for(const u of Tp)if(A[t][u])for(const a of Tp)for(const b of Tp)if(B[a][b]){
  const k=A[t][u]*B[a][b];for(const [p,x] of prod[t][a])for(const [q,y] of prod[u][b])for(const [pp,xx] of tr(p,T))for(const [qq,yy] of tr(q,U))Z[pp][qq]+=k*x*y*xx*yy;
 }
 if(JSON.stringify(Z)!==JSON.stringify(complementaryDirect(T,U)))throw ["direct OR complementary substitution disagrees",T,U];
 n2++;
}
return {n1,n2,uniqueOrts:ok.size,uniqueIntersections:ik.size};})();

const published={"keep":[0,1,2,3,4,5,12,13,15,16,17,18,19,20,21,23,29],"target":[940800,1881600,940800,1411200,2822400,1411200,940800,1881600,627200,1881600,1881600,1254400,1254400,1411200,2822400,1881600,627200],"old":[[282240,3386880,282240,1411200,2257920,1411200,2257920,0,0,1693440,1693440,0,4515840,1693440,3386880,0,0],[58240,949760,1518720,672000,4166400,1774080,707840,2885120,0,349440,1935360,2392320,376320,1491840,4838400,3118080,806400],[2903040,1935360,645120,3870720,1935360,0,0,0,1935360,5806080,0,1290240,0,2903040,0,0,0],[11289600,0,0,0,0,0,0,0,11289600,0,0,0,0,0,0,0,0],[35280,1128960,1234800,882000,3951360,2363760,282240,2822400,0,211680,3175200,1411200,0,2328480,4656960,1693440,1693440],[0,994560,1666560,322560,3628800,1774080,806400,4193280,0,0,2257920,2580480,483840,967680,3870720,3386880,1935360],[1478400,3252480,268800,2661120,1209600,806400,1344000,537600,725760,4515840,1612800,0,2419200,1209600,0,806400,0],[4838400,2150400,107520,3225600,645120,322560,0,0,3870720,5806080,645120,0,0,967680,0,0,0]],"oldW":["94315/1520802","96460/253467","1505/506934","108517/4055472","78080/760401","230125/3041604","998935/3041604","84875/4055472"]};
const {keep,target,old,oldW}=published, h=columns[0];
if(columns.length!==12||columns.some(x=>x.old.join(",")!==h.old.join(",")||x.aux.join(",")!==h.aux.join(",")))throw "not one decorated orbit";
if(direct.n1!==1680||direct.n2!==280)throw "raw named-list count";
const abs=n=>n<0n?-n:n,gcd=(a,b)=>{while(b){[a,b]=[b,a%b]}return abs(a)};
function F(n,d=1n){if(d<0n){n=-n;d=-d;}const g=gcd(n,d);return [n/g,d/g];}
const add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]),str=([n,d])=>n+"/"+d,parse=s=>F(...s.split("/").map(BigInt));
const eq=(a,b)=>str(a)===str(b);
function solve(col){
 const R=target.map((_,i)=>old.map(o=>F(BigInt(o[i]))).concat([F(BigInt(col[keep[i]]))]));
 for(let k=0;k<8;k++){
  const j=R.findIndex((r,i)=>i>=k&&r[k][0]);if(j<0)throw "old columns not independent";
  [R[k],R[j]]=[R[j],R[k]];
  const q=R[k][k];R[k]=R[k].map(x=>div(x,q));
  for(let i=0;i<R.length;i++)if(i!==k&&R[i][k][0]){const v=R[i][k];R[i]=R[i].map((x,z)=>add(x,neg(mul(v,R[k][z]))));}
 }
 if(R.slice(8).some(r=>r[8][0]))throw "not in old span";
 return R.slice(0,8).map(r=>r[8]);
}
const coH=solve(h.aux),coCross=solve(h.old);
const reuse=typeof process!=="undefined"&&process.argv.includes("--reuse");
const den=reuse?399n:495n, distinct=reuse?240n:336n;
const comb=coH.map((q,i)=>add(F(i===0?7n:i===4?56n:0n,den),add(mul(F(distinct,den),coCross[i]),mul(F(96n,den),q))));
const ratios=comb.map((q,i)=>q[0]>0n?div(parse(oldW[i]),q):null);
const min=ratios.filter(Boolean).reduce((a,b)=>a[0]*b[1]<=b[0]*a[1]?a:b);
const eps=F(1n,40n);
const residual=comb.map((q,i)=>add(parse(oldW[i]),neg(mul(eps,q))));
const terminal=comb.map((q,i)=>add(parse(oldW[i]),neg(mul(min,q))));
if(residual.some(x=>x[0]<=0n)||!eq(residual.reduce(add,eps),F(1n)))throw "strict positivity";
if(terminal.slice(0,7).some(x=>x[0]<=0n)||terminal[7][0]!==0n)throw "terminal positive faces";
const pairs=Array.from({length:5},(_,i)=>Array.from({length:5-i},(_,j)=>[i,i+j])).flat(), dual=k=>k===4?4:3-k;
const at=(s,t)=>pairs.findIndex(([i,j])=>i===Math.min(s,t)&&j===Math.max(s,t));
const comp=k=>{if(k<15){const c=Math.floor(k/3),r=k%3;return 3*dual(c)+2-r;}const [i,j]=pairs[k-15];return 15+at(dual(i),dual(j));};
const unpack=arr=>Array.from({length:30},(_,j)=>{
 const k=keep.indexOf(j),l=keep.indexOf(comp(j));if(k<0&&l<0)throw "representative omission";return BigInt(arr[k<0?l:k]);
});
const rows40=M=>M.slice(0,15).map(x=>F(x)).concat(Array.from({length:5},(_,i)=>Array.from({length:5},(_,j)=>F(M[15+at(i,j)],i===j?1n:2n))).flat());
const O=old.map(x=>rows40(unpack(x))), target40=rows40(unpack(target));
const X=rows40(h.old.map(BigInt)), H=rows40(h.aux.map(BigInt));
let rows=0;
for(let j=0;j<40;j++){
 if(!eq(coH.reduce((z,x,i)=>add(z,mul(x,O[i][j])),F(0n)),H[j]))throw "aux span failure";
 if(!eq(coCross.reduce((z,x,i)=>add(z,mul(x,O[i][j])),F(0n)),X[j]))throw "cross span failure";
 const column=mul(F(1n,den),[mul(F(7n),O[0][j]),mul(F(56n),O[4][j]),mul(F(distinct),X[j]),mul(F(96n),H[j])].reduce(add,F(0n)));
 const actual=residual.reduce((z,x,i)=>add(z,mul(x,O[i][j])),mul(eps,column));
 if(!eq(actual,target40[j]))throw "full uncompressed calibration mismatch";rows++;
}
console.log(JSON.stringify({direct,rows,aux17:keep.map(k=>h.aux[k]),coH:coH.map(str),column:comb.map(str),eps:str(eps),residual:residual.map(str),max:str(min),terminal:terminal.map(str)},null,2));

