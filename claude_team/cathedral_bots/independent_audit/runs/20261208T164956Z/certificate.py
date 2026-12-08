"""Independent audit: chiral ground frequency selective response.
2026-12-08T164956Z. Conditional external canonical dynamics, NOT a gate closure.
Reproduce: git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py
OPENBLAS_NUM_THREADS=1 python certificate.py nov7.py
Requires numpy scipy git. Local execution, no CI. Manager reproduction requested.
"""
import numpy as np, scipy.linalg as la, sys, subprocess
from pathlib import Path
from scipy.integrate import solve_ivp
p=Path(sys.argv[1]); assert subprocess.check_output(['git','hash-object',str(p)],text=True).strip()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
d={};exec('\n'.join(l for l in p.read_text().split('# For any 50-component')[0].splitlines() if not l.startswith(('Delta=','eta='))),d)
idx=np.concatenate([np.arange(g['offset'],g['offset']+g['V']) for g in d['geom'].values()]);K0=(d['D']@d['D']+d['Cbridge'])[np.ix_(idx,idx)];lam,U=la.eigh(K0); U=U[:,lam>1e-8];lam=lam[lam>1e-8];K=np.diag(lam);R=d['C']@d['Plinear']@U
Uh=d['Uh'];Hh=d['Hbits'];Bs=[]
for energy in (18,16):
 w,V=la.eigh(Hh);proj=V[:,abs(w-energy)<1e-8];F,s,_=la.svd(Uh.T@proj,full_matrices=False);assert np.count_nonzero(s>1e-8)==4;Bs.append(F[:,:4])
B=np.column_stack(Bs);assert la.norm(B.T@B-np.eye(8))<1e-12
for j,P in enumerate((d['P3'],d['P5'])):assert la.norm(B[:,4*j:4*j+4]@B[:,4*j:4*j+4].T-P)<1e-12
v0=np.zeros(50,complex);g=d['geom']['dodecahedron'];x,y,z=g['points'].T;w=np.exp(2j*np.pi/3);v0[g['v_offset']:g['v_offset']+g['V']]=x*x+w*y*y+w*w*z*z;v0/=la.norm(v0);v=U.T@v0
r,N,theta=d['r'],d['N'],d['theta']; c=lambda q,k:abs(r*(1-np.exp(1j*(q*theta-2*np.pi*k/N))))**2;k0=int(np.argmin([c(1,k) for k in range(N)]));m=np.sqrt(2+c(1,k0));assert la.norm(K@v-2*v)<1e-10;assert la.norm(B.T@(R@v)**2)<1e-10
n=57;Dq=np.diag([1]*49+[2]*8);I=np.eye(n);P=np.r_[np.eye(49),np.zeros((8,49))];print('m,k',m,k0)
def block(Q,k):
 J=2*np.sqrt(Q/m)*(B.T*(R@v))@R;A=np.diag(np.repeat([18.,16.],4)+c(2,k+2*k0)-4*m*m);L=K+np.eye(49)*(c(1,k+k0)-m*m);H=np.block([[L+J.conj().T@J/2,-J.conj().T],[-J,A]]);return H,J,A
def modes(H):
 C=np.block([[np.zeros((n,n)),I],[H,-2*m*Dq]]);ev,V=la.eig(C);assert np.max(abs(ev.imag))<1e-6;ev=ev.real;res=0;out=[]
 for i,t in enumerate(ev):
  u=V[:n,i];u/=la.norm(u);res=max(res,la.norm((H-t*t*I-2*m*t*Dq)@u));out.append((t,u))
 assert res<1e-9;return out,res
for Q in [.01,.1,1.,10.]:
 mins=[];sums=np.zeros(2);res=0;null=[]
 for k in range(N):
  H,J,A=block(Q,k);ev=la.eigvalsh(H);assert ev.min()>-1e-10;null.append(sum(ev<1e-9));sp,e=modes(H);res=max(res,e);mins.append(min(abs(t) for t,u in sp if abs(t)>1e-7));Z=H[:49,:49]-J.conj().T@la.solve(A,J);T=la.solve(A,J@la.pinvh(Z,rtol=1e-10));sums+=np.array([la.norm(T[:4])**2,la.norm(T[4:])**2]);
 assert null==[1]+[0]*23;print('Q,min,p5,static,res',Q,min(mins),sums[1]/sum(sums),sums,res)
def poles(H):
 sp,_=modes(H);freq=sorted(t for t,u in sp if t>1e-7);groups=[]
 for t in freq:
  if groups and abs(t-groups[-1][-1])<1e-8:groups[-1].append(t)
  else:groups.append([t])
 for group in groups:
  t=np.mean(group);_,s,Vh=la.svd(H-t*t*I-2*m*t*Dq);U=Vh[-len(group):].conj().T;assert max(s[-len(group):])<1e-8;M=U.conj().T@(2*t*I+2*m*Dq)@U;T=U@la.solve(M,U.conj().T@P);yield t,T
