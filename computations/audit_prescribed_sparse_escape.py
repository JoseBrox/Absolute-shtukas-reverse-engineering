"""Prescribed cyclic Smith entry in a uniformly sparse integer graph difference."""
from sympy import Matrix, eye, ZZ
from sympy.matrices.normalforms import smith_normal_form

def presentation(m, radix=2):
    assert m>0 and radix>1
    bits=[]
    while m:
        m,b=divmod(m,radix)
        bits.append(b)
    bits.reverse()
    L=len(bits);s=2*L+1
    E=eye(s); y=lambda j:E[:,j];x=lambda j:E[:,L+j]
    co=[y(j)-y(j-1) for j in range(1,L+1)]
    co += [x(j)-(radix*x(j-1) if j>1 else 0*x(1))-bits[j-1]*y(j)
           for j in range(1,L+1)]
    return Matrix.hstack(*co,x(L)),Matrix.hstack(*co,y(0))

def diag(A):
    D=smith_normal_form(A,domain=ZZ)
    return [abs(D[i,i]) for i in range(min(D.rows,D.cols)) if D[i,i]]

def test(m,k):
    P,Q=presentation(m,k);s=P.rows
    assert (P-Q).rank()==1
    for B,ref in [(P,[1]*(s-1)+[m]),(Q,[1]*s)]:
        N1=max(sum(abs(B[i,j]) for i in range(s)) for j in range(s))
        Ni=max(sum(abs(B[i,j]) for j in range(s)) for i in range(s))
        assert N1<=2*k and Ni<=k+1
        assert diag(B)==ref
        if s<35:
            T=2*eye(s)-B
            G=Matrix.vstack(Matrix.hstack(eye(s),eye(s)),Matrix.hstack(2*eye(s),T))
            assert diag(G)==[1]*s+ref
    A=Q.inv() # (2I-T')^(-1) sends Γ(T') to Γ(1).
    assert all(v.q==1 for v in A)

if __name__=='__main__':
    nums=[1,2,3,5,7,11,16,31,37,80,127,257,701,1021,2**17,2**21-1,31**7]
    for k in [2,3,7]:
        for m in nums:test(m,k)
    print(f'{3*len(nums)} prescribed entries: exact sparse Smith, unit repair, full graph Smith on small cases and uniform row/column bounds.')
