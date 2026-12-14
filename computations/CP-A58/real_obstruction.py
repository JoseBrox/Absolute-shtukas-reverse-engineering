from locallead3 import *
from itertools import product
G=(255,0,0,1);ph=phases[tuple(x%16 for x in G)];st=Counter();details={}
for off in product(range(2),range(8),range(8),range(2),range(2),range(2)):
 k=tuple((-2*x)%64 for x in off)
 if any(k[i]%STEP[i]!=eps6(G)[i] for i in range(6)) or tuple(x%8 for x in k[1:3])!=ph:continue
 v=evR(G,k).copy();v[2]^=32*off[0];v[3]^=32*off[0];z=((np.eye(5,dtype=np.int64)+rh(G))@v)%Hmods
 assert all(z[j]==0 for j in (0,1,2,4)) and z[3]%64==0
 o=int(z[3]//64)%2;st[o]+=1;details.setdefault(off[:3],set()).add(o)
assert details[(0,3,4)]=={0}
print('real phases',ph,'cases',st,'details',details)
