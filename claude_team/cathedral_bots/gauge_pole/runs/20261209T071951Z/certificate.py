#!/usr/bin/env python3
"""Manager replay requested: unrestricted real-space compact Q161 vacuum search.
Not a gate closure. No Delta, measured alpha, or fitted normalization is used.
Reproduce: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python certificate.py /path/to/repo
Requires numpy, scipy, sympy and the archived original Q161/Q125/v61 source files.
Alternatively supply the extracted charged_native root from the original native-charge package.
This is a consolidated reproduction of the executed load/search/curvature/continuation scripts.
The initial 450-iteration continuation timed out; the executed 160-iteration continuation is included instead.

Proof: at each link e=(x,y,j), H_q=gamma5 D_W(A) has forward block
Z_e=sgn_AP gamma5 F_j exp(i q A_e), reverse Z_e^*. Thus H_q is Hermitian.
S=-1/2 sum_{q,m} multiplicity(q) Tr log(H_q^2+(k e_m)^2).
Charge conjugate pairs are grouped; checked numerically at a nonuniform field.
Gauge covariance H(A+G phi)=U_phi H(A) U_phi^*, hence G^T grad S=0 and Hess(S)G=0.
Define f(x)=sum_m x/(x^2+mu_m^2). dS=-sum_q mult Tr f(H)dH.
The exact divided difference -f[x,y]=sum_m (xy-mu_m^2)/((x^2+mu_m^2)(y^2+mu_m^2)),
including x=y by continuity. Consequently Hess_ab is its signed eigenbasis Gram of
dH_a,dH_b, minus Tr f(H)d^2H_ab. No finite-difference Hessian used.
Full quotient is ker G^T, dim 481 on 48 sites; all 528 compact link angles vary.
The gauge variable has period 6pi because the smallest charge is 1/3.
k=0 is a decoupled control; 1/256 is a blind rational sensitivity probe, not a derived physical scale.
No bare action is added. This is the conditional original graded determinant, not the full
interacting physical vacuum. The exact curved branch is known from November 17;
new work is an unrestricted search and independent real-space Hessian/current implementation.

Recorded actual outputs (float last digits may vary):
grad check 78.60999976401217 78.61000029066983 ward 7.2426335040728e-13
old_curved start -100070.33755529998 end -100070.33755529998 iterations 0 grad 5.055520225133406e-13 flux_mean (1.722546424198833e-16+1j) flux_abs_std 1.9229626863835638e-16 success True
curved_perturb start -99383.79550206898 end -100070.33755137974 iterations 81 grad 0.0028417720080560643 flux_mean (-5.807301458737807e-06+0.999999999886385j) flux_abs_std 1.3910603442322045e-05 success True
flat_perturb start -39294.38810112335 end -93365.77249466536 iterations 150 grad 7.0337030201218385 flux_mean (-0.07235846088601842+0.012281765113569857j) flux_abs_std 0.9973030689734698 success False
haar start -74054.86791600364 end -93955.07180950207 iterations 150 grad 4.101792700928366 flux_mean (0.03399021538519826-0.027432472482409237j) flux_abs_std 0.9990456069227118 success False
mass test old_curved -100108.7610151639 grad 4.784908109343464e-13 iterations 0
mass test curved_perturb -100108.76101143868 grad 0.0009778451844211166 iterations 5
HESSIAN curved action -100108.7610151639 gradient 6.204406076973925e-13 eig min/max 0.03325000614700002 13493.65408453092 inertia 481 0 0 ward 1.513201549087601e-17 fd 4.666389957110882e-10
WILSON charge1 curved triangle gaussian variance 0.011739191946139938 bare phase (-1.8369701987210297e-16-1j) gaussian expectation (-1.826219507811359e-16-0.9941475964513983j)
WILSON charge1 curved winding gaussian variance 0.0002134537507921784 bare phase (-1.8369701987210297e-16-1j) gaussian expectation (-1.8367741550932724e-16-0.9998932788197142j)
FINITE static charge1 curved kphys² 19.739208802178716 response 0.00023983574440463096 4pi/(kphys² response) 2654.3990511002785 not a pole limit
continuation 160 -94038.42797618725 4.152946077163591 STOP: TOTAL NO. OF ITERATIONS REACHED LIMIT
HESSIAN continued action -94038.42797618725 gradient 4.152946077163591 eig min/max -27.794094864340043 13127.602228621943 inertia 477 4 0 ward 1.4709356160431542e-17 fd 7.271220400744572e-10

Interpretation: curved seed has an observed attraction basin in full links, and independent
positive quotient Hessian at a nonzero blind history-scale probe. The two generic starts
did not converge; the continued Haar start remains nonstationary with four negative
directions. No claim of global minimum, uniqueness, compact interacting ensemble,
scale selection or continuum pole. The finite oblique static k=(pi,pi,pi,0) response
uses the conserved native two-step charge-one current, not a small-momentum extrapolation.
The Wilson expectations are local Gaussian predictions, not full Haar averages.
Next: descend actual negative quotient modes of the nonuniform iterate using line search,
then compare converged minima and perform compact gauge integration, with no tuning to alpha.

Provenance: original source files from native-charge package, also in newtons-cathedral.
Original file SHA256:
cd8b0fc2e70f9305142839c0fe098f80de1452b75383fac21c7c8aa6d6323831 MOVING_ARF_DERIVATION.py
8877d2bfe9ee7a3a72967b921fdbf47b75ceea59ce4ff74702b430610afd2298 Q124_NATIVE_CHARGED_BARRIER.py
3809bcf86f0cecaacbec3e75807801910f259d221be187105eabc426e10fd943 Q125_NATIVE_WEDGE_CHARGED_COUPLING.py
fccc08219b0780a0b2185b440224e19c3faab819a247b9047c667b039f386366 Q161_THERMODYNAMIC_PHOTON_NATIVE_CERT.py
e6bd037ffd706150dd9fe8eeeca8908a7c1a88c71a21f589b7eb05ce93128d75 Newton_Cathedral_Full_v61.py
Read state ledgers, archived NS4 curved source, most recent gauge checkpoint header,
and manager's independent neutral Gauss/compact Wilson checkpoint header. Full compressed
previous checkpoints not decoded in this run; novelty relative to all prior files not established.
"""
import sys
from pathlib import Path
from itertools import product
import numpy as np
from scipy.linalg import eigh, null_space
from scipy.optimize import minimize

