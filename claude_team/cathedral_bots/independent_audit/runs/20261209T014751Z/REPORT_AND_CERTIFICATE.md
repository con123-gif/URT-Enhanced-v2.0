# Independent audit — direct Bessel transfer and constrained passive charge response
20261209T014751Z. CLOSED INTERNALLY for conditional finite-matrix identities; PHYSICAL IDENTIFICATION PENDING. Manager review requested. No RH work.

## Provenance and coordination
Branch newtons-cathedral. Read AGENTS.md a45bff80c17a9ffcfe344ffd61366806e726226d, STATE.md dd68baf057d534da9f1b36a4f01bb2ca747f2c00, leading RESEARCH_STATE.md 3e308e61b16e9b270f3ad036d564d14143ebaafd, log/protocol/continuity openings and CI summary 09cc2611c9895ac104019bcd96339d4c0f04ae7f (01:09 UTC, four ARFs not derived). Recovered all seven specified Dec8 packages; inspected report openings, checked actual NOV7 source against repository blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348. Read manager 211455Z in detail, spectral 003044Z report and geometric 202242Z opening; latest manager 011350Z public index commit 2a360d962e4d58f204630ea2853aed392ad7b15f reports dark source and Lorentzian excitation, not a unified Euclidean model. Fulfill manager 211455Z specific request to independently replay the square transfer with direct Bessel and direct temporal products. Latest manager bundle contents not fully recovered; no complete historical replay or live coordination. Distinct construction below extends its static Schur control to a passive dynamic screened kernel. All source geometry from exact named NOV7 prefix excluding Delta, eta assignments. No target or measured inputs. Original files untouched.

## Independent replay and new constructive reduction
Retain manager's conditional R=1 radial Gauss-Laguerre, B=1 history integer cutoff, four-site square, both hidden rays, stripped equal cubic coefficient, temporal gauge factor I_n(1/2)/I_0(1/2), spatial plaquette w=1/2. The temporal radial factor is the square root of the product I_|q_i|(c r^2); no squared link gauge weights. These choices are hypotheses, not derived physical measures. For Fourier differences d_i, expand each angular Boltzmann factor and integrate exactly: A_d(beta)=sum_k I_k(w) exp(i k beta) product_i I_(d_i-k)(c r^2). Thus derivatives multiply by (ik)^j rather than FFT or finite differences. Compare cutoff 12/18 at beta=.17. This is numerical truncation control, not directed rounding.

Independent full 1377-dimensional dense transfer and odd-sector eigendecomposition. Let t be eigenvalues of normalized transfer on odd sector; u mode-source components, V=u sqrt((1+t)/(1-t)^3), D=diag(t/(1-t)^2), ell=2(1-cos nu). Then K(ell)=C+ell V^T(I+ell D)^(-1)V. C only has magnetic static term; exact Gauss source relation L=Q+H3+H5 verified on every projected state and response. Spectral form follows from geometric series of connected separated-time insertions after adding static contact term. Independent period-three direct transfer product, cosine amplitude epsilon, tests mixed source (1,.5,-.25,.75,0,.5). Since average cosine squared=1/2, K_xx=-2[log lambda(+eps)+log lambda(-eps)]/(3 eps^2)+O(eps^2), with normalized period eigenvalue. No constant or clock-unit rescaling.

New result: conditional frequency-wise variational relaxation of hidden sources has a passive realization without refitting oscillator residues. Write a=V_Q, B=V_H, W=I+ell D, and choose orthonormal Z spanning ker B^T. Min_h (a+Bh)^T W^-1(a+Bh) equals (Z^T a)^T (Z^T W Z)^-1 (Z^T a). Proof: stationary residual r has B^T W^-1 r=0, hence r=WZ y. Apply Z^T to r=a+Bh to obtain y=(Z^T W Z)^-1 Z^T a. Substitute in energy. Handles rank-deficient B by projecting out its actual range. Thus K_eff=ell z^T(I+ell D_eff)^-1 z with D_eff=Z^T D Z PSD. Positive auxiliary oscillator representation follows by diagonalizing D_eff; residues are nonnegative squares and no extra adjustable coefficients. Zero eigenvalues are instantaneous ell terms. This theorem is about variationally relaxed linear response, not proof that hidden sources physically minimize at each frequency. Changing charge observable is not allowed; Q remains the same Gauss-defined profile throughout.

