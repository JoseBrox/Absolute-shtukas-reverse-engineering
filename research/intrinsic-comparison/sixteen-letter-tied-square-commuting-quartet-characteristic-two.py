from itertools import product
from functools import lru_cache
import numpy as np
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form
I=np.eye(8,dtype=np.int64)
H=(1,2,4,8)
L=range(1,16)
def dot(a,b):return (a&b).bit_count()%2
def q(a):return I[0]-sum((I[y] for y in range(1,8) if dot(a,y)),np.zeros(8,dtype=np.int64))
FRAME={2:(1,8,2,4),3:(8,12,1,2),6:(1,8,12,2),7:(8,10,12,1)}
def loc(a,l):
 r=0
 for h,v in zip(H,a):
  if l&h:r^=v
 return r
def bitframe(m,h):
 a=FRAME[m];return next(k for k in L if all(dot(k,loc(a,l))==bool(h&l) for l in L))
def baseP(m,h):
 k=bitframe(m,h);x=loc(FRAME[m],h);a=k&7
 R=np.zeros((8,8),dtype=np.int64)
 if x>=8:
  if a==0 or k&8:R[0]=q(x&7)
  if a:R[a]=q(x&7)*(1 if k&8 else -1)
 else:
  norm=-1 if k&8 else 1
  if k&8:R[0]=sum((I[y] for y in range(1,8) if dot(y,x)),np.zeros(8,dtype=np.int64))
  for y in range(1,8):R[y]=I[y] if dot(y,x) else -norm*I[y^a]
 return R
def Z(X):return not np.any(X)
def dt(A):return int(Matrix(A.tolist()).det(method='domain-ge'))
def ui(A):
 out=np.rint(np.linalg.inv(A)).astype(np.int64)
 assert np.array_equal(A@out,np.eye(len(A))) and np.array_equal(out@A,np.eye(len(A)))
 return out
def greedy2(rows):
 P={};out=[]
 for r in rows:
  p=sum((int(x)&1)<<i for i,x in enumerate(r))
  while p:
   k=p.bit_length()-1
   if k in P:p^=P[k]
   else:P[k]=p;out.append(r);break
 return np.array(out,dtype=np.int64).reshape((-1,rows.shape[1]))
@lru_cache(None)
def cut_frame(m,l,kind):
 x=loc(FRAME[m],l)
 if x>=8:
  J=np.vstack([q(x&7),I[1:]]); C=[0]
 else:
  J=I;C=[y for y in range(8) if dot(x,y)]
 if kind=='p':return J,C
 return np.kron(J,J),[8*i+j for i in range(8) for j in range(8) if i in C or j in C]
@lru_cache(None)
def cut(m,l,kind):
 U,P=cut_frame(m,l,kind);return U[P]
@lru_cache(None)
def annih(m,l,kind):
 U,P=cut_frame(m,l,kind);return ui(U).T[sorted(set(range(len(U)))-set(P))]
@lru_cache(None)
def ann_raw(m,l,kind):
 x=loc(FRAME[m],l)
 if x<8:N=I[[y for y in range(8) if not dot(x,y)]]
 else:N=np.array([I[y]+dot(x&7,y)*I[0] for y in range(1,8)])
 return N if kind=='p' else np.kron(N,N)
def cut_raw(m,l,kind):
 U=cut(m,l,'p')
 if kind=='p':return U
 return np.array([v for a in U for e in I for v in (np.kron(a,e),np.kron(e,a))])
@lru_cache(None)
def oper(m,h,kind):
 X=baseP(m,h)
 return X if kind=='p' else np.eye(64,dtype=np.int64)-np.kron(I-X,I-X)
@lru_cache(None)
def words(m,kind):
 S={w:[] for w in range(16)}
 if kind=='p':
  for w in S:
   M=I
   for h in H:
    P=oper(m,h,'p');M=M@(P if w&h else I-P)
   S[w]=greedy2(M)
 else:
  A,_=words(m,'p')
  for w,z in product(range(16),repeat=2):
   for a,b in product(A[w],A[z]):S[w|z].append(np.kron(a,b))
 for w in S:S[w]=np.array(S[w],dtype=np.int64).reshape((-1,8 if kind=='p' else 64))
 F=ui(np.vstack(list(S.values()))).T
 B={};i=0
 for w in S:B[w]=F[i:i+len(S[w])];i+=len(S[w])
 return S,B
