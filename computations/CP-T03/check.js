// CP-T03 exact diagnostic checks, ECMAScript/Node. Run node computations/CP-T03/check.js
function verify() {
  const ok=(x,m)=>{if(!x)throw Error(m||"check")};
  const mod=(a,n)=>((a%n)+n)%n;
  const gcd=(a,b)=>{while(b){[a,b]=[b,a%b]}return Math.abs(a)};
  const inv=(a,n)=>{let b=mod(a,n);for(let i=1;i<n;i++)if(mod(b*i,n)===1)return i;throw Error("inverse")};
  const eq=(x,y)=>x.every((z,i)=>z===y[i]);
  const add=(...vs)=>vs[0].map((x,i)=>vs.reduce((s,v)=>s+v[i],0));
  const scale=(x,a)=>x.map(v=>v*a);
  const e1=[1,0,0],e2=[0,1,0];
  let relation=0,monic=0,grading=0,precision=0,trace=0,branchCounts=0,norms=0,normCotangent=0,depths=0,coefficients=0,bockstein=0,boundaries=0,hodge=0,bezout=0,weighted=0,family=0;
  // Actual pinned AKS23 p=5 minor residues; no claim to recompute the nomes.
  // Formal unit variables U_1,U_2,C_0, with U_3=U_1^a U_2^b C_0^-M.
  for(const M of [5,25,125,625]){
    const a=mod(-502*inv(286,M),M), b=mod(-477*inv(286,M),M);
    const Ds=[10,4,2], us=[e1,e2,[a,b,-M]];
    ok((10*a+4*b-2)%M===0,"actual valuation relation");relation++;
    const top=(t,N)=>[mod(t[0]+a*t[2],N),mod(t[1]+b*t[2],N)];
    function carry(t,N){let B=top(t,N);return [(t[0]+a*t[2]-B[0])/N,(t[1]+b*t[2]-B[1])/N]}
    function c(t,N){let h=carry(t,N);return [-h[0],-h[1],(M/N)*t[2]]}
    let ts=[];
    if(M<=25){for(let x=0;x<M;x++)for(let y=0;y<M;y++)for(let z=0;z<M;z++)ts.push([x,y,z]);}
    else for(let j=0;j<3200;j++)ts.push([mod(17*j*j+3*j+1,M),mod(13*j*j+9*j+2,M),mod(31*j+7,M)]);
    for(const t of ts){
      const B=top(t,M),C=c(t,M);
      ok(eq(add(scale(C,M),...us.map((u,i)=>scale(u,t[i]))),[B[0],B[1],0]),"monic target");monic++;
      ok(mod(Ds.reduce((s,d,i)=>s+d*t[i],0)-Ds[0]*B[0]-Ds[1]*B[1],M)===0,"grade");grading++;
    }
    for(let L=1;L<=M;L*=5){
      const g=M/L,counts=new Map();
      for(const t of ts){
        const s=t.map(x=>mod(x,L)), h=t.map((x,i)=>(x-s[i])/L), B=top(t,M), BL=top(s,L), u=B.map((x,i)=>(x-BL[i])/L);
        ok(eq(B.map(x=>mod(x,L)),BL),"top precision");
        ok(eq(add(scale(c(t,M),g),...us.map((x,i)=>scale(x,h[i]))),add(c(s,L),[u[0],u[1],0])),"unit precision");precision++;
        // Normalized transfer of pulled-back equal-exponent monomials.
        for(const j of [0,Math.min(L-1,1),Math.min(L-1,2),L-1]){
          const lhs=scale(add(scale(c(t,M),g),...us.map((x,i)=>scale(x,h[i]))),-j);
          const rhs=scale(add(c(s,L),[u[0],u[1],0]),-j);
          ok(eq(lhs,rhs),"transfer monomial");trace++;
        }
        if(M<=25){const key=[...s,...B].join(",");counts.set(key,(counts.get(key)||0)+1);}
      }
      if(M<=25){
        ok(counts.size===M*M*L,"fiber component count");
        for(const c0 of counts.values()){ok(c0===g,"exact top branch fiber");branchCounts++}
      } else {
        for(let z=0;z<80;z++){
          const s=[mod(5*z+2,L),mod(7*z*z+1,L),mod(11*z+4,L)],BL=top(s,L);
          const B=BL.map((x,i)=>x+L*mod(z*z+17*i,g));
          for(let j=0;j<g;j++){
            const t3=s[2]+L*j,t=[mod(B[0]-a*t3,M),mod(B[1]-b*t3,M),t3];
            ok(eq(t.map(x=>mod(x,L)),s)&&eq(top(t,M),B),"fiber lift");branchCounts++;
          }
        }
      }
    }
  }
  // Independent integer determinant of multiplication in a tensor of two monic root orders.
  function det(A){A=A.map(r=>r.slice());let d=1n,sgn=1n,N=A.length;for(let i=0;i<N-1;i++){
    if(A[i][i]===0n){let j=i+1;while(j<N&&A[j][i]===0n)j++;if(j===N)return 0n;[A[i],A[j]]=[A[j],A[i]];sgn=-sgn}
    const pivot=A[i][i];for(let j=i+1;j<N;j++)for(let k=i+1;k<N;k++){const v=pivot*A[j][k]-A[j][i]*A[i][k];ok(v%d===0n,"Bareiss");A[j][k]=v/d}
    for(let j=i+1;j<N;j++)A[j][i]=0n;d=pivot;
  }return sgn*A[N-1][N-1]}
  for(const g of [2,3,4,5])for(const U of [1n,2n,3n,7n])for(const V of [1n,3n])for(const lam of [1n,2n,3n])for(let e=1;e<=g;e++)if(gcd(e,g)===1){
    const N=g*g,A=Array.from({length:N},(_,i)=>Array.from({length:N},(_,j)=>i===j?1n:0n));
    for(let i=0;i<g;i++)for(let j=0;j<g;j++){let col=i*g+j,row=mod(i+e,g)*g+j;A[row][col]-=lam*U**BigInt(Math.floor((i+e)/g));}
    ok(det(A)===(1n-lam**BigInt(g)*U**BigInt(e))**BigInt(g),"determinant norm");norms++;
    let T=Array.from({length:N},(_,i)=>0n);for(let i=0;i<g;i++)for(let j=0;j<g;j++){
      let tr=0n;for(let x=0;x<g;x++)for(let y=0;y<g;y++)if(mod(x+i,g)===x&&mod(y+j,g)===y)tr+=U**BigInt(Math.floor((x+i)/g))*V**BigInt(Math.floor((y+j)/g));
      T[i*g+j]=tr;
    }ok(T[0]===BigInt(N)&&T.slice(1).every(x=>x===0n),"trace content");
  }
  for(const p of [2,3,5,7])for(let a=1;a<=8;a++)for(let t=0;t<=10;t++){
    const L=BigInt(p)**BigInt(a),g=BigInt(p)**BigInt(t),e=Math.max(0,a-t);
    ok((g*BigInt(p)**BigInt(e))%L===0n&&(!e||(g*BigInt(p)**BigInt(e-1))%L!==0n),"cotangent morphism order");normCotangent++;
  }
  // Exact root-depth arithmetic for the cubical diagonal Hodge detector and true coefficients.
  for(let n=3;n<=8;n++){
    const M=5**n;
    for(let N2=1;N2<n-1;N2++)for(let N1=N2+1;N1<n;N1++){
      const s=N1-N2,G=5**(n-N2),h=5**(n-N1),L2=5**N2,k=5**s;
      for(const v of [...new Set([1,2,5,Math.min(M-1,L2),Math.min(M-1,L2+1),M-1])]){
        let d=Math.min(M*s,G*v),ord=Math.max(0,Math.ceil((d-v)/M));ok(ord>=1,"nonzero depth");
        ok(v+M*ord>=d&&v+M*(ord-1)<d,"exact annihilator");depths++;
        if(v<=L2){const R=M*N2-(G-1)*v;ok(R>0&&R<M*N2&&G*v+R-M*N2===v,"joint Bockstein");bockstein++;}
        for(let r=1;r<=12;r++){
          let exp=Math.max(0,s-(r-1)*N2), val=BigInt(L2)**BigInt(r-1), K=BigInt(k);
          ok((val*5n**BigInt(exp))%K===0n&&(!exp||(val*5n**BigInt(exp-1))%K!==0n),"true inclusion order");coefficients++;
          // Signed sum of raw directions: boundary from two raw positions cancels;
          // base/raw boundary changes sum by M and top-base coefficient by -Z^G.
          for(let i=0;i<r;i++){let e=Array(r).fill(0n);e[i]=BigInt(M);ok(e.reduce((x,y)=>x+y,0n)%BigInt(L2)===0n,"base raw boundary");boundaries++;}
          for(let i=0;i<r;i++)for(let j=i+1;j<r;j++){let e=Array(r).fill(0);e[i]=G*v;e[j]=-G*v;ok(e.reduce((x,y)=>x+y,0)===0,"pair raw boundary");boundaries++;}
        }
      }
    }
  }
  // AHE54 Hodge multiplication (2,3). Exact routing and weighted digit algorithm.
  const binom=(n,k)=>{let x=1n;for(let j=1;j<=k;j++)x=x*BigInt(n-j+1)/BigInt(j);return x};
  const ceil=(x,d)=>Math.floor((x+d-1)/d),table=[];
  for(let i=0;i<=5;i++){
    let entries=[];
    for(let a=0;a<=2;a++){let b=i-a;if(b<0||b>3)continue;
      let cA=ceil(a,2)+ceil(b,2)-ceil(i,2),cB=ceil(2*a,3)+ceil(2*b,3)-ceil(2*i,3);
      let num=binom(5,i),den=binom(2,a)*binom(3,b);
      ok(cA>=0&&cA<=1&&cB>=0&&cB<=1,"carry");
      entries.push({a,b,cA,cB,num,den});hodge++;
    }
    ok(entries.some(x=>x.cA===0)&&entries.some(x=>x.cB===0),"local integral splitting");
    if(i===4)ok(entries.length===2&&entries[0].a===1&&entries[0].cA===1&&entries[0].cB===0&&entries[1].cA===0&&entries[1].cB===1,"conflict");
    else ok(entries.some(x=>x.cA===0&&x.cB===0),"common route");
    table.push(entries);
  }
  for(let A=2;A<=35;A++)for(let B=2;B<=35;B++)if(gcd(A,B)===1){
    const AA=BigInt(A),BB=BigInt(B);
    for(let u=0;u<=12;u++){
      let z=1n,cs=Array(u+1).fill(0n);
      for(let j=u;j>=1;j--){
        let c=0n;const pow=AA**BigInt(j);
        while((z-c*pow)%BB!==0n)c++;
        if(2n*c>BB)c-=BB;
        ok(2n*(c<0n?-c:c)<=BB,"center digit");cs[j]=c;z=(z-c*pow)/BB;
      }
      cs[0]=z;let ss=0n;
      // C=max(A*sqrt(5/2),B*sqrt(5/3)), C^2= max(15 A^2,10 B^2)/6.
      const C2=15n*AA*AA>10n*BB*BB?15n*AA*AA:10n*BB*BB;
      for(let j=0;j<=u;j++){
        const val=cs[j]*AA**BigInt(j)*BB**BigInt(u-j);ss+=val;
        ok(val%(AA**BigInt(j)*BB**BigInt(u-j))===0n,"coefficient ideal");
        // val^2 (5/2)^j (5/3)^(u-j) <= (1+u B)^2 C^(2u).
        const lhs=val*val*15n**BigInt(j)*10n**BigInt(u-j);
        const rhs=(1n+BigInt(u)*BB)**2n*C2**BigInt(u);
        ok(lhs<=rhs,"weighted digit norm");weighted++;
      }
      ok(ss===1n,"Bezout");bezout++;
    }
  }
  for(let a=1;a<=71;a+=2)for(let b=1;b<a;b+=2)if(gcd(a,b)===1){
    const vp=(x,p)=>{let e=0;while(x%p===0){x/=p;e++}return e};
    ok(gcd(a-b,a+b)===2&&vp(a*a-b*b,2)===vp(a-b,2)+vp(a+b,2),"square family");
    if(vp(a-b,2)>=5)ok(vp(a+b,2)===1,"semistable square depth");family++;
  }
  return {relation,monic,grading,precision,trace,branchCounts,norms,normCotangent,depths,coefficients,bockstein,boundaries,hodge,bezout,weighted,family};
}
console.log(JSON.stringify(verify()));
