'use strict';
const assert=require('node:assert/strict');
const M=4n*7n**4n*11n**4n*19n**4n*23n**4n,w0=M-1n,w1=2n*(2n*M+1n);
const old=[19898n,-960n,5123047750n];
const oldWeighted=w0*old[0]+w1*old[2];
assert.equal(oldWeighted%49n,35n);assert.equal(oldWeighted%11n,4n);assert.equal(oldWeighted%19n,18n);
const cal0=[-10n,1n,0n,9n,3n,1n],cal1=[2n,0n,1n,0n,0n,0n];
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0n);
const F0=old[0]+dot(cal0,cal0),F1=old[2]+dot(cal1,cal1);
assert.deepEqual([F0,old[1]+dot(cal0,cal1),F1],[20090n,-980n,5123047755n]);
assert.equal(F0%49n,0n);assert.equal(F1%49n,0n);
assert.equal((F1-F0/2n)%2n,0n);
assert(98n*w0<49n*w1);
const t=(w0*F0+w1*F1)/2n;
assert.equal(t%98n,0n);
const G0=Number(t)/Number(w0),G1=Number(t)/Number(w1);
assert(Math.min(G0,G1)>2e9);
const H=[4804584757/79022710,-1214797526/39511355,125401469/7902271];
const sig=[[1/5-51**2/86190,-153/86190],[-153/86190,4/15-9/86190]];
const r=[[1-83/1690,-102/845],[8/5+765/86190,-29172-4/5-612/86190]];
const determinant=sig[0][0]*sig[1][1]-sig[0][1]**2;
const inverse=[[sig[1][1]/determinant,-sig[0][1]/determinant],[-sig[1][0]/determinant,sig[0][0]/determinant]];
const tar=[[0,0],[0,1],[1,1]];
const d=(a,b)=>a.reduce((s,x,j)=>s+x*b[j],0);
const cov=(W,R)=>tar.map(([i,j],k)=>H[k]+R.reduce((s,row,l)=>s+row[i]*d(W[l],R.map(z=>z[j])),0));
const GtagA=cov([[1/sig[0][0]]],[r[0]]),GtagC=cov([[1/sig[1][1]]],[r[1]]),Gboth=cov(inverse,r);
assert(GtagA[0]+GtagA[2]<100);
assert(GtagC[2]>G1&&Gboth[2]>G1);
const gcd=(a,b)=>b?gcd(b,a%b):(a<0n?-a:a);
function q(a,b=1n){a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b;}const g=gcd(a,b);return[a/g,b/g];}
const add=(a,b)=>q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
const mul=(a,b)=>q(a[0]*b[0],a[1]*b[1]);
const Hq=[q(4804584757n,79022710n),q(-1214797526n,39511355n),q(125401469n,7902271n)];
const Dq=[[q(1607,1690),q(-102,845)],[q(2719,1690),q(-24651022,845)]];
const iq=[[q(114875,19507),q(765,19507)],[q(765,19507),q(73185,19507)]];
const aug=tar.map(([i,j],k)=>Dq.reduce((s,row,l)=>Dq.reduce((s2,c,m)=>add(s2,mul(mul(row[i],iq[l][m]),c[j])),s),Hq[k]));
assert.deepEqual(aug,[q(346407917928n,4560639065n),q(-808183272064052n,4560639065n),q(14561756902692014803n,4560639065n)]);
const tag=tar.map(([i,j],k)=>add(Hq[k],mul(mul(Dq[0][i],q(1690,287)),Dq[0][j])));
assert.deepEqual(tag,[q(887377845n,13419833n),q(-2108351152n,67099165n),q(1070556623n,67099165n)]);
for(let k=0;k<7;k++)for(let c=0;c<7;c++)assert.equal((6*k+2*c)%7===0,(c-4*k)%7===0);
const strictDual=add(add(q(86190),q(-51*51*5)),q(-9*15,4));
assert.deepEqual(strictDual,q(292605,4));
for(const p of [2n,7n,11n])assert.notEqual(strictDual[0]%p,0n);
for(let k=0;k<=7;k++)for(let c=0;c<=7;c++){
 const rhs=255*k-204*c+204*k-9*29172*c-9*(-2*k+7294*c);
 assert.equal(rhs,477*k-328398*c);
}
const theta0={ '0231':204,'0312':-204,'0321':0 },theta3={ '3021':9,'3102':-9,'3210':0 };
for(const block of [theta0,theta3]){
 const x=Object.values(block);
 assert.equal(x[0]+x[1]-2*x[2],0);
}
console.log(JSON.stringify({oldWeighted:String(oldWeighted),residues:[35,4,18],newF:[String(F0),String(F1)],t:String(t),G0,G1,GtagA,GtagC,Gboth}));
