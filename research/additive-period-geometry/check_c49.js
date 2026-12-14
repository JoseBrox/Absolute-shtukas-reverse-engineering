// Exact CP-C49 diagnostics for actual monic cotangent matrices and divided-power Euler homotopy.
function checkC49(){
 const out={charts:0,matrix_identities:0,integral_inverse_entries:0,precision_pairs:0,return_cases:0,return_contractions:0,exterior_weight_tests:0,exterior_monomials:0,euler_checks:0,tensor_cutoff_cases:0};
 const assert=(x,m)=>{if(!x)throw Error(m)};
 const ab=x=>x<0n?-x:x;
 function gcd(a,b){a=ab(a);b=ab(b);while(b){let t=a%b;a=b;b=t}return a||1n}
 function rat(a,b){if(b<0n){a=-a;b=-b}let g=gcd(a,b);return[a/g,b/g]}
 const O=new Map();
 function t(a=1,b=1,h=0,z=0){a=BigInt(a);b=BigInt(b);return a?new Map([[`${h},${z}`,rat(a,b)]]):O}
 function plus(a,b){let r=new Map(a);for(const [k,[x,y]]of b){let[z,w]=r.get(k)??[0n,1n];let[n,d]=rat(x*w+z*y,y*w);if(n)r.set(k,[n,d]);else r.delete(k)}return r}
 function mul(a,b){let r=O;for(const [k,[x,y]]of a)for(const [l,[z,w]]of b){let e=k.split(",").map(Number),f=l.split(",").map(Number);r=plus(r,t(x*z,y*w,e[0]+f[0],e[1]+f[1]))}return r}
 const neg=a=>mul(t(-1),a), eq=(a,b)=>plus(a,neg(b)).size===0;
 const mm=(a,b)=>a.map(row=>b[0].map((_,j)=>row.reduce((r,x,i)=>plus(r,mul(x,b[i][j])),O)));
 function meq(a,b,msg){assert(a.length===b.length&&a[0].length===b[0].length,msg);for(let i=0;i<a.length;i++)for(let j=0;j<a[i].length;j++){assert(eq(a[i][j],b[i][j]),msg+" "+i+","+j);out.matrix_identities++}}
 function vp(a){a=ab(a);let v=0;if(!a)throw Error("zero vp");while(a%5n===0n){a/=5n;v++}return v}
 function pv(n){return 5n**BigInt(n)}
 function pp(n){return n>=0?t(pv(n)):t(1,pv(-n))}
 const eye=(m,c=t())=>Array.from({length:m},(_,i)=>Array.from({length:m},(_,j)=>i===j?c:O));
 function chart(M,g,n,v){
   const L=M/g,J=(g-1)*L,alpha=t(g-1,1,1,-1),H=t(1,1,1),Z=t(1,1,0,1),mu=t(1,1,M),lambda=t(M,1,M-1);
   const d=[[t(g,1,0,g-1),O,alpha,t()],[t(-1,1,0,g),t(L),neg(H),O],[O,O,t(M),O],[O,O,O,t(M)]];
   const K=[[t(M*L,1,0,1-g),O,t(-L*(g-1),1,1,-g),t(-L,1,0,1-g)],[t(M,1,0,1),t(M*M,L),H,neg(Z)],[O,O,t(M),O],[O,O,O,t(M)]];
   const s=[[t(J,1,M,-g)],[neg(mu)],[neg(lambda)],[O]], w=[[O],[O],[t()],[O]], dh=[[t(-M*M,1,M-1)]];
   // monomial integrality in the actual monic R_g, formal unit u and Y, not normalized D.
   function depth(key,coef){let [a,b]=key.split(",").map(Number);let z=a*(g-1)+b;let q=Math.floor(z/g);return M*(vp(coef[0])-vp(coef[1]))+v*(2*M-g)*a+q*v*g}
   function integral(x){for(const [key,c]of x)if(depth(key,c)<0)return false;return true}
   return{d,K,s,w,dh,H,Z,mu,lambda,integral,depth};
 }
 for(let n=3;n<=6;n++){
   const M=5**n;
   for(let j=1;j<n;j++){
     let g=5**j;
     for(let v of [1,2,5]){
       if(v*g>M)continue;
       const C=chart(M,g,n,v),{d,K,s,w,dh,integral}=C;
       meq(mm(d,K),eye(4,t(M*M)),"right inverse"); meq(mm(K,d),eye(4,t(M*M)),"left inverse");
       meq(mm(d,s),mm(w,dh),"contracted high inclusion");
       for(const row of K)for(const a of row){assert(integral(a),"nonintegral inverse");out.integral_inverse_entries++}
       assert(!integral(mul(t(1,5),K[1][3])),"sharp annihilator at inverse-root form");
       const D=v*(2*M-1),q=D+Math.min(0,n-2*v),E=D+Math.min(0,n-2*v+1),B=D+2*n-2*v+1;
       assert(q>=2*n+1&&E<B&&E>=n,"exponent range");
       // Directly compute constant-residue lattice minima by enumerating Z-basis factors.
       const lambdaExp=M*(D+n-2*v),muExp=M*D;
       let lambdaConst=Infinity,muConst=Infinity,tConst=Infinity;
       for(let l=0;l<g;l++){
         if((l+1)%g===0){lambdaConst=Math.min(lambdaConst,lambdaExp+Math.floor((l+1)/g)*v*g);tConst=Math.min(tConst,lambdaExp+M*n+Math.floor((l+1)/g)*v*g)}
         if(l%g===0)muConst=Math.min(muConst,muExp+Math.floor(l/g)*v*g);
       }
       const d0=Math.min(lambdaConst,muConst), dn=M*D+Math.min(0,M*(n-2*v)+v);
       assert(d0===M*D+Math.min(0,M*(n-2*v)+v*g),"root scalar contraction");
       assert(d0-dn===(n<2*v?v*(g-1):0),"normalization charge");
       assert(Math.ceil(d0/M)===E&&Math.ceil(tConst/M)===B,"scalar contraction");
       out.return_contractions++;
       // Coherent smaller scalar branch: use H^M times the power p^(E-D), a common unit times p^E.
       if(E<D){
         const m=mul(C.mu,pp(E-D)),omega=mul(m,t(1,M,1-M,0));
         assert(integral(omega),"optimal divided return integral");
         const r0=[[O,O,m,O]],r1=[[O,O,neg(omega),O]];
         meq(mm(r0,d),mm(dh,r1),"optimal homotopy return chain");meq(mm(r1,s),[[m]],"optimal conormal composite");meq(mm(r0,w),[[m]],"optimal form composite");
         assert(!integral(mul(t(1,5),omega)),"one lower lambda division");
         out.return_cases++;
       }
       for(let b=2;b<=12;b++){
         assert((b-1)*q>=2*n+vp(BigInt(b)),"exterior nullity exponent");out.tensor_cutoff_cases++;
       }
       out.charts++;
     }
   }
   for(let j=2;j<n;j++)for(let l=1;l<j;l++){
     const g=5**j,h=5**l,k=g/h,v=1,G=chart(M,g,n,v),H=chart(M,h,n,v);
     const delta=t(k-1,1,1,-h);
     const J1=[[t(k,1,0,g-h),O,delta,O],[O,t(),O,O],[O,O,t(),O],[O,O,O,t()]],J0=[[t(),O,O,O],[O,t(k),O,O],[O,O,t(),O],[O,O,O,t()]];
     meq(mm(H.d,J1),mm(J0,G.d),"actual precision chain");
     meq(mm(J1,G.K),mm(H.K,J0),"natural inverse nullhomotopy");
     meq(mm(J1,G.s),H.s,"strict contracted high conormal");
     meq(mm(J0,G.w),H.w,"strict contracted high form");
     const D=5*(2*M-1),E=D+Math.min(0,n-10+1);
     if(E<D){
       const m=mul(H.mu,pp(E-D)),omega=mul(m,t(1,M,1-M,0));
       const r0=[[O,O,m,O]],r1=[[O,O,neg(omega),O]];
       meq(mm(r0,J0),r0,"optimal return form naturality");meq(mm(r1,J1),r1,"optimal return conormal naturality");
     }
     out.precision_pairs++;
   }
 }
 // Independently verify the divided-power/exterior Euler homotopy in every monomial
 // of weights 1..5 on actual g=5,25 at n=3. Coefficients exact Laurent polynomials.
 function pop(m){let z=0;while(m){z+=m&1;m>>=1}return z}
 function* comps(n,k,a=[]){if(k===1){yield [...a,n];return}for(let i=0;i<=n;i++)yield* comps(n-i,k-1,[...a,i])}
 function key(p,mask){return p.join(",")+":"+mask}
 function decode(k){let[a,b]=k.split(":");return[a.split(",").map(Number),Number(b)]}
 function inc(map,k,c){const x=plus(map.get(k)??O,c);if(x.size)map.set(k,x);else map.delete(k)}
 function deriv(P,mask,C,type){
   const ans=new Map();
   if(type==="d"){
     for(let i=0;i<4;i++)if(P[i])for(let j=0;j<4;j++)if(!(mask&(1<<j))&&C.d[j][i].size){
       const p=P.slice();p[i]--;const s=pop(mask&((1<<j)-1))%2?-1:1;
       inc(ans,key(p,mask|(1<<j)),mul(t(s),C.d[j][i]));
     }
   }else{
     for(let j=0;j<4;j++)if(mask&(1<<j))for(let i=0;i<4;i++)if(C.K[i][j].size){
       const p=P.slice();p[i]++;const s=pop(mask&((1<<j)-1))%2?-1:1;
       inc(ans,key(p,mask^(1<<j)),mul(t(s*p[i]),C.K[i][j]));
     }
   }
   return ans;
 }
 function compose(a,C,type,ans){for(const[k,c]of a){const[P,m]=decode(k);for(const[l,d]of deriv(P,m,C,type))inc(ans,l,mul(c,d));}}
 for(const g of [5,25]){
   const M=125,C=chart(M,g,3,1);
   for(let b=1;b<=5;b++){
     for(let mask=0;mask<16;mask++){
       if(pop(mask)>b)continue;
       for(const P of comps(b-pop(mask),4)){
         const ans=new Map();
         compose(deriv(P,mask,C,"h"),C,"d",ans);
         compose(deriv(P,mask,C,"d"),C,"h",ans);
         inc(ans,key(P,mask),t(-b*M*M));
         assert(ans.size===0,"Euler identity "+g+" "+b+" "+key(P,mask));
         out.euler_checks++;out.exterior_monomials++;
       }
     }
     out.exterior_weight_tests++;
   }
 }
 return out;
}
console.log(JSON.stringify(checkC49(),null,2));
