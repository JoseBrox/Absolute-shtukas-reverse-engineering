"""Exact scalar lanes of the monic six-chart compression diagram."""
from itertools import product
from math import gcd

W = ('bcde','acdf','abef','cbed','cafd','bafe')
E = ('cd','af','be','cd','af','be')
K = (4,5)*3
words = dict(zip("abcdef", ("0011", "0101", "0110", "1001", "1010", "1100")))

def mul_u(v, n):
    return ((6*v[-1]) % n,) + v[:-1]

def mask(k, n):
    d = [n]*7
    for j in range(7):
        a = tuple(int(i==j) for i in range(7))
        for _ in range(k):
            a = mul_u(a, n)
        for i,b in enumerate(a):
            d[i] = gcd(d[i],b)
    return d

def h(i, incoming, outgoing, b, n):
    s,l = (incoming,outgoing) if i%2 else (outgoing,incoming)
    return dict(zip(W[i], (l,s,(b-s)%n,(b-l)%n)))

def diff(Y, n):
    return [tuple((Y[i][w]-Y[(i+1)%6][w])%n for w in E[i]) for i in range(6)]

def recover_delta(C, n):
    b = 0
    ans = []
    for i, (x,y) in enumerate(C):
        ans.append(h(i,0,x,b,n))
        b = (b-x-y)%n
    assert b == 0
    return ans

for i,(a,b) in enumerate(((1,2),(2,3),(1,3))*2):
    def move(w):
        s = list(words[w]); s[a],s[b] = s[b],s[a]
        return "".join(s)
    assert tuple(map(move,W[i])) == tuple(words[w] for w in W[(i+1)%6])
    assert all(move(w) == words[w] for w in E[i])

for p,t in product((2,3,5,7),range(1,5)):
    n = p**t
    masks = {k:mask(k,n) for k in (0,2,3,4,5,6,7,8,7*t-1)}
    for k,D in masks.items():
        q,a = divmod(k,7)
        assert D == [gcd(n,6**(q+int(j<a))) for j in range(7)]
        size = 1
        for d in D:
            size *= n//d
        expect = 7*t if p>3 else (7-a)*max(t-q,0)+a*max(t-q-1,0)
        assert size == p**expect
    for j in range(7):
        images = []
        for i,m in enumerate(K):
            x = masks[m][j]%n
            z = [(0,0)]*6
            z[i] = (x,(-x)%n)
            images.append(z)
        b = masks[7][j]%n
        for i in range(5):
            z = [(0,0)]*6
            z[i],z[5] = (0,b),(0,(-b)%n)
            images.append(z)
        for z in images:
            assert diff(recover_delta(z,n),n) == z
        for g in range(7):
            x = [0]*6
            B = b if g==6 else 0
            if g<6:
                x[g] = masks[K[g]][j]%n
            Y = [h(i,x[(i-1)%6],x[i],B,n) for i in range(6)]
            assert diff(Y,n) == [(0,0)]*6
            for i,m in enumerate(K):
                s0,s1 = [W[i].index(w) for w in E[i]]
                assert (s0,s1) == ((1,2) if m==4 else (0,3))
                assert (s0,s1) == tuple(W[(i+1)%6].index(w) for w in E[i])
                q = [(Y[i][W[i][r]],Y[i][W[i][2+r]]) for r in (0,1)]
                y0,y1 = (q[s%2][s//2] for s in (s0,s1))
                assert (s0%2,s0//2,s1%2,s1//2) == ((1,0,0,1) if m==4 else (0,0,1,1))
                assert (y0,y1) == (x[i],(B-x[i])%n)
                v = tuple(B if k==j else 0 for k in range(7))
                s = tuple((y0+y1)%n if k==j else 0 for k in range(7))
                assert (mul_u(s,n) if m==4 else s) == (mul_u(v,n) if m==4 else v)
    if p in (2,3):
        top = (0,)*6+(6**(t-1)%n,)
        assert any(top) and mul_u(top,n) == (0,)*7 and masks[2][6] == 1
        if t==1:
            assert masks[7] == [n]*7 and masks[2][2] == 1 and masks[3][3] == 1
    else:
        assert masks[4] == masks[5] == masks[7] == [1]*7

print('112 residue lanes; 1,232 cycle-image and 784 compatible generators; exact old normalized marks.')