src=Path(sys.argv[1])/'research_archive/2026-11-17_q161_thermodynamic_photon/Q161_THERMODYNAMIC_PHOTON_NATIVE_CERT.py'
raw=src.read_text().split('# Fix: source-native KMS transfer scale')[0]
ns={'__file__':str(src),'__name__':'native_load'}
exec(compile(raw,str(src),'exec'),ns)
D,F,B,g5,r,M,e=ns['D'],ns['F'],ns['B'],ns['g5'],ns['r'],float(ns['v'].M_EXACT),np.r_[ns['er'],ns['el']]
assert len(e)==888
shape=np.array([6,2,2,2]); sites=np.array(list(product(*map(range,shape))))
V=len(sites); L=V*11; N=4*V
idx=np.arange(V); dest=np.ravel_multi_index(((sites[:,None,:]+D)%shape).reshape(-1,4).T,shape).reshape(V,11)
origin=np.broadcast_to(idx[:,None],dest.shape).ravel(); target=dest.ravel(); typ=np.tile(np.arange(11),V)
rr=4*origin[:,None,None]+np.arange(4)[None,:,None]+np.zeros((1,1,4),int)
cc=4*target[:,None,None]+np.arange(4)[None,None,:]+np.zeros((1,4,1),int)
phase=np.where(sites[origin,0]+D[typ,0]>=shape[0],-1,1)
blocks=phase[:,None,None]*(g5@F[typ]); assert np.max(abs(g5@B-(g5@F).conj().transpose(0,2,1)))<1e-12
base=np.kron(np.eye(V),(3*r+1-M)*g5)
G=np.zeros((L,V)); G[np.arange(L),origin]+=1; G[np.arange(L),target]-=1
assert np.linalg.matrix_rank(G)==V-1
U=null_space(G.T); assert U.shape==(528,481)
charges=[(1.,6),(2/3,18),(1/3,18)]
def ham(A,q):
    z=blocks*np.exp(1j*q*A)[:,None,None]
    h=base.copy(); np.add.at(h,(rr,cc),z); np.add.at(h,(cc,rr),z.conj()); return h,z
