// Exact integer controls for the finite path/chain inequalities. Run with Node.js.
function auditTreeRules(){
let seed=529091;const rnd=m=>{seed=(1664525*seed+1013904223)>>>0;return seed%m;};
const check=(x,s)=>{if(!x)throw Error(s);};let verified=0,active=0,discount=0,hostile=0;
function test(m,M,d){
 const a=i=>3*i,x=i=>3*i+1,b=i=>3*i+2, nn=m+1;
 let C=0,V=0,S0=0,S1=0,D0=0,D1=0,peak=0;
 for(let i=0;i<nn;i++){
  const p=d(a(i),x(i)),q=d(x(i),b(i));C+=d(a(i),b(i));V+=p+q;peak=Math.max(peak,p,q);
  if(i<m){D0+=p;D1+=q;S0+=d(a(i),x(i+1));S1+=d(b(i),x(i+1));
   for(let j=0;j<3;j++)peak=Math.max(peak,M*d(3*i+j,3*(i+1)+j));
  }
 }
 const B=2*M*nn,xx=d(x(0),x(m));let aa=[(V-D0+S0)*M,(V-D1+S1)*M,(B-1)*peak];
 check((C+xx)*M<=Math.max(...aa),"path");
 check((C+S0)*M<=Math.max((V+D0+xx)*M,(B+m*M-1)*peak),"chain minus");
 check((C+S1)*M<=Math.max((V+D1+xx)*M,(B+m*M-1)*peak),"chain plus");
 if(B*peak-C*M<(m+1)*peak&&peak)active++;else discount++;
 if(aa[2]<(C+xx)*M && Math.min(...aa.slice(0,2))<(C+xx)*M)hostile++;
 verified+=3;
}
for(let t=0;t<2700;t++){
 const m=1+rnd(6), M=8*(m+1),n=3*(m+1);
 if(t%3===0){const parent=[0], weights=[0];for(let i=1;i<n+3;i++){parent.push(rnd(i));weights.push(rnd(22));}
  const pin=Array.from({length:n},()=>rnd(n+3));const d=(i,j)=>{let a=pin[i],b=pin[j],mp=new Map();let w=0;for(;;){mp.set(a,w);if(!a)break;w+=weights[a];a=parent[a];}w=0;while(!mp.has(b)){w+=weights[b];b=parent[b];}return w+mp.get(b);};test(m,M,d);
 }else{
  const step=t%3===1?1:-1,z=Array.from({length:n},(_,i)=>(i%3-1)*M+step*Math.floor(i/3)),h=Array.from({length:n},(_,i)=>(t%5===0&&i%3===1)?rnd(2):0);
  test(m,M,(i,j)=>i===j?0:Math.abs(z[i]-z[j])+h[i]+h[j]);
 }
}
return {verified,active,discount,hostile};
}
console.log(JSON.stringify(auditTreeRules()));
