'use strict';
const canon=x=>JSON.stringify(x,(_,v)=>typeof v==='bigint'?String(v):v);
const assert={deepEqual(a,b){if(canon(a)!==canon(b))throw Error('literal reference mismatch');}};
function check(ok,msg){if(!ok)throw Error(msg);}
const gcd=(a,b)=>b?gcd(b,a%b):(a<0n?-a:a);
function f(a,b=1n){a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b;}const g=gcd(a,b);return[a/g,b/g];}
const add=(x,y)=>f(x[0]*y[1]+y[0]*x[1],x[1]*y[1]), mul=(x,y)=>f(x[0]*y[0],x[1]*y[1]);
const dot=(x,y,w)=>x.reduce((s,v,j)=>add(s,mul(f(w[j]),mul(v,y[j]))),f(0));
const lin=(x,k,y,c)=>x.map((v,j)=>add(mul(f(k),v),mul(f(c),y[j])));
const mod=(a,p)=>(a%p+p)%p;
const perms=a=>a.length?a.flatMap((v,j)=>perms(a.filter((_,k)=>k!==j)).map(t=>v+t)):[''];
const tags=perms(['0','1','2','3']);
const sites=[0,1,2,3],wi=[4,4,4,3],pin=['0123','1023','2013','3012'];
const z=['0123/2/0','0123/2/1','0132/2/0','0132/2/1'];
const theta=[[184,-184,204,-204,0],[220,-220,220,-220,0],[0,0,0,0,0],[9,-9,0,0,0]];
const extra=['0213/2/0','0213/2/1','0231/2/0','0231/2/1','0312/2/0','0312/2/1','0321/2/0','0321/2/1','1023/3/0'];
const names=[...tags,...z,...extra], w=names.map((a,j)=>j<24?wi[+a[0]]:1),rr=[93,110,111,117];
const read=(x,p)=>dot(x,p,Array(x.length).fill(1));
const X=sites.map(i=>names.map((n,j)=>f(+(j<24&&+n[0]===i))));
const y0=lin(X[0],2,X[1],1),y3=lin(X[0],1,X[3],1),g=lin(y0,1,y3,4);
const B5=names.map((_,j)=>add(f(j>=24&&j<28?rr[j-24]:0),mul(f(-17),g[j])));
const ellRow=[-153,-18,21,-36],ind=[0,0,0,0];
const strict=names.map((n,j)=>j>=24?f(0):f(ellRow[+n[0]]+(pin.includes(n)?0:theta[+n[0]][ind[+n[0]]++])));
function least(k,c){
  const A=[k,c-2*k,-2*c+4*k,4*c-8*k],ell=255*k-204*c,g=17*c-28*k,ii=[0,0,0,0];
  return names.map((n,j)=>{if(j>=28)return f(0);if(j>=24)return f(17*g*rr[j-24],46759);
   if(pin.includes(n))return f(0);const i=+n[0];return add(f(A[i],5),f(-ell*theta[i][ii[i]++],86190*wi[i]));});
}
const U=Object.fromEntries([['0231',1],['1320',-2],['2103',4],['3102',51],['3120',-59],[z[0],28],[z[1],-28]]);
const V=Object.fromEntries([['1320',1],['2031',-2],['3021',-29172],['3210',29176],['0132',1428],['0321',-1428],[z[0],-17],[z[1],17]]);
const rawU=names.map(t=>f(U[t]||0)),rawV=names.map(t=>f(V[t]||0)),l0=least(1,0),l1=least(0,1);
for(const [x,a,k,c] of [[l0,[1,-2,4,-8],1,0],[l1,[0,1,-2,4],0,1],[rawU,[1,-2,4,-8],1,0],[rawV,[0,1,-2,4],0,1]]){
 assert.deepEqual(X.map(r=>read(x,r)),a.map(v=>f(v)));
 assert.deepEqual(pin.map(t=>x[names.indexOf(t)]),Array(4).fill(f(0)));
 assert.deepEqual([read(x,B5),read(x,strict),read(x,y0),read(x,y3)],[f(0),f(0),f(c),f(4*c-7*k)]);
}
const H=[dot(l0,l0,w),dot(l0,l1,w),dot(l1,l1,w)];
assert.deepEqual(H,[f(4804584757n,79022710n),f(-1214797526n,39511355n),f(125401469n,7902271n)]);
assert.deepEqual([dot(rawU,rawU,w),dot(rawU,rawV,w),dot(rawV,rawV,w)],[f(19898),f(-960),f(5123047750n)]);

