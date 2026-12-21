#!/usr/bin/env node
'use strict';
// From this directory: node check-native-auxiliary-half-cuts.js P check-or3-nonconstant-source-cut46.js check-or3-source-column-chain45.js rebuild-or3-repair-robustness42.js rebuild-or3-routing41.js ../intrinsic-comparison
const fs=require('node:fs'),{createHash}=require('node:crypto');
const [p,cut,chain,...args]=process.argv.slice(2);
function pinned(path,sha){const s=fs.readFileSync(path,'utf8');if(createHash('sha256').update(s).digest('hex')!==sha)throw Error('wrong proof pin: '+path);return s;}
function replace(s,a,b){if(s.split(a).length!==2)throw Error('missing or ambiguous native hook');return s.replace(a,b);}
function run(s,argv){const out=[];new Function('require','process','console',s.slice(s.indexOf('\n')+1))(require,{argv:[null,null,...argv]},{log:x=>out.push(x)});if(out.length!==1)throw Error('unexpected native output');return JSON.parse(out[0]);}

if(p==='2'){
 let src=pinned(chain,'16e98a7fb71fc767f8671518f37f790e3073266e1f40648d1fc12a4526b8f9dc');
 const hook=String.raw`
 const orderCap=(()=>{
  const exact=[[0,-1n],[2,1n],[12,1n],[14,-1n],[37,1n],[363,1n],[372,1n],[374,-2n]];
  const e=ev(n,132),a=z(n);for(const [i,t] of exact)a[i]=t;
  check(eq(bmm([a],frame)[0],e),'wrong actual e132 word');
  const gcd=(x,y)=>{if(x<0n)x=-x;if(y<0n)y=-y;while(y)[x,y]=[y,x%y];return x;};
  const g=z(n+1);for(let i=n-1;i>=0;i--)g[i]=gcd(a[i],g[i+1]);
  const val=(p,d)=>{let r=0;if(!d)throw Error('zero val');while(d%p===0n){r++;d/=p;}return r;};
  const small=new Map();
  for(const p of [2n,7n])for(let h=1;h<=5;h++){
   let lo=0,hi=0;const diff=[];
   for(let i=0;i<n;i++){
    const d=weights[i],b=Math.min(h,val(p,d));let f=b;
    if(i<374){
     const x=a[i]/g[i],m=g[i+1]/g[i];check(gcd(x,m)===1n,'nonprimitive tail');
     const u=Math.min(val(p,d),val(p,m),x?val(p,x):Infinity);
     f=Math.min(h,u)+Math.min(h,val(p,d*m)-u);
     if(h<=2)small.set([p,h,d,x,m].join(),[p,h,d,x,m,f]);
    }else if(i===374)f=0;
    lo+=b;hi+=f;if(f!==b)diff.push([i,f-b]);
   }
   check(p===2n?lo===12&&hi===13&&JSON.stringify(diff)==='[[372,1]]':lo===2&&hi===2&&!diff.length,'wrong exact interval class');
  }
  for(const [p,h,d,b,m,f] of small.values()){
   const mod=p**BigInt(h),L=Number(mod),seen=new Set();
   for(let x=0n;x<mod;x++)for(let y=0n;y<mod;y++)
    seen.add(Number(((d*x+b*y)%mod+mod)%mod)*L+Number(m*y%mod));
   check(BigInt(seen.size)===mod*mod/p**BigInt(f),'finite tail image');
  }
  const raw=deq.filter(([p])=>p===2n), odd=deq.filter(([p])=>p===7n);
  const hits=raw.map(([,y])=>dot0(e,y));
  check(eq(hits,[1n,...Array(11).fill(0n)])&&odd.every(([,y])=>dot0(e,y)===0n),'actual probe evaluations');
  check(exact.every(([i])=>weights[i]===BigInt(i===0?2:1)),'raw output floor');
  const C=[[[0n,1n]],[[1n,1n]],[[0n,2n]],[[1n,1n],[0n,2n]]];
  let rawFinite=0,oldNamed=0,capPoints=0;
  for(let h=1;h<=7;h++)for(let k=1;k<=h;k++){
   const M=2n**BigInt(h),P=2n**BigInt(k),d=P/2n,t=h-k+1,L=M/d;
   for(let j=0;j<12;j++){
    const [,y,A,Pj,sgn]=raw[j];
    check(A.every(x=>x*d%P===0n)&&dot0(Pj,y)*d===sgn*d,'old raw witness');
    check(eq(raw.map(([,Y])=>dot0(Pj,Y)),ev(12,j).map(x=>sgn*x)),'old named observer identities');oldNamed++;
   }
   for(let l=0;l<C.length;l++){
    let ct=0;const bits=new Set();
    for(let i=0n;i<L;i++)for(let j=0n;j<L;j++){
     if(C[l].every(([x,y])=>(x*i*hits[0]*d+y*j*hits[0]*d)%M===0n)){
      ct++;bits.add(String(i%2n)+String(j%2n));
     }
     capPoints++;
    }
    const loss=[t,t,t-1,2*t-1][l],named=['00,10','00,11',t===1?'00,01,10,11':'00,10',t===1?'00,11':'00'][l];
    check(BigInt(ct)===L*L/2n**BigInt(loss)&&[...bits].sort().join()===named,'actual marked stretched cap');rawFinite++;
   }
  }
  return {localCases:small.size,rawFinite,oldNamed,capPoints};
 })();
`;
 src=replace(src,' return {rows:n,rawRank:',JSON.stringify(hook).slice(1,-1)+' return {orderCap,rows:n,rawRank:');
 const result=run(src,args);if(!JSON.stringify(result).includes('"orderCap"'))throw Error('missing order cap output');console.log(JSON.stringify(result));
}else if(p==='7'){
 let s=pinned(cut,'003dfc5a691448a9cb62f7bf65e59f77324bc58f3091a7086c8ec5fb7e656706');
 s=replace(s,'hostileSeven:{word:[se.slot,se.idx],gcdTail:','hostileSeven:{word:[se.slot,se.idx],support:se.supp.map(([i,x])=>[i,String(x)]),gcdTail:');
 const r=run(s,[chain,...args]).cut46.hostileSeven,S=r.support;
 if(r.word.join()!=='3,42'||S.map(x=>x[0]).join()!=='156,162,301,302,303'||S.slice(0,3).some(x=>x[1]!=='1'))throw Error('wrong literal row');
 const A=BigInt(S[3][1]),B=BigInt(S[4][1]),md=(x,n)=>(x%n+n)%n,pow=h=>7**h;
 if(md(A,2401n)!==63n||md(B,2401n)!==1015n)throw Error('wrong cut coefficients');
 // All histogram counts and their products and sums are integers bounded by 343^6 < 2^53.
 function cs(h,k,j,l,t,prim,rotate=false){
  const Q=pow(h),m=pow(k),c=pow(l),d=pow(t),a=Number(A/7n%BigInt(Q)),b=Number(B/7n%BigInt(Q));
  const dist=new Float64Array(c*d), xcount=j<=301?Q/m:1;
  for(let y=0;y<Q;y++)for(let z=0;z<Q;z++){
   if(j>302&&(prim?y:7*y)%Q||j>303&&(prim?z:7*z)%Q)continue;
   if(j>301&&md((prim?1:7)*(a*y+b*z),m))continue;
   dist[((y+(rotate?z:0))%c)*d+(z%d)]+=xcount;
  }
  return dist;
 }
 function len(c,a){let r=0;while(c>a){if(c%7)throw Error('bad 7-length');c/=7;r++;}if(c!==a)throw Error('bad primitive denominator');return r;}
 const mul=(a,b)=>a.reduce((s,u,i)=>s+u*b[i],0),sum=a=>a.reduce((s,u)=>s+u,0);
 let count=0,single=0;
 for(let h0=1;h0<=3;h0++)for(let h1=1;h1<=3;h1++){
  const u=Math.min(h0,h1);
  for(let k=0;k<=h1;k++)for(let j=301;j<=304;j++)for(let l=0;l<=u;l++)for(let t=0;t<=u;t++){
   const [a,b,c,d]=[cs(h0,0,j,l,t,false),cs(h1,k,j,l,t,false),cs(h0,0,j,l,t,true),cs(h1,k,j,l,t,true)];
   const old=[0,0,1,2][j-301], yes=(k?[0,1,2,2]:[0,0,1,2])[j-301];
   const loss=Number(j>302&&l===u)+Number(j>303&&t===u);
   if(len(sum(a),sum(c))!==old||len(sum(b),sum(d))!==yes||len(mul(a,b),mul(c,d))!==old+yes-loss)throw Error('literal mixed clock');count++;
  }
 }
 function named(j,rotate){return len(mul(cs(2,0,j,2,1,false,rotate),cs(2,2,j,2,1,false,rotate)),mul(cs(2,0,j,2,1,true,rotate),cs(2,2,j,2,1,true,rotate)));}
 const original=[named(303,false),named(304,false)],rotated=[named(303,true),named(304,true)];
 if(original.join()!=='2,3'||rotated.join()!=='3,3')throw Error('stale full detector');
 for(let h=1;h<=2;h++)for(let k=1;k<=h;k++)for(let j=301;j<=304;j++){
  const Q=pow(h),m=BigInt(pow(k));let num=0;
  for(let x=0;x<Q;x++)for(let y=0;y<Q;y++)for(let z=0;z<Q;z++){
   if(j>301&&x||j>302&&7*y%Q||j>303&&7*z%Q)continue;
   if((BigInt(x)+A*BigInt(y)+B*BigInt(z))%m===0n)num++;
  }
  if(num!==sum(cs(h,k,j,0,0,false)))throw Error('uncollapsed literal-prefix count');single++;
 }
 console.log(JSON.stringify({count,single,original,rotated}));
}else throw Error('choose 2 or 7');