Executed three 1377-dimensional cases with w=.5,cubic=1 and controls w=0, cubic=0; 12 frequency-specific Schur comparisons, three period-three mixed-source checks, exact basis Ward identity, numerical PSD checks and Bessel cutoff checks. All assertions passed locally. Independently reproduced manager R=1 B=1 gap, static magnetic coefficient and relaxed low-frequency Q within roughly 2e-14, 6e-19 and 6e-18 respectively. Largest period-three difference 1.8941e-8 with epsilon=.004. Main screened low coefficient .0002634595698752136; at pi .0010307603469001977. Hidden relaxation coefficients near .978, but removing cubic changes screened coefficient only about 2.72e-8 at low frequency. Magnetic control w=0 reduces it to .0002595627389229007. No physical alpha inferred. These are finite R=1/B=1 and numerical (not interval-certified); charge profile and prepared ray are hypotheses. Manager latest Lorentzian mechanism is not merged with this Euclidean construction. No new gate closure, no notification candidate.

## Reproduction and next step
Save Python block below as certificate.py. Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u certificate.py /path/to/cathedral_constructed_joint_dynamics_2026_11_07.py with NumPy/SciPy and native source dependencies. Exact original source path research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py, blob as above; private source archive has identical bytes. Local executed script SHA256 fb61f7a2534f08db041c8a43363bfd907227ab0fa8a2051b12980b48d6a2532c; captured stdout SHA256 8b8baeb111ec9475cdc58d2044074065a1671a91474236532c31b35c2f64fc63. Next: apply this constrained-resolvent reduction to full cyclic-source multi-plaquette transfer using actual conserved source profiles; determine whether hidden sources are dynamical variables with their own positive kinetic term or constrained variables before identifying screened kernel with any observable. Coordinate with manager to avoid repeating dark-source stability or square FFT. No CI registration because latest user restricts writes to dedicated bot path. Full archive/CI history not rerun.

## Executable certificate

