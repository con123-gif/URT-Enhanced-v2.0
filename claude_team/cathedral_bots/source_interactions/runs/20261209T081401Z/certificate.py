#!/usr/bin/env python3
"""Native moving spectra, conditional transfer and exact compact temporal response.
Usage: OPENBLAS_NUM_THREADS=1 python -u certificate.py ROOT
ROOT contains original research_archive. NumPy SciPy SymPy.
No Delta, measured target, or determinant divisor. Read REPORT below before interpretation.
"""
import sys,pathlib,math,hashlib
import numpy as np
from scipy.linalg import eigh
from scipy.special import expit
from collections import Counter
from math import lcm
from fractions import Fraction
root=pathlib.Path(sys.argv[1]); archive=root/'research_archive'
p=archive/'2026-11-15_q125_native_hidden_charged_join/Q125_NATIVE_WEDGE_CHARGED_COUPLING.py'
p101=archive/'2026-11-14_q101_moving_arf/MOVING_ARF_DERIVATION.py'
p124=archive/'2026-11-14_q124_charged_barrier_extension/Q124_NATIVE_CHARGED_BARRIER.py'
for src in (p,p101,p124): print(src.name,hashlib.sha256(src.read_bytes()).hexdigest())
s=p101.read_text(); old={};exec(s.split('# Exact enumeration:')[0],old)
exec(s[s.index('# Exact native hidden face geometry.'):s.index('# All-five geometry:')],old)
exec(s[s.index('# Exact Iico Iico^T'):s.index('Pl=sp.simplify(P3v+P5v)')+len('Pl=sp.simplify(P3v+P5v)')],old)
charge={};exec(p124.read_text().split('W=words@xyz')[0],charge)
raw=p.read_text();d={'old':old,'charge':charge,'math':math,'np':np,'sp':old['sp'],'lcm':lcm,'Counter':Counter,'Fraction':Fraction};exec(raw[raw.index('V=old['):raw.index('# Q124 U96 links')],d)
n=len(d['masks']);assert n==444
masks=np.array(d['masks']);axis=np.asarray(charge['Wcoef'],float);axis=axis[:,:,0]+float(charge['phi'])*axis[:,:,1];axis=axis[masks];axis/=np.linalg.norm(axis,axis=1)[:,None]
sigma=np.asarray([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]]);S=np.einsum('xi,ijk->xjk',axis,sigma);u=np.linalg.eigh(S)[1][:,:,1]
i,j=np.array([(i,j) for i,j,b in d['links']]).T;assert len(i)==1032
J=np.array([float(a)+math.sqrt(5)*float(b) for a,b in d['jfield'].values()]);assert list(d['jfield'])==list(zip(i,j))
U=np.einsum('ij,ij->i',u[i].conj(),u[j])*np.sqrt(2/(1+np.einsum('ij,ij->i',axis[i],axis[j])));assert max(abs(abs(U)-1))<1e-12
I=np.eye(n);E=charge['H'][masks];r=math.pi/math.e;N=24
def winding(e,alpha,q=1,fermionic=False):
    w=np.exp(-N*e);c=np.cos(q*alpha);sgn=1 if fermionic else -1
    den=1+2*sgn*w*c+w*w
    sign=-1 if fermionic else 1
    f=sign*np.log(den).sum(); fp=sign*np.sum(-2*sgn*w*q*np.sin(q*alpha)/den)
    fpp=sign*np.sum(-2*sgn*w*q*q*c/den-(2*sgn*w*q*np.sin(q*alpha)/den)**2)
    return np.array([f,fp,fpp])
def check_scalar(e,alpha,q):
    m2=2*r*r*(np.cosh(e)-1);links=np.zeros(N);links[0]=alpha/3;links[5]=alpha/6;links[-1]=alpha/2
    def direct(links):
        M=(m2+2*r*r)*np.eye(N,dtype=complex)
        for a in range(N):
            b=(a+1)%N;M[b,a]=-r*r*np.exp(1j*q*links[a]);M[a,b]=M[b,a].conjugate()
        return np.linalg.slogdet(M)[1]
    a=direct(links)-direct(np.zeros(N));b=winding(np.array([e]),alpha,q)[0]-winding(np.array([e]),0,q)[0]
    assert abs(a-b)<2e-10,(e,a,b)
    psi=np.linspace(0.,.9,N);assert abs(direct(links+np.roll(psi,-1)-psi)-direct(links))<2e-10
    return abs(a-b)
