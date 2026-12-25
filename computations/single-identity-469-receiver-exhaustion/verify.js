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
  const selected = [112,128,132,319,127];
  const co=selected.map(i=>dual.map(y=>y[i]));
  const D=dual.map(y=>dual.map(z=>dot0(y,z)));
  const a=co[1][2],c=co[3][2];
  const sourceRows=selected.map(makeCut);
  check(sourceRows.every(r=>r.supp.every(([i])=>target.includes(i)||weights[i]===1n||(i===302&&r.a[i]%7n===0n))),'raw spectator not killed');
  check(show(co)===show([[-1n,-1n,0n],[0n,-1n,a],[-1n,0n,0n],[0n,0n,c],[0n,0n,a]]),'physical projection differs');
  const [b,l,e,h,t]=sourceRows;
  check(t.slot===0&&t.idx===42&&e.slot===0&&e.idx===47&&h.slot===3&&h.idx===42,'bad literal receiver or word');
  check(l.a[301]===t.a[301]&&l.a[301]%2n===1n&&weights[301]===1n,'distinct original C or no unit payment');
  check(l.a[302]===t.a[302]&&l.a[302]%7n===0n&&l.a[303]===t.a[303],'changed signed tail');
  check(t.a[0]===0n&&t.a[1]===0n&&l.a[1]===-1n,'raw near bridge relation');
  const omega=dual[2].map((x,i)=>x+a*(dual[1][i]-dual[0][i]));
  check(selected.map(i=>omega[i]).every((v,j)=>v===[0n,0n,a,c,a][j]),'original common evaluation');
  const paidTests=deq.map(([p,y,A])=>{
  const j=A.findIndex(x=>x!==0n);
  check(j>=0&&weights[j]===p&&A.every((x,k)=>k===j?x===p||x===-p:x===0n),'actual paid primitive detector');
  check(frame.every((f,k)=>dot0(f,y)===(k===j?A[j]/p:0n)),'full raw detector dual pairings');
  return [p,y,j];
 }).filter(([, ,j])=>!target.includes(j));
 check(paidTests.length===11&&paidTests.filter(([p])=>p===2n).length===10&&paidTests.filter(([p])=>p===7n).length===1,'wrong paid torsion axes');
 const scan = [1,2,4,5].flatMap(slot => Array.from({length:64},(_,i)=>{
 const coord=85+64*slot+i;
 const tor=(paidTests.some(([p,y])=>p===2n&&y[coord]%2n)?2n:1n)*(paidTests.some(([p,y])=>p===7n&&y[coord]%7n)?7n:1n);
 return [slot,i,coord,omega[coord],tor];
 }));
 return JSON.parse(show({selected,co,D,overlapNorm:dot0(omega,omega),C:l.a[301],scan}));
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


let all=0,totalNZ=0,totalOrd=0,total27=0;
const exact27={1:[],2:[255,256,257,258],4:[],5:[447,448,449,450]};
const abs=x=>x<0n?-x:x;
const pair=abs(a*c/7n);
for(const recv of [1,2,4,5]){
 const rows=native.scan.filter(r=>r[0]===recv).map(([s,i,j,d,t])=>[i,j,BigInt(d),BigInt(t)]);
 const nonzero=rows.filter(r=>r[2]!==0n);
 const good=nonzero.filter(([i,j,d,t])=>pair%(d*t)===0n);
 const all27=nonzero.filter(([i,j,d,t])=>g(d*t,4n)<=2n&&g(d*t,49n)<=7n);
 const r27=all27.map(x=>x[1]);
 check(rows.length===64&&nonzero.length===4&&good.length===0&&JSON.stringify(r27)===JSON.stringify(exact27[recv]),'wrong actual independent roster partition');
 const hash=showhash(rows.map(([i,j,d,t])=>[i,j,d,t,pair%((d||1n)*t)].join(',')).join('\n'));
 console.log('receiver '+recv+': '+rows.length+' physical identities; visible '+nonzero.map(r=>r[1]).join(',')+'; exact ordinary preservation none; both 2/7 '+(r27.join(',')||'none')+'; SHA256 '+hash);
 all+=rows.length;totalNZ+=nonzero.length;totalOrd+=good.length;total27+=all27.length;
}
console.log(all+' literal candidates; '+totalNZ+' visible; '+totalOrd+' exact ordinary retentions; '+total27+' all-depth 2/7 retentions.');
