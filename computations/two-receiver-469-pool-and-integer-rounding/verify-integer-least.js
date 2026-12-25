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
 
 const wanted=[191,192,255,256,383,384,447,448];
 const rows=wanted.map(r=>{
   const full=makeCut(r);
   check(target.every((i,k)=>full.a[i]===dual[k][r]),'full original free coordinates by row and dual');
   check(full.a[0]===0n&&full.a[1]===0n&&full.a[303]===omega[r],'actual pool free coordinate');
   const seen=paidTests.filter(([p,y,j])=>{
     const v=(y[r]%p+p)%p;
     check(v===0n||full.a[j]%p!==0n,'wrong actual paid slot');
     check((full.a[j]%p)!==0n ? v!==0n : !v,'paid dual disagrees with literal row');
     return v!==0n;
   }).map(([p,y,j])=>j);
   return [r,full.slot,full.idx,omega[r],seen];
 });
 check(show(rows.map(([r,s,i,d,t])=>[s,i,t]))===show([[1,42,[]],[1,43,[49]],[2,42,[]],[2,43,[97]],[4,42,[]],[4,43,[193]],[5,42,[]],[5,43,[241]]]),'wrong actual physical word or paid mark');
 return JSON.parse(show({selected,co,D,overlapNorm:dot0(omega,omega),C:l.a[301],rows}));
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


const ext=(a,b)=>{let r0=a,r1=b,s0=1n,s1=0n,t0=0n,t1=1n;while(r1){let q=r0/r1;[r0,r1]=[r1,r0-q*r1];[s0,s1]=[s1,s0-q*s1];[t0,t1]=[t1,t0-q*t1];}return r0<0n?[-r0,-s0,-t0]:[r0,s0,t0]};
const md=(x,m)=>(x%m+m)%m;
const floor=(x,m)=>(x-md(x,m))/m;
const nearest=(x,m)=>floor(2n*x+m,2n*m);
const sq=x=>x*x;
function metrics(a,c,g,j) {
 const L=(a*c/7n)<0n?-(a*c/7n):a*c/7n;
 const G=g/7n, J=j/7n, D=G*G+J*J, N=L/7n;
 const [one,k,l]=ext(G,J);
 check(one===1n&&G*k+J*l===1n,'no exact normalized Bézout');
 // For tL use x0=tN(k,l), difference between actual lattice lift and real projection is in span (J,-G).
 const p= -(N*k*J-N*l*G);
 const n0=nearest(p,D);
 const u=N*k+n0*J,v=N*l-n0*G,r=p-n0*D;
 check(2n*(r<0n?-r:r)<D,'unexpected tie');
 check(G*u+J*v===N&&md(u-v,2n)===0n,'wrong actual integer solution/parity');
 const factor=(md(u,2n)===1n)?1n:(floor(D,2n*(r<0n?-r:r))+1n);
 // At factor=1 when u odd the clean nearest is already forbidden. Otherwise transferring one ray produces the first known forbidden clean projection.
 const p1=factor*p,m1=nearest(p1,D),U=factor*N*k+m1*J,V=factor*N*l-m1*G;
 const residue=p1-m1*D;
 check(md(U,2n)===1n&&md(V,2n)===1n&&G*U+J*V===factor*N,'no actual strict witness');
 const parity=md(factor*N*k,2n);
 const m2=parity+2n*nearest(p1-parity*D,2n*D);
 const U2=factor*N*k+m2*J,V2=factor*N*l-m2*G;
 const res2=p1-m2*D;
 check(md(U2,2n)===0n&&md(V2,2n)===0n&&G*U2+J*V2===factor*N,'failed actual correct parity');
 const gap=sq(U2)+sq(V2)-sq(U)-sq(V);
 check(gap>0n&&D*gap===sq(res2)-sq(residue),'wrong off-band real excess');
 check(D*(sq(U)+sq(V))-sq(factor*N)===sq(residue),'wrong real orthogonal cost');
 return {G,J,N,D,L,k,l,u,v,r,factor,U,V,U2,V2,gap,residue,res2};
}

const raw=native.rows;
const Fs=raw.map(x=>BigInt(x[3]));
check([0,2,4,6].every(i=>Fs[i]===Fs[i+1]),'switching original words changes free coefficient');
check([Fs[0],Fs[2],Fs[4],Fs[6]].every(x=>x%2n!==0n&&x%7n===0n),'actual odd pool slopes');
const f=[Fs[0],Fs[2],Fs[4],Fs[6]];
const pairs=[];
for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)pairs.push(g(f[i],f[j]));
check(pairs.join()===['7','49','7','7','175','7'].join(),'exact candidate pool gcds');
const m=metrics(a,c,Fs[0],Fs[6]);
check(m.factor===1n&&m.r!==0n&&m.gap%10000n===3026n,'generator clean odd / dirty strict least');
const base=sq(m.L/a)+sq(m.L/c),clean=sq(m.u)+sq(m.v),dirty=sq(m.U2)+sq(m.V2);
check(m.D*clean>m.N*m.N&&m.D*dirty>m.N*m.N,'one least ordinary graph accidentally real');
check(m.N*m.N*10n**2070n/(m.D*base)===4n,'true real pooled fraction');
check(clean*10n**17n/base===28525465n&&m.gap*10n**17n/base===83332959n,'true arithmetic fractions');
check(m.L%5n!==0n&&m.L/7n%7n!==0n,'exact failure indices at 5 or 7');
for (const p of [2n,3n,5n,7n,11n,23n])for(let h=1;h<=12;h++){
 const r=p**BigInt(h);
 const exact=[1n,2n,7n,14n].map(k=>g(k,r));
 const common=g(m.L,r);
 check(common%g(7n,r)===0n&&common%g(14n,r)===0n,'raw clean and hostile pool preserve old output');
 for(const gPool of [49n,175n]){
   const pairPool=gPool*m.L/g(gPool,m.L);
   check(g(pairPool,r)===g((gPool===49n?7n:25n)*m.L,r),'exact failed pool valuation');
 }
 check(exact[2]=== (p===7n?7n:1n)&& exact[3]===(p===7n?7n:p===2n?2n:1n),'literal parity/paid orders');
}
console.log("Original paired alternatives: e191/e192 carry the same g and f49 only on e192; e447/e448 the same j and f241 only on e448.");
console.log("g="+showhash(String(Fs[0]))+" j="+showhash(String(Fs[6]))+" L="+showhash(String(m.L)));
console.log("Pool gcds (receivers 1,2,4,5): "+pairs.join(",")+". Clean and corresponding dirty (1,5) retain L in all 72 depth checks.");
console.log("Generator least clean amplitudes both odd; dirty both even; both integer minima exceed the real least.");
console.log("clean u,v="+showhash(String(m.u))+","+showhash(String(m.v)));
console.log("dirty u,v="+showhash(String(m.U2))+","+showhash(String(m.V2)));
console.log("strict squared gap="+showhash(String(m.gap))+" ("+String(m.gap).length+" digits, mod 10000 "+(m.gap%10000n)+").");
console.log("Ratios vs CW literal squared lift: real pooled <5e-2070; floor(1e17*clean pooled/CW)=28525465; floor(1e17*gap/CW)=83332959.");
