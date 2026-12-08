"""
Conditional native NOV7 kinetic selector and resonant recycling candidate.
2026-12-08T143857Z. Independent review/CI pending. No gate closure.
Reproduce: OPENBLAS_NUM_THREADS=1 python kinetic_selector.py /path/to/nov7.py
Original NOV7 research_archive/2026-11-07_joint_interacting_native/
cathedral_constructed_joint_dynamics_2026_11_07.py, Git blob
7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 verified from original-action archive.
Read AGENTS a45bff80c17a9ffcfe344ffd61366806e726226d, STATE
dd68baf057d534da9f1b36a4f01bb2ca747f2c00, relevant RESEARCH_STATE
91e1c96fdf5cc470174397d83fde377bc05685fd. Seven Dec8 archives materialized,
report portions inspected. Library search missed prior ZIPs; previous pair
certificate 5922e121041bc58682c3acbccd99f1239a687121, energy exchange
6bb80eacfef4fb1d48e9305adab91e8a5238113b and exact certification
7ccc5d0c12681c0d791600280667230eed98f1e5 read. History inspection incomplete.

PROOF: NOV7 complex charge-one x, charge-two y allows y <-> xx and
conjugates. OCT28 real y+y -> x+x cannot simply be copied: wrong charge.
Instead y5+anti-y5 -> x+anti-x via actual NOV7 cubic. Select the lightest
P5 clock mode and lightest active vertex mode; include all portal-active
intermediate branches. Conditional canonical external Lorentzian time,
T_aij=sum_f h_fa (Ru_i)_f(Ru_j)_f, vertex 2T/sqrt(24).
For invariant S and angle cosine z, t=M^2+a^2-S/2+2pqz,
A_abij=(4/24)sum_c T_aic T_bjc/(t-m_c^2). Signs distinguishable, one
charge-allowed exchange diagram; no y^2 x^2 contact. Cross section is
integral (q/p) avg|A|^2/(32pi S) dz. Thermal average uses relativistic
Maxwell-Boltzmann invariant integral. Threshold check first caught an
extra factor 2, corrected and rerun. Selected single channel suffices
for kinetics, NOT full pair rate. Stripped couplings, no target inputs.

Homogeneous charge-symmetric classical gas, rapid internal thermal and
polarization mixing, common T(t), x restricted to active modes. Let per
sign n=(nx,n3,n5), fixed E=sum n_i e_i(T), Z_i=sum d m^2 T K2(m/T)/(2pi^2),
e_i=3T+weighted m K1/K2, f_i=n_i/Z_i.
D_s=C_s(T)(f_s-fx^2), C_s=sum Z_mode Gamma_mode K1/K2.
P=C_pair(T)(f5^2-fx^2), C_pair=Z5,k^2 <sigma v>.
n'=(2(D3+D5)+P,-D3,-D5-P), T fixed by conserved initial energy,
not a thermostat. Conjugate doubles E and entropy, net charge zero.
Ring momentum not tracked separately by fast mixing approximation.
Microreversibility gives reverse reactions. Per-sign entropy
s=E/T+sum n_i(1-log f_i), derivative
sum D_s log(f_s/fx^2)+P log(f5/fx)>=0.
Equality in positive interior requires f3=f5=fx^2 and f5=fx,
hence f=1. Equilibrium T unique because equilibrium energy strictly
increases with T. Negative entropy Hessian diag(1/n_i)+
e e^T/(T^2 sum n_i e_i'), positive definite; reaction vectors span R^3,
strict local attraction. Global boundary convergence not proved.
Without pair, nx+2(n3+n5) conserved and a fugacity survives.
Pair rate much smaller than decays. Finite-difference numerical gap is
cancellation-sensitive, not a rigorous physical timescale. Energy residual
checks enforcement of closure, not independent microscopic conservation.

ACTUAL EXECUTED OUTPUT (kinetics.py and beam.py independently executed;
combined here for reproduction, private checkpoint contains exact originals).
decay widths per stripped g_s^2 [(0.00732830550622997,0.009192017487775556),
(0.0005531041208868645,0.0006151910504264944)]
neutral pair k=18,m=9,M=4.001278386358272,a=1.415117806536006,
threshold sigma*v=1.613731761047607e-09.
Thermal sigma*v at T=.5,1,2: 1.004118219343938e-09,
6.560136163194227e-10,3.1537742775901126e-10.
Columns: energy label T*, initial fugacity multipliers, relative g5,
pair active, final odds,Tfinal,gap estimate,relative equilibrium error,
energy residual,entropy gain.
.5 (2,.7,.4) 1 True 1.4785124429559209 .4999999999835707 3.837014083278222e-15 1.1446843473095214e-10 4.440892098500626e-16 .003059452280172792
.5 (.7,2,.5) 1 True 1.4785124429287828 .500000000003562 3.837014083278222e-15 2.497424489433797e-11 4.440892098500626e-16 .0036475553259158744
.5 (.7,.5,2) 1 True 1.4785124429120167 .5000000000159698 3.837014083278222e-15 1.1139733580023403e-10 4.440892098500626e-16 .00517203261250021
1 (2,.7,.4) 1 True 1.1827360667588636 .9999999999581063 1.0258441778398512e-12 1.482867162394541e-10 4.440892098500626e-16 .8023152879822248
1 (.7,2,.5) 1 True 1.1827360666787161 1.0000000002739673 1.0258441778398512e-12 9.748704066225855e-10 4.440892098500626e-16 1.0001534261640472
1 (.7,.5,2) 1 True 1.1827360667573783 .9999999999645289 1.0258441778398512e-12 1.2621703682214047e-10 4.440892098500626e-16 1.1387722762026442
2 (2,.7,.4) 1 True 1.0675379861077146 1.9999999999931966 1.1883994650684892e-11 1.1520118192720474e-11 7.849276784099857e-14 27.48685756682562
2 (.7,2,.5) 1 True 1.0675379860916865 2.0000000003102985 1.1883994650684892e-11 5.269589209433434e-10 8.126832540256146e-14 33.445382056123435
2 (.7,.5,2) 1 True 1.0675379860694039 2.000000000751433 1.1883994650684892e-11 1.275914152110147e-09 4.440892098500626e-16 34.95131073004677
1 (.7,2,.5) .5 True 1.18273606667854 1.0000000002746605 6.411500000678972e-14 9.773389875178395e-10 4.440892098500626e-16 1.0001534261640472
1 (.7,2,.5) 2 True 1.182736066673338 1.0000000002951217 1.6413517621126903e-11 1.050149744941109e-09 4.440892098500626e-16 1.0001534261640188
1 (.7,2,.5) 1 False 1.192120855178286 .9646073266843287 .0005448034882082328 .13510217272422786 4.440892098500626e-16 .9371976663773296
posthoc Pure odds 6.19606606165215e-06, equilibrium odds
1.478512442933698,1.1827360667483617,1.0675379861073735. PASS.
Command wrapper timed out despite captured final PASS; exit not confirmed.

ALTERNATE: select lowest P3 parent and minimum-rest-energy open mixed
pair, opposite momenta derived by conservation. k=18, branches 0,1,
m=h=9, parent mass 4.243845982730506, daughter masses
1.415117806536006,1.5438302082873858, p=1.520389933771634,
P3 Gram 1.1233981159720872, P5 mixed Gram .0007549907905921955.
P5 same-beam and cross-beam squared-invariant detunings:
-7.999995099636742,-6.476581877055157,+2.0000000000000107.
Half angles 0,.01,.05,.1,.2,.4,.8,1.57 yield 0,0,0,0,0,0,1,3
possible P5 resonances. PASS. Conditional inverse-production filter:
P3 on shell while P5 off shell in ideal fixed-magnitude narrow beams.
No derived beam preparation, finite-width transport, escape, or pump.
NEXT: compute scattering and transport of these specific daughter modes
through native five-solid/clock network, whether a self-generated
directional distribution survives and recycles preferentially, then
solve energy/charge-conserving nonequilibrium kinetics. No fitted data.
Scope: canonical continuation, weak tree interactions, classical gas,
unit stripped gains (original relative gain not derived), numerical
quadrature/interpolation, no full pair rate, no independent CI/lab.
No RH work, source edits, or gate closure.
"""
import sys, subprocess
from pathlib import Path
import numpy as np
from scipy.special import kn
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss
raw=Path(sys.argv[1]); assert subprocess.check_output(['git','hash-object',str(raw)],text=True).strip()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
prefix='\n'.join(line for line in raw.read_text().split('# For any 50-component complex vertex scalar')[0].splitlines() if not line.startswith(('Delta=','eta=')))
s={};exec(prefix,s);assert 'Delta' not in s
idx=[i for g in s['geom'].values() for i in range(g['offset'],g['offset']+g['V'])]
K=(s['D']@s['D']+s['Cbridge'])[np.ix_(idx,idx)];R=s['C']@s['Plinear'];w,U=np.linalg.eigh(K)
groups=[]
for i,v in enumerate(w):
    if not groups or abs(v-w[groups[-1][0]])>1e-8: groups.append([i])
    else:groups[-1].append(i)
