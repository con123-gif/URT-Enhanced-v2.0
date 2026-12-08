"""Independent NOV7 beam audit. Run OPENBLAS_NUM_THREADS=1 python certificate.py nov7.py.
NumPy, SciPy, mpmath, git. External canonical time, fixed clock, unit stripped gains.
No target or Delta inputs. Exact free oscillator flow and nonlinear potential kicks.
"""
import numpy as np,sys,subprocess
from pathlib import Path
raw=Path(sys.argv[1]); blob=subprocess.check_output(['git','hash-object',str(raw)],text=True).strip();assert blob=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
s={};exec('\n'.join(line for line in raw.read_text().split('# For any 50-component complex vertex scalar')[0].splitlines() if not line.startswith(('Delta=','eta='))),s);assert 'Delta' not in s
ix=[i for g in s['geom'].values() for i in range(g['offset'],g['offset']+g['V'])]; K=(s['D']@s['D']+s['Cbridge'])[np.ix_(ix,ix)];R=s['C']@s['Plinear'];lam,U=np.linalg.eigh(K)
groups=np.split(np.arange(len(lam)),np.where(np.diff(lam)>1e-8)[0]+1);groups=[g for g in groups if np.linalg.norm(R@U[:,g])>1e-9]; B=[R@U[:,g] for g in groups]; l=np.array([lam[g[0]] for g in groups]);Q=[np.linalg.eigh(s[key])[1][:,-4:] for key in ['P3','P5']];N=s['N'];r=s['r'];theta=s['theta'];clock=lambda q,k:2*r*r*(1-np.cos(q*theta-2*np.pi*k/N))
k=int(np.argmin([clock(2,j) for j in range(N)]));M=np.sqrt(18+clock(2,k));choices=[]
for i in range(len(B)):
 for j in range(i+1,len(B)):
  T=np.einsum('fa,fi,fj->aij',Q[0],B[i],B[j]);
  if np.linalg.norm(T)<1e-9:continue
  for m in range(N):
   h=(k-m)%N;a,b=np.sqrt([l[i]+clock(1,m),l[j]+clock(1,h)])
   if a+b<M:choices.append((a+b,i,j,m,h,a,b))
_,i,j,m,h,a,b=min(choices);p=np.sqrt((M*M-(a+b)**2)*(M*M-(a-b)**2))/(2*M);A,D=B[i],B[j];da,db=A.shape[1],D.shape[1];nz=da+db;T=np.einsum('fa,fi,fj->aij',Q[0],A,D);ii,jj=np.unravel_index(np.argmax(np.sum(T*T,axis=0)),(da,db))
print('blob',blob,'active eigenvalues',l.tolist());print('beam k i j m h p masses',k,i,j,m,h,p,a,b,M,'dimensions',da,db)
C=[];sec=[];kk=[];pm=[]
for sector,QQ in enumerate(Q):
 for pair,kl,mu in [(0,2*m%N,2),(1,k,0),(2,2*h%N,-2)]:
  block=np.zeros((4,nz,nz))
  if pair==0:block[:,:da,:da]=np.einsum('fa,fi,fj->aij',QQ,A,A)
  if pair==1:
   block[:,:da,da:]=np.einsum('fa,fi,fj->aij',QQ,A,D);block[:,da:,:da]=block[:,:da,da:].transpose(0,2,1)
  if pair==2:block[:,da:,da:]=np.einsum('fa,fi,fj->aij',QQ,D,D)
  C.extend(block/np.sqrt(N));sec.extend([sector]*4);kk.extend([kl]*4);pm.extend([mu]*4)
C=np.array(C);sec=np.array(sec);kk=np.array(kk);pm=np.array(pm);ny=len(C);size=nz+ny
assert np.max(abs(C-C.transpose(0,2,1)))<1e-14
F=C.reshape(ny,-1);Fc=C.transpose(1,0,2).reshape(nz,-1)
def src(z):return F@np.outer(z,z).ravel()
def kick(u):
 z,y=u[:nz],u[nz:];H=src(z);return np.r_[2*(Fc@np.outer(y-H/2,z.conj()).ravel()),H]
def pot(u):
 H=src(u[:nz]);return -np.vdot(u[nz:],H).real+.25*np.vdot(H,H).real
rng=np.random.default_rng(1024);u=(rng.normal(size=size)+1j*rng.normal(size=size))*.1;v=rng.normal(size=size)+1j*rng.normal(size=size);ep=1e-6
err=abs((pot(u+ep*v)-pot(u-ep*v))/(2*ep)+np.vdot(kick(u),v).real);print('gradient error',err);assert err<1e-9
L=4096;x=rng.normal(size=(L,da));x/=np.linalg.norm(x,axis=1)[:,None];y=rng.normal(size=(L,db));y/=np.linalg.norm(y,axis=1)[:,None];strength=np.linalg.norm(np.einsum('aij,ni,nj->na',T,x,y),axis=1)**2;theory=np.linalg.norm(T)**2/(da*db)
print('isotropic mixed portal theory mean median max-preparation',theory,strength.mean(),np.median(strength),np.sum(T[:,ii,jj]**2));assert abs(strength.mean()/theory-1)<.08

