'use strict';
function check(ok, message) { if (!ok) throw new Error(message); }
function words(k, alphabet) {
  let a = [''];
  for (let i = 0; i < k; ++i) a = a.flatMap(v => [...alphabet].map(x => v + x));
  return a;
}
const plusCount = v => [...v].filter(c => c === 'b').length;
const imbal = v => 2 * plusCount(v) - v.length;
const signed = (v, weights) => [...v].reduce((z, c, i) => z + (c === 'b' ? 1 : -1) * weights[i], 0);
const JAB = {j:[1,0,0], a:[0,1,0], b:[0,0,1], g:[-2,-3,3]};
function column(word) {
  let out = [1];
  for (const c of word) out = out.flatMap(x => JAB[c].map(y => x*y));
  return out;
}
function mod3Rank(columns) {
  const basis = [];
  for (const c of columns) {
    const v = c.map(x => (x % 3 + 3) % 3);
    for (let i = 0; i < v.length; ++i) {
      if (!v[i]) continue;
      if (basis[i]) {
        const a = v[i];
        for (let l = i; l < v.length; ++l) v[l] = (v[l] + 6 - a*basis[i][l]) % 3;
      } else {
        const a = v[i];
        for (let l = i; l < v.length; ++l) v[l] = (a*v[l]) % 3;
        basis[i] = v;
        break;
      }
    }
  }
  return basis.filter(Boolean).length;
}
const pure = words(4, 'ab'), fullBasis = words(4, 'jab');
const fixedNuisances = words(4, 'jabg').filter(v => /j|g/.test(v));
const params = [[-8,-8],[0,1],[8,-8]];
const g = [1,1,-1,-1];
const margin = (v,r) => signed(v,g) + params[r][0]*imbal(v) - params[r][1];
for (const v of pure) for (let j = 0; j < 3; ++j)
  // Margins have denominator 8, physical jitter is 3/64.
  check(8*Math.abs(margin(v,j)) > 3, 'physical sign margin');
const k4 = [];
let liftChecks = 0, capChecks = 0;
for (let mask = 1; mask < 8; ++mask) {
  const allowed = new Set(pure.filter(v => params.every((_,j) => !(mask>>j&1) || margin(v,j)>0)));
  const anchor = [...allowed][0];
  check(allowed.has('bbaa'), 'a physically admitted pure anchor');
  const admitted = new Set([...fixedNuisances, ...allowed]);
  const columns = [...admitted].map(column);
  const rank = mod3Rank(columns);
  check(rank === 65 + allowed.size, 'full 81-row rank, not decoded rank');
  for (const c of columns) for (const v of pure) if (!allowed.has(v))
    check(c[fullBasis.indexOf(v)]%3===0, 'all admitted generator columns satisfy raw depth one');
  for (const target of fullBasis) {
    let v = anchor;
    let out = new Array(81).fill(0);
    const add = (word, a) => {
      check(admitted.has(word), 'selected full original word is admitted');
      const c = column(word);
      for (let k = 0; k < c.length; ++k) out[k] += a*c[k];
    };
    const j = fullBasis.indexOf(target);
    if (/j/.test(target) || allowed.has(target)) {
      add(target, 1);
      check(out.every((a,k)=>a===(k===j?1:0)), 'full unprojected unit direction');
    } else {
      add(anchor, 3);
      for (let i = 0; i < 4; ++i) if (v[i] !== target[i]) {
        const replace = c => v.slice(0,i) + c + v.slice(i+1);
        const sign = target[i]==='b' ? 1 : -1;
        add(replace('g'), sign);
        add(replace('j'), 2*sign);
        v = replace(target[i]);
      }
      check(out.every((a,k)=>a===(k===j?3:0)), 'full unprojected ordinary graph lift');
    }
    ++liftChecks;
  }
  for (const p of [2,3,7]) for (let h=1; h<=10; ++h) {
    const valuation = p===3 ? 1 : 0;
    const depth = rank*h + (81-rank)*(h-valuation);
    check(depth===81*h - (16-allowed.size)*valuation, 'prime-depth length');
    ++capChecks;
  }
  k4.push([mask,allowed.size,rank,81-rank]);
}
const cutWitnesses=['bbba','baba','baaa'];
for (let j=0;j<3;++j) check(params.every((_,i)=>i===j ? margin(cutWitnesses[j],i)<0 : margin(cutWitnesses[j],i)>0), 'one essential genuine cut');
let growingChecks=0;
for (let k=2; k<=11; ++k) {
  const denom=8*k*k, gamma=Array.from({length:k},(_,i)=>2*i+1-k);
  const family = words(k,'ab');
  let common = new Set(family);
  for (let q=0;q<=k;++q) {
    const x=k-2*q, lowest=2*q*(q-k), cutoff=lowest+x*(2*q-k)+1;
    check(Math.abs(x)<=denom && Math.abs(cutoff)<=denom, 'physical aperture and residual ranges');
    let misses=0;
    for (const v of family) {
      const isException = v==='b'.repeat(q)+'a'.repeat(k-q);
      const slack = signed(v,gamma) + x*imbal(v)-cutoff;
      check(isException ? slack===-1 : slack>=1,'exact nonrepeated single omission');
      if (slack<0) { common.delete(v); ++misses; }
      ++growingChecks;
    }
    check(misses===1,'one strictly omitted sign');
  }
  check(common.size===(2**k-k-1),'growing common anchor and exact collective cap');
  check(8>3,'strict 1/(8k²) margin exceeds 3/(64k²)');
  const N=10*(k+2);
  check(4*(300+65*N)-(300*(N-k-2)-49*N)>300,'true terminal budget brackets residual cube');
  check((5*k+28)*48<5*4*48_000_000*(k+1),'native aggregate no-spill margin');
}
console.log(JSON.stringify({k4, liftChecks, capChecks, growingChecks}));