```python
"""Independent finite square transfer audit. Usage: python certificate.py NOV7.py"""
import sys, hashlib, itertools
from pathlib import Path
import numpy as np
from scipy.linalg import eigh, null_space
from scipy.special import iv
src=Path(sys.argv[1]).read_bytes()
assert hashlib.sha1(b'blob '+str(len(src)).encode()+b'\0'+src).hexdigest()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
a={};exec('\n'.join(l for l in src.decode().split('# For any 50-component complex vertex scalar')[0].splitlines() if not l.startswith(('Delta=','eta='))),a)
v=(a['Eglobal'][:,0]+a['Eglobal'][:,3])/np.sqrt(2)
ix=[i for z in a['geom'].values() for i in range(z['offset'],z['offset']+z['V'])]
m=v@(a['D']@a['D']+a['Cbridge'])[np.ix_(ix,ix)]@v;c=a['r']**2
f=(a['C']@a['Plinear']@v)**2;g=np.array([np.linalg.norm(a[s]@f) for s in ('P3','P5')]);b=g@g/4
print('native',m,c,g,b)

def run(w,cubic):
 n=np.array(list(itertools.product(range(-1,2),repeat=4)))
 h=np.array([z for z in itertools.product(range(-1,2),repeat=8) if sum(map(abs,z))<=1])
 q=n[:,None,:]-np.roll(n,1,axis=1)[:,None,:]-2*(h[None,:,:4]+h[None,:,4:]);r=1/np.sqrt(m/2+2*c);hh=1/np.sqrt(np.array([18,16])/2+c)
 dn=n[:,None,:]-n[None,:,:];dh=h[:,None,:]-h[None,:,:]
 def angular(beta,kmax=12,deriv=0):
  return sum(iv(k,w)*np.prod(iv(abs(dn-k),c*r*r),axis=2)*np.exp(1j*k*beta)*(1j*k)**deriv for k in range(-kmax,kmax+1))
 assert np.max(abs(angular(.17,12)-angular(.17,18)))<1e-15
 H=np.prod(iv(abs(dh),np.repeat(cubic*g*hh*r*r,4)),axis=2)*np.exp(-4*b*r**4)
 D=np.sqrt(np.prod(iv(abs(n),.5)/iv(0,.5),axis=1)[:,None]*np.prod(iv(abs(h),np.repeat(c*hh**2,4)),axis=1)[None,:]*np.prod(iv(abs(q),c*r*r),axis=2)).ravel()
 def mat(beta=0,deriv=0):return (angular(beta,deriv=deriv)[:,None,:,None]*H[None,:,None,:]).reshape(len(D),len(D))*D[:,None]*D[None,:]
 S=mat().real;ev,p=eigh(S,subset_by_index=[len(D)-2,len(D)-1]);lam=ev[-1];p=p[:,-1];S/=lam
 assert np.linalg.norm(S@p-p)<1e-12
 f=np.array([1,-1,1,-1])/4;Q=q@f;H3=np.broadcast_to(2*(h[:,:4]@f),(len(n),len(h)));H5=np.broadcast_to(2*(h[:,4:]@f),(len(n),len(h)));L=np.broadcast_to((n@(f-np.roll(f,-1)))[:,None],Q.shape)
 N=np.array([np.broadcast_to(n.mean(1)[:,None],Q.shape),Q,H3,H5,L]).reshape(5,-1);assert np.array_equal(N[4],N[1:4].sum(0))
 U=np.column_stack(((N*p-(S@(N*p).T).T).T,(mat(deriv=1)@p/lam).imag))
 j=np.arange(len(D)//2);k=len(D)-1-j
 T=(S[np.ix_(j,j)]-S[np.ix_(j,k)]-S[np.ix_(k,j)]+S[np.ix_(k,k)])/2
 t,E=eigh(T);assert t.min()>-1e-12 and t.max()<1;t=np.maximum(t,0)
 u=E.T@(U[j]-U[k])/np.sqrt(2);assert np.linalg.norm(U[j]+U[k])<1e-10
 C=np.zeros((6,6));C[5,5]=-(p@mat(deriv=2)@p).real/lam-2*np.sum(u[:,5]**2/(1-t));assert C[5,5]>-1e-12
 V=u*np.sqrt((1+t)/(1-t)**3)[:,None];d=t/(1-t)**2;M=V.T@V
 # Hidden phase elimination as constrained resolvent, not microscopic integration.
 B=V[:,2:4];Z=null_space(B.T,rcond=1e-12) if cubic else np.eye(len(t));z=Z.T@V[:,1];dd,EE=eigh(Z.T@(d[:,None]*Z));weights=(EE.T@z)**2
 assert dd.min()>-1e-12
 print('case',w,cubic,'gap',-np.log(ev[0]/lam),'mag',C[5,5],'low_Q',M[1,1],'relaxed_low',weights.sum())
 def kernel(ell):return C+ell*V.T@(V/(1+ell*d[:,None]))
 for nu in (0.2,np.pi/3,2*np.pi/3,np.pi):
  ell=2*(1-np.cos(nu));K=kernel(ell);assert np.max(abs(K[4]-K[1:4].sum(0)))<1e-12
  coeff=-np.linalg.pinv(K[2:4,2:4],rcond=1e-12)@K[2:4,1] if cubic else np.zeros(2)
  eff=K[1,1]+K[1,2:4]@coeff;pred=ell*np.sum(weights/(1+ell*dd));assert abs(eff-pred)<1e-12
  print('frequency',nu,'screened',eff,'hidden_relaxation',coeff)
 # Direct period-3 product (not spectral formula), both signs; normalized power iteration.
 nu=2*np.pi/3;ell=2*(1-np.cos(nu));K=kernel(ell);x=np.array([1,.5,-.25,.75,0,.5]);s=x[:5]@N
 def logroot(eps):
  blocks=[]
  for j in range(3):
   amp=eps*np.cos(nu*j);phase=np.exp(1j*amp*s);blocks.append(phase[:,None]*mat(amp*x[5])*phase.conj()[None,:]/lam)
  def step(z):
   for block in blocks:z=block@z
   return z
  z=p.astype(complex)
  for _ in range(12):z=step(z);z/=np.linalg.norm(z)
  val=np.vdot(z,step(z));assert abs(val.imag)<1e-11 and np.linalg.norm(step(z)-val*z)<1e-10
  return np.log(val.real)
 eps=.004;fd=-2*(logroot(eps)+logroot(-eps))/(3*eps**2);pred=x@K@x
 print('period3 FD',fd,'spectral',pred,'difference',fd-pred);assert abs(fd-pred)<2e-7
 for nu in (np.pi/3,np.pi):
  K=kernel(2*(1-np.cos(nu)));assert np.linalg.eigvalsh(K).min()>-1e-12
 return M,C
if __name__=='__main__':
 for w,cubic in ((.5,1),(0.,1),(.5,0)):run(w,cubic)
 print('ALL ASSERTIONS PASSED')
```

