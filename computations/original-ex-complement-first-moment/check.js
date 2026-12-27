"use strict";
const abs=x=>x<0n?-x:x;
function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a;}
const det=(x,y)=>x[0]*y[1]-x[1]*y[0];
function smith(rows){
  let a=0n,b=0n;
  for(let i=0;i<rows.length;i++){
    a=gcd(a,gcd(rows[i][0],rows[i][1]));
    for(let j=0;j<i;j++)b=gcd(b,det(rows[i],rows[j]));
  }
  if(!(a>0n&&b>0n&&b%a===0n))throw Error("full-rank Smith check");
  return [a,b/a];
}
function vp(x,p){let n=0;while(x%p===0n){x/=p;n++;}return n;}
const sum=(a,f)=>a.reduce((s,x)=>s+f(x),0);
const ok=(x,m)=>{if(!x)throw Error(m);};
let profiles=0, caps=0, strict=0;
for(let a=1n;a<=7n;a++)for(let d=1n;d<=7n;d++)for(let b=0n;b<=6n;b++){
  const V=[[a,b],[0n,d]];
  const cases=[[[0n,1n]],[[1n,0n],[0n,1n]]];
  for(let r=1n;r<=5n;r++)for(let s=-6n;s<=6n;s++)if(gcd(r,s)===1n)cases.push([[r,s]]);
  for(const H of cases){
    const HZ=H.length===2||H[0][0]===0n?[[0n,1n]]:[];
    const W0=V.concat(H), W1=V.concat(HZ);
    const v=smith(V), x=smith(W0), y=smith(W1);
    profiles++;
    for(const p of [2n,3n,5n,7n]){
      const [ev,ex,ey]=[v,x,y].map(a=>a.map(t=>vp(t,p)));
      const full=sum(ey,q=>q)-sum(ex,q=>q);
      ok(full>=0,"full difference");
      let last=0;
      for(let h=0;h<=5;h++){
        const d=sum(ey,t=>Math.min(h,t))-sum(ex,t=>Math.min(h,t));
        const bound=sum(ev,t=>Math.max(0,t-h));
        ok(last<=d&&d<=full&&full-d<=bound,"own ambient cap vs pure ancestor tail");
        if(d<full)strict++;
        caps++;last=d;
      }
    }
  }
}
let grids=0, edges=0, bracket=0;
for(let j=1;j<=9;j++){
  const m=3n**BigInt(j), n=9n*m, s0=7n*m, v0=8n*m;
  const ds=1n; // units omega/n
  ok(s0+1n===7n*m+1n&&v0>s0+2n,"first-child is genuinely interior");
  let c=0n;
  for(let i=1n;i<m;i++){
    const w=s0+i-1n,u=s0+i,v=s0+i+1n;
    ok(s0<=w&&w<u&&u<v&&v<=v0,"actual physical grid order");
    if(i===1n)ok(w===s0,"first child's preceding head is exact retained head");
    // Synthetic affine profile 3s+2w+v verifies the numerical endpoint
    // bookkeeping and the interval integration remainder, not any native value.
    const child=2n*w+3n*u+v;
    for(const end of [u,v])ok(abs(child-6n*end)<=7n*ds,"native Riemann address error bound");
    c+=child;edges++;bracket+=2;
  }
  const exact3int=3n*(v0*v0-s0*s0);
  ok(abs(c-exact3int)<=7n*(v0-s0)+6n*v0,"endpoints plus chosen-cell approximation");
  grids++;
}
console.log(JSON.stringify({profiles,caps,strict,grids,edges,bracket,
  scope:"exact polynomial/address and synthetic lattice cap controls; no native diagonal value evaluated"},null,2));
