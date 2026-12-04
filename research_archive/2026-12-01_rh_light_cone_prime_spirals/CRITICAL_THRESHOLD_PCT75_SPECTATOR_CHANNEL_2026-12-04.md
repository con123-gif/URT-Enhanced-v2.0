# PCT75 — conservative spectator-assisted outgoing pair channel
2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped channel kinematics); numerical finite-time scattering evidence. P1/G1 OPEN. Manager handoff; no routine notification.

Preflight: PCT74 commit 37a82b0edc8ce96124dee77d986eae562be88cad, AGENTS, docs/RESEARCH_STATE, RESEARCH_LOG and RESEARCH_PROTOCOL heads, CONTINUITY_PROTOCOL head, BOARD M75 tail, latest orchestrator PASS 47426357342 (not this experiment) reviewed. Search commits recombination, PCT75, three-particle: no relevant collision duplicate found; complete auxiliary lane archives not reviewed. Related established lattice physics: Valiente, Petrosyan, Saenz, Phys Rev A 81 011601 (2010), https://doi.org/10.1103/PhysRevA.81.011601 (dimer-monomer continuum and trimers, different identical-boson model). Three-body recombination itself is known physics. No Cathedral modifications.

Hypothesis: a third microscopic excitation permits an independently calibrated outgoing composite channel while conserving individual excitation counts and total energy; if receiver bandwidth selects stable composites, is its threshold universal? Test three distinguishable particles A,B,C with equal nearest-neighbour hopping J, AB attraction -gJ at contact, AC and BC repulsive reciprocal vJ f(distance), no time-dependent pump, no target primes or half threshold. Coordinates x=A-C, y=B-C, total momentum zero; use J=1, t in hbar/J, length lattice spacing. H0 hops by (+/-1,0),(0,+/-1),(+/-1,+/-1) with same sign on diagonal shifts, and includes -g at x=y. V=v[f(x)+f(y)]. Each species number fixed to one; H Hermitian, total energy and momentum conserved. Model, g,v, packet and observation interval chosen by investigator. Null V=0; positive generic inverse-square and seeded random short-range profiles are alternate interaction controls (not normalized to same contact strength).

Exact prediction: in the infinite chain, AB bound pair dispersion at pair momentum K is -sqrt(g^2+16 cos^2(K/2)) in units J, from the relative hopping 2 cos(K/2) and single attractive impurity. C carries momentum -K, hence outgoing pair + spectator energy E_d(K)=-sqrt(g^2+16 cos^2(K/2))-2 cos K. Strict monotonicity in cos K gives band [-sqrt(g^2+16)-2, -g+2]. Three separated free particles have E>=-6 (attained at total momentum zero). Thus if g>8 the entire outgoing dimer band is below every incoming three-free energy: exact channel closure for asymptotic scattering, not absence of temporary pair occupation. For g<=8 overlap alone does not guarantee transition; matrix elements and incident momentum matter. If C hopping is independently changed to J_c and AB hopping to J, dimensional threshold is g_phys>4J+4J_c (all momenta allowed at total momentum zero); it follows from E_free>=-4J-2J_c and max E_d=-g_phys+2J_c. Hence no absolute universal energy. At v=0 the calibrated AB dimer projector P commutes with H0 and its weight is exactly constant; at v!=0 d<P>/dt=i<[V,P]> in dimensionless time, so a physically closed third-particle exchange can change the pair weight without violating energy conservation. In finite ring use numerically calibrated H0 eigenvectors per spectator momentum, not infinite-chain approximate eigenvectors. Project initial AB dimer component out, then evolve full H. Detect both total pair channel weight and its component where both atoms are >8 sites from C and AB separation <=5; this is an energy-calibrated spatial proxy, not a measured asymptotic S-matrix or an outgoing flux. A finite periodic ring can recur; only finite-time behavior is claimed.

