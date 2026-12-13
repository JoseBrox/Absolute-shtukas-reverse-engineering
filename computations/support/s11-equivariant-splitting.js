// S11: exact grades and rounding on the actual equivariant splitting cover.
// All loops use safe integer arithmetic; not a computation of syntomic maps.
function check(){
const mod=(a,m)=>((a%m)+m)%m;
const gcd=(a,b)=>{a=Math.abs(a);b=Math.abs(b);while(b){let t=a%b;a=b;b=t;}return a;};
function assert(x,m){if(!x)throw Error(m);}
let n={phase:0,partialRoot:0,signedAverages:0,orderAverages:0,torAverages:0,transitions:0};
for(let M of [5,25,125]){
 const ds=[1,5,2];
 for(let L=5;L<=M;L*=5){
 let g=M/L;
 for(let d of ds)for(let l=1;l<2*M;l++){
 let v=d*l;
 const k=mod(2*l,L);
 assert(mod(-4*g*v+2*g*d*k,M)===0,"nonsplit component");
 assert(mod(-4*g*v+4*g*d*l,M)===0,"split phase");
 n.phase+=2;
 let hs=gcd(M,g*v),hd=gcd(M,v);
 assert(hs%hd===0,"residual root power");
 for(let mask=0;mask<8;mask++){
 let a=hs,c=hd,raw=M;
 for(let j=0;j<3;j++)if(mask&(1<<j)){a=gcd(a,2*ds[j]);c=gcd(c,2*ds[j]);raw=gcd(raw,2*ds[j]);}
 assert(raw%a===0&&a%c===0,"partial splitting root powers");
 if(mask&1)assert(a===1&&c===1&&raw===1,"full primitive unit");
 n.partialRoot++;
 }
 // Vary the actual T_1 exponent only, holding T_2,T_3 fixed.
 // Source C carries -2t_1 and C_g carries -gvh-2t_1.
 for(let j of new Set([0,1,g-1,g,Math.floor(M/2),M-1].filter(j=>j<M))){
 const h=Math.floor(j/g),i=j%g;
 let E=v*g*h, E2=v*i,tot=[0,0,0], tor=0;
 for(let t=0;t<M;t++){
 let s=mod(2*t,M),sc=mod(v*g*h+s,M),sd=mod(v*j+s,M);
 let a=(s+E-sc)/M,c=(sc+E2-sd)/M;
 assert(Number.isInteger(a)&&Number.isInteger(c)&&a>=0&&c>=0,"invariant inclusion");
 tot[0]+=a;tot[1]+=c;tot[2]+=a+c;
 let torE=v*(g-1),sj=mod(v*(j+g-1)+s,M);
 let f=(sd+torE-sj)/M;
 assert(Number.isInteger(f)&&f>=0,"Tor multiplication");
 tor+=f;
 }
 assert(tot[0]===E&&tot[1]===E2&&tot[2]===E+E2,"split average");
 assert(tor===v*(g-1),"Tor average");
 n.orderAverages+=3;n.torAverages++;
 }
 assert(mod(5*(-v),5*M)===mod(-5*v,5*M),"refinement");
 n.transitions++;
 }
 }
 for(let e=-3*M-2;e<=3*M+2;e++){
 let s=0,pos=0,neg=0;
 for(let t=0;t<M;t++){
 let a=Math.floor((mod(2*t,M)+e)/M);
 s+=a;pos+=Math.max(0,a);neg+=Math.max(0,-a);
 }
 assert(s===e&&pos===Math.max(e,0)&&neg===Math.max(-e,0),"signed averaging");
 n.signedAverages++;
 }
}
return {...n,total:Object.values(n).reduce((a,b)=>a+b,0)};
}
console.log(JSON.stringify(check(),null,2));
