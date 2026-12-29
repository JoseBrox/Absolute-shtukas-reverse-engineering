'use strict';
function check(ok,msg){if(!ok)throw new Error(msg);}
const ps=[7n,11n,19n,23n],Q=ps.reduce((a,p)=>a*p**4n,1n),M=4n*Q;
const mod=(a,m)=>(a%m+m)%m;
function inv(a,m){let x=1n,y=0n,b=m;a=mod(a,m);while(b){let q=a/b;[a,b]=[b,a%b];[x,y]=[y,x-q*y];}check(a===1n,'CRT unit');return mod(x,m);}
function blockSwap(x){return mod(ps.reduce((s,p)=>{
 const D=p*p,n=D*D,u=x%n,a=mod(u,D),b=u/D,R=Q/n;
 return s+(b+D*a)*R*inv(R,n);
},0n),Q);}
const cases=[];
for(const L of [0n,1n])for(const e of [0n,1n]){
 let K=0n,C=0n,cases1=0;
 for(const u of [0n,1n,12345n,Q-1n])for(const w of [0n,2n,7890n,Q-1n]){
  let xx=0n,yy=0n,signedCross=0n,trueMean=0n;
  for(let h=0n;h<2n;h++)for(let l=0n;l<2n;l++){
   const k=e^l,a=2n*h+k,b=2n*l+(e^h),ss=(h^k)?-1n:1n;
   xx+=(2n*a-3n)*(2n*b-3n);
   yy+=ss*(4n*w+2n*l+2n-(h^L))*(4n*blockSwap(u)+2n*h+2n-(l^L));
   for(const s of [-1n,1n]){
    const c=s*(4n*w+2n*l+2n-(h^L));
    const cp=ss*s*(4n*blockSwap(u)+2n*h+2n-(l^L));
    trueMean+=c; signedCross+=c*cp;
   }
   check(4n*u+a>=0n&&4n*blockSwap(w)+b<M,'literal raw kappa ranges');
  }
  const r=e?-1n:1n;check(xx===16n*r&&yy===5n*r,'conditional exact Walsh crosses');
  check(trueMean===0n&&signedCross===2n*yy,'actual sign quotient');
  cases1++;
 }
 cases.push({label:String(L),phase:String(e),fixedCores:cases1});
}
let wordTests=0;
for(let L=1;L<=7;L++){
 const all=(1<<L)-1,drop=1<<(L-1);
 for(let base=0;base<drop;base++){
  const fibres=[base,base|drop],r=(u,i)=>((u>>i)&1)?-1n:1n;
  const char=(u,S)=>{let v=1n;for(let i=0;i<L;i++)if((S>>i)&1)v*=r(u,i);return v;};
  check(fibres.reduce((a,x)=>a+char(x,all),0n)===0n,'selected full signed product cross vanishes');
  if(L>1){
   const mu4=(M-1n)**2n,S=1;
   let xx=0n;
   for(const u of fibres){
    let v=5n*r(u,0);
    for(let i=1;i<L;i++)v*=mu4+4n*r(u,i);
    xx+=v;
   }
   check(xx!==0n,'full raw selected mixed word cross need not vanish');
  }
  wordTests++;
 }
}
check(Q**2n%2n===1n&&4n*Q**2n===M*M/4n,'odd numerator phase mass');
console.log(JSON.stringify({Q:String(Q),cases,wordTests,selectedScale:[1,7]}));

for(let L=2;L<=7;L++) {
 for(let ph=0;ph<1<<L;ph++){
  let selected=0;
  for(let signs=0;signs<1<<L;signs++){
   const r=(signs&1)^((signs>>1)&1);
   const ks=ph^r;
   selected+=ks.toString(2).split('').filter(a=>a==='1').length%2?-1:1;
  }
  check(selected===0,'diagonal-only phase masks one relative sign');
 }
}
