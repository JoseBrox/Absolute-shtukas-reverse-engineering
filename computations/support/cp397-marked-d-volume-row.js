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


/* G2830 primitive actual d-border and exact cap checks. */
const Zmap={'0213':1,'0321':-1,'1032':1,'1320':-1,'3201':1,'0123/2/0':2,'0123/2/1':1,'0132/2/0':-1,'0132/2/1':-1};
const Z=names.map(t=>f(Zmap[t]??0));
assert.deepEqual(X.map(x=>read(Z,x)),[f(0),f(0),f(0),f(1)]);
assert.deepEqual([read(Z,strict),read(Z,B5),read(Z,y0),read(Z,y3)],[f(0),f(0),f(0),f(1)]);
assert.deepEqual(pin.map(t=>Z[names.indexOf(t)]),Array(4).fill(f(0)));
assert.deepEqual([dot(rawU,Z,w),dot(rawV,Z,w),dot(Z,Z,w)],[f(36),f(5691),f(26)]);
let small=0,free=0;
for(let a=-2;a<=2;a++)for(let b=-2;b<=2;b++)for(let c=-2;c<=2;c++)for(let d=-2;d<=2;d++)if(a*a+b*b+c*c+d*d<=7){
 small++;if(93*a+110*b+111*c+117*d===68){free++;assert.deepEqual([a,b,c,d],[2,1,-1,-1]);}
}
check(free===1&&small===297,'sharp free port energy');
const divisions=new Set([0]);for(const co of [theta[0],theta[1]])for(const a of co)for(const b of co)divisions.add(a-b);
check(!divisions.has(36),'tag contrast lower-bound check');
const sub=(x,y)=>add(x,f(-y[0],y[1])),inv=x=>f(x[1],x[0]),div=(x,y)=>mul(x,inv(y));const det=sub(mul(H[0],H[2]),mul(H[1],H[1]));
const A=div(H[2],det), B=div(f(-H[1][0],H[1][1]),det), C=div(H[0],det);
assert.deepEqual([add(add(A,C),mul(f(2),B)),sub(add(A,C),mul(f(2),B))],[f(54588947755n,7724852003n),f(5997046715n,7724852003n)]);
const P=[[f(1),f(1),f(0),f(1)],[f(0),f(11),f(1),f(0)]], Q0=[[f(1),f(-1),f(0),f(1)],[f(0),f(-3),f(1),f(0)]];
assert.deepEqual(P.map((x,i)=>x.map((y,j)=>mul(mul(y,[f(1),f(3,11)][i]),[f(1),f(-1),f(11,3),f(1)][j]))),Q0);
let caps=0,shifts=0;
for(const p of [2n,3n,7n,11n,19n,23n])for(const sign of [-1n,1n]){
 const s=4n+7n*sign,e=Number(s%p===0n);
 for(let h=1;h<=3;h++){
  const M=p**BigInt(h);let kernel=0n;
  // v=0 forces k=-sign*c. The second row then equals s*c.
  for(let c=0n;c<M;c++)if((s*c)%M===0n)kernel++;
  check(kernel===p**BigInt(e),'literal joint kernel');
  for(let a=-3;a<=3;a++)for(let b=-3;b<=3;b++){
   const direct=-Math.min(e-a-b,h-a,h-b),formula=Math.max(a,b)+Math.max(Math.min(a,b)-e,-h);
   check(direct===formula,'unequal depth formula from actual minors');shifts++;
  }caps++;
 }
}
console.log('primitive Z: actual square 26, crosses 36/5691, unique free minimizer in',small,'small port controls');
console.log(caps,'exact named cap checks;',shifts,'unequal labelled shift checks');