def run(amp,step,shift=0,pol=None,unc=False):
 pp=p*(1+shift);E=np.r_[np.full(da,np.hypot(a,pp)),np.full(db,np.hypot(b,pp))];O=np.sqrt(np.where(sec==0,18,16)+clock(2,kk)+(pm*pp)**2);W=np.r_[E,O];weights=np.r_[np.ones(nz),2*np.ones(ny)];momentum=np.r_[np.full(da,pp),np.full(db,-pp),pm*pp];z=np.zeros(size,complex)
 if pol is None:z[ii]=amp/np.sqrt(E[ii]);z[da+jj]=amp/np.sqrt(E[da+jj])
 else:z[:da]=amp*pol[0]/np.sqrt(E[0]);z[da:nz]=amp*pol[1]/np.sqrt(E[da])
 w=-1j*W*z
 def inv(z,w):return np.array([.5*(np.vdot(w,w).real+np.vdot(W*z,W*z).real)+(0 if unc else pot(z)),np.vdot(weights*z,w).imag,np.vdot(momentum*z,w).imag])
 v0=inv(z,w);g=2*np.linalg.norm(C[4:8,ii,da+jj])/np.sqrt(E[ii]*E[da+jj]*O[4]);end=8/(amp*g);steps=int(np.ceil(end/step));dt=end/steps
 # Fourth-order Yoshida composition of Strang steps; free flow exact.
 flows=[(t,np.cos(W*t),np.sin(W*t)/W,np.sin(W*t)*W) for t in [dt/(2-2**(1/3)),-2**(1/3)*dt/(2-2**(1/3)),dt/(2-2**(1/3))]];maxima=np.zeros(2);errs=np.zeros(3);stride=max(1,steps//3000)
 for n in range(steps):
  for t,c,sb,sw in flows:
   if not unc:w+=t/2*kick(z)
   z,w=c*z+sb*w,c*w-sw*z
   if not unc:w+=t/2*kick(z)
  if n%stride==0 or n==steps-1:
   e=.5*(abs(w[nz:])**2+O**2*abs(z[nz:])**2);maxima=np.maximum(maxima,[e[sec==j].sum()/v0[0] for j in (0,1)]);errs=np.maximum(errs,abs(inv(z,w)-v0)/v0[0])
 print('run amp dt shift random unc steps end P3max P5max errE errQ errP',amp,dt,shift,pol is not None,unc,steps,end,*maxima,*errs,flush=True);assert max(errs)<2e-5;return maxima
if __name__=='__main__':
 a0=run(.2,.08);a1=run(.2,.04);assert abs(a0[0]-a1[0])<2e-4;assert .64<a1[0]<.66
 det=run(.2,.08,.15);assert det[0]<.01
 unc=run(.2,.08,unc=True);assert np.all(unc==0)
 for n in range(3):run(.2,.08,pol=(x[n],y[n]))
 print('all assertions passed; no target or physical attractor asserted')

# Independent audit — two-beam inverse production, 2026-12-08T155115Z
# Independently reproduced conditional finite Hamiltonian mechanism, NOT physical identification or gate closure.
# Manager review requested. Original NOV7 blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 verified.
# Read AGENTS.md a45bff80c17a9ffcfe344ffd61366806e726226d, Claude STATE
# dd68baf057d534da9f1b36a4f01bb2ca747f2c00 and opening RESEARCH_STATE
# 91e1c96fdf5cc470174397d83fde377bc05685fd. All seven December 8 source archives
# recovered and report openings read. Library checkpoint search located energy-exchange
# checkpoint but no newer independent-audit ZIP; prior conversation checkpoint available.
# Manager report e9a5bec8a7d1eb015e5b471c7a4c1536e344cfa0 requested independent
# integrator and occupation audit; compared certificate 1c314da9cd2ccba41d33cf5d03fdcb7d8d78592c
# and stdout 96ada4b38f7649fa6a2fc9050645f0eb1ad4399b; sibling angular packet
# 2e0b29b7244fe99dab493e314749f97da624bf2c and spectral report
# bf7295efdf7dc32a4715cbf893b4d368e8913741. BOARD.md not found (404); manager
# report is coordination anchor. Full older archive and sibling code not replayed.
#
# Rebuild original geometry, Hbits, projectors, C Plinear and clock before
# entropy or source-dependent code. External canonical time, unit stripped gains
# and fixed clock inherited hypotheses, NOT derived. Select mixed two-vertex
# branch by direct nonzero tensor norm and least open energy threshold.
# Both hidden quartets at all three pair-sum momenta are retained.
# H=(|w|^2+|W u|^2)/2-Re(y^*h)+|h|^2/4, h_c=z^T C_c z.
# Negative real nonlinear gradient f=(2 sum C_c conjugate(z)(y_c-h_c/2),h).
# Each kick w+=t f(u) is exact potential flow; free oscillator flow exact.
# Yoshida symmetric fourth-order composition of Strang flows as above.
# Each subflow preserves U(1) charge and momentum by matching each monomial's
# charge and momentum. Energy not exactly conserved by splitting; measured.
# Completing square in y yields positive quadratic plus nonnegative quartic
# because hidden W^2>=16; exact finite Hamiltonian is global, NOT attracting.
# Gradient checked by centered real directional difference.
# Ring 1/sqrt(24), mean spatial volume Fourier. No target inputs.
#
# Independent integrator reproduces manager DOP853 .2 peak P3 fraction
# 0.65181251249 to 1.78e-7 absolute at finer step (different sample grid).
# Detuned P3 peak 0.001096422 versus manager 0.001095993. P5 maximum
# differs slightly with sample grid. Max energy drift 1.40e-8, charge/momentum
# below 1.35e-12. All final assertions passed; coarse/fine on selected
# preparation only, not each random draw.
#
# Alternative to eigenbasis-maximizing preparation: independent isotropic real
# unit polarizations X,Y on branch spheres. E[XX^T]=I/da, E[YY^T]=I/db;
# hence E||T(X,Y)||^2=||T||_F^2/(da db), exactly basis invariant, nonzero.
# Nonzero polynomial on product spheres has measure-zero zeros here, so almost
# sure nonzero instantaneous coupling, NOT long-time conversion lower bound.
# 4096 controls give mean 0.3011800868 versus analytic 0.2995728309.
# First three unfiltered draws have P3 peaks .889943,.811221,.767589;
# all exceed maximum-initial-tensor preparation's peak. Maximizing initial
# tensor overlap is not a reliable prescription for maximizing conversion.
# Real isotropic polarization, seed, amplitude are controls, not physical
# state law. Counterpropagating beam support and coherence still unselected.
# Free-energy fractions are not density odds. No target comparison made.
# No physical time, relative gain, steady population or charge derived.
# Near-resonant branch 2 and omitted momenta remain. No CI yet.
# Next: extend split integrator to all 31 polarizations and angular packets;
# measure full phase-space flux in derived localized wave model; independently
# select incoming ensemble and physical clock, not assume phase coherence or reset.
# No RH work, no protected file changes, no gates promoted.
#
# Reproduce: git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py
# OPENBLAS_NUM_THREADS=1 python certificate.py nov7.py
# Local stdout (original standalone code, without these appended comments):
# blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 active eigenvalues [1.9999999999999953, 2.380853305645392, 3.9999999999999973, 5.999999999999995, 6.302083262050952, 7.407563051786798, 8.437364425517266, 8.99999999999999]
# beam k i j m h p masses 18 0 1 9 9 1.520389933771634 1.415117806536006 1.5438302082873858 4.243845982730506 dimensions 5 3
# gradient error 3.8209713171255544e-13
# isotropic mixed portal theory mean median max-preparation 0.2995728309258899 0.30118008681415 0.30599481658378813 0.4526183772696857
# run amp dt shift random unc steps end P3max P5max errE errQ errP 0.2 0.07999945927608128 0 False False 7956 636.4756980005027 0.6518129416696873 3.59492287391444e-06 1.1389453284731105e-08 6.891451469542561e-14 3.746664711310468e-13
# run amp dt shift random unc steps end P3max P5max errE errQ errP 0.2 0.03999972963804064 0 False False 15912 636.4756980005027 0.6518126899466521 3.595369104835527e-06 7.463121484933803e-10 1.3495963500673562e-12 3.1815738657207535e-13
# run amp dt shift random unc steps end P3max P5max errE errQ errP 0.2 0.07999165558696716 0.15 False False 8591 687.208313147635 0.0010964222631669454 2.1907721962198285e-06 4.0092901928658025e-09 1.977784481314165e-13 7.787337097272408e-13
# run amp dt shift random unc steps end P3max P5max errE errQ errP 0.2 0.07999945927608128 0 False True 7956 636.4756980005027 0.0 0.0 1.5042445973704492e-14 1.3243892650761565e-14 5.660333440784591e-13
# run amp dt shift random unc steps end P3max P5max errE errQ errP 0.2 0.07999945927608128 0 True False 7956 636.4756980005027 0.8899427312984272 7.47806832147744e-06 1.3973475596312531e-08 1.2695547358142254e-13 2.2225382730166938e-13
# run amp dt shift random unc steps end P3max P5max errE errQ errP 0.2 0.07999945927608128 0 True False 7956 636.4756980005027 0.811221310199421 6.875561146242005e-06 1.3201701770635038e-08 1.070908253367706e-13 2.6345569263670033e-13
# run amp dt shift random unc steps end P3max P5max errE errQ errP 0.2 0.07999945927608128 0 True False 7956 636.4756980005027 0.7675889520953412 3.4399067357387604e-06 1.0194104496359297e-08 9.80994398348381e-14 3.091767345461314e-13
# all assertions passed; no target or physical attractor asserted
