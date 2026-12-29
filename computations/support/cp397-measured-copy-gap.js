"use strict";
const eq=(a,b)=>{if(JSON.stringify(a)!==JSON.stringify(b))throw Error(JSON.stringify({got:a,expected:b}));};
const gcd=(a,b)=>b?gcd(b,a%b):(a<0n?-a:a);
function q(n,d){const g=gcd(n,d);return String(n/g)+"/"+String(d/g);}
let c=[];
for(const [a,b] of [[2n,3n],[3n,4n]]){
 const m2=b*b-a*a,m4=b**4n-a**4n; // 2 E[d^4] numerator.
 const D=6n*m2*m2-m4; // 4 times fourth-moment increase at 45 degrees.
 c.push({m2:String(m2),m4:q(m4,2n),delta:q(D,4n),curveGap:q(D,48n*b*b)});
}
eq(c.map(o=>o.curveGap),["85/432","119/768"]);
eq(c.map(o=>o.delta),["85/4","119/4"]);
const mod=(a,p)=>(a%p+p)%p;
const H=chi=>[7,mod(chi-7,343)];
const u=H(-7),v=H(42),diff=v.map((x,i)=>mod(x-u[i],343));
eq(diff,[0,49]);eq(u.map(x=>x%49), v.map(x=>x%49));
for(const [a,b] of [u,v]){
 const c=mod((a+7)*86,343),e=mod(b*86,343);
 eq([mod(4*c-a,343),mod(4*e-b,343)],[7,0]);
}

const p4=2401;
const H4=chi=>[7,mod(chi-7,p4)];
const x=H4(-7),y=H4(336);
eq(x,[7,2387]);eq(y,[7,329]);
const d4=y.map((v,j)=>mod(v-x[j],p4));
eq(d4,[0,343]);eq(x.map(v=>v%343),y.map(v=>v%343));
for(const [a,b] of [x,y]){
 const c=mod((a+7)*1801,p4),e=mod(b*1801,p4);
 eq([mod(4*c-a,p4),mod(4*e-b,p4)],[7,0]);
}
eq([9+16,3+4],[25,7]);
// Evaluate the original capped curve at 5/2 and the saturated copy result.
const old8=(25-16)+10;
const new8=(9+16)*20/25;
eq([old8,new8,new8-old8],[19,20,1]);
// Twice-composed arc piece endpoints, all in units of 1/25.
for (const [k,v] of [[9,[126,175,25,27]],[12,[168,175,25,36]],[16,[32,48]]]) {
 const actual=2*k<25?[14*k,175,25,3*k]:[2*k,3*k];
 eq(actual,v);
}
console.log(JSON.stringify({moments:c,heldDifference:diff,depthFourDifference:d4,sameClockGap:"1/8"}));
