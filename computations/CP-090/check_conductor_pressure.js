// CP090: exact Newton evaluation exponents, symmetry, orbit-intersection controls and AP209 necessary window.
// Arithmetic finite diagnostics, not a test of all restrictions or actual original higher maps.
function check() {
  const ok=(b,msg)=>{if(!b)throw Error(msg)};
  const vp=(x,p)=>{let v=0;while(x%p===0){x/=p;v++}return v};
  let out={profiles:0,triangularValuations:0,dualSymmetry:0,determinants:0,selectedInterpolation:0,orbitCases:0,orbitMembers:0,nontrivialInvariantSets:0,parameterWindows:0,firstWindow:null};
  for(let p of [2,3,5,7,11])for(let n=1;p**n<=81;n++){
    let N=p**n,phi=N-N/p,w=[0];
    for(let i=1;i<N;i++)w.push(w[i-1]+p**vp(i,p));
    ok(w[N-1]===n*phi,"conductor");
    out.profiles++;
    let s=0;
    for(let j=0;j<N;j++){
      ok(w[j]+w[N-1-j]===n*phi,"dual weight");out.dualSymmetry++;s+=w[j];
      for(let r=j;r<N;r++){
        let a=0;for(let i=0;i<j;i++)a+=p**vp(r-i,p);
        ok(a>=w[j]&&(r!==j||a===w[j]),"Newton denominator");out.triangularValuations++;
      }
    }
    ok(2*s===N*n*phi,"mean");
    let vd=0;for(let i=0;i<N;i++)for(let j=i+1;j<N;j++)vd+=p**vp(j-i,p);
    ok(vd===s,"Vandermonde determinant");out.determinants++;
    // Arbitrary row subsets, checked using the actual zero pattern and normalized
    // evaluation divisibilities in a product of two monic root grids.
    if(N<=25){let I=[];for(let i=0;i<N;i++)for(let j=0;j<N;j++)
       if((i*3+j*5)%7<3&&w[i]+w[j]<=n*phi)I.push([i,j]);
       for(let a=0;a<I.length;a++)for(let b=0;b<I.length;b++){
         let [r0,r1]=I[a],[c0,c1]=I[b];
         let nz=r0>=c0&&r1>=c1;if(nz){ok(a>=b,"lex triangular");
         let v=0;for(let t=0;t<c0;t++)v+=p**vp(r0-t,p);
         for(let t=0;t<c1;t++)v+=p**vp(r1-t,p);
         ok(v>=w[c0]+w[c1],"product denominator");
         if(a===b)ok(v===w[c0]+w[c1],"unit diagonal");}
         else ok(a!==b,"zero diagonal");out.selectedInterpolation++;
       }
    }
  }
  // Test orbit-intersection construction for the full ambient affine Tate
  // permutation group; this is a superset, not an assertion of actual image.
  for(let [p,n,m] of [[2,1,4],[2,2,3],[3,1,3],[3,2,2],[5,1,2],[5,1,3]]){
    let N=p**n,phi=N-N/p,w=[0];for(let i=1;i<N;i++)w.push(w[i-1]+p**vp(i,p));
    let G=[];for(let u=1;u<N;u++)if(u%p)for(let k=0;k<N;k++)G.push([u,k]);
    let b=N*N,total=b**m;
    function weight(id){let s=0;for(let i=0;i<m;i++){s+=w[id%N];id=Math.floor(id/b)}return s}
    function act(id,u,k){let res=0,mult=1;for(let i=0;i<m;i++){let d=id%b,a=Math.floor(d/N),x=d%N;res+=mult*(a*N+(u*x+a*k)%N);id=Math.floor(id/b);mult*=b}return res}
    for(let budget of [Math.floor(m*n*phi/2),Math.floor(3*m*n*phi/4),m*n*phi]){
      let inS=Array(total).fill(false),low=0,sz=0,orbits=0,vis=new Set();
      for(let x=0;x<total;x++){
        if(weight(x)<=budget)low++;
        inS[x]=G.every(([u,k])=>weight(act(x,u,k))<=budget);
        if(inS[x])sz++;
      }
      ok(sz>=Math.max(0,total-G.length*(total-low)),"union bound");
      for(let x=0;x<total;x++)if(inS[x]&&!vis.has(x)){
        orbits++;
        for(let [u,k] of G){let y=act(x,u,k);ok(inS[y],"stable orbit");vis.add(y);out.orbitMembers++}
      }
      ok(vis.size===sz&&orbits*G.length>=sz,"orbit count");
      if(sz>0&&sz<total)out.nontrivialInvariantSets++;out.orbitCases++;
    }
  }
  // Exact necessary first AP209 parameter window, not a nonvanishing test.
  for(let n=3;n<=8;n++)for(let N1=2;N1<n;N1++)for(let N2=1;2*N2<=N1;N2++){
    let M=5**n,g=5**(n-N1),L=5**N1;
    let necessary=4*g*N2<4*N1+1;
    if(necessary&&!out.firstWindow)out.firstWindow={n,N1,N2,M,g,L};
    if(n<=5)ok(!necessary,"first feasible geometry");
    out.parameterWindows++;
  }
  ok(out.firstWindow.n===6&&out.firstWindow.N1===5&&out.firstWindow.N2===1,"first candidate");
  let M=15625,v=M+2,N1=5,N2=1,L=3125,s=N1-N2;
  ok(2*v<=M*N1&&v>M*N2&&4*v<=L*(4*N1+1)&&v%5&&v<2*M,"explicit AP209 candidate");
  out.firstWindow={...out.firstWindow,v,ell:v,projectedOrder:5**(Math.min(s,Math.ceil(v/M))-N2)};
  return out;
}
console.log(JSON.stringify(check(),null,2));
