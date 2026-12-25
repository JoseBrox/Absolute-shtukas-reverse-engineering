#!/usr/bin/env node
'use strict';
const fs=require('node:fs'),path=require('node:path'),cp=require('node:child_process'),crypto=require('node:crypto');
const root=process.argv[2];if(!root)throw Error('pass pinned checkout path');
const dir=path.join(root,'research/foundations-rebuild'),nativeRev='c0f393b98f966e9a48aa042d21852684ad008264';
const filenames=['check-or3-nonconstant-source-cut46.js','check-or3-source-column-chain45.js','rebuild-or3-repair-robustness42.js','rebuild-or3-routing41.js'];
const declared=['003dfc5a691448a9cb62f7bf65e59f77324bc58f3091a7086c8ec5fb7e656706','16e98a7fb71fc767f8671518f37f790e3073266e1f40648d1fc12a4526b8f9dc','7151c72dc69bcd5285f93a6a778127ef4875258d59717cb2e3b4292d1a33e0a0','ab86b02bf63e59b6a7cb62325d9c9a31393d2c680ece90869d16759de0a1fa1d'];
const hash=x=>crypto.createHash('sha256').update(x).digest('hex');
const ok=(x,m)=>{if(!x)throw Error(m);};
const files=filenames.map(f=>path.join(dir,f));
ok(files.every((f,i)=>hash(fs.readFileSync(f))===declared[i]),'wrong pinned replay');
let source=fs.readFileSync(files[0],'utf8');
const anchor='const cut46={primary:';
ok(source.split(anchor).length===2,'wrong literal CUT46 hook');
function collect(){
  const target=[0,1,302,303,...[1,2,3,4,5].flatMap(j=>[48*j,48*j+1])];
  check(n===469&&weights[49]===2n&&weights[241]===2n&&weights[302]===7n,'literal paid scales');
  const dual=target.map(i=>{
    const found=deq.find(([p,y,A])=>A[i]!==0n);
    check(found&&found[2].every((v,j)=>j===i? v!==0n:!v),'named exact dual');
    const sign=found[2][i]/weights[i];
    check(sign*sign===1n,'orientation');
    const y=found[1].map(x=>sign*x);
    check(frame.every((f,j)=>dot0(f,y)===BigInt(i===j)),'physical dual unit');
    return y;
  });
  const selected=[112,128,132,319,191,192,447,448,255];
  const co=selected.map(r=>dual.map(y=>y[r]));
  const sourceRows=selected.map(makeCut);
  check(sourceRows.every((row,i)=>target.every((j,k)=>row.a[j]===co[i][k])),'native full row expansions vs duals');
  check(sourceRows.every(row=>row.supp.every(([i])=>target.includes(i)||weights[i]===1n)),'omitted nonunit paid axis');
  const a=co[1][3],c=co[3][3],b=co[4][3],g=co[6][3],b2=co[8][3];
  const free=co.map(row=>[row[0],row[1],row[3]]);
  check(show(free)===show([[-1n,-1n,0n],[0n,-1n,a],[-1n,0n,0n],[0n,0n,c],[0n,0n,b],[0n,0n,b],[0n,0n,g],[0n,0n,g],[0n,0n,b2]]),'literal free outputs');
  check(co.every(row=>row[2]%7n===0n),'original paid signed spectator');
  const odd=co.map(row=>target.slice(4).filter((_,j)=>row[j+4]%2n!==0n));
  check(show(odd)===show([[],[],[],[],[],[49],[],[241],[]]),'actual independent named spectator residues');
  const d=[dual[0],dual[1],dual[3]],D=d.map(x=>d.map(y=>dot0(x,y)));
  const omega=d[2].map((x,i)=>x+a*(d[1][i]-d[0][i]));
  return JSON.parse(show({selected,free,odd,D,delta:dot0(omega,omega),words:sourceRows.slice(2).map(row=>[row.slot,row.idx])}));
}
const esc=s=>JSON.stringify(s).slice(1,-1);
source=source.replace(anchor,()=>esc(esc('const dhPoolingNativeReceipt=('+collect.toString()+')();'))+'const cut46={dhPoolingNativeReceipt,primary:');
const req=m=>m==='node:fs'?{...fs,readFileSync:(p,...a)=>String(p).includes('@native@')?cp.execFileSync('git',['-C',root,'show',nativeRev+':research/intrinsic-comparison/'+path.basename(p)],{maxBuffer:24e6}):fs.readFileSync(p,...a)}:require(m);
const logs=[];
new Function('require','process','console',source.slice(source.indexOf('\n')+1))(req,{argv:[null,null,...files.slice(1),'/@native@']},{log:x=>logs.push(x)});
ok(logs.length===1,'wrong native receipt');
const original=JSON.parse(logs[0]).cut46.dhPoolingNativeReceipt;
const [a,c,b,g,b2]=[1,3,4,6,8].map(i=>BigInt(original.free[i][2]));
const abs=x=>x<0n?-x:x;
const gcd=(x,y)=>{while(y)[x,y]=[y,x%y];return abs(x);};
const mod=(x,m)=>(x%m+m)%m;
const lcm=(...xs)=>xs.reduce((u,v)=>abs(u*v)/gcd(u,v),1n);
function egcd(x,y){
  let r0=x,r1=y,s0=1n,s1=0n,t0=0n,t1=1n;
  while(r1){let q=r0/r1;[r0,r1]=[r1,r0-q*r1];[s0,s1]=[s1,s0-q*s1];[t0,t1]=[t1,t0-q*t1];}
  return r0<0n?[-r0,-s0,-t0]:[r0,s0,t0];
}
const w=BigInt(original.D[2][2]);
ok(JSON.stringify(original.D)===JSON.stringify([['6','1','0'],['1','4',String(-a)],['0',String(-a),String(w)]])
   &&BigInt(original.delta)===w+6n*a*a&&w>a*a,'wrong counted target quotient');
