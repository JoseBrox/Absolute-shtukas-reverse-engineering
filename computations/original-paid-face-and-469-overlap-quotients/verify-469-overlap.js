#!/usr/bin/env node
'use strict';
// Pass path to the read-only verified project checkout.
const fs=require('node:fs'),path=require('node:path'),cp=require('node:child_process'),crypto=require('node:crypto');
const r=process.argv[2]; if(!r)throw Error('pass pinned project checkout path');
const d=path.join(r,'research/foundations-rebuild'), v='c0f393b98f966e9a48aa042d21852684ad008264';
const script=path.join(d,'check-or3-nonconstant-source-cut46.js');
let s=fs.readFileSync(script,'utf8');
if(crypto.createHash('sha256').update(s).digest('hex')!=='003dfc5a691448a9cb62f7bf65e59f77324bc58f3091a7086c8ec5fb7e656706')throw Error('wrong CUT46');
const hook='const cut46={primary:';
function collect(){
  const target=[0,1,303];
  const dual=target.map(i=>{
    let found=deq.find(([p,y,A])=>A[i]!==0n);
    check(found&&found[2].every((v,j)=>j===i? v!==0n:!v),'named exact dual');
    const sign=found[2][i]/weights[i];
    check(sign*sign===1n,'orientation');
    const y=found[1].map(x=>sign*x);
    check(frame.every((f,j)=>dot0(f,y)===BigInt(i===j)),'dual unit');
    return y;
  });
  const selected = [112,128,132,319];
  const co=selected.map(i=>dual.map(y=>y[i]));
  const D=dual.map(y=>dual.map(z=>dot0(y,z)));
  const a=co[1][2],c=co[3][2];
  const sourceRows=selected.map(makeCut);
  check(sourceRows.every(r=>r.supp.every(([i])=>target.includes(i)||weights[i]===1n||(i===302&&r.a[i]%7n===0n))),'raw spectator not killed');
  check(show(co)===show([[-1n,-1n,0n],[0n,-1n,a],[-1n,0n,0n],[0n,0n,c]]),'physical projection differs');
  const omega=dual[2].map((x,i)=>x+a*(dual[1][i]-dual[0][i]));
  return JSON.parse(show({selected,co,D,overlapNorm:dot0(omega,omega)}));
}
const esc = s => JSON.stringify(s).slice(1,-1);
if(s.split(hook).length!==2)throw Error('bad extraction hook');
s=s.replace(hook,()=>esc(esc('const cw=(' +collect.toString()+')();'))+'const cut46={cw,primary:');
const req=m=>m==='node:fs'?{...fs,readFileSync:(p,...a)=>String(p).includes('@native@')?cp.execFileSync('git',['-C',r,'show',v+':research/intrinsic-comparison/'+path.basename(p)],{maxBuffer:24e6}):fs.readFileSync(p,...a)}:require(m);
const logs=[];
const inputs=['check-or3-source-column-chain45.js','rebuild-or3-repair-robustness42.js','rebuild-or3-routing41.js'].map(x=>path.join(d,x));
new Function('require','process','console',s.slice(s.indexOf('\n')+1))(req,{argv:[null,null,...inputs,'/@native@']},{log:x=>logs.push(x)});
if(logs.length!==1)throw Error('missing receipt');
const native=JSON.parse(logs[0]).cut46.cw;

const showhash=x=>crypto.createHash('sha256').update(String(x)).digest('hex');
const a=BigInt(native.co[1][2]),c=BigInt(native.co[3][2]),w=BigInt(native.D[2][2]);
const g=(x,y)=>{while(y)[x,y]=[y,x%y];return x<0n?-x:x;};
const check=(x,m)=>{if(!x)throw Error(m);};
check(native.D[0][0]==='6'&&native.D[0][1]==='1'&&native.D[1][1]==='4'&&native.D[0][2]==='0'&&BigInt(native.D[1][2])===-a,'actual cotangent Gram');
check(a!==0n&&c!==0n&&w>=a*a+c*c&&g(a,c)===7n&&g(a,49n)===7n&&g(c,49n)===7n,'literal index and norm witnesses');
const A=8n*w-a*a,B=6n*w+11n*a*a,C=5n*(w-a*a),delta=w+6n*a*a,det=23n*w-6n*a*a;
check(BigInt(native.overlapNorm)===delta&&C>0n&&A*B-C*C===delta*det,'nonzero original cross Gram and quotient coarea');
check(48n*(A*B-C*C)>23n*A*B,'universal strict rational bridge bound');
const ordinary=[c/7n,a/7n],common=a*c/7n;
check(g(...ordinary)===1n&&a*ordinary[0]===c*ordinary[1]&&c*ordinary[1]===common,'primitive actual ordinary graph');
function egcd(x,y){
  let r0=x,r1=y,s0=1n,s1=0n,t0=0n,t1=1n;
  while(r1){let q=r0/r1;[r0,r1]=[r1,r0-q*r1];[s0,s1]=[s1,s0-q*s1];[t0,t1]=[t1,t0-q*t1];}
  return r0<0n?[-r0,-s0,-t0]:[r0,s0,t0];
}
const [one,x,y]=egcd(a/7n,-c/7n);
check(one===1n&&a*x-c*y===7n&&(ordinary[0]*y-ordinary[1]*x)===-1n,'Bezout complement');
let count=0;
for(const p of [2n,3n,5n,7n,11n,23n])for(let h=1;h<=12;h++){
  const m=p**BigInt(h),da=g(a,m),dc=g(c,m),fresh=g(7n,m);
  const i=da*dc/g(da,dc);
  check(g(common,m)===i,'meet and ordinary reduced graph have same actual image');
  check((a*x*(m/fresh))%m===0n&&(c*y*(m/fresh))%m===0n,'fresh extra coordinate does not affect output');
  check(fresh===(p===7n?7n:1n),'fresh witness excess order');
  count++;
}
console.log("Rows 112,128,132,319; full 469 dual checks on axes 0,1,303.");
console.log(["a","c","w"].map((k,i)=>k+"="+showhash([a,c,w][i])).join(" "));
console.log("Cotangent Gram [[6,1,0],[1,4,-a],[0,-a,w]]; cross numerator 5(w-a²)>0; ||z||²=1/(w+6a²).");
console.log(count+" actual intersected image/fresh witness checks; unchanged named torsion spectators.");

