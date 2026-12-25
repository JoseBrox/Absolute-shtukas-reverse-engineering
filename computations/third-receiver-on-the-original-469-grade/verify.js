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
  check(n===469&&weights[241]===2n&&weights[302]===7n,'literal paid scales');
  const dual=target.map(i=>{
    const found=deq.find(([p,y,A])=>A[i]!==0n);
    check(found&&found[2].every((v,j)=>j===i? v!==0n:!v),'named exact dual');
    const sign=found[2][i]/weights[i];
    check(sign*sign===1n,'orientation');
    const y=found[1].map(x=>sign*x);
    check(frame.every((f,j)=>dot0(f,y)===BigInt(i===j)),'physical dual unit');
    return y;
  });
  const selected=[112,128,132,319,447,448];
  const co=selected.map(r=>dual.map(y=>y[r]));
  const sourceRows=selected.map(makeCut);
  check(sourceRows.every((row,i)=>target.every((j,k)=>row.a[j]===co[i][k])),'native full row expansions vs duals');
  check(sourceRows.every(row=>row.supp.every(([i])=>target.includes(i)||weights[i]===1n)),'omitted nonunit paid axis');
  const a=co[1][3],c=co[3][3],g=co[4][3];
  const free=co.map(row=>[row[0],row[1],row[3]]);
  check(show(free)===show([[-1n,-1n,0n],[0n,-1n,a],[-1n,0n,0n],[0n,0n,c],[0n,0n,g],[0n,0n,g]]),'literal free outputs');
  check(co.every(row=>row[2]%7n===0n),'original paid signed spectator');
  const odd=co.map(row=>target.slice(4).filter((_,j)=>row[j+4]%2n!==0n));
  check(show(odd)===show([[],[],[],[],[],[241]]),'actual named dyadic spectator modulo payment');
  const d=[dual[0],dual[1],dual[3]],D=d.map(x=>d.map(y=>dot0(x,y)));
  const omega=d[2].map((x,i)=>x+a*(d[1][i]-d[0][i]));
  return JSON.parse(show({selected,free,odd,D,delta:dot0(omega,omega),words:sourceRows.slice(2).map(row=>[row.slot,row.idx])}));
}
const esc=s=>JSON.stringify(s).slice(1,-1);
source=source.replace(anchor,()=>esc(esc('const dfReceiver5Receipt=('+collect.toString()+')();'))+'const cut46={dfReceiver5Receipt,primary:');
const req=m=>m==='node:fs'?{...fs,readFileSync:(p,...a)=>String(p).includes('@native@')?cp.execFileSync('git',['-C',root,'show',nativeRev+':research/intrinsic-comparison/'+path.basename(p)],{maxBuffer:24e6}):fs.readFileSync(p,...a)}:require(m);
const logs=[];
new Function('require','process','console',source.slice(source.indexOf('\n')+1))(req,{argv:[null,null,...files.slice(1),'/@native@']},{log:x=>logs.push(x)});
ok(logs.length===1,'wrong native receipt');
const original=JSON.parse(logs[0]).cut46.dfReceiver5Receipt;
const [a,c,g]=original.free.slice(2,5).map((row,i)=>BigInt(i===0?original.free[1][2]:row[2]));
const abs=x=>x<0n?-x:x;
const gcd=(x,y)=>{while(y)[x,y]=[y,x%y];return abs(x);};
const mod=(x,m)=>(x%m+m)%m;
const lcm=(...xs)=>xs.reduce((u,v)=>abs(u*v)/gcd(u,v),1n);
const w=BigInt(original.D[2][2]);
ok(JSON.stringify(original.D)===JSON.stringify([['6','1','0'],['1','4',String(-a)],['0',String(-a),String(w)]])
   &&BigInt(original.delta)===w+6n*a*a&&w>a*a,'wrong counted cotangent block');