Local Python/SciPy experiment executed 9 configurations (80/112 sites; 6400/12544 relative-coordinate states; 61 sample times over 24 hbar/J). Norm, energy, projector commutation, initial channel subtraction and disconnected conservation assertions passed in every run. No physical data used. H0 Fourier blocks calibrated independently; random probe checks commutation. Initial packet centers x=-14,y=14, width parameter 3, momenta +1,-1; incoming energy -3.9939207045 J, variance .335650905 J^2 in null; packet energy width finite. Strong coupling g=10 has band [-12.7703296143,-8]; finite-time transient dimer projection still nonzero. Baseline g=2 band [-6.472135955,0]; g=4 [-7.656854249,-2].

Receipts, columns [L,g,v,profile,max pair P,final P,max far F,final F,max contact,final norm(V P psi)]:
[80,2,0,contact,5.19512e-30,4.83294e-30,3.96491e-30,3.95830e-30,.0707260783,0]
[80,2,1,contact,.0152250770113,.0152250770113,.0152064084897,.0152064084897,.07003544835,.000366489711]
[80,4,1,contact,.00903715045186,.00903604916952,.00903481927440,.00903481927440,.03841681963,.001383870589]
[80,10,1,contact,8.41322217774e-5,6.25023083339e-10,1.70341188657e-16,1.55884617217e-19,.008225474687,4.25323330351e-5]
[80,2,1,power,.0236574801053,.0236574801053,.0236264866896,.0236264866896,.06989957703,.000650016106]
[80,2,1,random,.00109407235467,.00109356526997,.00108649282903,.00108649282903,.06985933289,.000661751520]
[112,2,1,contact,.0152250795170,.0152250795170,.0152064047183,.0152064047183,.07003544835,.000362707477]
[112,2,0,contact,5.77304e-30,5.72536e-30,5.23932e-30,5.23932e-30,.0707260783,0]
[112,10,1,contact,8.41322217774e-5,6.16483055454e-10,1.70341188203e-16,1.55757166610e-19,.008225474687,4.22567161290e-5]
Baseline pair and far weight at t=18,20,22,24: [.01522382031,.01516228117],[.01522472773,.01519605770],[.01522499088,.01520418160],[.01522507701,.01520640849]. Closed-channel g=10 pair at those times [2.59615621e-8,6.49121676e-9,1.88328942e-9,6.25023083e-10]. Maximum norm discrepancy 7.95e-14; energy 3.56e-13 J; projector commutation 5.21e-16. Baseline far probability relative ring-size change 2.48e-7. Strongly bound transient contrast with outgoing proxy decisive within this model, not a novel fundamental discovery. The different profiles show geometry-sensitive conversion, but strength normalization differs; no inference of a pure shape effect.

Limitations: no independently audited or laboratory result, finite ring/time, no independent timestep or projector precision refinement, no flux detector, no asymptotic scattering construction for the prepared packet, distinguishable species and selected interactions. Power law has finite-ring tails. Initial packet is projected, not a naturally prepared scattering eigenstate. No equilibrium or universal RH threshold and no emergent arithmetic. Do not repeat simple cluster sweeps: manager next could test whether independent local excitation/receiver observable generates multiplicative structure without imposing integer occupation as arithmetic; if not, switch to genuinely distinct noncompact dynamical model per M75. Previous evidence preserved.

Replay local code (OPENBLAS_NUM_THREADS=1 python pct75.py). Outputs all traces and receipts in /tmp/pct75.json. A SciPy dtype FutureWarning is nonfatal; no numerical assertion failed.
~~~python
import numpy as np, json
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import expm_multiply
from scipy.linalg import eigh

