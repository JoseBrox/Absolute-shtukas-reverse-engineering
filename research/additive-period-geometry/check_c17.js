function checkC17(){
  let n=0, g=0, s=0; const ok=(x)=>{if(!x)throw Error("assertion failed");n++};
  for(const q of [4n,8n,9n,16n,25n]){
    const mod=x=>((x%q)+q)%q; const gcd=(a,b)=>b===0n?a:gcd(b,a%b);
    for(let t=0n;t<q;t++){
      const A=[];for(let a=0n;a<q;a++)if(gcd(mod(1n+t*a),q)===1n)A.push(a);
      const mul=(a,b)=>mod(a+b+t*a*b);
      for(const a of A)for(const b of A){
        ok(mod(1n+t*mul(a,b))===mod((1n+t*a)*(1n+t*b)));g++;
        for(const c of A){ok(mul(mul(a,b),c)===mul(a,mul(b,c)));g++}
        for(const m of [2n,4n,8n]){let u=0n;for(let j=0n;j<m;j++)u=mul(u,b);
          ok(mod(1n+t*mul(a,u))===mod((1n+t*a)*(1n+t*b)**m));g++}
      }
    }
  }
  for(let e=1n;e<=24n;e++){
    const q=2n**e;const mod=x=>((x%q)+q)%q;
    const square=([a,b])=>[mod(a*a-b*b),mod(2n*a*b-b*b)];
    for(let a=0n;a<16n;a++)for(let b=0n;b<16n;b++){
      let v=[mod(1n+2n*a),mod(2n*b)];
      for(let j=1n;j<e;j++){v=square(v);ok((v[0]-1n)%(2n**(j+1n))===0n&&v[1]%(2n**(j+1n))===0n);s++}
      ok(v[0]===1n&&v[1]===0n);s++;
    }
    if(e>=3n){let v=[1n,2n];for(let j=0n;j<e-2n;j++)v=square(v);ok(v[0]!==1n||v[1]!==0n);s++;v=square(v);ok(v[0]===1n&&v[1]===0n);s++;}
  }
  return {assertions:n,group:g,nilpotent:s};
}
console.log(JSON.stringify(checkC17()));