B=[R@U[:,g] for g in groups];active=[i for i,b in enumerate(B) if np.linalg.norm(b)>1e-9];B=[B[i] for i in active];l=np.array([w[groups[i][0]] for i in active]);d=np.array([b.shape[1] for b in B]);H=[b@b.T for b in B]
N=s['N'];r=s['r'];theta=s['theta'];n=np.arange(N);sh=lambda q:r*r*(2-2*np.cos(q*theta-2*np.pi*n/N))
x=np.sqrt(l[:,None]+sh(1));ys=np.sqrt(np.array([18,16])[:,None]+sh(2));width=[]
for P,Y in zip([s['P3'],s['P5']],ys):
    G=np.array([[np.trace(P@(a*b))/4 for b in H] for a in H]);assert G.min()>-1e-10;G=np.maximum(G,0)
    W=[]
    for k,M in enumerate(Y):
        a=x[:,:,None];b=x[:,(k-n)%N].T[None,:,:];ok=M>a+b;rad=(M*M-(a+b)**2)*(M*M-(a-b)**2)
        W.append(np.sum(G[:,None,:]*np.sqrt(np.maximum(rad,0))*ok)/(8*np.pi*N*M**3))
    width.append(W)
width=np.array(width);assert width.min()>0
print('decay width min,max per stripped g_s^2',[(float(a.min()),float(a.max())) for a in width])
k=int(np.argmin(ys[1]));i,m=np.unravel_index(np.argmin(x),x.shape);M=ys[1,k];a=x[i,m];P=s['P5'];ev,V=np.linalg.eigh(P);v=V[:,ev>.5]
T=[np.einsum('fa,fi,fj->aij',v,B[i],b) for b in B];C=np.stack([np.einsum('aiq,bjq->abij',t,t) for t in T]);internal=x[:,(k-m)%N]**2
assert M>a and np.linalg.norm(C)>0
zg,wg=leggauss(24)
def sigma(S):
    p=np.sqrt(S/4-M*M);q=np.sqrt(S/4-a*a);t=M*M+a*a-S/2+2*p*q*zg
    A=4/N*np.einsum('zc,cabij->zabij',1/(t[:,None]-internal),C)
    avg=np.sum(A*A,axis=(1,2,3,4))/16
    return q/p*np.dot(wg,avg)/(32*np.pi*S)