def valuegrad(A,k):
    mm=(k*e)**2; total=0.;grad=np.zeros(L)
    for q,m in charges:
        h,z=ham(A,q); w,v=eigh(h,check_finite=False,driver='evd')
        den=w[:,None]**2+mm[None,:]
        total-=.5*m*np.log(den).sum()
        f=(v*(w*np.reciprocal(den).sum(axis=1)))@v.conj().T
        grad-=2*m*np.real(np.einsum('lij,lij->l',f[rr,cc].conj(),1j*q*z))
    return total/V,grad/V
def loops(A):
    A=A.reshape(V,11); lookup={tuple(d):i for i,d in enumerate(D)}; out=[]
    for i in range(3):
        for j in range(3,11):
            d=D[j]+D[i]
            if tuple(d) in lookup:
                l=lookup[tuple(d)]
                out.extend(A[:,j]+A[dest[:,j],i]-A[:,l])
    return np.array(out)
def hessian(A,k):
    mm=(k*e)**2; H=np.zeros((L,L)); diagonal=np.zeros(L)
    for q,m in charges:
        h,z=ham(A,q); w,v=eigh(h,check_finite=False,driver='evd')
        inv=1/(w[:,None]**2+mm[None,:]); f=(v*(w*inv.sum(axis=1)))@v.conj().T
        C=(w[:,None]*w[None,:])*(inv@inv.T)-(inv*mm)@inv.T
        J=np.empty((L,N,N),complex)
        vr=v.reshape(V,4,N)
        for l,(a,b) in enumerate(zip(origin,target)):
            x=vr[a].conj().T@(1j*q*z[l])@vr[b]
            J[l]=x+x.conj().T
        J=J.reshape(L,-1); c=C.ravel()
        for sel,sgn in [(c>0,1),(c<0,-1)]:
            tmp=J[:,sel]*np.sqrt(abs(c[sel]))
            H+=m*sgn*(tmp.real@tmp.real.T+tmp.imag@tmp.imag.T)
        diagonal+=2*m*q*q*np.real(np.einsum('lij,lij->l',f[rr,cc].conj(),z))
    H[np.diag_indices(L)]+=diagonal
    return H
def report(label,A,k):
    f,g=valuegrad(A,k); H=hessian(A,k); K=U.T@H@U
    ward=np.linalg.norm(H@G)/max(1,np.linalg.norm(H)*np.linalg.norm(G))
    rng=np.random.default_rng(73); z=rng.normal(size=L);z/=np.linalg.norm(z); eps=1e-5
    fd=V*(valuegrad(A+eps*z,k)[1]-valuegrad(A-eps*z,k)[1])/(2*eps)
    err=np.linalg.norm(fd-H@z)/max(1,np.linalg.norm(fd)); assert err<2e-6 and ward<1e-9
    ev=np.linalg.eigvalsh(K)
    print('HESSIAN',label,'action',f,'gradient',np.linalg.norm(g),'eig min/max',ev[0],ev[-1],'inertia',sum(ev>1e-7),sum(ev<-1e-7),sum(abs(ev)<=1e-7),'ward',ward,'fd',err,flush=True)
    if ev[0]>1e-7:
        lookup={tuple(d):i for i,d in enumerate(D)}; j=lookup[(1,-1,0,0)]; l=lookup[(1,0,0,0)]
        b=np.zeros(L); b[j]=1;b[11*dest[0,j]]=1;b[l]=-1
        winding=np.zeros(L); winding[0]=1; winding[11*dest[0,0]]=1
        for nm,c in [('triangle',b),('winding',winding)]:
            assert np.linalg.norm(G.T@c)==0
            u=U.T@c; var=u@np.linalg.solve(K,u); hol=np.exp(1j*c@A); W=hol*np.exp(-var/2)
            print('WILSON charge1',label,nm,'gaussian variance',var,'bare phase',hol,'gaussian expectation',W,flush=True)
        kk=np.array([np.pi,np.pi,np.pi,0]); physical=np.array([0,np.pi,np.pi,0]); src=np.zeros(11,complex)
        for i in range(3,11):
            j=lookup[tuple(np.r_[1,-1-D[i,1:]])];src[i]+=1/16;src[j]+=np.exp(-1j*D[i]@kk)/16
        cur=np.exp(1j*sites@kk)[:,None]*src.conj()[None,:]/np.sqrt(V); c=cur.ravel();assert np.linalg.norm(G.T@c)<1e-12
        u=U.T@c; response=np.vdot(u,np.linalg.solve(K,u)).real
        print('FINITE static charge1',label,'kphys²',physical@physical,'response',response,'4pi/(kphys² response)',4*np.pi/((physical@physical)*response),'not a pole limit',flush=True)
    return H,ev