ok([a,c,b,g,b2].map(x=>hash(String(x))).join(' ')===['6749094ec0dc21d152c7cdaf5bd77739ed3fe7e30458af07bc1cdc25868fbd75','c26d8f59723efd067a07fe7a7202e7cf5101a9b830910dd67ddbdc25ab67d6fc','5332400d17e2ba7aa1fbcc87526f73d1d4fb3b52d290b96bd37eb6b87f67ea33','e1d6cef49e98f4e07f794dc1fcfb8ad260e557b374b891e0045765edbe166b44','a5b6426bb1508c9af1b3947fa1cbf64db8ca67e2ef72342558332b2c064d6b94'].join(' '),'literal coefficient pins');
ok(mod(a,32n)===6n&&mod(c,32n)===19n&&mod(b,64n)===15n&&b%343n===0n&&b%2401n!==0n&&mod(g,64n)===33n&&mod(g,343n)===84n,'original local valuations');
ok(gcd(a,c)===7n&&gcd(b,g)===7n&&gcd(b2,g)===175n,'literal success and hostile alternative gcd');
const A=a/7n,C=c/7n,U=b/7n,V=g/7n,old=lcm(a,c),signed=a*c/7n;
ok(gcd(A,C)===1n&&gcd(U,V)===1n&&old%14n===0n&&old%5n!==0n,'original normalized coefficients and old pure line');
ok(lcm(old,gcd(b2,g))===25n*old,'hostile alternative exact relative index');
ok([A*U,A*V,C*U,C*V].reduce((x,y)=>gcd(x,y),0n)===1n,'actual divided equality minors');
let eqCases=0,basisCases=0,gramClean=null;
for(const d1 of [1n,2n]) for(const d5 of [1n,2n]){
  const D=gcd(d1,d5),rho=d1*d5/D,[d,r,t]=egcd(d1*U,d5*V);
  ok(d===D&&d1*U*r+d5*V*t===D,'actual scaled Bezout');
  const x=d1*r*A*C/D,y=d5*t*A*C/D;
  ok(a*C===signed&&c*A===signed&&b*x+g*y===signed&&x%d1===0n&&y%d5===0n,'native old output witness');
  const kx=rho*V,ky=-rho*U;
  ok(b*kx+g*ky===0n&&kx%d1===0n&&ky%d5===0n&&x%2n===y%2n,'actual internal kernel and linked parity');
  const gram=(A*A+C*C+x*x+y*y)*(kx*kx+ky*ky)-(x*kx+y*ky)**2n;
  const ref=rho*rho*((A*A+C*C)*(U*U+V*V)+(A*C)**2n);
  ok(gram===ref,'actual counted graph determinant');
  if(gramClean===null)gramClean=gram;
  else ok(gram===4n*gramClean,'paid internal ordinary index exactly two');
  basisCases++;
  for(const p of [2n,3n,5n,7n,11n,13n,17n,19n,23n,29n])for(let h=1;h<=16;h++){
    const m=p**BigInt(h);
    const pool=gcd(gcd(b*d1,g*d5),m);
    ok(lcm(gcd(a,m),gcd(c,m),pool)===gcd(old,m),'exact full old image');
    const last=m/gcd(7n,m);
    ok([a,c,b,g].every(z=>z*last%m===0n),'zero output of the two actual complement directions');
    if(p===5n)ok(gcd(lcm(old,gcd(b2,g)),m)===gcd(25n,m),'hostile 5 depth behavior');
    eqCases++;
  }
}
function hist(c,m,even){
  const n=Number(m), out=new Array(n).fill(0);
  for(let k=0n;k<m;k++)if(!even||!(k%2n))out[Number(mod(c*k,m))]++;
  return out;
}
let counts=0;
for(const [p,max] of [[2n,7],[3n,4],[5n,3],[7n,3],[11n,2]])for(let h=1;h<=max;h++){
 const m=p**BigInt(h),q=Number(m),ea=hist(a,m,false),hc=hist(c,m,false);
 for(const d1 of [1,2]) for(const d5 of [1,2]){
   const A1=hist(b,m,p===2n&&d1===2),A5=hist(g,m,p===2n&&d5===2),pool=new Array(q).fill(0);
   for(let i=0;i<q;i++)for(let j=0;j<q;j++)pool[(i+j)%q]+=A1[i]*A5[j];
   let G=0,out=0;
   for(let i=0;i<q;i++){
    G+=ea[i]*hc[i]*pool[i];
    if(ea[i]&&hc[i]&&pool[i])out++;
   }
   const late=gcd(7n,m),pi=p===2n&&(d1+d5>2)?2n:1n;
   ok(BigInt(G)===m*m*late*late/pi&&BigInt(out)===m/gcd(old,m),'direct full pooled graph count');
   counts++;
 }
}
ok(JSON.stringify(original.words)==='[[0,47],[3,42],[1,42],[1,43],[5,42],[5,43],[2,42]]','original words and receiver tags');
const recv=id=>id<85?-1:Math.floor((id-85)/64);
const bit=id=>(((id-85)%64)>>5);
const read=(j,n,word)=>{let sum=0,k=0;for(let i=0;i<word.length&&k<n;i+=2)
   if(recv(word[i])===j&&recv(word[i+1])===j){k++;sum+=bit(word[i])===bit(word[i+1])?1:-1;}return sum;};