threshold=4/N*np.einsum('c,cabij->abij',1/(a*a-M*M-internal),C)
sv0=np.sqrt(M*M-a*a)*np.sum(threshold**2)/16/(32*np.pi*M**3)
assert abs(sigma(4*M*M+1e-7)*2*np.sqrt(1e-7/4)/np.sqrt(M*M+1e-7/4)/sv0-1)<1e-6
print('neutral pair channel k,m, masses, threshold sigma*v',k,m,M,a,sv0)
def sv(T):
    val=quad(lambda E: sigma(E*E)*(E*E-4*M*M)*E*E*2*kn(1,E/T),2*M,2*M+55*T,epsabs=1e-30,epsrel=2e-6)[0]
    return val/(8*M**4*T*kn(2,M/T)**2)
tgrid=np.geomspace(.12,8,120);svgrid=np.array([sv(t) for t in tgrid]);assert np.all(svgrid>0)
print('thermal sigma*v at T=.5,1,2',[sv(t) for t in [.5,1,2]])
masses=[x.ravel(),ys[0],ys[1]];deg=[np.repeat(d,N),np.full(N,4),np.full(N,4)]
def thermo(T):
    Z=[];E=[];Zmode=[]
    for mm,dd in zip(masses,deg):
        f=dd*mm**2*T*kn(2,mm/T)/(2*np.pi**2);ee=3*T+mm*kn(1,mm/T)/kn(2,mm/T)
        Z.append(f.sum());E.append(f@ee/f.sum());Zmode.append(f)
    return np.array(Z),np.array(E),Zmode
def flux(T,occ,g5=1.,pair=True):
    Z,E,zmode=thermo(T);f=occ/Z
    rates=[np.dot(zmode[j+1],width[j]*kn(1,ys[j]/T)/kn(2,ys[j]/T)) for j in range(2)]
    rates[1]*=g5**2
    D=np.array(rates)*(f[1:]-f[0]**2)
    P=(zmode[2][k]**2*np.exp(np.interp(np.log(T),np.log(tgrid),np.log(svgrid)))*g5**4*(f[2]**2-f[0]**2)) if pair else 0.
    return np.array([2*D.sum()+P,-D[0],-D[1]-P]),D,P,f