def run():
    rng=np.random.default_rng(20261209); old=np.tile(np.r_[np.full(3,3*np.pi/4),[-np.pi/4,np.pi/2,np.pi/2,5*np.pi/4,np.pi/2,5*np.pi/4,5*np.pi/4,2*np.pi]],V)
    a=rng.normal(0,.2,L)
    val,g=valuegrad(a,0.); z=rng.normal(size=L); z/=np.linalg.norm(z); eps=1e-5
    fd=(valuegrad(a+eps*z,0)[0]-valuegrad(a-eps*z,0)[0])/(2*eps)
    print('grad check',fd,g@z,'ward',np.linalg.norm(G.T@g),flush=True)
    assert abs(fd-g@z)<1e-4 and np.linalg.norm(G.T@g)<1e-8
    for q,_ in charges:
        x=np.linalg.eigvalsh(ham(a,q)[0]);y=np.linalg.eigvalsh(ham(a,-q)[0])
        assert np.max(abs(np.sort(x*x)-np.sort(y*y)))<1e-10
    phi=rng.normal(size=V); assert abs(valuegrad(a+G@phi,0)[0]-val)<1e-8
    sols=[]
    for label,A in [('old_curved',old),('curved_perturb',old+rng.normal(0,.25,L)),('flat_perturb',rng.normal(0,.25,L)),('haar',rng.uniform(-3*np.pi,3*np.pi,L))]:
        f0=valuegrad(A,0)[0]
        fit=minimize(lambda x:valuegrad(x,0),A,jac=True,method='L-BFGS-B',options={'maxiter':150,'ftol':1e-12,'gtol':1e-6,'maxls':30})
        f,g=valuegrad(fit.x,0); w=np.exp(1j*loops(fit.x)/3)
        print(label,'start',f0,'end',f,'iterations',fit.nit,'grad',np.linalg.norm(g),'flux_mean',np.mean(w),'flux_abs_std',np.std(w),'success',fit.success,flush=True)
        sols.append((label,fit.x.copy(),f))
    k=1/256
    for label,A,f in sorted(sols,key=lambda x:x[2])[:2]:
        fit=minimize(lambda x:valuegrad(x,k),A,jac=True,method='L-BFGS-B',options={'maxiter':120,'ftol':1e-13,'gtol':1e-6})
        val,g=valuegrad(fit.x,k);print('mass test',label,val,'grad',np.linalg.norm(g),'iterations',fit.nit,flush=True)
        if label=='old_curved':report('curved',fit.x,k)
    a=sols[3][1]
    fit=minimize(lambda x:valuegrad(x,k),a,jac=True,method='L-BFGS-B',options={'maxiter':160,'ftol':1e-12,'gtol':1e-6})
    print('continuation',fit.nit,fit.fun,np.linalg.norm(fit.jac),fit.message,flush=True)
    report('continued',fit.x,k)
if __name__=='__main__':run()
