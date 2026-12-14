/* CP-093 independent finite diagnostic; run node check.js. */
function audit(){
const mod=(x,m)=>((x%m)+m)%m, inv=(x,m)=>{for(let a=1;a<m;a++)if(mod(a*x,m)===1)return a;throw Error("nonunit")}, assert=(x,msg)=>{if(!x)throw Error(msg)};
const prod=(g,h)=>[g[0]*h[0]+g[1]*h[2],g[0]*h[1]+g[1]*h[3],g[2]*h[0]+g[3]*h[2],g[2]*h[1]+g[3]*h[3]].map(x=>mod(x,16));
const inverse=g=>{let u=inv(g[0]*g[3]-g[1]*g[2],16);return [g[3],-g[1],-g[2],g[0]].map(x=>mod(u*x,16))};
const mul=(p,q)=>{let o=Array(p.length+q.length-1).fill(0);for(let i=0;i<p.length;i++)for(let j=0;j<q.length;j++)o[i+j]=mod(o[i+j]+p[i]*q[j],16);return o};
const P=[[0,0,0,0],[0,4,8,0],[0,4,0,0],[1,0,0,0],[4,0,0,8]];
function action(g){let [a,b,c,d]=inverse(g);let D=Array.from({length:5},(_,j)=>{let f=[1];for(let i=0;i<4-j;i++)f=mul(f,[a,c]);for(let i=0;i<j;i++)f=mul(f,[b,d]);return f});let cols=Array.from({length:4},(_,j)=>{let x=D.map(row=>mod(row.reduce((t,v,i)=>t+v*P[i][j],0),16));assert(x[0]===0&&x[2]%4===0&&mod(x[1]-x[2],8)===0&&mod(x[4]-4*x[3],8)===0,"stable P");return [x[3],x[2]/4,mod((x[1]-x[2])/8,2),mod((x[4]-4*x[3])/8,2)]});return Array.from({length:4},(_,i)=>cols.map(c=>c[i]))}
const gens=[[1,0,2,1],[15,0,0,1],[5,0,0,1],[1,0,0,5],[1,2,0,1]], places=[2,3,5,7,17,43,0], units=[-1,2,3,5,7,17,43], cusp={3:[96,3440],5:[215,1536],7:[119,3440],17:[119,3440],43:[215,1536]};
function frame(p,s){if(p===0)return [[15,0,0,1]];let B=p===2||p===3?[0,1,1,0]:p===5||p===43?[0,1,1,-1]:[1,0,0,1];B=prod(B,[1,0,0,s]);let gs=p===2?[[-1,0,0,1],[5,2,0,1],[1,4,0,1],[1,170,0,1]]:[[p,0,0,1],[1,2,0,1]];return gs.map(g=>{g=prod(prod(inverse(B),g),B);return g[3]%4===1?g:g.map(x=>mod(-x,16))})}
function bits(u,p){if(p===0)return [+ (u<0)];if(p===2){let v=u===2?1:0,x=mod(v?u/2:u,8),s=+(x%4===3);return [s,v,0,+(mod((s?-1:1)*x,8)===5)]}let v=+(u===p),x=v?mod(u/p*cusp[p][1]*inv(cusp[p][0]/p,p),p):mod(u,p);return [+( !Array.from({length:p-1},(_,i)=>mod((i+1)**2,p)).includes(x)),v]}
const pack=a=>a.reduce((s,v,i)=>s+(v<<i),0), range=n=>Array.from({length:n},(_,i)=>i);
const product=ms=>ms.reduce((a,m)=>a.flatMap(v=>range(m).map(x=>[...v,x])),[[]]);
const V=product([16,4,2,2]), Q=product([8,2]);
const fw=[v=>true,v=>v[0]%2===0,v=>v[0]%4===0&&v[1]%2===0&&v[3]===0,v=>v[0]%8===0&&v[1]===0&&v[2]===0&&v[3]===0,v=>v.every(x=>x===0)], fq=[v=>true,v=>v[0]%2===0,v=>v[0]%4===0&&v[1]===0,v=>v.every(x=>x===0)];
const qw=[v=>[v[0]%2],v=>[Math.floor(v[0]/2)%2,v[1]%2,v[3]],v=>[Math.floor(v[0]/4)%2,Math.floor(v[1]/2)%2,v[2]],v=>[Math.floor(v[0]/8)%2]], qq=[v=>[v[0]%2],v=>[Math.floor(v[0]/2)%2,v[1]],v=>[Math.floor(v[0]/4)%2]];
const diff=(M,v,ms)=>ms.map((m,i)=>mod(M[i].slice(0,ms.length).reduce((a,c,j)=>a+c*v[j],-v[i]),m));
let matrices=0,stability=0;
for(const a of [1,3,5,7,9,11,13,15])for(const b of [0,2,4,6,8,10,12,14])for(const c of [0,2,4,6,8,10,12,14])for(const d of [1,5,9,13]){let M=action([a,b,c,d]);matrices++;for(let j=0;j<4;j++)for(const v of V.filter(fw[j])){assert(fw[j+1](diff(M,v,[16,4,2,2])),"V layer");stability++}for(let j=0;j<3;j++)for(const v of Q.filter(fq[j])){assert(fq[j+1](diff(M,v,[8,2])),"Q layer");stability++}}
const charLocal=places.map(p=>range(128).map(mask=>{let n=bits(1,p).length,o=0;for(let i=0;i<7;i++)if(mask>>i&1)o^=pack(bits(units[i],p));return {o,n}}));
function test(VV,ms,F,qs){const out=[];for(let j=0;j<qs.length;j++){let q=qs[j],d=q(VV[0]).length;
 const evalpat=(g,v)=>q(diff(action(g),v,ms));
 const local=places.map(p=>{let ss=p===0?[1]:[1,3];let sets=ss.map(s=>{let gs=frame(p,s),MM=gs.map(action),P=new Set;for(let v of VV){let ds=MM.map(M=>diff(M,v,ms));if(ds.every(F[j]))P.add(pack(ds.flatMap(q)))}return P});assert(sets.every(S=>S.size===sets[0].size&&[...S].every(x=>sets[0].has(x))),"frame choice");return sets[0]});
 const global=new Set;
 for(const v of VV){if(!gens.every(g=>F[j](diff(action(g),v,ms))))continue;global.add(places.map(p=>pack(frame(p,1).flatMap(g=>evalpat(g,v)))).join(","))}
 let candidates=[];const counts=128**d;for(let t=0;t<counts;t++){let masks=range(d).map(i=>Math.floor(t/128**i)%128),pat=[];let ok=true;for(let w=0;w<places.length;w++){let n=charLocal[w][0].n,z=0;for(let i=0;i<d;i++){let b=charLocal[w][masks[i]].o;for(let k=0;k<n;k++)z|=((b>>k)&1)<<(k*d+i)}if(!local[w].has(z)){ok=false;break}pat.push(z)}if(ok){assert(global.has(pat.join(",")),"non-coboundary candidate");candidates.push(masks.map(x=>x.toString(16)).join(":"))}}
 assert(candidates.length===global.size,"dimension and injectivity");
 out.push({stage:j,candidates:candidates.length,globalCoboundaries:global.size,localPatternSizes:local.map(x=>x.size),characterTuples:candidates});
 }return out}
const v=test(V,[16,4,2,2],fw,qw),q=test(Q,[8,2],fq,qq);
assert(JSON.stringify(v.map(x=>x.candidates))==="[1,2,4,2]","V counts");assert(JSON.stringify(q.map(x=>x.candidates))==="[1,2,2]","Q counts");
// Uniform reverse comparison: direct scalar, balanced relations, and grouping exponents.
let tuples=0,balances=0,groups=0,sharp=0;
for(let m=1;m<=7;m++)for(let n=1;n<=5;n++){let N=n-Math.ceil(n/m),max=0;for(const ds of product(Array(n).fill(m))){let r=ds.map(d=>mod(-d,m)),sum=r.reduce((a,b)=>a+b,0);if(ds.reduce((a,b)=>a+b,0)%m===0){assert(sum%m===0&&sum/m<=N,"carry");max=Math.max(max,sum/m);tuples++;
 for(let cut=1;cut<n;cut++){let blocks=[ds.slice(0,cut),ds.slice(cut)],Ns=blocks.map(b=>b.length-Math.ceil(b.length/m)),No=2-Math.ceil(2/m);let rb=blocks.map(b=>mod(-b.reduce((a,c)=>a+c,0),m)),power=No-rb.reduce((a,b)=>a+b,0)/m;for(let i=0;i<2;i++){let orig=blocks[i].map(d=>mod(-d,m)),after=[...blocks[i]];after[0]=mod(after[0]+rb[i],m);let rr=after.map(d=>mod(-d,m));power+=Ns[i]-rr.reduce((a,b)=>a+b,0)/m+(rb[i]+rr[0]-orig[0])/m}assert(power===No+Ns[0]+Ns[1]-sum/m,"group scalar");groups++}
 }if(n>=2&&mod(ds.reduce((a,b)=>a+b,0)+1,m)===0){let adjusted=i=>{let a=[...ds];a[i]=mod(a[i]+1,m);return a.map(d=>mod(-d,m))};let a=adjusted(0),b=adjusted(1);let e=x=>N-x.reduce((s,v)=>s+v,0)/m;assert(e(a)+((a[0]+1-r[0])/m)===e(b)+((b[1]+1-r[1])/m),"balancing");balances++}}
 assert(max===N,"sharp maximum");sharp++}
let mixed=0;for(let m=2;m<=6;m++)for(let n=1;n<=3;n++)for(const lengths of product(Array(n).fill(m-1)).map(x=>x.map(y=>y+1))){let last=lengths.indexOf(Math.min(...lengths)),l=lengths[last],others=range(n).filter(i=>i!==last);for(const ds of product(Array(n).fill(m))){let rs=ds.map(d=>mod(-d,m));for(let mask=0;mask<2**others.length;mask++){let J=others.filter((_,i)=>mask>>i&1),g=ds.reduce((a,b)=>a+b,0)+J.reduce((a,i)=>a+lengths[i],0),q=mod(-g,m),e=rs.reduce((a,b)=>a+b,0)+J.reduce((a,i)=>a+m-lengths[i],0);assert(mod(e,m)===q,"mixed grade");if(e<l)assert(q===e&&rs.every((r,i)=>r<lengths[i]),"mixed nonzero");mixed++}}}
return {A57:{matrices,stability,V:v,quotient:q},native:{tuples,balances,groups,sharp,mixed}};
}
console.log(JSON.stringify(audit(),null,2));
