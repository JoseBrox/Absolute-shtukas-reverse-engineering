// CP-T01 exact finite diagnostics. Run: node computations/CP-T01/check.js
function check(log) {
  function ok(x){if(!x)throw Error("check failed")}
  function gcd(a,b){while(b){[a,b]=[b,a%b]}return Math.abs(a)}
  function mod(a,n){return ((a%n)+n)%n}
  function vp(x,p){if(x===0n)return Infinity;let n=0;while(x%BigInt(p)===0n){x/=BigInt(p);n++}return n}
  function binom(n,k){let x=1n;for(let i=1;i<=k;i++)x=x*BigInt(n+1-i)/BigInt(i);return x}
  let profiles=0,carries=0,coefficients=0,fourier=0,phases=0;
  for(const N of [2,3,4,5,8,9,16,25]){
    for(let D=0;D<N;D++){
      const g=gcd(N,D);
      const sets=Array.from({length:N},(_,a)=>[...new Set(Array.from({length:N},(_,k)=>mod(D*a*k,N)))]);
      for(let a=0;a<N;a++) for(let k=0;k<N;k++) for(let l=0;l<N;l++){
        let s=mod(D*a*k,N),t=mod(D*a*l,N),u=mod(D*a*(k+l),N);
        ok(s+t-u===N*Math.floor((s+t)/N));carries++;
      }
      for(let m=1;m<=(N<=5?3:2);m++){
        let mx=0, separate=0;
        function walk(aVec,S,gs,sep){
          if(aVec.length===m){let z=Math.max(...S);ok(z===N-gs);mx=Math.max(mx,z);separate=Math.max(separate,sep);profiles++;return;}
          for(let a=0;a<N;a++){
            let H=new Set();for(let x of S)for(let y of sets[a])H.add(mod(x+y,N));
            walk([...aVec,a],H,gcd(gs,D*a),sep+Math.max(...sets[a]));
          }
        }
        walk([],new Set([0]),N,0);ok(mx===N-g&&separate===m*(N-g));
      }
    }
  }
  for(const p of [2,3,5,7]){
    for(let N=p;N<=32;N*=p)for(const u0 of [1,2,1+p,1+p*p,2*p+1]){
      if(u0%p===0)continue;let U=BigInt(u0*u0);
      for(let a=0;a<N;a++){
        let ua=U**BigInt(a),c=ua%BigInt(p),b=Array.from({length:N},(_,i)=>binom(N,i)*c**BigInt(N-i));
        b[0]-=ua;let rn=1,rd=1,first=true;
        for(let i=0;i<N;i++){let v=vp(b[i],p);if(v!==Infinity){ok(v>=1);if(first||v*rd<rn*(N-i)){rn=v;rd=N-i;first=false}}}
        ok(!first&&rn*N>=rd);
        let lam=Array(N).fill(0n);lam[N-1]=1n;
        for(let s=N;s<=5*(N-1);s++)lam.push(-b.reduce((v,bi,i)=>v+bi*lam[s-N+i],0n));
        for(let s=0;s<lam.length;s++){let v=vp(lam[s],p);ok(v===Infinity||v*rd>=rn*(s-N+1));coefficients++}
      }
    }
  }
  for(const [p,N] of [[2,2],[3,3],[2,4],[5,5],[2,8],[3,9]]){
    const phi=N-N/p;
    for(let a=0;a<N;a++)for(let b=0;b<N;b++)for(let c=0;c<N;c++){
      let hist=Array(N).fill(0);for(let i=0;i<N;i++)for(let j=0;j<N;j++)hist[mod(-a*i-b*j+c*mod(i+j,N),N)]++;
      for(let k=N-1;k>=phi;k--){const h=hist[k];for(let z=0;z<p;z++)hist[k-phi+z*N/p]-=h;}
      ok(hist[0]===(a===b&&b===c?N*N:0)&&hist.slice(1).every(x=>x===0));fourier++;
    }
  }
  for(const p of [3,5,7,11,13,17,19]){
    let P=BigInt(p),p2=P*P;let powers=new Set();
    for(let u=1n;u<p2;u++)if(u%P!==0n)powers.add(String(u**P%p2));
    for(let a=1;a<p;a++){ok(!powers.has(String((1n+P)**BigInt(2*a)%p2)));phases++;}
  }
  log({profiles,carries,coefficients,fourier,phases});
}
check(console.log);
