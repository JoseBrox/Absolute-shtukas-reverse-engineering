// Run with Node.js. Exact rational bounds for (1+cuberoot(2)+7/cuberoot(2))^3.
const assert=(ok)=>{ if(!ok) throw new Error("failed check"); };
function n(a,b){return a*b+a*a+7n*b*b;}
function d(a,b){return a*b;}
const l=1259921n,ld=1000000n,u=125992105n,ud=100000000n;
assert(l**3n<2n*ld**3n && u**3n>2n*ud**3n);
assert(l>ld && u*u<7n*ud*ud);
assert(1000n*n(l,ld)**3n<477447n*d(l,ld)**3n);
assert(1000n*n(u,ud)**3n>477446n*d(u,ud)**3n);
console.log("477.446 < CP409 real-chain constant < 477.447");