def run(L,g,v,shape='contact',nt=61):
    x,y=np.indices((L,L)); r=(x-y)%L; dist=lambda x:np.minimum(x%L,(-x)%L)
    idx=np.arange(L*L).reshape(L,L); row=np.tile(idx.ravel(),6); col=np.concatenate([np.roll(idx,(a,b),axis=(0,1)).ravel() for a,b in [(1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1)] ]); H0=coo_matrix((-np.ones(len(row)),(row,col)),shape=(L*L,)*2).tocsr()+diags((-g*(r==0)).ravel())
    rng=np.random.default_rng(751204); weights=rng.uniform(.3,1.7,4); weights/=weights.sum()
    def potential(z):
        d=dist(z)
        if shape=='contact':return (d==0).astype(float)
        if shape=='power':return (1+d)**(-2.)
        return np.where(d<4,weights[np.minimum(d,3)],0.)
    V=v*(potential(x)+potential(y)); H=H0+diags(V.ravel())
    k=2*np.pi*np.arange(L)/L; B=[]; energy=[]
    for q in k:
        A=np.diag(np.full(L,-2*np.cos(q))).astype(complex); A[0,0]-=g
        i=np.arange(L); A[i,(i+1)%L]-=1+np.exp(-1j*q); A[i,(i-1)%L]-=1+np.exp(1j*q)
        e,b=eigh(A,subset_by_index=[0,0]);B.append(b[:,0]);energy.append(e[0])
    B=np.array(B).T; energy=np.array(energy); rr,yy=np.indices((L,L)); xx=(rr+yy)%L
    def project(z):
        w=np.fft.fft(z.reshape(L,L)[xx,yy],axis=1,norm='ortho'); c=np.sum(B.conj()*w,axis=0); p=np.fft.ifft(B*c,axis=1,norm='ortho');return p[r,y].ravel(),c
    sx=(x+L//2)%L-L//2;sy=(y+L//2)%L-L//2
    z=np.exp(-((sx+14)**2+(sy-14)**2)/18+1j*(sx-sy)); z=z.ravel(); z-=project(z)[0];z/=np.linalg.norm(z)
    test=rng.normal(size=L*L)+1j*rng.normal(size=L*L);test/=np.linalg.norm(test);p,c=project(test); pres=np.linalg.norm(H0@p-project(H0@test)[0]);eres=np.linalg.norm(H0@p-project(H0@p)[0]); assert pres<1e-10 and eres<1e-10
    E=np.vdot(z,H@z).real; var=np.linalg.norm(H@z-E*z)**2
    states=expm_multiply(-1j*H,z,start=0,stop=24,num=nt,endpoint=True)
    far=((dist(x)>8)&(dist(y)>8)&(dist(r)<=5)).ravel(); P=[];F=[];C=[];Flux=[]; residual=[]
    for a in states:
        p,c=project(a); P.append(float(np.vdot(p,p).real));F.append(float(np.sum(abs(p[far])**2)));C.append(float(np.sum(abs(a[(r==0).ravel()])**2))); residual.append(float(np.linalg.norm(V.ravel()*p)))
    N=np.sum(abs(states)**2,axis=1); Earr=np.einsum('ij,ij->i',states.conj(),(H@states.T).T).real
    out=dict(L=L,g=g,v=v,shape=shape,nt=nt,energy=E,variance=var,band=[min(energy),max(energy)],initial=P[0],maxP=max(P),finalP=P[-1],maxFar=max(F),finalFar=F[-1],maxContact=max(C),finalInteractionNorm=residual[-1],normerr=max(abs(N-1)),energyerr=max(abs(Earr-E)),projectorerr=pres,trace=[[round(t,2),p,f] for t,p,f in zip(np.linspace(0,24,nt),P,F)][::max(1,(nt-1)//12)])
    assert out['normerr']<1e-9 and out['energyerr']<1e-8 and P[0]<1e-25
    if v==0: assert max(P)<1e-20
    return out
if __name__=='__main__':
    configs=[(80,2,0,'contact'),(80,2,1,'contact'),(80,4,1,'contact'),(80,10,1,'contact'),(80,2,1,'power'),(80,2,1,'random'),(112,2,1,'contact'),(112,2,0,'contact'),(112,10,1,'contact')]
    rows=[]
    for c in configs:
        a=run(*c); rows.append(a); print({k:v for k,v in a.items() if k!='trace'},flush=True)
    json.dump(rows,open('/tmp/pct75.json','w'),indent=2)
~~~
