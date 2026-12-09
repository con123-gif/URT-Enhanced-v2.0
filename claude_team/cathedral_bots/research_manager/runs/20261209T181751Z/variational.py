"""Full positive cyclic NOV7 transfer: squeezed Gaussian and radial Jensen bound.
Run with sectors.py and pinned nov7.py in same directory.
"""
import sys
from pathlib import Path
exec(Path(__file__).with_name('sectors.py').read_text().split('e=lambda k:')[0])
from scipy.optimize import minimize_scalar, minimize
from scipy.special import roots_genlaguerre, gammaln, logsumexp
from scipy.stats import qmc
from scipy.special import ndtri
from scipy.linalg import eigh
r2=r*r; e=lambda k:2*np.arcsinh(np.sqrt(k)/(2*r)); b=lambda k:np.sqrt(k*(r2+k/4))
base=sum(e(ka))+sum(e(mu)); D=sum(e(mu)-e(mu-2)); threshold=2*min(e(ka))-D
# rank-8 portal projector (not a new action term, only variational state).
U,s,_=np.linalg.svd(V,full_matrices=False); W=U[:,:8].T@V; U=U[:,:8]; Pr=W.T@np.linalg.solve(W@W.T,W); rank=8
assert np.linalg.norm(Pr@Pr-Pr)<1e-12
# conditional exact hidden Gaussian integration; radial Jensen on only 8 complex portal coords
nodes,weights=roots_genlaguerre(128,rank-1); lw=np.log(weights)-gammaln(rank)
def trial(t,g=1.,rad=True):
    Kp=np.diag(ka)+t*Pr; kp,O=eigh(Kp); Bp=(O*b(kp))@O.T
    Cprec=Bp+(np.diag(ka)-Kp)/2; C=np.linalg.inv(Cprec)
    # m = E W for whitened proper complex Gaussian; y integral exact with free trial.
    m=g*g/2*np.einsum('a,aij,jk,akl,li->',1-1/b(mu),T,C,T,C,optimize=True)
    cost=sum(e(kp))-sum(e(ka))-np.linalg.slogdet(Bp)[1]+np.linalg.slogdet(Cprec)[1]
    # radial bound: R^2~Gamma(rank,1); E[W|R^2]=m R^4/(rank(rank+1)).
    radcost=-logsumexp(lw-m*nodes**2/(rank*(rank+1)))
    return cost+(radcost if rad else m),cost,m,radcost,C
print('threshold comparator neutral',threshold,'base free energy',base)
for g in [0,.25,.5,1]:
    ans=minimize_scalar(lambda t:trial(t,g)[0],bounds=(0,100),method='bounded',options={'xatol':1e-8}); val,c,m,rad,_=trial(ans.x,g)
    print('g',g,'t',ans.x,'upper energy',val,'squeeze cost',c,'mean quartic',m,'radial cost',rad,'gap lower',threshold-val,'unsqueezed',trial(0,g)[0]); assert val<=trial(0,g)[0]+1e-7
# independent QMC expectation at optimized state and exact radial bound via numerical integral
from scipy.integrate import quad
ans=minimize_scalar(lambda t:trial(t,1)[0],bounds=(0,100),method='bounded'); val,c,m,rad,C=trial(ans.x)
integ=quad(lambda x:np.exp((rank-1)*np.log(x)-x-gammaln(rank)-m*x*x/(rank*(rank+1))),0,np.inf,epsabs=1e-12)[0]
assert abs(-np.log(integ)-rad)<1e-10
S=W@C@W.T; L=np.linalg.cholesky(S); P=np.array(P); records=[]
for seed in range(8):
    X=ndtri(qmc.Sobol(16,scramble=True,seed=seed+81).random_base2(15)); z=(X[:,:8]+1j*X[:,8:])/np.sqrt(2); f=z@L.T@U.T; h=f*f@P.T
    quart=abs(h)**2@(1-1/b(mu))/4
    records.append([quart.mean(),np.exp(-quart).mean()])
R=np.array(records); avg=R.mean(0);se=R.std(0,ddof=1)/np.sqrt(8);print('QMC mean quartic and overlap',avg,'SE',se,'exact mean',m,'radial lower overlap',integ,'QMC trial energy',c-np.log(avg[1]));assert abs(avg[0]-m)<5*se[0] and avg[1]>integ
print('all assertions passed; floating numerical variational test, not interval certified')
