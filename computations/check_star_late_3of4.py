"""Exact finite color controls and variance margins for the partial late split."""
from fractions import Fraction as F
from pathlib import Path
from runpy import run_path

HERE=Path(__file__).resolve().parent
old=run_path(str(HERE/'check_earlier_private_star.py'))
Q0=(1,0);Q1=(0,1);P=(1,1)
copies=((Q0,Q0),(Q0,P),(Q1,Q1),(Q1,P)) # (reflected spare R, new Z)
def covariance(t,u):
    if t==u:return 1
    assert abs(t[0]*u[1]-t[1]*u[0])==1
    return -1
assert sum(covariance(R,Z) for R,Z in copies)==0
assert sum(covariance(P,Z) for R,Z in copies)==0
assert sum(covariance(Q0,Z) for R,Z in copies)==-2
assert sum(covariance(Q1,Z) for R,Z in copies)==-2
assert all(covariance(P,R)==-1 for R,Z in copies)
Pe=old['Pe']; M=old['M']; gamma2=old['gam2']; j=old['j']; a=old['pad']; k=old['op']; rho2=old['R']
G_norm2=Pe+8*Pe*Pe/M+gamma2*Pe*Pe/j
kappa2=2*gamma2*Pe*Pe/G_norm2
assert 0<kappa2.l<kappa2.u<1
eps2=F(1,5)
total=rho2/k+eps2+eps2*kappa2/a
assert total.u<F(99856,100000)
share=eps2*(Pe+8*Pe*Pe/M)/G_norm2
assert share.l>F(6,100)
assert (rho2/k+F(1,10)*(1+kappa2/a)).u<F(83,100)
assert (F(49,36)*rho2/k+rho2/(36*(kappa2+a))).u<1
eta=old['eta']; ell=old['ell']; b=old['b']
oeq=ell-b
# Defect no-go with h=1: rho > sqrt(2-2rho/sqrt(ell)).
# Since 2-rho²>0, square rho/sqrt(ell) > 1-rho²/2.
assert (rho2/ell).l>((1-rho2/2)**2).u and oeq.l>0
print('All four reflected-spare covariance averages are integral pair controls.')
print('Γ norm²',G_norm2,'κ²',kappa2,'variance before fill',total)
