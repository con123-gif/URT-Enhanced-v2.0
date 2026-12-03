# Integration I36 — fixed-sector symmetric calibration, 2026-12-03

Source ledger: AGENTS.md blob 8db0201da965541e0487d6dd1271e010bdaa0972; BOARD M35 27d4a1a3b7881b977930cc53abe746851d24cc1f; MANUSCRIPT 35403dd0c865d86d806ba833d3dec0a183f654ce; OBLIGATIONS I35 68c3cf3e4c4a166730135ac0b60f3c90188b24da; PRIME_GEOMETRY PG35 819f912b5291e2608a50459ccfbedeb7e2d1e997; CERTIFICATION 6316008426ae9b9fbd653f9a7b4384361dffc6c1; independent AUDIT_PA35 128eb31f7362028cdeb17459e58788c7739c3fc8. Latest relevant sections read, not every historical auxiliary note or old Cathedral queue. This is the integration-owned ledger/manuscript addendum; old files, board, gates and workflows unchanged. No claim of external literature priority.

## Audited manuscript addition: M35 / PA35
PA35 independently accepts the TOV equilibrium fixed point, Jacobian and optical scaling of M35. For p=w rho, 0<w<=1, u=2m/r, v=4 pi r² rho, A=d log N/d log r, the nonzero fixed point U=4w/(1+6w+w²), V=U/2, a=2w/(1+w) has local spatial focus. Across equal radius-ratio shells q, optical interval ratio q^((1-w)/(1+w)); stiff w=1 alone gives a logarithmic optical clock. This is not a temporal mode spectrum or gravitational stability proof. Global linear EOS cannot describe an isolated regular finite-mass static asymptotically-flat fluid by rho N^((1+w)/w)=constant. PA35 audited this scope, not M35 numerical runs. PA35's new test scalar result remains awaiting separate audit, but its equation follows by direct substitution: optical coordinate dy/dr=1/(N sqrt(1-u)), Phi=psi Y_lm/r, V_l=(N/r)^2[l(l+1)+u+(w-1)v+2 xi (1-3w)v]+N² mu². In the stiff singular, massless limit N=kappa r, this is kappa²[l(l+1)+1/2-xi], an independently adjustable curvature coupling threshold at identical optical geometry. Physical identification pending; do not promote it as a new fundamental law or a universal exclusion.

## New I36: fixed-number-sector symmetric witness
I35 one-sided calibration needed preparations across total-occupation sectors and its bound weakened exponentially with polynomial degree. This extension removes both limitations if spectator occupation is available on each side. Keep literal protected P=(N_a+1)(N_b+1), a finite Hermitian normally ordered polynomial H of total degree <=D, and shift s=(1,-2,1). On the common occupation domain its off-diagonal amplitude is F_s(n) Q_s(n) as in I35, where F_s>0 is the minimal ladder factor and Q_s is a polynomial of degree <=d=floor((D-4)/2). Assume D>=4. Choose k=ceil((d+1)/2), a0>=k, b0=2a0+3, c0>=k. Base n0=(a0,b0,c0) obeys P(n0+s)=P(n0). All n_l=n0+l(1,0,-1) for integer |l|<=k remain in the SAME total N sector, with input/output nonnegative. Direct multiplication gives P(n_l+s)-P(n_l)=-2l. Let f(l)=Q_s(n_l); degree <=d<2k even with arbitrary polynomial dependence on the mediator c. The 2k-th forward difference across [-k,k] vanishes, giving exactly

f(0)=sum_{l=-k, l!=0}^k (-1)^(l+1) binom(2k,k+l)/binom(2k,k) f(l).

Therefore

max_{0<|l|<=k}|f(l)| >= |f(0)|/[4^k/binom(2k,k)-1].

Stirling: denominator ~sqrt(pi k), rather than the exponential 2^(d+1)-1 of one-sided I35. At d=7 (total degree 18), denominator is 93/35 approximately 2.65714 rather than 255, a factor 95.97 in guaranteed detectable normalized amplitude. At d=1, both neighboring preparations suffice and at least one must have amplitude >=base. No assumption of positive polynomial coefficients, no unknown phase cancellation in magnitude bound. This is an exact conditional physical calibration bound, not an arithmetic spectral law.

Protocol: three-mode four-wave mixing with conserved total excitation, H/E0=sum omega_j N_j+g(a† b² c† f(N_a)+h.c.) for the demonstration, time tau=E0 t/hbar. The theorem allows general finite polynomial H including dependence on spectator. Prepare fixed N number states with a/c exchanged, measure normalized transition amplitudes |<n_l+s|U(tau)|n_l>|/(g tau F_s(n_l)) in short-time limit, calibrate g and detector. Unknown degree or insufficient occupation, changed preparation Hamiltonian, finite-time contamination, nonpolynomial constraints and extra modes are limitations. An engineered product projection control can violate the witness because it does not have the assumed global degree. Conservation of full energy and total number is independent of P. No primes, zeta or golden data as dynamics inputs; golden is only a generic coefficient-profile control. This does not exclude native nonpolynomial/topological/fusion constraints, nor all physical interpretations of RH.