Q=1.;rows=[]
for k in range(N):
 H,J,A=block(Q,k)
 for t,T in poles(H):
  a,b=la.norm(T[49:53])**2,la.norm(T[53:])**2
  if a>1e-10:rows.append((a,b,t,k))
rows.sort(reverse=True);print('top P3 residue (a,b,nu,k)',rows[:8]); print('most selective with nonzero residue',sorted(rows,key=lambda x:x[1]/x[0])[:8])
a,b,nu,k=rows[0]; H,J,A=block(Q,k);sp,_=modes(H);other=[abs(t-nu) for t,u in sp if abs(t-nu)>1e-7];gap=min(other);print('selected pole gap',gap,'limiting P5 intensity fraction',b/(a+b))
def resp(nu,eps):
 s=nu-1j*eps;return la.solve(H-s*s*I-2*m*s*Dq,P)
for eps in [gap/2,gap/8,gap/32,gap/128]:
 T=resp(nu,eps);a0,b0=la.norm(T[49:53])**2,la.norm(T[53:])**2;print('eps, P3,P5 intensities, p5, scaledP3',eps,a0,b0,b0/(a0+b0),eps**2*a0)
assert abs(eps**2*a0-a)/a<.015
eps=gap/2;T=resp(nu,eps);f=la.svd(T[49:53],full_matrices=False)[2][0].conj();s=eps+1j*nu
G=np.block([[np.zeros((n,n)),I],[-H,-2j*m*Dq]])
for e in [eps,eps/4]:
 s=e+1j*nu;u=resp(nu,e)@f; q=np.r_[u,s*u];q0=np.zeros(2*n,complex);duration=8/e; end=q-la.expm(G*duration)@q*np.exp(-s*duration);err=la.norm(end[:n]-u)/la.norm(u);print('turn-on duration, relative transient',duration,err);assert err<.003
duration=40.;s=eps+1j*nu;u=resp(nu,eps)@f;q=np.r_[u,s*u];expected=q-la.expm(G*duration)@q*np.exp(-s*duration)
def ode(t,y):return G@y+np.r_[np.zeros(n),P@f*np.exp(s*t)]
sol=solve_ivp(ode,[-duration,0],np.zeros(2*n,complex),rtol=1e-10,atol=1e-12,method='DOP853');assert sol.success;err=la.norm(sol.y[:,-1]-expected)/la.norm(expected);print('direct force integration relative error',err);assert err<1e-8
for offset in [-gap/2,0,gap/2]:
 T=resp(nu+offset,gap/8);a0,b0=la.norm(T[49:53])**2,la.norm(T[53:])**2;print('detuning',offset,'intensities',a0,b0,'P5 fraction',b0/(a0+b0))
print('all assertions passed; conditional externally driven susceptibility only')