def rank_port(src,tgt,coeff):
 _,A=words(7,src);B,_=words(3,tgt)
 fj=[]
 for w in (0,1,2,3):
  fj.extend(np.outer(u,v) for u,v in product(np.vstack((A[w],A[w|8])),np.vstack((B[w|4],B[w|12]))))
 M=sum((c*fj[k] for k,c in coeff),np.zeros_like(fj[0]))
 return M,len(fj)
def transport(m,n,h,j,kind):
 S=tuple((a^loc(FRAME[m],j)) if u==h else a for u,a in zip(H,FRAME[m]))
 perm=[loc(FRAME[n],next(k for k in range(16) if loc(S,k)==x)) for x in range(16)]
 a=perm[8]&7
 G=np.vstack([q(a)]+[(-1 if dot(a,y) else 1)*I[y] for x in range(1,8)
    for y in [next(y for y in range(1,8) if all(dot(z,x)==dot(perm[z],y) for z in range(8)))]])
 if kind=='o':G=np.kron(G,G)
 IG=np.eye(len(G),dtype=np.int64)
 return (IG-oper(m,h,kind))@G@oper(n,h,kind)


from math import gcd
from functools import reduce
from itertools import product
from collections import Counter
def bdet3(M):return int(M[0]@np.cross(M[1],M[2]))
def diag(blocks):
 a=np.zeros((sum(len(B) for B in blocks),sum(B.shape[1] for B in blocks)),dtype=np.int64)
 r=c=0
 for B in blocks:
  s,t=B.shape;a[r:r+s,c:c+t]=B;r+=s;c+=t
 return a
def nspace(V,A):
 R=Matrix((V@A.T).T[:,::-1].tolist())
 K=np.array([np.array(v,dtype=np.int64).ravel()[::-1] for v in R.nullspace()][::-1])
 for v,x in zip(R.nullspace()[::-1],K):assert all(a==int(a) for a in v)
 return K@V

from fractions import Fraction
from functools import reduce
from math import gcd,lcm
from itertools import product
p7=oper(7,1,'o');p6=oper(6,1,'o');q7=oper(7,4,'o');q6=oper(6,4,'o')
I64=np.eye(64,dtype=np.int64)
Fs=[transport(7,6,1,t,'o') for t in (2,4,10,12)]
def carry(kind,m,n,h,M,raw=False):
 P=cut_raw if raw else cut
 A=ann_raw if raw else annih
 counts=0
 for l in L:
  if l&h:continue
  U=P(m,l,kind);V=A(n,l,kind)
  assert not np.any(U@M@V.T),(m,n,h,l)
  counts+=len(U)*len(V)
 return counts
def strict(m,n,h,V):
 assert np.array_equal((I64-oper(m,h,'o'))@V@oper(n,h,'o'),V)
for A in Fs:strict(7,6,1,A);carry('o',7,6,1,A,True)
def vocab(a,b):
 _,Cs=words(a,'o');Ds,_=words(b,'o')
 Z=[(u,v) for w in (0,1) for u,v in product(np.vstack([Cs[j] for j in range(16) if j&5==w]),np.vstack([Ds[j] for j in range(16) if j&5==w|4]))]
 x,y=zip(*Z);return np.array(x),np.array(y)
def constraints(a,b,V):
 U,Z=V;rows=[]
 for l in L:
  if l&4:continue
  X=cut_raw(a,l,'o')@U.T;Y=ann_raw(b,l,'o')@Z.T
  R=(X[:,None,:]*Y[None,:,:]).reshape((-1,len(U)))
  rows.extend(tuple(map(int,r)) for r in R if np.any(r))
 return list(dict.fromkeys(rows))
