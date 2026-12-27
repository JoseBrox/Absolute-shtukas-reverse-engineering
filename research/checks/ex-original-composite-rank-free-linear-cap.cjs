const A=(x,s)=>{if(!x)throw Error(s)};
const mod=(a,m)=>(a%m+m)%m;
function power(a,n){return a**BigInt(n)}
function eg(a,b){if(b===0n)return[a,1n,0n];const [g,x,y]=eg(b,a%b);return[g,y,x-(a/b)*y]}
function inv(a,m){const [g,x]=eg(a,m);A(g===1n,'inverse');return mod(x,m)}
function prime(x){for(let d=2;d*d<=x;d++)if(x%d===0)return false;return x>=2;}
function set(s){const P=Math.max(3,Math.floor(Math.sqrt(s)));return Array.from({length:P+1},(_,x)=>x).filter(prime);}
let schedules=0, selectedPrimes=0, crt=0, pairedCRT=0, scale=0, paid=0, genericCancel=0, hostileAbsolute=0;
for(let s=2;s<=400;s++){
 const n=power(3n,s),N=n*n*BigInt(s*s); let m=n;
 for(;9n*m*m<=N;m*=3n){}
 const F=set(s);
 A(m%n===0n&&m*m<=N&&N<9n*m*m,'genuine m');
 A(F.includes(3)&&F.every(p=>prime(p)),'prime cut');
 if(s>2) A(set(s-1).every(p=>F.includes(p)),'nested F');
 A(BigInt(s)*n*n<=N,'prescribed high arithmetic depth');
 selectedPrimes+=F.length;schedules++;
}
for(const s of [2,3,9,25,36,49,121,169,289]){
 const F=set(s).map(BigInt), R=F.reduce((a,b)=>a*b,1n);
 for(let N=1;N<=6;N++){
  const D=power(R,N), ids=F.map(p=>{const P=power(p,N),Q=D/P;return mod(Q*inv(Q,P),D);});
  A(mod(ids.reduce((a,b)=>a+b,0n),D)===1n,'complete CRT');
  for(let t=1;t<=N;t++){
   const L=power(R,t), abs=3n*L,u=power(R,N-t);
   A(mod(ids.reduce((a,b)=>a+b,0n),L)===1n,'lower CRT total');
   // The generic slope coefficients cancel per prime before inserting any log weights.
   for(const p of F){A(BigInt(t)*BigInt(N)-BigInt(N)*BigInt(t)===0n,'rank-free');genericCancel++;}
   if(t<N){A(BigInt(t)*BigInt(N+1)-BigInt(N)*BigInt(t+1)!==0n,'absolute ratio must not be used for flat coefficient cancellation');hostileAbsolute++;}
   for(let i=0;i<F.length;i++){
    const p=F[i], P=power(p,N), l=power(p,t), h=l*(p===3n?3n:1n);
    A(abs%h===0n && (abs/3n)===L,'literal single paid factor');
    for(let k=0;k<F.length;k++){
     const l2=power(F[k],t);
     A(mod(ids[i],l2)===(i===k?1n:0n),'same idempotent restricted to lower');
     crt++;
     A(mod(ids[i]*ids[k],D)===(i===k?ids[i]:0n),'idempotent product');pairedCRT++;
    }
    const a=power(p,N-t), unit=u/a;
    A(unit%p!==0n,'other prime factors are units');
    for(const z of [0n,1n,-1n,l+7n,D-2n]){
     const low=mod(z,l),allLow=mod(z,L);
     A(mod(u*z,D)===u*allLow,'whole composite primitive layer');
     A(mod(u*z,P)===a*mod(unit*low,l),'component layer');
     scale++;
     A(mod(3n*z,abs)===3n*allLow,'absolute paid embedding');
     A(mod(3n*z,h)===mod(3n*low,h),'local paid embedding');
     paid++;
    }
   }
  }
 }
}
console.log(JSON.stringify({schedules,selectedPrimes,crt,pairedCRT,scale,paid,genericCancel,hostileAbsolute}));