ok([a,c,g].map(x=>hash(String(x))).join(' ')===['6749094ec0dc21d152c7cdaf5bd77739ed3fe7e30458af07bc1cdc25868fbd75','c26d8f59723efd067a07fe7a7202e7cf5101a9b830910dd67ddbdc25ab67d6fc','e1d6cef49e98f4e07f794dc1fcfb8ad260e557b374b891e0045765edbe166b44'].join(' '),'literal coefficient pins');
ok(mod(a,32n)===6n&&mod(c,32n)===19n&&mod(g,64n)===33n&&mod(g,343n)===84n,'original local valuations');
ok(abs(g)>7n&&[gcd(a,c),gcd(a,g),gcd(c,g)].every(x=>x===7n),'pairwise gcds');
const two=lcm(a,c),triple=lcm(a,c,g),hk=lcm(c,g);
const A=a/7n,C=c/7n,G=g/7n,k=[C*G,A*G,A*C];
ok(triple===two*abs(G)&&gcd(abs(G),14n)===1n&&hk%2n===1n,'actual ordinary relative output index');
ok(gcd(gcd(k[0],k[1]),k[2])===1n&&a*k[0]===c*k[1]&&c*k[1]===g*k[2],'primitive full marked graph');
ok(gcd(gcd(a*c,a*g),c*g)===49n,'two rank-two Smith divisors');
let depthCases=0;
for(const p of [2n,3n,5n,7n,11n,13n,17n,19n,23n,29n]) for(let h=1;h<=16;h++){
  const m=p**BigInt(h);
  ok(lcm(gcd(a,m),gcd(c,m),gcd(g,m))===gcd(triple,m),'pure line intersection for clean K');
  ok(lcm(gcd(a,m),gcd(c,m),gcd(2n*g,m))===gcd(triple,m),'spectator intersection with E');
  ok(lcm(gcd(c,m),gcd(2n*g,m))===gcd(2n*hk,m),'genuine uncancelled H,K digit');
  if(p===2n||p===7n)ok(gcd(triple,m)===p&&gcd(two,m)===p,'unchanged CW raw only here');
  const last=m/gcd(7n,m);
  ok([a,c,g].every(x=>mod(last*x,m)===0n),'actual excess last-layer witnesses invisible');
  depthCases++;
}

function vals(c,m,even){
  const n=Number(m), out=new Array(n).fill(0);
  for(let k=0n;k<m;k++)if(!even||!(k%2n))out[Number(mod(c*k,m))]++;
  return out;
}
let counts=0;
for(const [p,max] of [[2n,8],[3n,5],[5n,4],[7n,3],[11n,2]])for(let h=1;h<=max;h++){
  const m=p**BigInt(h);
  const ve=vals(a,m,false),vh=vals(c,m,false),vc=vals(g,m,false),vs=vals(g,m,p===2n);
  let G0=0,G1=0,P0=0,P1=0,hs0=0,hs1=0,image=0;
  for(let i=0;i<Number(m);i++){
    G0+=ve[i]*vh[i]*vc[i];G1+=ve[i]*vh[i]*vs[i];
    if(ve[i]&&vh[i]&&vc[i]) image++;
    P0+=vh[i]*vc[i];P1+=vh[i]*vs[i];
    if(vh[i]&&vc[i])hs0++; if(vh[i]&&vs[i])hs1++;
  }
  ok(G0===G1&&BigInt(G0)===m*gcd(7n,m)**2n&&BigInt(image)===m/gcd(triple,m),'direct fresh triple membership count');
  ok(P0===(p===2n?2:1)*P1&&hs0===(p===2n?2:1)*hs1,'direct pure H,K loss');
  counts++;
}
ok(JSON.stringify(original.words)==='[[0,47],[3,42],[5,42],[5,43]]','original words and receiver tags');
const recv=id=>id<85?-1:Math.floor((id-85)/64);
const bit=id=>(((id-85)%64)>>5);
const read=(j,n,word)=>{let sum=0,k=0;for(let i=0;i<word.length&&k<n;i+=2)
   if(recv(word[i])===j&&recv(word[i+1])===j){k++;sum+=bit(word[i])===bit(word[i+1])?1:-1;}return sum;};
let suffixes=0;
for(let n=1;n<=12;n++){
  const tail=[0];for(const row of [132,319,447])for(let t=0;t<n;t++)tail.push(row,row);
  const length=2*(1+Math.ceil(4*n*469**2/64**2));
  while(tail.length<length-1)tail.push(0);
  ok(read(0,n,[132,...tail])===n&&read(3,n,[319,...tail])===n&&read(5,n,[447,...tail])===n&&read(5,n,[448,...tail])===n,'literal common suffix');
  for(const first of [0,405,437,447,448,469-1]){
    tail[0]=first;ok(read(5,n,[447,...tail])===read(5,n,[448,...tail]),'same finite receiver5 read');
  }
  suffixes++;
}
console.log("Rows 112,128,132,319,447,448; original 469 dual checks on 14 actual axes.");
console.log("a="+hash(String(a))+" c="+hash(String(c))+" g="+hash(String(g))+" w="+hash(String(w)));
console.log("Receiver5 words 42,43: identical free coefficient and score; only row 448 carries f241 mod 2.");
console.log(depthCases+" exact prime-depth identities; "+counts+" direct finite marked graph counts; "+suffixes+" actual shared suffix tests.");