def raw_null(R,d):
 # Fraction-free independent descending elimination in the raw integral coordinates.
 P={}
 for a in R:
  z={j:c for j,c in enumerate(a) if c}
  while z:
   j=max(z)
   if j not in P:
    g=reduce(gcd,z.values())*(1 if z[j]>0 else -1)
    P[j]={k:v//g for k,v in z.items()}
    break
   B=P[j];d0=gcd(B[j],z[j]);m=B[j]//d0;n=z[j]//d0
   z={k:m*z.get(k,0)-n*B.get(k,0) for k in z.keys()|B.keys()}
   z={k:v for k,v in z.items() if v}
   if z:
    g=reduce(gcd,z.values())
    if g>1:z={k:v//g for k,v in z.items()}
 K=[]
 for j in range(d):
  if j in P:continue
  x=[Fraction(0)]*d;x[j]=Fraction(1)
  for t,v in sorted(P.items()):
   x[t]=-sum((x[k]*a for k,a in v.items() if k!=t),Fraction(0))/v[t]
  g=reduce(lcm,(a.denominator for a in x))
  K.append([int(a*g) for a in x])
 Z=np.array(K,dtype=np.int64)
 assert not np.any(np.array(R,dtype=np.int64)@Z.T)
 return len(P),Z
A=vocab(7,7);B=vocab(6,6);C=vocab(7,6)
assert (len(A[0]),len(B[0]),len(C[0]))==(494,383,356)
n7,V7=raw_null(constraints(7,7,A),len(A[0]))
n6,V6=raw_null(constraints(6,6,B),len(B[0]))
assert (n7,n6,len(V7),len(V6))==(484,375,10,8)
def op(D,c):return (D[0].T*c)@D[1]
patches=[op(A,V7[i]) for i in (0,9)]+[op(B,V6[i]) for i in (3,7)]
for m,V in zip((7,7,6,6),patches):
 strict(m,m,4,V);carry('o',m,m,4,V,True)
 assert np.array_equal(oper(m,1,'o')@V,V@oper(m,1,'o'))
N7=-(patches[0]+patches[1]);N6=-(patches[2]+patches[3])
M7=q7+N7;M6=q6+N6
assert [int(np.count_nonzero(np.any(cut_raw(m,5,'o')@N,axis=1))) for m,N in ((7,N7),(6,N6))]==[32,10]

SUPPORT=[[1,2,3,5,7,10,13,14,26,27,29,30,33,34,35,45,85,87,117,170,175,179,183,185,190,195,198,215,217,221,225,233,239,255,257,262,267,270,273,274,278,290,295,297,301,302,303,307,314,315,319,339,343,350,354,356,371,377,382,385,387,389,390,391,393,397,410,411,414,415,417,421,430,431,435,436,451,454,455,457,462,465,467,469,470,473,474,475,477,491,494,497,499,500,501,502,503,508,509,510,511,512,513,514,531,534,535,537,539,543,547,549,550,551,553,570,571,574,575,577,581,582,587,588,589,590,591,592,610,611,614,617,622,629,630,631,634,651,655,659,661,663,665,670,671,674,675,690,691,702,705,707,709,711,713,730,731,741,742,745,749,750,751,771,775,779,781,785,787,791,793,794,795,810,820,829,830,832,850,851,854,855,862,865,867,869,871,873,890,891,894,895,901,902,905,909,910,911,912,913,914,915,930,941,942,947,949,954,955,970,974,975,977,982,985,989,990,993,995,1011,1017,1019,1023,1027,1029,1033,1050,1051,1057,1061,1062,1067,1070,1071,1073,1074,1075,1094,1095,1097,1099,1105,1111,1113,1114,1158,1199,1238,1279,1316,1357,1396,1437,1441,1449,1451,1453,1486,1495,1502,1511,1516,1525,1532,1541,1562,1564,1565,1576,1577,1586,1589,1601,1615,1627,1638,1650,1655,1656,1657,1658,1659,1660,1662,1664,1680,1686,1687,1689,1691,1692,1693,1694,1695,1696,1698,1700,1716,1722,1723,1725,1727,1729,1730,1731,1732,1736,1752,1758,1759,1763,1765,1766,1767,1768,1772,1788,1794,1795,1803,1839,1875,1876,1902,1911,1912,1938,1957,1958,1961,1963,1964,1970,1971,1972,1973,1994,1997,1999,2000,2006,2007,2008,2009,2029,2030,2033,2036,2042,2043,2044,2045,2066,2069,2072,2078,2079,2080,2081,2097,2098,2100,2101,2102,2104,2105,2106,2111,2113,2116,2135,2136,2137,2140,2144,2147,2150,2151,2169,2170,2172,2173,2174,2176,2177,2178,2185,2188,2207,2208,2209,2212,2216,2222,2223,2237,2242,2243,2245,2249,2252,2253,2254,2259,2278,2279,2281,2285,2288,2289,2290,2295,2309,2313,2314,2315,2318,2321,2324,2325,2326,2331,2349,2350,2351,2354,2357,2360,2361,2362,2367,2385,2388,2392,2393,2394,2396,2397,2398,2401,2402,2405,2423,2438,2457,2460,2464,2465,2466,2468,2469,2470,2473,2477,2495,2526,2530,2531,2533,2536,2537,2538,2540,2541,2542,2546,2548,2549,2566,2567,2569,2572,2573,2574,2576,2577,2578,2582,2584,2585,2598,2602,2603,2605,2606,2608,2609,2612,2613,2617,2638,2639,2641,2642,2644,2645,2648,2649,2653,2673,2674,2680,2681,2682,2685,2690,2691,2692,2709,2710,2714,2716,2717,2718,2721,2726,2727,2728,2754,2758,2761,2762,2763,2765,2786,2790,2794,2797,2798,2799,2801,2818,2819,2820,2821,2837,2854,2857,2862,2865,2866,2869,2871,2873,2890,2892,2894,2896,2898,2900,2902,2907,2908,2909,2925,2927,2930,2933,2936,2937,2941,2942,2943,2983,3019,3054,3090],[1,2,3,13,15,26,27,37,47,77,85,117,119,170,177,179,183,185,187,190,193,194,195,198,215,221,222,233,234,239,251,257,259,263,267,270,271,274,275,278,295,302,303,305,311,314,319,330,334,341,345,347,349,350,353,355,356,358,371,377,379,383,385,387,391,393,397,399,414,417,422,427,430,433,435,436,438,450,451,457,462,467,469,470,473,477,479,490,500,505,509,512,513,530,535,539,543,554,555,575,577,579,582,583,585,587,588,589,592,617,627,629,633,634,635,650,651,654,655,659,662,663,667,670,671,673,690,695,699,703,707,709,713,715,730,731,734,737,749,750,751,753,754,770,777,781,782,783,790,791,793,794,795,810,814,815,817,820,822,828,830,832,834,835,854,855,867,870,874,891,897,899,903,911,912,913,914,930,931,939,943,947,949,951,953,954,955,970,971,977,979,983,985,987,991,994,995,1014,1015,1029,1031,1033,1050,1054,1055,1057,1062,1065,1067,1069,1070,1091,1099,1101,1102,1111,1113,1114,1115,1158,1199,1238,1279,1316,1318,1357,1359,1396,1398,1437,1439,1443,1445,1449,1453,1455,1486,1495,1502,1511,1516,1518,1525,1527,1532,1534,1541,1543,1562,1565,1576,1577,1586,1588,1589,1601,1615,1627,1638,1639,1650,1651,1653,1655,1656,1657,1658,1664,1679,1680,1689,1691,1693,1694,1698,1700,1715,1716,1727,1728,1729,1730,1734,1736,1752,1763,1765,1766,1772,1788,1804,1830,1840,1866,1875,1902,1903,1911,1938,1939,1953,1954,1956,1957,1961,1962,1963,1966,1969,1970,1990,1992,1993,1994,1997,1998,1999,2002,2005,2006,2025,2026,2028,2029,2033,2034,2038,2041,2042,2062,2064,2065,2066,2069,2070,2074,2077,2078,2097,2102,2105,2106,2108,2109,2110,2111,2113,2115,2116,2117,2135,2147,2169,2174,2177,2178,2180,2181,2182,2185,2187,2188,2189,2207,2237,2242,2243,2244,2245,2246,2248,2249,2251,2252,2257,2261,2278,2279,2280,2281,2282,2284,2285,2288,2293,2297,2309,2314,2315,2316,2320,2321,2323,2324,2329,2330,2333,2350,2351,2352,2356,2357,2360,2365,2366,2369,2386,2389,2390,2393,2397,2401,2421,2422,2423,2424,2428,2430,2433,2434,2440,2441,2458,2461,2462,2465,2469,2473,2474,2493,2494,2495,2496,2500,2502,2505,2506,2510,2512,2513,2526,2531,2532,2533,2534,2536,2537,2541,2543,2549,2567,2568,2569,2570,2572,2573,2577,2585,2598,2601,2602,2605,2609,2613,2615,2617,2619,2620,2621,2637,2638,2641,2645,2649,2653,2655,2656,2657,2673,2674,2677,2678,2680,2681,2682,2684,2686,2693,2709,2710,2713,2716,2717,2718,2720,2722,2726,2729,2746,2747,2749,2750,2754,2761,2764,2782,2783,2785,2790,2797,2798,2800,2818,2822,2824,2825,2830,2835,2836,2837,2856,2857,2861,2864,2866,2870,2872,2873,2889,2890,2891,2893,2894,2896,2901,2902,2909,2925,2926,2928,2932,2934,2937,2938,2941,2943,2983,3019,3054,3055,3090,3091]]

IDS=(7,6,3,2);I256=np.eye(256,dtype=np.int64)
V=[vocab(a,b) for a,b in ((7,3),(6,2),(7,2))]
widths=[len(U[0]) for U in V];assert widths==[1544,1548,900]
cuts=np.cumsum([0]+widths)
def exact_rank2(A):
 P={}
 for a in A:
  z=sum((int(x)&1)<<i for i,x in enumerate(a))
  while z:
   k=z.bit_length()-1
   if k in P:z^=P[k]
   else:P[k]=z;break
 return len(P)
def install(M,i,j,X):
 a,b=IDS.index(i)*64,IDS.index(j)*64
 M[a:a+64,b:b+64]=X
def strict2(m,n,h,V):
 return not np.any(((I64-oper(m,h,'o'))@V@oper(n,h,'o')-V)%2)
def whole(Q,h,l):
 P=diag([cut(m,l,'o') for m in IDS])
 Tx=diag([ui(cut_frame(m,h,'o')[0])[:,cut_frame(m,h,'o')[1]] for m in IDS])
 X=diag([cut(m,h,'o') for m in IDS])
 M=P@Q@Tx%2
 assert not np.any((P@Q-M@X)%2)
 assert M.shape==(126,126)
 assert exact_rank2(M)==126
 return M
def marks_whole(Q,h):
 X=diag([cut(m,h,'o') for m in IDS]);A=diag([annih(m,h,'o') for m in IDS])
 assert not np.any((X@Q-X)%2) and not np.any(Q@A.T%2)
 assert not np.any((Q@Q-Q)%2)
 c=0;n=0;allt=0
 for i,m in enumerate(IDS):
  for j,b in enumerate(IDS):
   Y=Q[i*64:i*64+64,j*64:j*64+64]
   use=bool(np.any(Y%2))
   n+=use
   for l in L:
    if l&h:continue
    U=cut_raw(m,l,'o');V=ann_raw(b,l,'o')
    assert not np.any(U@Y@V.T%2)
    if use:c+=len(U)*len(V)
    allt+=len(U)*len(V)
 return c,n,allt
FL=transport(3,2,1,2,'o')
strict(3,2,1,FL);carry('o',3,2,1,FL,True)
first=[]
for i,k in enumerate((0,2)):
 U=sum(((-1 if j==k else 1)*V0 for j,V0 in enumerate(Fs)))
 assert not np.any(U%2)
 FH=U//2;first.append(FH%2)
 strict(7,6,1,FH);carry('o',7,6,1,FH,True)
 assert np.array_equal(FH@M6,M7@FH)
 assert len(SUPPORT[i])==[567,552][i] and len(set(SUPPORT[i]))==len(SUPPORT[i])
 c=np.zeros(cuts[-1],dtype=np.int64);c[SUPPORT[i]]=1
 N0,N1,T=[op(Z,c[a:b]) for Z,a,b in zip(V,cuts[:-1],cuts[1:])]
 assert not np.any(T)
 assert strict2(7,3,4,N0) and strict2(6,2,4,N1) and strict2(7,2,4,T)
 Q1=diag([oper(m,1,'o') for m in IDS])
 F=np.zeros_like(Q1);install(F,7,6,FH);install(F,3,2,FL)
 assert not np.any(F@F)
 S=I256+F
 assert not np.any((S@Q1@S-Q1-F)%2)
 Q1=(Q1+F)%2
 Qn=diag([M7,M6,oper(3,4,'o'),oper(2,4,'o')])
 install(Qn,7,3,N0);install(Qn,6,2,N1);install(Qn,7,2,T)
 Q4=Qn.copy()
 corner=T+FH@N1-N0@FL
 assert not np.any(corner%2)
 install(Q4,7,2,corner)
 Q4%=2
 assert not np.any((S@Qn@S-Q4)%2)
 assert not np.any((Q1@Q4-Q4@Q1)%2)
 B1=marks_whole(Q1,1);B4=marks_whole(Q4,4)
 assert B1==B4==(37248,6,124672)
 for Q,h,l in ((Q1,1,3),(Q1,1,5),(Q4,4,5)):whole(Q,h,l)
 print('Minus high tail',(2,4,10,12)[k],'full native 256 and all actual 126x126 comparisons passed over F2.',flush=True)
 print('carry pairings on nonzero blocks / their count / all directed blocks:',B1,B4,flush=True)
 print('normalized T and actual propagated 7→2 both zero over F2;',int(np.count_nonzero(corner)),'even nonzero entries in the chosen raw integer corner before reduction.',flush=True)
assert not np.array_equal(first[0],first[1])
assert sum(len(cut(m,3,'o')) for m in IDS)==126 and sum(len(cut(m,2,'o')) for m in IDS)==60
