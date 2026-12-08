// CP-C15 exact finite algebraic tests. Not period-ring or cohomology verification.
function run() {
 const counts={contraction:0,recurrence:0,unitSymbols:0,evenCoefficients:0,activeMinors:0,diagonalWedges:0};
 function check(ok,key){if(!ok)throw new Error(key);counts[key]++}
 function choose(n,j){if(j<0||j>n)return 0n;let c=1n;for(let i=1;i<=j;i++)c=c*BigInt(n+1-i)/BigInt(i);return c}
 function fall(n,j){return choose(n,j)*Array.from({length:j},(_,i)=>BigInt(i+1)).reduce((a,b)=>a*b,1n)}
 function gcd(a,b){while(b)[a,b]=[b,a%b];return a<0n?-a:a}
 function val(a,p){if(!a)return Infinity;a=a<0n?-a:a;let v=0;while(a%p===0n){a/=p;v++}return v}
 function mod(x,m){return (x%m+m)%m}
 function inv(x,m){let a=mod(x,m),b=m,u=1n,v=0n;while(b){let q=a/b;[a,b]=[b,a-q*b];[u,v]=[v,u-q*v]}if(a!==1n)throw Error("inverse");return mod(u,m)}
 for(let k=0;k<=40;k++){let n=k+2;
  for(let j=0;j<=k;j++){check(fall(n-j,2)*fall(n,j)===fall(n,2)*fall(k,j),"contraction")}
  for(let j=1;j<=n-1;j++)for(let m=1;m<=31;m++)check(BigInt(n-j+1)*fall(n,j-1)*BigInt(m)**BigInt(j+1)===fall(n,j)*BigInt(m)**BigInt(j+1),"recurrence");
 }
 for(let p0 of [2,3,5,7]){let p=BigInt(p0),m=p**3n;
  for(let z=0n;z<m;z+=p)for(let a=0n;a<m;a++){
   let f=mod(1n+z*a,m);check(gcd(f,m)===1n,"unitSymbols");
   if(a%p===0n){let b=mod((a-1n)*inv(1n+z,m),m),g=mod(1n+z*b,m);
    check(gcd(b,m)===1n&&gcd(g,m)===1n&&mod((1n+z)*g-f,m)===0n,"unitSymbols");
   }
  }
 }
 const N=48;
 let lcm=1n;for(let n=1;n<=N;n++)lcm=lcm*BigInt(n)/gcd(lcm,BigInt(n));
 function sigma(n,k){let s=0n;for(let r=1;r<=n;r++)if(n%r===0)s+=BigInt(r)**BigInt(k+1);return s}
 function series(t,k,j,D){let f=0n,g=0n,tf=1n,tg=1n;
  for(let n=1;n<=N;n++){tf*=t;tg*=t*t;let m=n,a=0;while(m%2===0){m/=2;a++}
   if(a===0)f+=sigma(n,k)*tf*(D/BigInt(n)**BigInt(j+1));
   let coef=2n**BigInt(a*(k-j))*sigma(m,k)*(D/BigInt(m)**BigInt(j+1));
   let orig=sigma(n,k)*(D/BigInt(n)**BigInt(j+1));
   if(a>0)orig-=sigma(n/2,k)*(D/BigInt(n)**BigInt(j+1));
   check(coef===orig,"evenCoefficients");
   g+=coef*tg;
  }
  return [f,g];
 }
 for(let p0 of [2,3,5,7,11,13,17,19]){let p=BigInt(p0);
  for(let k of [4,6,8,12,16,24,32])for(let d=1;d<=4;d++)for(let r=1;r<=3;r++){if(r%p0===0)continue;
   let t=p**BigInt(d)*BigInt(r),D=lcm**3n;
   let j=(p0===3&&d===1)?2:1;
   let [f0,g0]=series(t,k,0,D),[fj,gj]=series(t,k,j,D);
   let minor=f0*(-3n*2n**BigInt(k-j-1)*gj)-fj*(-3n*2n**BigInt(k-1)*g0);
   let expected=p0===2?3*d+k-2:p0===3&&d===1?3:3*d+(p0===3?1:0);
   check(val(minor,p)-2*val(D,p)===expected,"activeMinors")
  }
 }
 for(let p0 of [7,11,13,17,19]){let p=BigInt(p0);
  for(let k of [4,6,8,10,12]){if(p0<=k+2)continue;
   for(let d of [k+2,k+3]){let t=p**BigInt(d),D=lcm**BigInt(k+1),Den=2n*D*p**BigInt(k+1),s=d-k-1,va=2*d-k-1,x=[],z=[];
    for(let j=0;j<=k;j++){let [f,g]=series(t,k,j,D);
     x.push(2n*f*p**BigInt(k-j));z.push(-3n*2n**BigInt(k-j)*g*p**BigInt(k-j));
    }
    check(Math.min(...x.map(v=>val(v,p)-val(Den,p)))===s,"diagonalWedges");
    let cancel=mod(-3n*inv(2n,p),p);
    for(let nu of [0,1,va-1,va,va+1,va+3,Infinity])for(let c of [1n,2n,cancel]){
     let zz=z.slice();if(nu!==Infinity)zz[k]+=Den*c*p**BigInt(nu);
     let b=Infinity;for(let i=0;i<k;i++)for(let j=i+1;j<=k;j++)b=Math.min(b,val(x[i]*zz[j]-x[j]*zz[i],p)-2*val(Den,p)-s);
     let expected=nu<va?nu+1:nu>va?va+1:va+(mod(c-cancel,p)===0n?2:1);
     check(b===expected,"diagonalWedges");
    }
   }
  }
 }
 return counts;
}
console.log(JSON.stringify(run(), null, 2));
