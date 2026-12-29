'use strict';
const assert=require('node:assert/strict');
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
const integr=(x,p)=>x.every(([,d])=>mod(d,p)!==0n);
for(let k=0;k<38;k++)for(let c=0;c<38;c++){
 const L=least(k,c);
 assert.equal(integr(L,2n),k%2===0);
 assert.equal(integr(L,19n),mod(BigInt(17*c-28*k),19n)===0n);
 assert.equal(integr(L,7n)&&integr(L,11n),true);
}
const plus=least(38,76),minus=least(38,-76);
for(const p of [2n,7n,19n])assert.equal(integr(plus,p)&&integr(minus,p),true);
assert.deepEqual(dot(plus,plus,w),f(3886005742n,2079545n));
assert.deepEqual(dot(minus,minus,w),f(878677990n,2461n));
const M=4n*7n**4n*11n**4n*19n**4n*23n**4n,w0=M-1n,w1=2n*(2n*M+1n);
assert.equal(gcd(w0,w1),3n);
const optA=w1/3n,optC=w0/3n;
const ca=[1n,2614831380n,43073n,167n,483n], cc=[960n,1307415688n,23865n,51n,209n];
const sq=a=>a.reduce((s,x)=>s+x*x,0n);
assert.equal(19898n+sq(ca),optA);assert.equal(5123047750n+sq(cc),optC);assert.equal(-960n+ca[0]*cc[0],0n);
const disc=(w0*4804584757n-w1*1254014690n)**2n+4n*w0*w1*2429595052n**2n;
assert.equal(mod(disc,47n),41n);assert.equal(Array.from({length:47},(_,j)=>j*j%47).includes(41),false);
const print=JSON.stringify({H:H.map(x=>x.map(String).join('/')),integerBalancedDiagonals:[optA,optC].map(String),leastPoleChecks:38*38,discMod47:41});
console.log(print);