# Coordination: manager 20261208T162127Z REPORT.md blob 5a1eb2b4c44628ab10164146b37ed865ed90267c
# explicitly assigned independent shifted-H and quadratic-pencil verification. Prior audit 155115Z
# private checkpoint read, energy_exchange 155231Z and native_computation 160959Z public reports
# read, hidden_selector 164203Z ballistic file retrieved (combined output truncated). Exact worker
# 160623Z report opening read. All seven named Dec8 packages recovered, report openings inspected.
# Library title search returned no matches; list succeeded. STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00,
# leading RESEARCH_STATE 91e1c96fdf5cc470174397d83fde377bc05685fd, AGENTS
# a45bff80c17a9ffcfe344ffd61366806e726226d read. Full historical/CI reconciliation incomplete.
# No RH or protected file changes. Original NOV7 blob verified by executable.
#
# Derivation: inherit manager external canonical complex time, global U(1), unit stripped gains,
# fixed archived clock phase, prepared conserved Q and common constant removed. Not derived
# physical time, quantization or local Gauss constraint; omit frozen entropy.
# Independent stiffness eigenbasis and Hbits eigenspaces pulled back via Uh.
# Native diagonal dodecahedral ray v proportional to x²+w y²+w² z², w³=1 nontrivial.
# K v=2v, h(v)=0. Ground z=sqrt(Q/m)v, y=0 in rotating winding frame.
# J=2 B^T diag(Rz) R. L=K+c1(k+k0)-m², A=diag(18,16)+c2(k+2k0)-4m².
# H=[[L+J*J/2,-J*],[-J,A]]. No anti-linear term since h=0,y=0.
# Completing square proves H>=0 since L>=0,A>2I; strict for k!=0.
# At k=0 one complex null (numerical, exact worker classification); radial variation and phase.
# Fixed Q removes radial direction. No Jordan chain at zero: H v=2m Dq u for
# u in kernel would contradict <u,Dq u>>0. Linear stability not orbital attraction.
# Direct companion [[0,I],[H,-2m Dq]] checks D(nu)=H-nu²I-2m nu Dq.
# For orthonormal U spanning kernel at isolated positive nu0, Taylor and Schur complement give
# D(nu)^-1 = -U[U*(2nu0 I+2m Dq)U]^-1 U*/(nu-nu0)+O(1).
# Positive derivative magnitude ensures simple pole even for degeneracy. Multiplying vertex
# inclusion and taking squared Frobenius norms of quartet rows gives basis-invariant
# residue intensities for isotropic force. Scan positive poles, select greatest absolute
# P3 intensity, NOT desired ratio. This external preparation reverses static bias.
# Force f exp((eps+i nu)t), eps>0, t<=0; response D(nu-i eps)^-1 P f.
# eps is switch-on bandwidth, not material damping. Force amplitude must shrink
# with eps to remain in linear regime. Q, gain, linewidth and pump are unselected.
# No physical occupation or Delta or charge derived. Numerical ordering/degeneracies
# not interval certified. Next: derive neutral source pump bandwidth and flux with
# backreaction, test nonlinear saturation; no prescribed force or arbitrary reservoir.
#
# Local captured stdout (main code retyped for publication; whitespace/comments differ;
# full exact private checkpoint retains executed source and stdout):
# m,k 1.4151178065360075 9
# Q,min,p5,static,res 0.01 0.00010382111390350143 0.9961231886470462 [  1.92447428 494.48200756] 1.0588873055642558e-12
# Q,min,p5,static,res 0.1 0.001035879054818491 0.9955347202897321 [ 0.22280282 49.67391857] 7.455212388911695e-13
# Q,min,p5,static,res 1.0 0.0101435389709989 0.9639799236779163 [0.22028837 5.89542249] 4.788218945519719e-13
# Q,min,p5,static,res 10.0 0.021282134401101743 0.9041385937110945 [0.14658371 1.38253747] 4.583459530982341e-13
# top P3 residue (a,b,nu,k) [(0.01345802291968524,3.1300170296597564e-06,1.6480802380479185,5),(0.013415251993103092,2.530483486368899e-06,1.619178866391015,5),(0.010345376940997042,2.6035295133122645e-07,1.7552821698183358,18),(0.010229896446653257,1.4253259470460027e-06,1.6935728564106052,19),(0.009577436238536826,5.464120283713571e-06,1.6603479320166523,19),(0.00939249846692989,5.8601106679899484e-06,1.786856729742025,18),(0.00729454566535411,5.1035343948983395e-08,1.7070964524324783,6),(0.00626811981779501,5.718200791462929e-07,1.5699300074706464,4)]
# most selective with nonzero residue [(0.002934287788586932,1.3245607536717338e-09,1.9025500525405654,16),(0.002775966493143374,1.5372497728988971e-09,1.8603917092222861,8),(0.0036604237053240425,2.4158848606034968e-09,1.7869221920528393,7),(0.0025354505105776963,2.437436818473179e-09,1.9581161969112113,15),(0.004415000701062053,6.448993472162567e-09,1.834340200848498,17),(0.0025330866988820845,4.036612532214525e-09,1.9240767541645631,9),(0.00245345003221629,6.851564723636118e-09,1.9982069456889633,14),(0.002504155230701925,1.0572054208273984e-08,1.9743676138942965,10)]
# selected pole gap 0.028901371656896213 limiting P5 intensity fraction 0.00023252220997524862
# eps, P3,P5 intensities, p5, scaledP3 0.014450685828448107 53.09060279500704 0.07355096142133029 0.001383469052442819 0.01108650289429761
# eps, P3,P5 intensities, p5, scaledP3 0.0036126714571120266 1017.1801606263878 0.30035824831889874 0.0002951980335221387 0.013275620120510185
# eps, P3,P5 intensities, p5, scaledP3 0.0009031678642780067 16484.314133376945 3.8978426483833504 0.00023640177928637774 0.013446455999932345
# eps, P3,P5 intensities, p5, scaledP3 0.00022579196606950167 263961.71538211155 61.45523067745749 0.00023276453553232448 0.013457299325717816
# turn-on duration, relative transient 553.6069426027469 0.00032437990552402297
# turn-on duration, relative transient 2214.4277704109877 0.000327688301641633
# direct force integration relative error 6.73383308527344e-10
# detuning -0.014450685828448107 intensities 221.5115624111435 0.07150088388850155 P5 fraction 0.00032268208059430973
# detuning 0 intensities 1017.1801606263878 0.30035824831889874 P5 fraction 0.0002951980335221387
# detuning 0.014450685828448107 intensities 29.197732881133735 0.06262464499511038 P5 fraction 0.002140255632187268
# all assertions passed; conditional externally driven susceptibility only
