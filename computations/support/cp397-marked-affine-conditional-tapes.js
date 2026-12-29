'use strict';
function check(ok,msg){if(!ok)throw new Error(msg);}
const mod=(a,p)=>(a%p+p)%p;
function inv(a,p){for(let i=1;i<p;i++)if(mod(a*i,p)===1)return i;throw new Error('not unit');}
const bin=[[1],[1,1],[1,2,1],[1,3,3,1]];
const jets=(f,t,p)=>f.map((_,j)=>mod(f.reduce((s,a,k)=>k<j?s:s+a*bin[k][j]*t**(k-j),0),p));
const encode=(a,p)=>a.reduceRight((s,d)=>s*p+d,0);
const out=[];
for(const p of [7,11,19,23]){
 const A=mod(13*inv(12,p),p),B=mod(19*inv(12,p),p);
 check(mod(B-A,p)===inv(2,p),'unit slope contrast');
 let tuples=0;
 for(let a=0;a<Math.min(p,5);a++)for(let b=0;b<Math.min(p,5);b++)
 for(let c=0;c<Math.min(p,5);c++)for(let d=0;d<Math.min(p,5);d++){
  const f=[a,b,c,d],v0=jets(f,0,p)[0],v1=jets(f,1,p)[0],v2=jets(f,2,p)[0],v3=jets(f,3,p)[0];
  const [u,v]=jets(f,4,p);
  check(v===mod(A*u-3*inv(4,p)*v0+8*inv(3,p)*v1-3*v2,p),'A affine jet');
  check(v===mod(B*u-inv(4,p)*v0+2*inv(3,p)*v1-2*v3,p),'B affine jet');
  tuples++;
 }
 const ghost=[64,-48,12,-1];
 check(jets(ghost,0,p)[0]===64%p&&jets(ghost,1,p)[0]===27%p&&jets(ghost,3,p)[0]===1,'literal incompatible first labels');
 const right=jets(ghost,4,p);
 check(right.join(',')===[0,0,0,p-1].join(','),'ghost fourth digit');
 const delta=[0,4,-5,1]; // T(T−1)(T−4)
 check(jets(delta,0,p)[1]===4%p&&jets(delta,1,p)[1]===mod(-3,p)&&jets(delta,4,p)[1]===12%p,'shared anchors versus right move');
 const u=inv(2,p),v=mod(13*inv(24,p),p);
 check(v===mod(A*u,p)&&v===mod(B*u-inv(4,p),p),'ghost shared-first conflict');
 const tau=(7n*BigInt(p))**2n,raw=[35n,-19n],w=[BigInt(v),BigInt(mod(v+(p-1)/2,p)-(p-1)/2)];
 const painted=[...raw,tau*w[0],tau*w[1]];
 check(painted[0]===raw[0]&&painted[1]===raw[1]&&painted[2]/tau===w[0]&&painted[3]/tau===w[1],'strict-held separate tape divisibility');
 out.push({p,A,B,tuples,ghostRight:encode(right,p)});
}
const prefixes=[29,8];
check(prefixes[0]%7===prefixes[1]%7&&7*(prefixes[0]-prefixes[1])%49===0&&7*(prefixes[0]-prefixes[1])%343!==0,'same absolute receiver vs one deeper rho');
const carry7=[0,1,2].map(a=>encode([mod(4*a,7),mod(3*a,7)],7));
const carry19=[0,1,2,3].map(a=>encode([0,mod(7*a,19),mod(8*a,19)],19));
check(carry7.join(',')==='0,25,43'&&carry19.join(',')==='0,3021,6042,1843','packed carry controls');
check(carry7[2]-2*carry7[1]===-7&&mod(carry19[3]-2*carry19[2]+carry19[1],19**3)===19**3-19**2,'not affine packed cap');

for(const p of [7,11,19,23]){
 const M=mod(1+p*inv(2,p),p*p);
 check(mod(M*M,p*p)===1+p&&mod(M*M,p*p)!==1&&mod(M*M,p*p)!==p*p-1,'same-plane Gram obstruction');
 const A=mod(13*inv(12,p),p),B=mod(19*inv(12,p),p);
 for(let u=0;u<p;u++)for(let eta=0;eta<p;eta++){
  const z=u+p*mod(A*u,p),w=u+p*mod(B*u+eta,p);
  check(mod(M*z+p*eta,p*p)===w,'literal affine common-low cap map');
 }
}
console.log(JSON.stringify({out,prefixes,carry7,carry19}));
