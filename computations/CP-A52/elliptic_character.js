// Quadratic characters of the actual marked 8-division group, with local frames.
function characterObstruction(){
 const mod=(a,m)=>(a%m+m)%m,assert=(a)=>{if(!a)throw Error("assertion failed")};
 function mul(g,h){return [g[0]*h[0]+g[1]*h[2],g[0]*h[1]+g[1]*h[3],g[2]*h[0]+g[3]*h[2],g[2]*h[1]+g[3]*h[3]].map(x=>mod(x,8))}
 const G=[[1,0,2,1],[7,0,0,1],[5,0,0,1],[1,0,0,5],[1,2,0,1]];
 let I=[1,0,0,1],queue=[I],path=new Map([[String(I),0]]),rel=[];
 for(let i=0;i<queue.length;i++)for(let j=0;j<G.length;j++){let g=queue[i],h=mul(g,G[j]),x=path.get(String(g))^(1<<j);if(!path.has(String(h))){path.set(String(h),x);queue.push(h)}else rel.push(x^path.get(String(h)))}
 assert(queue.length===128);
 const par=x=>{let b=0;while(x){b^=1;x&=x-1}return b},chars=Array.from({length:32},(_,i)=>i).filter(i=>rel.every(r=>!par(r&i)));
 const val=(g,i)=>par(path.get(String(g.map(x=>mod(x,8))))&i);
 function inv(a,m){for(let i=0;i<m;i++)if(mod(a*i,m)===1)return i;throw Error("inverse")}
 function mi(g){let k=inv(g[0]*g[3]-g[1]*g[2],8);return [g[3],-g[1],-g[2],g[0]].map(x=>mod(x*k,8))}
 function frame(p,s){let B=p===3?[0,1,1,0]:p===5||p===43?[0,1,1,-1]:I;B=mul(B,[1,0,0,s]);return [[p,0,0,1],[1,2,0,1]].map(g=>{g=mul(mul(mi(B),g),B);return g[3]%4===1?g:g.map(x=>mod(-x,8))})}
 const cusps={3:[96,3440],5:[215,1536],7:[119,3440],17:[119,3440],43:[215,1536]};
 function vu(a,b,p){let v=0;while(a%p===0){a/=p;v++}while(b%p===0){b/=p;v--}return[v,mod(a*inv(b,p),p)]}
 function pw(a,n,p){let r=1;a=mod(a,p);while(n){if(n%2)r=r*a%p;n=Math.floor(n/2);a=a*a%p}return r}
 function local(a,p){let [v,u]=vu(a,1,p),[_,c]=vu(...cusps[p],p);let z=mod(u*pw(inv(c,p),mod(v,p-1),p),p);return [+(pw(z,(p-1)/2,p)===p-1),mod(v,2)]}
 let candidates=chars.slice(),table=[];
 for(let p of [3,5,7,17,43]){let target=local(42,p);let prev=candidates;candidates=prev.filter(k=>[1,3].some(s=>frame(p,s).every((g,i)=>val(g,k)===target[i])));table.push({p,target,count:candidates.length,masks:candidates});}
 return {group:queue.length,quadraticCharacters:chars,table};
}
console.log(JSON.stringify(characterObstruction(),null,2));
