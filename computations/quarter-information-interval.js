const assert=(x,s)=>{if(!x)throw Error(s)};
function gcd(a,b){if(a<0n)a=-a;while(b){[a,b]=[b,a%b]}return a}
function Q(a,b=1n){a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}const g=gcd(a,b);return[a/g,b/g]}
const A=(x,y)=>Q(x[0]*y[1]+y[0]*x[1],x[1]*y[1]);
const S=(x,y)=>A(x,Q(-y[0],y[1]));
const M=(x,y)=>Q(x[0]*y[0],x[1]*y[1]);
const D=(x,y)=>Q(x[0]*y[1],x[1]*y[0]);
const P=(x,n)=>Q(x[0]**BigInt(n),x[1]**BigInt(n));
const lt=(x,y)=>x[0]*y[1]<y[0]*x[1];
function logInterval(n,N=70){const x=Q(n-1,n+1);let a=Q(0);for(let k=0;k<N;k++)a=A(a,D(M(Q(2),P(x,2*k+1)),Q(2*k+1)));const r=D(M(Q(2),P(x,2*N+1)),M(Q(2*N+1),S(Q(1),P(x,2))));return[a,A(a,r)]}
function info(rho,N=35){let a=Q(0);for(let k=1;k<=N;k++)a=A(a,D(P(rho,2*k),Q((2*k)*(2*k-1))));const r=D(P(rho,2*N+2),M(Q((2*N+2)*(2*N+1)),S(Q(1),P(rho,2))));return[a,A(a,r)]}
const hv=logInterval(2),gv=logInterval(3);
const s=[S(M(Q(2),hv[0]),M(Q(3,4),gv[1])),S(M(Q(2),hv[1]),M(Q(3,4),gv[0]))];
const upper=[S(M(Q(3,2),hv[0]),M(Q(3,4),gv[1])),S(M(Q(3,2),hv[1]),M(Q(3,4),gv[0]))];
const one=[S(M(Q(7,6),hv[0]),M(Q(5,8),gv[1])),S(M(Q(7,6),hv[1]),M(Q(5,8),gv[0]))];
let series=upper.map(x=>M(Q(1,2),x));
for(let j=1;j<=4;j++){const r=Q(1,3n**(2n**BigInt(j-1)));const v=info(r);series=series.map((x,k)=>A(x,M(Q(1,2n**BigInt(j+1)),v[k])))}
const rt=Q(1,3n**16n);
series[1]=A(series[1],D(P(rt,2),M(Q(64),S(Q(1),P(rt,2)))));
const r=Q(27,17);
assert(3n**17n<2n**27n&&lt(Q(0),S(S(Q(11,36),M(Q(1,6),r)),M(Q(1,64),P(r,2)))),'exact modulus weaker than one copy');
const scale=10n**12n;
const lfloor=a=>a[0]*scale/a[1];const lceil=a=>(a[0]*scale+a[1]-1n)/a[1];
const br=x=>[lfloor(x[0]).toString(),lceil(x[1]).toString()];
const low=Q(120871090000n,scale),high=Q(120871100000n,scale);
assert(lt(M(M(s[1],hv[1]),Q(1,2)),P(S(s[0],low),2)),'modulus lower bound');
assert(lt(P(S(s[1],high),2),M(M(s[0],hv[0]),Q(1,2))),'modulus upper bound');
const out={scale:String(scale),upper:br(upper),firstCopy:br(one),copyLimit:br(series),modulus:br([low,high])};
console.log(JSON.stringify(out));