const sub=(x,y)=>add(x,f(-y[0],y[1])),inv=x=>f(x[1],x[0]),div=(x,y)=>mul(x,inv(y));const det=sub(mul(H[0],H[2]),mul(H[1],H[1]));
const R=names.map((n,j)=>[div(sub(mul(l0[j],H[2]),mul(l1[j],H[1])),det),div(sub(mul(l1[j],H[0]),mul(l0[j],H[1])),det)]);
const ps=[2n,7n,11n,19n,23n],vp=(x,p)=>{if(x===0n)return 1000;let k=0;while(x%p===0n){x/=p;k++;}return k;},vpf=(x,p)=>x[0]?vp(x[0],p)-vp(x[1],p):1000;
const fmt=x=>x.join('/');
console.log('det='+fmt(det));
for(const p of ps){
 const s1=Math.min(...R.flat().map(x=>vpf(x,p)));let v2=1000;
 for(let i=0;i<R.length;i++)for(let j=i+1;j<R.length;j++)v2=Math.min(v2,vpf(sub(mul(R[i][0],R[j][1]),mul(R[i][1],R[j][0])),p));
 const need=[-s1,-(v2-s1)].map(k=>Math.max(0,k));
 const min=p**BigInt(need[0]),keys=[];
 for(let i=0;i<R.length;i++){let nz=R[i].map(x=>mul(x,f(min)));
 let row=nz.map(x=>{let a=mod(x[0],p),b=mod(x[1],p);for(let t=0n;t<p;t++)if((t*b)%p===a)return t;throw Error('pole');});
 if(row.some(Boolean))keys.push([names[i],row.join(',')]);}
 check(need.join()===(p===11n?'1,0':'0,0'),'tested local pole exponents');
 if(p===11n)check(keys[0][0]==='0132'&&keys[0][1]==='1,1'&&keys.every(x=>x[1].split(',')[0]===x[1].split(',')[1]),'literal 11 diagonal loss');
 console.log('p='+p,'depth shifts='+need);
}


const den=R.flat().reduce((d,x)=>d*x[1]/gcd(d,x[1]),1n),A=R.map(r=>r.map(x=>den/x[1]*x[0]));
let g1=0n,g12=0n;
for(let i=0;i<A.length;i++){for(const x of A[i])g1=gcd(g1,x);for(let j=i+1;j<A.length;j++)g12=gcd(g12,A[i][0]*A[j][1]-A[i][1]*A[j][0]);}
let d=den,out=[];for(let p=2n;p*p<=d;p++){let k=0;while(d%p===0n){d/=p;k++;}if(k)out.push([String(p),k]);}if(d>1n)out.push([String(d),1]);console.log('den',String(den),'A invariants',String(g1),String(g12/g1),'factors',JSON.stringify(out));
check(den===7724852003n&&g1===1n&&g12===den&&out.map(x=>x[0]).join()==='11,17,29,43,157,211'&&out.every(x=>x[1]===1),'global exact index and factorization');

function invmod(a,M){let [x,y,t,u]=[0n,1n,M,mod(a,M)];while(u){let q=t/u;[t,u]=[u,t-q*u];[x,y]=[y,x-q*y];}if(t!==1n)throw Error('nonunit');return mod(x,M);}
const row=A[names.indexOf('0132')],rrr=mod(-row[0]*invmod(row[1],den),den);
check(rrr===1147717702n&&row.join()==='1723310876,3391833908'&&A.every(([a,b])=>(a+b*rrr)%den===0n),'literal single global row');

const Hinv=[div(H[2],det), div(f(-H[1][0],H[1][1]),det), div(H[0],det)];
function gram(a,b){return add(add(mul(f(a[0]*b[0]),Hinv[0]),mul(f(a[0]*b[1]+a[1]*b[0]),Hinv[1])),mul(f(a[1]*b[1]),Hinv[2]));}
function less(a,b){return a[0]*b[1]<b[0]*a[1];}
let u=[1n,rrr>den/2n?rrr-den:rrr],v=[0n,den];
function round(r){return (r[0]<0n?-1n:1n)*(2n*(r[0]<0n?-r[0]:r[0])+r[1])/(2n*r[1]);}
for(let j=0;j<100;j++){if(less(gram(v,v),gram(u,u)))[u,v]=[v,u];const m=round(div(gram(u,v),gram(u,u)));if(!m)break;v=v.map((x,i)=>x-m*u[i]);}
console.log('gauss', u.join(','),v.join(','),[gram(u,u),gram(u,v),gram(v,v)].map(x=>x.join('/')).join(','));

check(u.join()==='147690,-93449'&&v.join()==='-291907,132396'&&u[0]*v[1]-u[1]*v[0]===-den,'reduced full integral basis');
assert.deepEqual([gram(u,u),gram(u,v),gram(v,v)],[f(1453771195n),f(178872980n),f(2121509390n)]);
check(2n*gram(u,v)[0]<=gram(u,u)[0]&&gram(u,u)[0]<=gram(v,v)[0],'exact Gauss reduced conditions');
for(const phi of [u,v,[1n,rrr],[0n,den]]){
 const z=R.map(([a,b])=>add(mul(a,f(phi[0])),mul(b,f(phi[1]))));
 check(z.every(x=>x[1]===1n),'actual physical integral anchor');
 assert.deepEqual([dot(z,rawU,w),dot(z,rawV,w)],phi.map(x=>f(x)));
}
check(gcd(den,rrr)===17n&&gcd(den,4n+7n*rrr)===1n,'named pure and mixed scalar minima');

