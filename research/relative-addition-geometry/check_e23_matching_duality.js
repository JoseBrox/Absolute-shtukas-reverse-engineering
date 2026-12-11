// CP-E23 exhaustive matching-prime weight-four full joint duality. Exact finite image model from RA176; see RA180 for all-depth completeness.
function run(){
 const mod=(a,m)=>(a%m+m)%m,ok=(a,m)=>{if(!a)throw Error(m||"check")};
 function pow(a,e,m){let x=1n;for(a=mod(a,m);e;e>>=1n,a=a*a%m)if(e&1n)x=x*a%m;return x}
 function inv(a,m){let b=m,u=1n,v=0n;a=mod(a,m);while(b){let q=a/b;[a,b]=[b,a-q*b];[u,v]=[v,u-q*v]}ok(a===1n,"inverse");return mod(u,m)}
 function vp(a,p){if(!a)return Infinity;let n=0;while(a%p===0n){a/=p;n++}return n}
 function bin(n,k){let z=1n;for(let i=1;i<=k;i++)z=z*BigInt(n+1-i)/BigInt(i);return z}
 function comps(k,n){if(n===1)return[[k]];let out=[];for(let j=0;j<=k;j++)for(let v of comps(k-j,n-1))out.push([j,...v]);return out}
 const B=comps(4,4),Q=B.filter(v=>v.slice(1).filter(x=>x>0).length>=2),idx=Q.map(v=>B.findIndex(w=>w.join()==v.join()));
 function mat(bas,chi,c,M){let pos=new Map(bas.map((v,i)=>[v.join(),i])),d=bas.length,A=Array.from({length:d},()=>Array(d).fill(0n));for(let j=0;j<d;j++){let[b,x,y,z]=bas[j];for(let i=0;i<=x;i++)for(let h=0;h<=y;h++)for(let l=0;l<=z;l++){
 let r=pos.get([b+x-i+y-h+z-l,i,h,l].join());if(r===undefined)continue;A[r][j]=mod(A[r][j]+pow(chi,BigInt(b+1),M)*bin(x,i)*bin(y,h)*bin(z,l)*pow(c[0],BigInt(x-i),M)*pow(c[1],BigInt(y-h),M)*pow(c[2],BigInt(z-l),M),M)}}return A.map((r,i)=>r.map((v,j)=>mod(v-BigInt(i===j),M)))}
 function smith(A,p,n,ker=false){const M=p**BigInt(n),R=A.length,d=A[0].length,V=ker?Array.from({length:d},(_,i)=>Array.from({length:d},(_,j)=>BigInt(i===j))):null;
 A=A.map(r=>r.map(x=>mod(x,M)));let vals=[];
 for(let s=0;s<Math.min(R,d);s++){let a=n,rr=-1,cc=-1;outer:for(let i=s;i<R;i++)for(let j=s;j<d;j++){let v=vp(A[i][j],p);if(v<a){a=v;rr=i;cc=j;if(!a)break outer}}
 if(rr<0)break;[A[s],A[rr]]=[A[rr],A[s]];for(let r of A)[r[s],r[cc]]=[r[cc],r[s]];if(V)for(let r of V)[r[s],r[cc]]=[r[cc],r[s]];
 let z=p**BigInt(a),u=inv(A[s][s]/z,M);A[s]=A[s].map(x=>mod(x*u,M));ok(A[s][s]===z);
 for(let i=s+1;i<R;i++){ok(A[i][s]%z===0n);let c=A[i][s]/z;if(c)for(let j=s;j<d;j++)A[i][j]=mod(A[i][j]-c*A[s][j],M)}
 for(let j=s+1;j<d;j++){ok(A[s][j]%z===0n);let c=A[s][j]/z;if(c){for(let i=s;i<R;i++)A[i][j]=mod(A[i][j]-c*A[i][s],M);if(V)for(let i=0;i<d;i++)V[i][j]=mod(V[i][j]-c*V[i][s],M)}}vals.push(a)}
 return{vals,V}}
 function kernel(A,p,n){let M=p**BigInt(n),d=A[0].length,{vals,V}=smith(A,p,n,true),out=[];for(let j=0;j<d;j++){let a=j<vals.length?vals[j]:n;if(!a)continue;let v=V.map(r=>mod(r[j]*p**BigInt(n-a),M));ok(A.every(r=>mod(r.reduce((s,x,i)=>s+x*v[i],0n),M)===0n),"kernel");out.push(v)}return{out,len:vals.reduce((s,x)=>s+x,0)+(d-vals.length)*n}}
 function image(cols,d,p,n){if(!cols.length)return 0;return smith(Array.from({length:d},(_,i)=>cols.map(c=>c[i])),p,n).vals.reduce((s,a)=>s+n-a,0)}
 let generatorRows=0;
 function calc(p,n,gens){let M=p**BigInt(n),J=kernel(gens.flatMap(([chi,c])=>mat(B,chi,c,M)),p,n),K=kernel(gens.flatMap(([chi,c])=>mat(Q,chi,c,M)),p,n),im=J.out.map(v=>idx.map(i=>v[i])),il=image(im,Q.length,p,n);
 ok(image(J.out,B.length,p,n)===J.len&&image(K.out,Q.length,p,n)===K.len,"kernel length");
 let lens=[];for(let e=0;e<=n;e++)lens.push(image(im.concat(K.out.map(v=>v.map(x=>mod(x*p**BigInt(e),M)))),Q.length,p,n)-il);
 ok(lens[0]===K.len-il&&lens[n]===0,"length");let exps=[];for(let e=1;e<=n;e++)for(let j=0;j<lens[e-1]-2*lens[e]+(lens[e+1]||0);j++)exps.push(e);ok(exps.reduce((s,a)=>s+a,0)===lens[0],"quotient smith length");generatorRows+=gens.length*(B.length+Q.length);return exps}
 function halfUnit(p,d,u,N){let M=p**BigInt(N),z=mod(u,M);for(let i=0;i<N+2;i++){let f=1n,t=z*p**BigInt(d);for(let j=1;(2*j-1)*d<N;j++)f=mod(f*(1n+pow(t,BigInt(2*j),M))*inv(1n+pow(t,BigInt(2*j-1),M),M),M);let w=mod(u*inv(pow(f,8n,M),M),M);if(w===z)return z;z=w}throw Error("nome")}
 function log5(u){let x=mod(u%4n===1n?u:-u,64n);for(let j=0;j<16;j++)if(pow(5n,BigInt(j),64n)===x)return j;throw Error("log")}
 let results=[],cache=new Map(),classified={};
 for(let d=1;d<=18;d++){let counts={};for(let U=1n;U<64n;U+=2n){
 let ds=[d,2*d+4,d+1],us=[U,U*U,U*(1n-U*2n**BigInt(d+3))],ls=us.map((u,i)=>log5(halfUnit(2n,ds[i],u,6)));
 if(d>=3)ok(ls[0]===log5(U)&&ls[1]===2*ls[0]%16&&ls[2]===ls[0],"deep nome");
 let key=ds.map(x=>x%16).concat(ls).join(),res=cache.get(key);
 if(!res){let c=(x,y)=>ds.map((v,i)=>mod(2n*(BigInt(v)*x+BigInt(ls[i])*y),32n));res=calc(2n,5,[[1n,c(2n,0n)],[1n,c(0n,1n)],[-1n,[0n,0n,0n]],[5n,c(1n,0n)]]);cache.set(key,res)}
 let k=res.join(",")||"-";counts[k]=(counts[k]||0)+1;
 let label=(d%4)+":"+log5(U)%4;
 if(classified[label]===undefined)classified[label]=k;else ok(classified[label]===k,"classification");
 ok(res.every(x=>x<=2),"dyadic bound");
 }results.push({d,counts})}
 let planes=[],lines=[],v=[];
 for(let a=0;a<3;a++)for(let b=0;b<3;b++)for(let c=0;c<3;c++){let w=[a,b,c];if(w.find(x=>x)!==1)continue;v.push(w)}
 let z=[0n,0n,0n],zero=calc(3n,1,[[2n,z]]);ok(zero.length===0);
 for(let w of v){let ww=w.map(BigInt),line=calc(3n,1,[[2n,z],[1n,ww]]);ok(line.join()==="1,1");lines.push([w,line]);let L=v.filter(u=>u.reduce((s,x,i)=>s+x*w[i],0)%3===0);let plane=calc(3n,1,[[2n,z],[1n,L[0].map(BigInt)],[1n,L[1].map(BigInt)]]);ok(plane.length===(w.filter(x=>x).length===1?2:1));planes.push([w,plane])}
 let ternaryActual=[];
 for(let d=1;d<=4;d++)for(let U=1n;U<9n;U++)if(U%3n){
 let ds=[d,3*d,d+1],us=[U*inv(16n,9n),U**3n*inv(16n,9n),U*(1n-U*3n**BigInt(d)+U*U*3n**BigInt(2*d-1))*inv(16n,9n)];
 function log4(u){u=mod(u,9n);for(let j=0;j<3;j++)if(pow(4n,BigInt(j),9n)===u||mod(-pow(4n,BigInt(j),9n),9n)===u)return j;throw Error("log4")}
 let ls=us.map((u,i)=>log4(halfUnit(3n,ds[i],u,2)));
 ok(ls[1]===1,"first-lift phase");
 let r=[ds[1]*ls[2]-ds[2]*ls[1],ds[2]*ls[0]-ds[0]*ls[2],ds[0]*ls[1]-ds[1]*ls[0]].map(x=>Number(mod(BigInt(x),3n)));
 ok(r.some(x=>x),"rank two");
 let w=r.map(x=>x*(r.find(x=>x)||1)%3),ans=planes.find(([v])=>v.join()===w.join())[1];
 let predicted=d%3!==1&&log4(U)===2?2:1;ok(ans.length===predicted,"actual ternary formula");
 ternaryActual.push({d,U:String(U),logs:ls,normal:w,rank:ans.length})
 }
 return{classified,dyadic:results,unique:cache.size,ternary:{zero,lines,planes,actual:ternaryActual},generatorRows}
}
console.log(JSON.stringify(run(),null,2));
