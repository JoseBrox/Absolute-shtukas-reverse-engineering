'use strict';
/* G2750 exact arithmetic controls for the scoped CP397 transport tests. */
const ps=[7n,11n,19n,23n],Q=ps.reduce((a,p)=>a*p**4n,1n), mod=(x,m)=>(x%m+m)%m;
function check(ok,msg){if(!ok)throw Error(msg);}
function inv(a,m){let [x,y,t,u]=[0n,1n,m,mod(a,m)];while(u){let q=t/u;[t,u]=[u,t-q*u];[x,y]=[y,x-q*y];}check(t===1n,'nonunit');return mod(x,m);}
function prod(x,y,m){return [mod(x[0]*y[0]-x[1]*y[1],m),mod(x[0]*y[1]+x[1]*y[0],m)];}
function pow(z,e,m){let y=[1n,0n];while(e){if(e&1n)y=prod(y,z,m);z=prod(z,z,m);e>>=1n;}return y;}
function cayley(k,c,m){const u=inv(c*c+k*k,m);return [mod((c*c-k*k)*u,m),mod(-2n*c*k*u,m)];}
function geom(z,p,m){return prod([0n,1n],pow([z[0],-z[1]],p,m),m);}
for(const p of ps){
 const c=1n+4n*p*(Q/p**4n);
 check(c<4n*Q&&c%4n===1n&&mod(c-1n,p)===0n&&mod(c-1n,p*p)!==0n,'literal slope witness');
 for(const q of ps.filter(q=>q!==p))check((c-1n)%q**4n===0n,'other whole odd caps');
 check(geom(cayley(1n,1n,p*p),p,p*p).join()===geom(cayley(1n,c,p*p),p,p*p).join(),'one collapsed digit');
 for(let h=1;h<=3;h++){
  const m=p**BigInt(h), seen=new Set(),sizes=new Map();
  function visit(k,c){const z=cayley(k,c,m);check(mod(z[0]**2n+z[1]**2n,m)===1n,'norm one');seen.add(z.join());
   const key=geom(z,p,m).join();sizes.set(key,1+(sizes.get(key)??0));}
  for(let c=0n;c<m;c++)visit(1n,c);for(let k=0n;k<m;k+=p)visit(k,1n);
  const a=(p+1n)*p**BigInt(h-1),b=(p+1n)*p**BigInt(Math.max(h-2,0));
  check(BigInt(seen.size)===a&&BigInt(sizes.size)===b&&[...sizes.values()].every(s=>s===(h===1?1:Number(p))),'projective cap counts');
  console.log('p',String(p),'h',h,'slope counts',String(a),String(b));
 }
}
const M=4n*Q,w0=M-1n,w1=2n*(2n*M+1n),F0=20090n,F1=5123047755n,cap=7n**4n;
const t=(w0*F0+w1*F1)/2n;
check(t===52542104705227467316117347930n&&t%cap===0n,'old calibration');
const forced=[mod(-w0*F0,cap),mod(-w1*F1,cap)], oldCross=[mod(F0*inv(2n,cap),cap),mod(F1*inv(2n,cap),cap)];
check(forced.join()==='882,1519'&&oldCross.join()==='441,1421','price or cross residues');
console.log('fixed lower: forced prices',forced.join(),'or old-price crosses',oldCross.join());
for(const p of ps){const z=(p-1n)/2n;let s=0n,q=0n;for(let j=-z;j<=z;j++){s+=j;q+=j*j;}
 check(s===0n&&12n*q===p*(p*p-1n),'balanced tap moment');}
const a0=20n*10n,a1=29n*7n, den=70n,num=a1-a0;
check(num*5n*56n===3n*den*4n&&num*9n*560n===27n*den*8n,'supplied weighted log-grid limits');
console.log('supplied ordered profile limits: 3/56 and 27/560');
