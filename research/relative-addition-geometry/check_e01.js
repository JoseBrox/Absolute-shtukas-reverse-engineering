// Exact elementary checks for RA8–RA9; run with node check_e01.js.
function mod(a,m){return (a%m+m)%m}
function inv(a,m){let x=0n,y=1n,b=m;a=mod(a,m);while(a){let q=b/a;[b,a]=[a,b%a];[x,y]=[y,x-q*y]}if(b!==1n)throw Error("nonunit");return mod(x,m)}
function pow(a,n,m){let r=1n;while(n){if(n%2n)r=r*a%m;a=a*a%m;n/=2n}return r}
function gcd(a,b){while(b)[a,b]=[b,a%b];return a}
let family=0,orders=0;
for(let N=0n;N<1000n;N++){let a=5n+125n*31n*3n*41n*N,b=a+31n,c=a+b;if(gcd(a,c)!==1n||a%5n||b%3n||c%41n)throw Error("family");let x=mod(a*inv(c,125n),125n);let z=mod((a/5n)**2n*inv(c*c*256n,25n)*(1n-x)**2n*inv((1n-x+x*x)**3n,25n),25n);if(z!==21n)throw Error("nome");family++}
for(let p of [2n,3n,5n,7n,11n]){let a=p===2n?2n:1n;for(let n=1n;n<=6n;n++)for(let m=a;m<=n+a+2n;m++){let M=p**(n+a),w=mod(1n+p**m,M),e=0n;while(w!==1n){w=pow(w,p,M);e++}if(e!==(n+a>m?n+a-m:0n))throw Error("order");orders++}}
console.log({family,orders})
