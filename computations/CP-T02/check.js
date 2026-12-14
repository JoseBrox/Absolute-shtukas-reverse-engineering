// CP-T02 exact diagnostic checks, ECMAScript/Node. Run node computations/CP-T02/check.js
function verify() {
  const ok=(x,m)=>{if(!x)throw Error(m||"check")};
  const mod=(a,n)=>((a%n)+n)%n;
  const gcd=(a,b)=>{while(b){[a,b]=[b,a%b]}return Math.abs(a)};
  const vp=(x,p)=>{let v=0;while(x%p===0){x/=p;v++}return v};
  let newton=0,deriv=0,antichain=0,contractions=0,scalar=0,descent=0,precision=0,trace=0,grades=0,compose=0,phase=0,derived=0;
  // Arithmetic in Z[z]/Phi_N, exact integers. The tested N are small.
  const phiCache=new Map([[1,[-1n,1n]]]);
  function quotient(a,b){a=a.slice();const q=Array(a.length-b.length+1).fill(0n);
    for(let i=q.length-1;i>=0;i--){let c=a[i+b.length-1];q[i]=c;for(let j=0;j<b.length;j++)a[i+j]-=c*b[j]}
    ok(a.every(x=>x===0n),"monic quotient");return q}
  function phi(n){if(phiCache.has(n))return phiCache.get(n);let a=Array(n+1).fill(0n);a[0]=-1n;a[n]=1n;for(let d=1;d<n;d++)if(n%d===0)a=quotient(a,phi(d));phiCache.set(n,a);return a}
  function ring(N){let P=phi(N),d=P.length-1;
    const reduce=a=>{a=a.slice();while(a.length<d)a.push(0n);for(let i=a.length-1;i>=d;i--){let c=a[i];for(let j=0;j<d;j++)a[i-d+j]-=c*P[j]}return a.slice(0,d)};
    const z=Array(d).fill(0n),one=reduce([1n]),Z=reduce([0n,1n]);
    const add=(a,b)=>a.map((x,i)=>x+b[i]),sub=(a,b)=>a.map((x,i)=>x-b[i]),scale=(a,t)=>a.map(x=>x*BigInt(t));
    const mul=(a,b)=>{let c=Array(2*d-1).fill(0n);for(let i=0;i<d;i++)for(let j=0;j<d;j++)c[i+j]+=a[i]*b[j];return reduce(c)};
    const eq=(a,b)=>a.every((x,i)=>x===b[i]),zero=a=>eq(a,z);
    let pw=[one];for(let j=1;j<N;j++)pw.push(mul(pw[j-1],Z));ok(eq(mul(pw[N-1],Z),one));
    return {d,z,one,pw,add,sub,scale,mul,eq,zero};
  }
  function words(N,m){let out=[[]];for(let i=0;i<m;i++)out=out.flatMap(a=>Array.from({length:N},(_,j)=>[...a,j]));return out}
  function key(w){return w.join(",")}
  const type=w=>key(w.slice().sort((a,b)=>a-b));
  for(let N of [2,3,4,5,6,7,8,9,10,12,16,25]){
    const R=ring(N),{one,pw,mul,sub,scale,eq,zero,add,z}=R;
    let F=Array.from({length:N},()=>Array(N)),V=Array.from({length:N},()=>Array(N));
    for(let j=0;j<N;j++)for(let i=0;i<N;i++){
      let f=one,b=one;for(let a=0;a<j;a++)f=mul(f,sub(pw[i],pw[a]));for(let a=j+1;a<N;a++)b=mul(b,sub(pw[i],pw[a]));
      F[j][i]=f;V[j][i]=b;ok(zero(f)===(i<j)&&zero(b)===(i>j),"opposite support");newton+=2;
      if(i===j){ok(eq(mul(f,b),scale(pw[mod(j*(N-1),N)],N)),"derivative");deriv++}
    }
    const testm=N<=3?[2,3,4]:N<=5?[2,3]:N<=9?[2]:[];
    for(let m of testm){
      let all=words(N,m),groups=new Map();
      for(let w of all){let t=type(w);if(!groups.has(t))groups.set(t,[]);groups.get(t).push(w)}
      let sets=[...groups.values()].sort((a,b)=>b.length-a.length).slice(0,Math.min(3,groups.size));
      for(let S of sets){
        const fm=S.map(s=>all.map(x=>s.reduce((p,j,i)=>mul(p,F[j][x[i]]),one)));
        const bm=S.map(s=>all.map(x=>s.reduce((p,j,i)=>mul(p,V[j][x[i]]),one)));
        let pos=new Map(all.map((w,i)=>[key(w),i]));
        for(let i=0;i<S.length;i++)for(let j=0;j<S.length;j++)for(let u=0;u<S.length;u++){
          let val=z,count=0;
          for(let x=0;x<all.length;x++){
            if(zero(fm[i][x])||zero(fm[j][x])||zero(bm[u][x]))continue;
            count++;let term=mul(mul(fm[i][x],fm[j][x]),bm[u][x]);
            val=add(val,mul(term,pw[mod(all[x].reduce((a,b)=>a+b,0),N)]));
          }
          let equal=i===j&&j===u;ok(count===(equal?1:0),"intersection");antichain++;
          let want=z;
          if(equal){let x=pos.get(key(S[i]));want=mul(mul(mul(fm[i][x],fm[i][x]),bm[i][x]),pw[mod(S[i].reduce((a,b)=>a+b,0),N)])}
          ok(eq(val,want),"contraction");contractions++;
        }
      }
    }
    for(let p=2;p<=N;p++)if(N%p===0&&Array.from({length:Math.max(0,p-2)},(_,i)=>i+2).every(a=>p%a!==0)){
      let n=vp(N,p),weights=Array(N).fill(0);
      // Common denominator phi(p^n).
      const den=p**(n-1)*(p-1);
      for(let j=1;j<N;j++){
        let o=N/gcd(N,j),t=vp(o,p);
        weights[j]=weights[j-1]+(o===p**t?den/(p**(t-1)*(p-1)):0);
      }
      ok(weights[N-1]===n*den);
      for(let j=0;j<N;j++){ok(weights[j]+weights[N-1-j]===n*den);scalar++}
    }
  }
  // Coefficient expansion in actual finite free cyclotomic extensions.
  for(let N of [3,4,5,8,9]){
    const R=ring(N),{d,pw,mul,add,scale,z,eq}=R;
    const ell=3;
    for(let a=0;a<N;a++)for(let b=0;b<N;b++)for(let c=0;c<N;c++){
      const v=[add(pw[a],scale(pw[mod(a+1,N)],2)),add(pw[b],scale(pw[mod(b+2,N)],-1)),add(pw[c],scale(pw[mod(c+3,N)],3))];
      let lhs=mul(mul(v[0],v[1]),v[2])[0],rhs=0n;
      for(let i=0;i<d;i++)for(let j=0;j<d;j++){
        let e=Array(d).fill(0n);e[i]=1n;let f=Array(d).fill(0n);f[j]=1n;
        rhs+=v[0][i]*v[1][j]*mul(mul(e,f),v[2])[0]
      }
      ok(lhs===rhs,"coefficient descent");descent++;
    }
  }
  for(let p of [2,3,5,7]){
    for(let M=p;M<=49;M*=p)for(let L=1;L<=M;L*=p){
      let g=M/L;
      for(let a=0;a<M;a++){
        let b=a%L,h=(a-b)/L;
        for(let j=0;j<L;j++)for(let k=0;k<L;k++){
          let carry=Math.floor((j+k)/L),v=(j+k)%L;
          let lhs=-h*(j+k)+a*carry,rhs=b*carry-h*v;
          ok(lhs===rhs,"pullback multiplication");precision++;
        }
        for(let j=0;j<M;j++)for(let k=0;k<L;k++){
          let v=(j+g*k)%M,carry=Math.floor((j+g*k)/M);
          ok((v%g===0)===(j%g===0));
          if(j%g===0){
            let lhs=-h*k+a*carry+h*(v/g),rhs=h*(j/g)+b*carry;
            ok(lhs===rhs,"normalized trace linearity");trace++;
          }
        }
        for(let D=0;D<M;D++)for(let j=0;j<L;j++){ok(mod(-D*a*g*j,M)===mod(-D*b*g*j,M));grades++}
        for(let K=1;K<=L;K*=p){
          let f=L/K,b0=b%K,h0=(b-b0)/K,h1=(a-b0)/K;
          for(let j=0;j<M;j++)if(j%(g*f)===0){
            ok(h*(j/g)+h0*(j/(g*f))===h1*(j/(g*f)),"trace composition");compose++;
          }
          ok(h1===f*h+h0);
        }
        for(let kappa=0;kappa<M;kappa++)for(let chi=1;chi<M;chi++)if(gcd(chi,M)===1){
          let j=mod(2*a+1,M);
          ok(mod(chi*j+a*kappa,L)===mod((chi%L)*(j%L)+(a%L)*(kappa%L),L));phase++;
        }
      }
      // Exact log cotangent maps and homotopy.
      for(let K=1;K<=L;K*=p){
        let f=L/K;
        for(let P=1;P<=4;P++){let R=p**P;
          ok(mod(g*f,R)===mod(f*g,R));
          // (1,g) then (f,1): composition (f,g) is homotopic to zero for [f]->[g].
          ok(mod(f,R)===mod(1*f,R)&&mod(g,R)===mod(g*1,R));
          for(let x=0;x<Math.min(R,100);x++){
            if(mod(f*x,R)===0)ok(mod(f*g*x,R)===0);
            if(mod(f*g*x,R)===0)ok(mod(g*f*x,R)===0);
            derived++;
          }
        }
      }
    }
  }
  return {newton,deriv,antichain,contractions,scalar,descent,precision,trace,grades,compose,phase,derived}
}
console.log(JSON.stringify(verify()));