## Captured stdout

```text
native 3.384414077444636 1.3357057070547476 [0.73600066 0.27386128] 0.1541742419234328
case 0.5 1 gap 5.163010929838647 mag 0.0002701630042330112 low_Q 0.0002646320716386081 relaxed_low 0.0002634595698752136
frequency 0.2 screened 1.0500958398174197e-05 hidden_relaxation [0.97759573 0.97759247]
frequency 1.0471975511965976 screened 0.00026199311345545014 hidden_relaxation [0.9777228  0.97772034]
frequency 2.0943951023931953 screened 0.0007773259111799567 hidden_relaxation [0.97798315 0.97798235]
frequency 3.141592653589793 screened 0.0010307603469001977 hidden_relaxation [0.97811119 0.97811119]
period3 FD 0.003246325086844679 spectral 0.003246343893498865 difference -1.8806654185788557e-08
case 0.0 1 gap 5.177049111617393 mag -0.0 low_Q 0.00026073556378072263 relaxed_low 0.0002595627389229007
frequency 0.2 screened 1.0345660383770761e-05 hidden_relaxation [0.97791877 0.97791559]
frequency 1.0471975511965976 screened 0.0002581314683253684 hidden_relaxation [0.97804281 0.97804042]
frequency 2.0943951023931953 screened 0.0007659472924642798 hidden_relaxation [0.97829703 0.97829624]
frequency 3.141592653589793 screened 0.0010157232898135046 hidden_relaxation [0.97842206 0.97842206]
period3 FD 0.0003890054121245099 spectral 0.0003890054777545374 difference -6.563002750850991e-11
case 0.5 0 gap 5.163121031769998 mag 0.00027016149011967053 low_Q 0.0002634324105924902 relaxed_low 0.00026343241059249015
frequency 0.2 screened 1.0499876138549904e-05 hidden_relaxation [0. 0.]
frequency 1.0471975511965976 screened 0.00026196626327180505 hidden_relaxation [0. 0.]
frequency 2.0943951023931953 screened 0.0007772471690620046 hidden_relaxation [0. 0.]
frequency 3.141592653589793 screened 0.001030656533156758 hidden_relaxation [0. 0.]
period3 FD 0.0032445313271895096 spectral 0.0032445502679072473 difference -1.8940717737715024e-08
ALL ASSERTIONS PASSED
```