const N0=79022710n, held11=l0.map((v,j)=>mul(f(N0),add(v,l1[j])));
check(held11.every(x=>x[1]===1n)&&N0%11n===8n,'whole held radical witness');
assert.deepEqual([dot(held11,rawU,w),dot(held11,rawV,w)],[f(2374989705n),f(-1175580362n)]);
check([dot(held11,rawU,w),dot(held11,rawV,w)].every(x=>x[0]%11n===0n),'literal radix loss for every held anchor');
const K=names.map((n,j)=>f(+(j<24&&n[0]==='0')));
const C=names.map((n,j)=>add(mul(f(2),K[j]),f(+(j<24&&n[0]==='1'))));
const ix0=[0,0,0,0];
const T=names.map((n,j)=>j>=24||pin.includes(n)?f(0):f(theta[+n[0]][ix0[+n[0]]++],w[j]));
const W=names.map((n,j)=>f(j>=24&&j<28?rr[j-24]:0));
const aK=T.map((x,j)=>add(x,sub(mul(f(64),K[j]),mul(f(51),C[j]))));
const aC=W.map((x,j)=>add(x,sub(mul(f(119),K[j]),mul(f(72),C[j]))));
check([K,C,T,W,aK,aC].every(v=>v.every(a=>a[1]===1n)),'ambient whole integer probes');
for(const [v,a,b] of [[K,4,0],[C,0,4],[T,-255,204],[W,-476,289],[aK,1,0],[aC,0,1]])
 assert.deepEqual([dot(v,rawU,w),dot(v,rawV,w)],[f(a),f(b)]);
const bc=R.map(([a,b],j)=>add(sub(mul(f(765),a),mul(f(611),b)),mul(f(3),T[j])));
check(bc.every(x=>ps.every(p=>x[1]%p!==0n)),'single strict-release semilocal probe');
assert.deepEqual([dot(bc,rawU,w),dot(bc,rawV,w)],[f(0),f(1)]);
assert.deepEqual([read(bc,strict),read(bc,B5)],[f(3*86190),f(0)]);
assert.deepEqual(pin.map(t=>bc[names.indexOf(t)]),Array(4).fill(f(0)));
const agg=X.map(x=>read(bc,x));assert.deepEqual(agg.slice(2),[mul(f(-2),agg[1]),mul(f(4),agg[1])]);
check(17n*(17n-28n)%11n===0n&&46759n%11n!==0n,'expanded-only release cannot break the held 11 radical');
console.log('all-held 11-radical, two integer ambient reads, and strict-only release checked');

const a0=[0,1,-2,4];const witness=names.map((n,j)=>{
 if(j<24){if(pin.includes(n))return f(0);
 let a=f(a0[Number(n[0])],5);if(n==='0231')a=add(a,f(204,20));if(n==='0132')a=sub(a,f(204,20));return a;}
 return n==='0123/2/0'?f(289,93):f(0);
});
assert.deepEqual(X.map(x=>read(witness,x)),a0.map(x=>f(x)));
assert.deepEqual([read(witness,strict),read(witness,B5)],[f(0),f(0)]);
check(witness.every(x=>x[1]%17n!==0n)&&204n%17n===0n&&289n%17n===0n,'literal p17 held witness');
check((-136n)%17n===0n&&68n%17n===0n,'mean term vanishes against all pinned A=0 at 17');
console.log('17 obstruction for pinned A=0 even after both fifths are released checked');

const ell=[255n,-204n];
const normal=R.map(([a,b],j)=>add(T[j],add(mul(a,f(ell[0])),mul(b,f(ell[1])))));
const energy=dot(normal,normal,w);
assert.deepEqual(energy,f(30719459874480n,454403059n));
assert.deepEqual([dot(normal,rawU,w),dot(normal,rawV,w)],[f(0),f(0)]);
const Pobs=ps.reduce((a,b)=>a*b,1n);
for(const k of [0n,1n,5n,13n]){
 const lam=f(3n,1n+k*Pobs);
 const a=R.map(([x,y],j)=>add(x,mul(lam,normal[j]))),b=R.map(([x,y],j)=>add(y,mul(lam,normal[j])));
 check([...a,...b].every(x=>ps.every(p=>x[1]%p!==0n)),'semilocal exact norm repair');
 const e=mul(mul(lam,lam),energy);
 assert.deepEqual([dot(a,a,w),dot(a,b,w),dot(b,b,w)],Hinv.map(x=>add(x,e)));
}
const kp=K.map((a,j)=>pin.includes(names[j])?f(0):a),cp=C.map((a,j)=>pin.includes(names[j])?f(0):a);
const ag0=T.map((a,j)=>add(a,sub(mul(f(64),kp[j]),mul(f(51),cp[j]))));
const ag1=W.map((a,j)=>add(a,sub(mul(f(119),kp[j]),mul(f(72),cp[j]))));
assert.deepEqual([dot(ag0,ag0,w),dot(ag0,ag1,w),dot(ag1,ag1,w)],[f(167090),f(92440),f(162939)]);
console.log('strict-only dual Gram infimum and pinned global ambient Gram exact');
