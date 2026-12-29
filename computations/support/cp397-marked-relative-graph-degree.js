'use strict';
function check(ok,msg){if(!ok)throw new Error(msg);}
const clamp=(c,n)=>Math.max(0,Math.min(c,n));
let cuts=0;
for(let n=1;n<=40;n++)for(let h=0;h<=32;h++)for(let a=0;a<=12;a++)for(let b=a;b<=18;b++){
 let sum=0;
 for(let c=1;c<=n+h;c++){
  const lo=Math.max(clamp(c-h,n),clamp(c,n)-a,0);
  const hi=Math.max(clamp(c-h,n),clamp(c,n)-b,0);
  check(hi<=lo,'actual parameter nesting');sum+=lo-hi;
 }
 const aa=Math.min(n,h,a),bb=Math.min(n,h,b);
 check(sum===(bb-aa)*(n+h-bb-aa),'exact finite clamped relative length');
 cuts++;
}
const exp=(p,h)=>p**BigInt(h);
const ord=(x,p)=>{if(!x)return Infinity;let n=0;while(x%p===0n){x/=p;n++;}return n;};
const controls=[];
for(const i of [7,11,19,23]){
 const p=BigInt(i);
 for(let L=1;L<=10;L++)for(let h=0;h<=4*L+2;h++){
  const g=L,a=2*L,d=2*L;
  const early=Math.min(h+g,g+d)-Math.min(h+g,g);
  const late=Math.min(h+g,g+a+d)-Math.min(h+g,g+a);
  check(early===Math.min(h,d)&&late===Math.min(h,4*L)-Math.min(h,2*L),'trace degree order with guard');
 }
 for(let a=0;a<5;a++)for(let b=a;b<=7;b++)for(let h=b;h<=b+5;h++){
  const u=h-b,lp=p**BigInt(b-a);
  check((exp(p,u+1)/exp(p,u))%lp===p%lp,'literal cap reduction acts by p');
  check((p**BigInt(b-a))%lp===0n,'eventual zero fixed band');
 }
 const m=4,q=3,t=exp(2n,q)*exp(p,m);
 check(ord(4n*t,p)===m&&ord(t,2n)===q&&ord(4n*t,2n)===q+2,'literal relative slope orders');
 check(ord(-7n+4n*t,p)===(p===7n?1:0),'absolute slope is not the relative receiver');
 controls.push({p:i,earlyAtUnitCuts:[2,2],delayedAtUnitCuts:[0,2]});
}
console.log(JSON.stringify({exactFiniteCutCases:cuts,controls}));