let suffixes=0;
for(let n=1;n<=12;n++){
  const tail=[0];for(const row of [132,319,191,447])for(let t=0;t<n;t++)tail.push(row,row);
  const length=2*(1+Math.ceil(4*n*469**2/64**2));
  while(tail.length<length-1)tail.push(0);
  ok(read(0,n,[132,...tail])===n&&read(3,n,[319,...tail])===n&&read(1,n,[191,...tail])===n&&read(5,n,[447,...tail])===n,'literal common four-way suffix');
  for(const first of [0,150,185,191,192,405,437,447,448,468]){
    tail[0]=first;
    ok(read(1,n,[191,...tail])===read(1,n,[192,...tail])&&read(5,n,[447,...tail])===read(5,n,[448,...tail]),'same finite own-receiver reads');
  }
  suffixes++;
}
console.log("Rows 112,128,132,319,191,192,447,448,255; 469 physical dual pairings on 14 actual axes.");
console.log("b="+hash(String(b))+" g="+hash(String(g))+" w="+hash(String(w)));
console.log("Actual f49/f241 spectators independent; gcd(191,447 slopes)=7, gcd(255,447 slopes)=175.");
console.log(basisCases+" exact native Bezout/coarea variants; "+eqCases+" prime-depth identities; "+counts+" direct finite pooled graph counts; "+suffixes+" four-way shared suffix tests.");