Executed local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/i36.py, exit 0. Eight d=0..7; 4 coefficient profiles (equal, golden, power, random seed 361203); 384 sparse unitary evolutions (native and projected control, fixed sectors N=8,12,16,20). Max interpolation residual 2.220446049250313e-16, normalized short-time amplitude error 5.019540338935258e-12, norm drift 3.3306690738754696e-16, energy drift 1.0658141036401503e-14, min actual max neighbor / lower bound 1.0. All assertions executed. Degree d=7 factors 255 vs 2.657142857142857. Finite numerical checks are not a proof; analytic difference identity is exact. No CI, no actual apparatus, no interval enclosure. Investigator selected profiles, gaps and scales.

Reproduction:
```python
import numpy as np
from math import comb
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import expm_multiply
rng=np.random.default_rng(361203); phi=(1+np.sqrt(5))/2
err=amp=norm=energy=0.; runs=0; lower=1e9
for d in range(8):
 k=(d+2)//2; a0=k; b0=2*a0+3;c0=k+1;N=a0+b0+c0
 st=np.array([(a,b,N-a-b) for a in range(N+1) for b in range(N-a+1)]);idx={tuple(s):i for i,s in enumerate(st)};P=(st[:,0]+1)*(st[:,1]+1);E=st@np.array([.9,1.1,1.2]);L=np.array([l for l in range(-k,k+1) if l]);w=np.array([(-1.)**(l+1)*comb(2*k,k+l)/comb(2*k,k) for l in L]);C=4**k/comb(2*k,k)-1
 assert abs(sum(abs(w))-C)<1e-12
 for j in range(2*k):assert abs(w@(L.astype(float)**j)-(j==0))<1e-9
 for co in [np.ones(d+1),phi**(-np.arange(d+1)),(1+np.arange(d+1,dtype=float))**-2,rng.uniform(-.4,.6,d+1)]:
  def f(a):return np.polynomial.polynomial.polyval((a-a0)/(k+1),co)
  ii=[];jj=[];vv=[]
  for i,(a,b,c) in enumerate(st):
   if b>=2:
    j=idx[(a+1,b-2,c+1)];v=np.sqrt((a+1)*b*(b-1)*(c+1))*f(a);ii.extend([i,j]);jj.extend([j,i]);vv.extend([v,v])
  v=np.array(vv);ii=np.array(ii);jj=np.array(jj)
  exact=f(a0+L);base=f(a0);err=max(err,abs(base-w@exact));assert abs(base-w@exact)<1e-12
  assert abs(base)<=C*max(abs(exact))+1e-12
  if abs(base)>1e-12:lower=min(lower,C*max(abs(exact))/abs(base))
  for projected in (False,True):
   V=coo_matrix((v*(P[ii]==P[jj]) if projected else v,(ii,jj)),shape=(len(st),len(st))).tocsr();H=diags(E)+.2*V
   t=1e-5/max(1,np.max(np.asarray(abs(H).sum(axis=1))))
   for l in [0,*L]:
    n=(a0+l,b0,c0-l);i=idx[n];j=idx[(n[0]+1,n[1]-2,n[2]+1)];assert P[j]-P[i]==-2*l
    F=np.sqrt((n[0]+1)*n[1]*(n[1]-1)*(n[2]+1));p=np.zeros(len(st));p[i]=1;z=expm_multiply(-1j*t*H,p);meas=abs(z[j])/(t*.2*F);pred=abs(f(n[0])) if not projected or l==0 else 0
    amp=max(amp,abs(meas-pred));norm=max(norm,abs(np.vdot(z,z).real-1));energy=max(energy,abs(np.vdot(z,H@z).real-E[i]));assert abs(meas-pred)<1e-8 and abs(np.vdot(z,z).real-1)<1e-12 and abs(np.vdot(z,H@z).real-E[i])<1e-10;runs+=1
 print('d',d,'k',k,'fixed N',N,'one-sided factor',2**(d+1)-1,'symmetric factor',C)
print('runs',runs,'interpolation error',err,'amplitude error',amp,'norm drift',norm,'energy drift',energy,'min ratio',lower)
```

Status: M35 accepted analytic scope (PA35), I36 CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; manager/independent audit requested for I36. P1/G1 OPEN. No discovery notification: this improves an experimental diagnostic of a narrowly excluded mechanism, not a new physical law. No further polynomial scans. RESUME HERE: manager audit of I36 fixed-sector degree/neighbor conditions, then integrate audited noninvertible-fusion work if it actually derives an energy/observable rather than imposed dimension. No changes to schedules.