def charge_distribution(e,ferm,M=64):
    p=np.zeros(2*M+1);p[M]=1.;j=np.arange(-M,M+1)
    for w in np.exp(-N*e):
        if ferm:
            t=np.zeros_like(p);t[M]=1+w*w;t[M-1]=t[M+1]=w;t/=(1+w)**2
        else:
            t=(1-w)/(1+w)*w**abs(j)
        p=np.convolve(p,t,mode='same')
    assert 1-1e-10<p.sum()<1+1e-10
    return p
def neutral_response(er,el,ferm):
    M=64;j=np.arange(-M,M+1);pr=charge_distribution(er,ferm,M);pl=charge_distribution(el,ferm,M)
    weights=pr*pl[::-1];prob=weights.sum();chi=np.dot(weights,j*j)/prob
    a=2*np.pi*np.arange(1024)/1024
    def cf(e,a):
        w=np.exp(-N*e)[:,None];s=1 if ferm else -1
        return np.exp((-1 if not ferm else 1)*np.log((1+2*s*w*np.cos(a)[None,:]+w*w)/(1+s*w)**2).sum(axis=0))
    z=np.mean(cf(er,a)*cf(el,a));assert abs(z-prob)<1e-12
    h=1e-4;zp=np.mean(cf(er,a+h)*cf(el,a));zm=np.mean(cf(er,a-h)*cf(el,a))
    fd=-(np.log(zp)+np.log(zm)-2*np.log(z))/h**2
    assert abs(fd-chi)<2e-6
    print('neutral', 'Fermi' if ferm else 'Bose','projection probability',format(prob,'.12g'),'relative susceptibility',format(chi,'.12g'),'FD',format(fd,'.12g'),'unprojected R',format(winding(er,0.,1,ferm)[2],'.12g'))
