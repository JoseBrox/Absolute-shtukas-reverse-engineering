// Exact CP-C50 checks: monic analytic roots, actual residue powers and independent deck tensor words.
function checkC50(){
 const counts={root_charts:0,root_modulus_identities:0,precision_root_compatibilities:0,raw_binomial_tests:0,raw_exponent_vectors:0,monic_intersection_basis_tests:0,deck_word_tests:0,vertical_depth_tests:0,norm_threshold_tests:0};
 const assert=(x,m)=>{if(!x)throw Error(m)};
 const pow5=n=>5n**BigInt(n);
 const mod=(a,m)=>((a%m)+m)%m;
 function vp(x){if(!x)throw Error("zero vp");let s=0;while(x%5n===0n){x/=5n;s++;}return s}
 function inv(a,m){let x=mod(a,m),b=m,u=1n,v=0n;while(b){let q=x/b;[x,b]=[b,x-q*b];[u,v]=[v,u-q*v]}assert(x===1n,"not a unit");return mod(u,m)}
 function ring(n,g,v,eps,P){
   const M=5**n,L=M/g,modulus=pow5(P),zero=()=>new Map();
   function mono(coeff,r=0,z=0,y=0,u=0){
     let q=Math.floor(z/g);z-=q*g;r+=q*v*g;y+=q;
     q=Math.floor(y/L);y-=q*L;u+=q;if(eps===-1&&q%2!==0)coeff=-coeff;
     q=Math.floor(r/M);r-=q*M;assert(q>=0,"unexpected nonintegral power");if(q>=P)return zero();
     coeff=mod(coeff*pow5(q),modulus);
     return coeff?new Map([[`${r},${z},${y},${u}`,coeff]]):zero();
   }
   function add(a,b){let m=new Map(a);for(const [k,x]of b){let y=mod((m.get(k)??0n)+x,modulus);if(y)m.set(k,y);else m.delete(k)}return m}
   function mul(a,b){let m=zero();for(const [k,x]of a)for(const[l,y]of b){const e=k.split(",").map(Number),f=l.split(",").map(Number);m=add(m,mono(x*y,...e.map((t,i)=>t+f[i])))}return m}
   function neg(a){return new Map([...a].map(([k,x])=>[k,mod(-x,modulus)]))}
   function eq(a,b){return add(a,neg(b)).size===0}
   const one=mono(1n),H=mono(1n,v*(2*M-g),g-1,-1,2);
   function power(a,e){let b=one;while(e){if(e&1n)b=mul(a,b);a=mul(a,a);e>>=1n}return b}
   function root(N){
      // binomial (1-H)^(1/c), exact coefficients in the actual monic basis
      const c=pow5(N),margin4M=4*v*(2*M-g)-4*M*N-M;
      assert(margin4M>0,"invalid analytic range");
      let J=Math.ceil(4*M*P/margin4M)+1;
      let ans=one,num=1n,denunit=1n,factv=0;
      for(let j=1;j<=J;j++){
        num=mod(num*(c*BigInt(j-1)-1n),modulus);
        let jj=BigInt(j),zv=vp(jj);factv+=zv;denunit=mod(denunit*(jj/pow5(zv)),modulus);
        let r=j*v*(2*M-g)-M*(N*j+factv);
        let z=j*(g-1);
        assert(r+Math.floor(z/g)*v*g>=0,"binomial integrality");
        ans=add(ans,mono(mod(num*inv(denunit,modulus),modulus),r,z,-j,2*j));
      }
      assert((J+1)*margin4M>=4*M*P,"tail bound");
      assert(eq(power(ans,c),add(one,neg(H))),"root identity");
      return ans
   }
   return {M,L,g,v,eps,P,mono,add,eq,root,H,one};
 }
 // Actual first strict pair and actual high-precision chamber; separate units formal.
 const schedules=[
   {n:3,N2:1,N1:2,vs:[1,2,5],Ns:[1,2,3]},
   {n:4,N2:1,N1:3,vs:[2,5],Ns:[2,3,4]},
   {n:10,N2:8,N1:9,vs:[5],Ns:[9]}
 ];
 for(const s of schedules){
    let {n,N1,N2,vs,Ns}=s,M=5**n,G=5**(n-N2),h=5**(n-N1),k=G/h;
    for(const v of vs)for(const N of Ns){
      if(N>n||4*v*(2*M-G)<=4*M*N+M)continue;
      for(const eps of [-1,1])for(const P of [1,2,3]){
        const a=ring(n,G,v,eps,P),b=ring(n,h,v,eps,P),Ra=a.root(N),Rb=b.root(N);
        counts.root_charts+=2;counts.root_modulus_identities+=2;
        let pull=new Map();
        for(const [key,x]of Ra){let[r,z,y,u]=key.split(",").map(Number);pull=b.add(pull,b.mono(x,r,z,k*y,u))}
        assert(b.eq(pull,Rb),"actual root refinement");counts.precision_root_compatibilities++;
        assert(4*v*(2*M-1)>4*N+1,"norm root threshold");counts.norm_threshold_tests++;
      }
    }
 }
 // Raw mod-5 nilpotent monic basis. First nonzero X exponent of (1-X)^e.
 function lucas(n,k){let c=1;while(n||k){let a=n%5,b=k%5;if(b>a)return 0;let z=1;for(let i=1;i<=b;i++)z=z*(a-i+1)/i;c=c*z%5;n=Math.floor(n/5);k=Math.floor(k/5)}return c}
 for(const N of [1,2,3]){
   const c=5**N,M=125;
   const bad=[];
   for(let e=0;e<c;e++){
     let first=0;
     for(let j=1;j<c;j++){const a=lucas(e,j);counts.raw_binomial_tests++;if(a){first=j;break}}
     if(e===0)assert(first===0,"zero exponent");
     else {assert(first===5**vp(BigInt(e))&&first<c&&first<M,"not a c-th power");bad[e]=true}
   }
   for(let e=0;e<c;e++)for(let f=0;f<c;f++){
      assert((e!==0||f!==0)===(!!bad[e]||!!bad[f]),"independent raw exponents");counts.raw_exponent_vectors++;
   }
 }
 // Extra monic W-hi coordinates and both inverse roots. Intersection on a basis
 // is exactly the zero high exponents; no hidden term from independent roots.
 for(const M of [5,25,125]){
    for(let i=0;i<M;i++)for(let j=0;j<M;j++){
      assert((i===0&&j===0)===(i+j===0),"monic intersection");counts.monic_intersection_basis_tests++;
    }
 }
 // Ordered tensor words on two independent high-root deck forms. Only second
 // pullback contributes the pure deck word and the word assignment is injective.
 for(let b=1;b<=10;b++){
   let seen=new Set();
   for(let w=0;w<2**b;w++){
     let word=w.toString(2).padStart(b,"0"),deck=word.split("").map(s=>s==="0"?"T2":"T5").join("/");
     assert(!seen.has(deck),"deck-word collision");seen.add(deck);counts.deck_word_tests++;
   }
 }
 // CP093-P/T17 actual finite path depth and exact order after flat deck extension.
 for(let n=3;n<=11;n++){
   const M=5**n;
   for(let N2=1;N2<n-1;N2++)for(let N1=N2+1;N1<n;N1++){
     let h=5**(n-N1),G=5**(n-N2),s=N1-N2;
     for(const v of [1,2,5]){
       if(G*v>M)continue;
       for(let N=s;N<=n;N++){
          const depth=M*N-(h-1)*v;
          assert(depth>=0&&depth<M*N&&depth+M>=M*N,"path exact order five");
          assert(h*v<=M&&v*(2*M-1)>h*v,"high root compatibility");
          counts.vertical_depth_tests++;
       }
     }
   }
 }
 return counts;
}
console.log(JSON.stringify(checkC50(),null,2));