def run(Tstar,f0,g5=1.,pair=True):
    Z,E,_=thermo(Tstar);energy=Z@E
    def temperature(occ):
        return brentq(lambda T:occ@thermo(T)[1]-energy,.12,8,xtol=1e-12)
    occ=Z*np.array(f0);occ*=energy/(occ@E)
    def rhs(t,y):
        v=y*Z;T=temperature(v);return flux(T,v,g5,pair)[0]/Z
    def entropy(y):
        v=y*Z;T=temperature(v);z,_,_=thermo(T);return energy/T+np.sum(v*(1-np.log(v/z)))
    h=1e-5;J=np.column_stack([(rhs(0,np.ones(3)+h*np.eye(3)[j])-rhs(0,np.ones(3)-h*np.eye(3)[j]))/(2*h) for j in range(3)])
    eig=np.linalg.eigvals(J);assert np.max(eig.real)<1e-9
    if pair: assert np.max(eig.real)<0
    gap=-max(eig.real) if pair else -sorted(eig.real)[1]
    tf=35/gap;ts=np.r_[0,np.geomspace(tf*1e-10,tf,90)]
    sol=solve_ivp(rhs,(0,tf),occ/Z,method='BDF',rtol=2e-8,atol=1e-10,t_eval=ts);assert sol.success and sol.y.min()>0,sol.message
    ent=np.array([entropy(y) for y in sol.y.T]);assert np.min(np.diff(ent))>-1e-6*max(1,abs(ent[-1]))
    v=sol.y[:,-1]*Z;T=temperature(v);err=max(abs(sol.y[:,-1]-1))
    if pair:assert err<2e-5,(Tstar,f0,err)
    energyerr=max(abs((y*Z)@thermo(temperature(y*Z))[1]/energy-1) for y in sol.y.T)
    print('run',Tstar,f0,g5,pair,'odds',v[2]/v[1],'Tfinal',T,'gap',gap,'relative equilibrium error',err,'energy residual',energyerr,'entropy gain',ent[-1]-ent[0])
    return v[2]/v[1]
for t in [.5,1.,2.]:
    for f0 in [(2,.7,.4),(.7,2,.5),(.7,.5,2)]:run(t,f0)
for g in [.5,2.]:run(1.,(.7,2,.5),g)
run(1.,(.7,2,.5),pair=False)
phi=(1+np.sqrt(5))/2;target=(3/20-80*np.pi/(1053*phi))**2
print('posthoc Pure odds',target,'equilibrium odds at .5,1,2',[thermo(t)[0][2]/thermo(t)[0][1] for t in [.5,1,2]])
print('PASS')
# Alternative beam computation, originally run separately after same prefix.
k=int(np.argmin(ys[0]));M=ys[0,k]
G=np.array([[np.trace(s['P3']@(a*b))/4 for b in H] for a in H])
candidates=[(x[i,m]+x[j,(k-m)%N],i,j,m) for i in range(len(l)) for j in range(i+1,len(l)) for m in n if G[i,j]>1e-9 and x[i,m]+x[j,(k-m)%N]<M]
_,i,j,m=min(candidates);h=(k-m)%N;a,b=x[i,m],x[j,h]
p=np.sqrt((M*M-(a+b)**2)*(M*M-(a-b)**2))/(2*M);ea,eb=np.sqrt(a*a+p*p),np.sqrt(b*b+p*p)
assert abs(ea+eb-M)<1e-12
G5=np.array([[np.trace(s['P5']@(a*b))/4 for b in H] for a in H])
print('P3 pump k,i,j,m,h, masses,p, ordered Gram',k,i,j,m,h,M,a,b,p,G[i,j])
print('P5 mixed Gram',G5[i,j]); margins=[]
for I,J,u,vv,ei,ej,same in [(i,i,m,m,ea,ea,True),(j,j,h,h,eb,eb,True),(i,j,m,h,ea,eb,False)]:
    parent=ys[1,(u+vv)%N];target=parent**2;base=(ei+ej)**2-((2*p)**2 if same else 0)
    print('P5 channel',I,J,'parent k',(u+vv)%N,'Gram',G5[I,J],'central invariant minus parent mass squared',base-target)
    if G5[I,J]>1e-10:margins.append((base,target,same))
for ang in [0,.01,.05,.1,.2,.4,.8,1.57]:
    spread=4*p*p*np.sin(ang)**2
    possible=[(base<=target<=base+spread if same else base-spread<=target<=base) for base,target,same in margins]
    print('half-angle',ang,'P5 resonant channel count',sum(possible))
    if ang<=.1:assert not any(possible)
print('PASS: conditional cold counterpropagating beam can produce P3 without on-shell P5 at narrow angles; preparation/escape unselected')