for beta in (0.,3.):
    by_chirality={}
    p=expit(-beta*(E[j]-E[i]))/13;q=expit(beta*(E[j]-E[i]))/13
    out=np.bincount(i,p,minlength=n)+np.bincount(j,q,minlength=n)
    for name,z in [('R',np.ones(len(i))),('L',U)]:
        H=np.zeros((n,n),complex);H[i,j]=1j*J*z;H[j,i]=H[i,j].conj()
        L=np.diag(out).astype(complex);L[i,j]=-np.sqrt(p*q)*z;L[j,i]=L[i,j].conj()
        h=H@H;K=h+L;k=eigh(K,eigvals_only=True);assert min(k)>0
        e=np.arccosh(1+k/(2*r*r));a,V=eigh(I+h);W=(V/np.sqrt(a))@V.conj().T
        D=W@(I-L-h)@W;dv=eigh(D,eigvals_only=True);assert dv[0]>-1 and dv[-1]<1
        coin=np.arccos(dv)
        by_chirality[name]=(e,coin)
        err=max(check_scalar(float(e[t]),.73,c) for t in [0,n//2,n-1] for c in [1,2])
        for t in (0,n//2,n-1):
            en=e[t];m2=k[t];M=(m2+2*r*r)*np.eye(N)-r*r*(np.roll(np.eye(N),1,axis=0)+np.roll(np.eye(N),-1,axis=0))
            dist=np.arange(N);C=(np.exp(-en*dist)+np.exp(-en*(N-dist)))/(2*r*r*np.sinh(en)*(-np.expm1(-N*en)))
            assert np.max(abs(np.linalg.solve(M,np.eye(N)[:,0])-C))<1e-9
        print('beta',beta,name,'Kmin',k[0],'Emin/max',e[0],e[-1],'coin min/max',coin.min(),coin.max(),'scalar determinant err',err)
        for mode,es in [('Gaussian-native-r',e),('coin-canonical',coin)]:
            for charge_q in (1,2):
                for ferm in (False,True):
                    zero=winding(es,0.,charge_q,ferm);gold=winding(es,2*np.pi*N/((1+np.sqrt(5))/2)**2,charge_q,ferm)
                    eps=1e-4;fd=(winding(es,eps,charge_q,ferm)[0]+winding(es,-eps,charge_q,ferm)[0]-2*zero[0])/eps**2
                    assert abs(fd-zero[2])<3e-5*max(1.,abs(zero[2])),(fd,zero)
                    print(mode,'q',charge_q,'Fermi' if ferm else 'Bose','chi0',format(zero[2],'.12g'),'gold dF',format(gold[0]-zero[0],'.12g'),'gold current',format(gold[1],'.12g'),'gold curvature',format(gold[2],'.12g'))
    for idx,mode in enumerate(('Gaussian-native-r','coin-canonical')):
        print('Gauss projection beta',beta,mode)
        for ferm in (False,True):neutral_response(by_chirality['R'][idx],by_chirality['L'][idx],ferm)
from itertools import combinations
Hbits=15*np.eye(64,dtype=int)
for s in range(64):
    for a,b in combinations(range(6),2):Hbits[s,s^(1<<a)^(1<<b)]=-1
walsh=np.array([[(-1)**((s&t).bit_count()%2) for t in range(64)] for s in range(64)])
k=np.array([2*t.bit_count()*(6-t.bit_count()) for t in range(64)]);assert np.array_equal(Hbits@walsh,walsh*k)
k.sort();assert Counter(k)=={0:2,10:12,16:30,18:20}
e=np.arccosh(1+k/(2*r*r));assert len(e)==64
for a in (.2,.4,2*np.pi*N/((1+np.sqrt(5))/2)**2):
    full=winding(e,a,2);massless=winding(e[:2],a,2);massive=winding(e[2:],a,2)
    assert np.max(abs(full-massless-massive))<1e-10
    print('NOV7 native H64, charge2, angle',a,'current',full[1],'curvature',full[2],'massive-current',massive[1])
print('ALL reached assertions passed; finite numerical tests only.')

REPORT=r"""
# Source interactions — exact transfer measure and temporal Gauss projection
Conditional constructive research; manager replay required; no physical gate closure. No RH work.

Continuity: read AGENTS.md a45bff80c17a9ffcfe344ffd61366806e726226d, Claude STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00, leading RESEARCH_STATE 3e308e61b16e9b270f3ad036d564d14143ebaafd. Materialized seven Dec8 packages, read principal report openings and original Q101/Q124/Q125 code. Original NOV7 source SHA256 5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd, Git blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348, lines 20–22,157–167,243–302: r=pi/e,N=24,Hbits pair flips, Gaussian history energy, charge2. Original history spectrum rebuilt by exact Walsh identity. Library checkpoint search found earlier notes, not latest source notes; immediate predecessor public certificate blob 58fc3fa0f22d7401008deff5e299c55b03a871dd and manager a32dc8f483ed0d071ce317ab9454c1013b2d41f8, spectral normalization 6a26a5fead944690f7e7fa16cbd33eaafc03883a, integration a617dd4049f47fe24021b2ce4763bac0f123559a reviewed. Spectral sibling already counted complement records, not repeated. No comprehensive historical CI audit. No Delta, measured targets, fits or determinant divisor.

Route A: physically normalized transfer. For positive Hermitian K, use original NOV7 Gaussian form S=1/2 sum_j (r²||x_(j+1)-exp(iq theta_j)x_j||²+<x_j,K x_j>). Original for H64 at zero source; conditional transplantation to moving K=H²+L using Q125 wedge and Q124 covariant reversible Laplacian; equality of relative coefficients and common clock metric remain hypotheses. beta0 and archived beta3 controls, not selected temperature. For m²>0 set E=arcosh(1+m²/(2r²)). Real coordinate kernel (r²/2pi)^1/2 exp[-r²(x'-x)²/2-m²(x'^2+x²)/4] equals exp(-H_osc) by Mehler identity, H_osc=P²/(2M)+M E² X²/2 and M=r² sinh(E)/E. This derives canonical positive transfer from specified Gaussian action, rather than inserting a mass into dispersion. Complex x has two real oscillators, charges ±q, both retained. Covariance on N ring = [exp(-Ed)+exp(-E(N-d))]/[2r² sinh(E)(1-exp(-NE))]. Winding free energy F=log det(1-2exp(-NE)cos(q alpha)+exp(-2NE)), alpha=sum theta_j, up to twist-independent terms. Local current F' equal on every link; curvature at zero sum q²/(cosh(NE)-1)=charge variance. Direct scalar determinant and Green function checks validate formulas at finite N, not physical identification.

Route B: use previous coin D=(I+H²)^(-1/2)(I-L-H²)(I+H²)^(-1/2). Active orthonormal basis (B,(S'B-BD)(I-D²)^(-1/2)); U rotates by block [[D,-sqrt(I-D²)],[sqrt(I-D²),D]]. Positive principal phase E=arccos D. Realifying as canonical (q,p) with H=(q*E q+p*E p)/2 gives a complex oscillator per active spatial mode, not an additional oscillator for canonical momentum; conditional symplectic form, principal branch, active sector. Complement records not established to be redundancies. Paired fermion Fock control has F=-log det(1+2exp(-NE)cos(q alpha)+exp(-2NE)). Not a derivation of fermionic NOV7 measure.

For either gapped canonical trace, choose normalized Haar integration over shared compact temporal connection (0+1D Gauss model, no electric term). P0=int d alpha/(2pi) exp(i alpha(Q_R+Q_L)). Unit charge test with all 444 modes in each chirality retained; Q96 embedding not claimed. Relative gauge-invariant probe Z0(a)=Tr P0 exp(-NH) exp(i a Q_R). Curvature F0''(0)=Var(Q_R|Q_R+Q_L=0), by charge conjugation. Total charge susceptibility zero identically but relative nonzero. Bose pair normalized p(k)=(1-w)/(1+w) w^|k|, w=exp(-NE). Fermi p(±1)=w/(1+w)^2,p(0)=(1+w²)/(1+w)^2. Convolve each spectrum and condition p0(k)=p_R(k)p_L(-k)/sum p_R p_L. No deletion of charged modes, no averaging of action. Test 129-bin convolution, independent 1024-node Haar integral and finite differences; lost probability <1e-10 per distribution, no rigorous derivative enclosure. Substantial conditional screening of relative temporal susceptibility (not 4D Wilson pole or inverse alpha). beta0 Gaussian Bose .433807518981 -> .00909629810663; beta3 6.97362354623 -> .0541364984903. Coin beta0 .0646359826397 -> .0000118055226757. Do not transplant scalar screening factor to Q161.

Native NOV7 original two Hbits zero modes retained: trivial holonomy has divergent trace and common Haar cannot normalize it because Q_total=0 permits arbitrary zero-energy neutral pairs. At nontrivial twist formal Gaussian determinant exists; golden holonomy derivative dominated by zero modes (massive contribution ~1.9e-22). Q18/Q16 source cannot lift uncoupled zero modes. Next repair: local Gauss electric links with native neutral portal; construct exact Mehler transfer across two spatial cells and compute actual charge-one Wilson current with Q96 charges, not relative chirality. Need derive spatial electric kinetic term and physical source interactions. No gate promotion; no independently reproduced breakthrough. Manager replay requested. No original files or schedules changed.

Reproduction: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u certificate.py ROOT. The private split code with comments and full proof notes executed locally; this public code is a text transcription with comments removed, not separately executed. Exact stdout below. 24 scalar determinant/gauge redistribution checks, 12 Green functions, 32 winding-curvature checks, eight projected trace checks and exact Walsh matrix all final assertions passed. No CI or independent manager review.

Exact executed output:
Q125_NATIVE_WEDGE_CHARGED_COUPLING.py 3809bcf86f0cecaacbec3e75807801910f259d221be187105eabc426e10fd943
MOVING_ARF_DERIVATION.py cd8b0fc2e70f9305142839c0fe098f80de1452b75383fac21c7c8aa6d6323831
Q124_NATIVE_CHARGED_BARRIER.py 8877d2bfe9ee7a3a72967b921fdbf47b75ceea59ce4ff74702b430610afd2298
beta 0.0 R Kmin 0.01110661664779652 Emin/max 0.09115597631329989 5.71449592616361 coin min/max 0.14918962301888858 3.0478702040491696 scalar determinant err 1.0269562977782698e-15
Gaussian-native-r q 1 Bose chi0 0.433807518981 gold dF 0.208412764269 gold current 0.344254687414 gold curvature 0.148538297935
Gaussian-native-r q 1 Fermi chi0 0.325325650039 gold dF 0.168317221734 gold current 0.299127618982 gold curvature 0.203274215693
Gaussian-native-r q 2 Bose chi0 1.73523007593 gold dF 0.578166248502 gold current 0.594266522818 gold curvature -0.822178962128
Gaussian-native-r q 2 Fermi chi0 1.30130260015 gold dF 0.538513570593 gold current 0.685572109121 gold curvature -0.610064814941
coin-canonical q 1 Bose chi0 0.0646359826397 gold dF 0.0320666175654 gold current 0.0545991844432 gold curvature 0.028802424118
coin-canonical q 1 Fermi chi0 0.0583753659185 gold dF 0.0297128223345 gold current 0.0519047615601 gold curvature 0.0319677517821
coin-canonical q 2 Bose chi0 0.258543930559 gold dF 0.0935722948334 gold current 0.103181184553 gold curvature -0.129732447197
coin-canonical q 2 Fermi chi0 0.233501463674 gold dF 0.0912449369764 gold current 0.108630768503 gold curvature -0.117493160805
beta 0.0 L Kmin 0.10701909448842926 Emin/max 0.2821213322010723 5.693665640244177 coin min/max 0.4669835885418374 3.0464463899876084 scalar determinant err 7.814929259275516e-16
Gaussian-native-r q 1 Bose chi0 0.0497846271967 gold dF 0.0250242017481 gold current 0.0431662871668 gold curvature 0.0246849098976
Gaussian-native-r q 1 Fermi chi0 0.0496511526103 gold dF 0.0249739612304 gold current 0.043108709383 gold curvature 0.0247523976286
Gaussian-native-r q 2 Bose chi0 0.199138508787 gold dF 0.0748810733006 gold current 0.0857303330078 gold curvature -0.10068383845
Gaussian-native-r q 2 Fermi chi0 0.198604610441 gold dF 0.0748313977224 gold current 0.0858467834697 gold curvature -0.100422926534
coin-canonical q 1 Bose chi0 0.000384734588386 gold dF 0.000193451090822 gold current 0.000333810956598 gold curvature 0.000191276188162
coin-canonical q 1 Fermi chi0 0.000384721642738 gold dF 0.000193446218008 gold current 0.000333805372138 gold curvature 0.000191282733771
coin-canonical q 2 Bose chi0 0.00153893835355 gold dF 0.000579257660298 gold current 0.00066384649367 gold curvature -0.000778121195769
coin-canonical q 2 Fermi chi0 0.00153888657095 gold dF 0.00057925284228 gold current 0.000663857788183 gold curvature -0.000778095890027
Gauss projection beta 0.0 Gaussian-native-r
neutral Bose projection probability 0.676534688645 relative susceptibility 0.00909629810663 FD 0.00909627928536 unprojected R 0.433807518981
neutral Fermi projection probability 0.694421341357 relative susceptibility 0.00894668103871 FD 0.00894671003948 unprojected R 0.325325650039
Gauss projection beta 0.0 coin-canonical
neutral Bose projection probability 0.940256439573 relative susceptibility 1.18055226757e-05 FD 1.18072218669e-05 unprojected R 0.0646359826397
neutral Fermi projection probability 0.941726835069 relative susceptibility 1.17961852985e-05 FD 1.17891807427e-05 unprojected R 0.0583753659185
beta 3.0 R Kmin 0.0012640578108542003 Emin/max 0.030761744028697392 5.714857522994885 coin min/max 0.050288284371031076 3.0518365671327583 scalar determinant err 1.1879386363489175e-13
Gaussian-native-r q 1 Bose chi0 6.97362354623 gold dF 2.06429714397 gold current 2.28910206665 gold curvature -1.07202425114
Gaussian-native-r q 1 Fermi chi0 0.993929895549 gold dF 0.556396769704 gold current 1.07534614035 gold curvature 1.08686214902
Gaussian-native-r q 2 Bose chi0 27.8944941849 gold dF 3.81861513599 gold current 2.12950215428 gold curvature -4.34007458592
Gaussian-native-r q 2 Fermi chi0 3.9757195822 gold dF 2.32265942277 gold current 4.59900805895 gold curvature 4.24064443447
coin-canonical q 1 Bose chi0 2.37702600145 gold dF 0.937283855685 gold current 1.29175886395 gold curvature -0.0921771796606
coin-canonical q 1 Fermi chi0 0.705536121609 gold dF 0.39031326383 gold current 0.743370428471 gold curvature 0.701054862981
coin-canonical q 2 Bose chi0 9.50810400578 gold dF 2.05327577466 gold current 1.47305482175 gold curvature -2.80674960928
coin-canonical q 2 Fermi chi0 2.82214448644 gold dF 1.51169309364 gold current 2.58515844675 gold curvature 0.303736095761
beta 3.0 L Kmin 0.10170595240204794 Emin/max 0.27507393556739335 5.694000100974188 coin min/max 0.4550593346795673 3.0500786013448784 scalar determinant err 1.3483138217029733e-15
Gaussian-native-r q 1 Bose chi0 0.0690166871774 gold dF 0.0346880996909 gold current 0.0598310221556 gold curvature 0.0341964329812
Gaussian-native-r q 1 Fermi chi0 0.0687832428527 gold dF 0.0346002301316 gold current 0.0597303199706 gold curvature 0.0343144676391
Gaussian-native-r q 2 Bose chi0 0.276066748709 gold dF 0.103780472094 gold current 0.118785394656 gold curvature -0.139576430288
Gaussian-native-r q 2 Fermi chi0 0.275132971411 gold dF 0.1036935906 gold current 0.11898906377 gold curvature -0.139120100639
coin-canonical q 1 Bose chi0 0.000633044775793 gold dF 0.000318304933461 gold current 0.000549252148048 gold curvature 0.000314721201745
coin-canonical q 1 Fermi chi0 0.000633011762055 gold dF 0.000318292506905 gold current 0.000549237906666 gold curvature 0.000314737894229
coin-canonical q 2 Bose chi0 0.00253217910317 gold dF 0.000953107655899 gold current 0.00109228209157 gold curvature -0.00128032524136
coin-canonical q 2 Fermi chi0 0.00253204704822 gold dF 0.000953095369078 gold current 0.00109231089462 gold curvature -0.00128026070715
Gauss projection beta 3.0 Gaussian-native-r
neutral Bose projection probability 0.193195562762 relative susceptibility 0.0541364984903 FD 0.0541364286732 unprojected R 6.97362354623
neutral Fermi projection probability 0.383694306153 relative susceptibility 0.0415309606086 FD 0.0415310008606 unprojected R 0.993929895549
Gauss projection beta 3.0 coin-canonical
neutral Bose projection probability 0.352415153983 relative susceptibility 0.000343984998685 FD 0.00034399150195 unprojected R 2.37702600145
neutral Fermi projection probability 0.481378755652 relative susceptibility 0.000299794776943 FD 0.000299760216649 unprojected R 0.705536121609
NOV7 native H64, charge2, angle 0.2 current 19.732619502347582 curvature -101.34406810610707 massive-current 8.685639934627308e-23
NOV7 native H64, charge2, angle 0.4 current 9.460889680156441 curvature -26.37710838502266 massive-current 1.6000008303477973e-22
NOV7 native H64, charge2, angle 57.59911751348768 current 2.2920884685989966 curvature -5.313417386971123 massive-current 1.9243003428965058e-22
ALL reached assertions passed; finite numerical tests only.
"""
