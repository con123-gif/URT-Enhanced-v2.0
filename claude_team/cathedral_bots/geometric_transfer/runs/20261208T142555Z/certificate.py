"""Native clock texture -> hidden chirality; no frozen rail inputs.
2026-12-08T142555Z. Geometric transfer. Conditional theorem; local certificate;
independent review pending. No physical gate closure.

PROVENANCE: native NOV7 research_archive/2026-11-07_joint_interacting_native/
cathedral_constructed_joint_dynamics_2026_11_07.py, git blob
7f21bb5e0dc44ab0ba6a7b84106e344f8c092348. Previous exact geometric source and
C2 compression: commit 077de788c2905aab1a7fa64e9d7476ff4f58ff4b.
Read STATE.md dd68baf057d534da9f1b36a4f01bb2ca747f2c00, leading
RESEARCH_STATE.md 91e1c96fdf5cc470174397d83fde377bc05685fd, AGENTS.md,
acceleration and engine docs, and manager/energy-exchange sibling reports.
Recovered seven Dec 8 package reports and preceding checkpoint. Full historical
and CI replay not performed. No original or RH files changed.

PROOF: x_j=a_j d+b_j q, with d_i=z_i and q_i=x_i y_i on the native ico vertices.
For real a,b use the actual all-five lift Plinear^T x_j. Previous exact source
identities give h3=f u, h5=g w, f=ab, g=b^2, u=2P3(Cd* Cq),
w=P5(Cq)^2 (entrywise products), u^T Jw=||u||||w||. Every real f and
strictly positive g are accessible via b=sqrt(g), a=f/b. The real input is
a prepared class in the uniform link gauge, not a gauge-invariant restriction
on all coordinates. The current itself is gauge neutral. Before propagation
the local signed current is zero.

T3=(18I+r^2 L)^-1, T5=(16I+r^2 L)^-1 for the native charge-two clock L.
With unit source gains (control, not a derived physical gain), minimizing the
quadratic history energy gives y=(T3 h3+T5 h5)U^T. The exact native identity
C2 U=UJ/2 yields j=sum y_j^dagger iC2 y_j / sum ||y_j||^2 =
-||u||||w|| Im(f^T T3 T5 g)/(||u||^2||T3 f||^2+||w||^2||T5 g||^2).
Real constant gains can be absorbed into sources. This is not the full
frozen-gain action and no reference Delta is used.

With Fourier F_jm=exp(2pi i jm/N)/sqrt(N), c_m=2r^2(1-cos(2pi m/N-2theta)),
A_m=1/(18+c_m), B_m=1/(16+c_m), the imaginary cross term is exactly
sum_{m=1}^{11} (A_m B_m-A_-m B_-m) Im(fhat_m^* ghat_m).
The paired term is zero for f proportional to g or theta=0, and reverses
under reflection of the preparation or reversal of the uniform phase.
For f=sin(2pi mj/N), g=2+cos(2pi mj/N), the paired Fourier imaginary
product is N/4, so j is nonzero whenever sin(2pi m/N)sin(2theta) !=0.
The golden phase satisfies this for all m=1,...,11. This is a genuine
texture-induced signed current even with real local relative phases, but
requires a prepared orientation. It does not violate the previous
reflection-conjugation equilibrium no-go.

SHARP BOUND for unrestricted real face sources (not necessarily realizable by
the nonlinear map): let p_m=||h3hat_m|| sqrt(A_m^2+A_-m^2) and
q_m=||h5hat_m|| sqrt(B_m^2+B_-m^2). J is a real isometry between quartets.
The paired imaginary term is bounded by ||h3hat_m||||h5hat_m||. Hence the
numerator <= sum d_m p_m q_m, where
d_m=|A_m B_m-A_-m B_-m|/sqrt((A_m^2+A_-m^2)(B_m^2+B_-m^2)).
The denominator >= sum(p_m^2+q_m^2), including nonnegative unpaired modes.
Thus |j|<=max_m d_m/2 by 2pq<=p^2+q^2. Equality in unrestricted real
source space: maximizing pair, sine/cosine, J-matched face directions, equal
filtered norms. Not necessarily attainable by the quadratic upstream map.

REPRODUCTION:
git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > /tmp/original_nov7.py
OPENBLAS_NUM_THREADS=1 python certificate.py /tmp/original_nov7.py
Requires Python, NumPy, SciPy, mpmath. Original blob checked before execution.

SCOPE: 11 Fourier texture tests, 44 controls, 32 random prepared textures
and 32 reflected controls, unrestricted bound saturation passed locally.
Fixed amplitudes and equal gains are preparation/test choices, not fitted
targets. Numerical evaluation not interval-enclosed. No measured inputs.
No physical time, exchange rate, reverse amplitude, absolute gauge coupling,
or spontaneous orientation derived. No independent CI or laboratory test.
RESUME: determine whether independently defined nonequilibrium native
upstream dynamics creates the oriented source texture and its reverse
production; do not select its sign or magnitude by fiat.

EXACT LOCAL STDOUT (numerical diagnostics):
native theta, real-source current upper bound, maximizing frequency: 2.39996322972865 0.133176213357265 6
vacuum bound: 1.00581474904184e-16
11 prepared texture currents: 0.00979901511681,0.0188851001804,0.0266105952845,0.032446289013,0.0360157292945,0.037110784998,0.035692981775,0.0318857532676,0.0259609208207,0.0183203420814,0.00947204545
unrestricted real-source saturation: 0.133176213357266
32 random prepared texture current range: -0.00215943389729 0.00499981936301
max zero/sign-reversal control residual: 1.38777878078e-16
ALL ASSERTIONS PASSED (local numerical diagnostics; bound proven analytically)
"""
import sys, hashlib
from pathlib import Path
import numpy as np
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
src=raw.decode(); ns={}
prefix=src.split('# All 4096 codewords')[0]
exec('\n'.join(l for l in prefix.splitlines() if not l.startswith(('Delta=','eta='))),ns)
exec(src[src.index('def hidden_source('):src.index('def entropy_response(')],ns)
exec(src[src.index('def clock_laplacian('):src.index('def history_source_solve(')],ns)
N=ns['N']; r=ns['r']; theta=ns['theta']; P3=ns['P3']; P5=ns['P5']; U=ns['Uh']; H=ns['Hbits']; P=ns['Plinear']; pts=ns['points']; faces=ns['faces']
# Reconstruct native signed pentagram orientation as in previous certificate.
W=np.zeros((20,20)); cen=np.array([pts[f].sum(axis=0) for f in faces])
for i in range(20):
    for j in range(i+1,20):
        common=set(faces[i])&set(faces[j])
        if len(common)==1:
            W[i,j]=np.sign(pts[next(iter(common))]@np.cross(cen[i],cen[j])); W[j,i]=-W[i,j]
J=W/np.sqrt(15); C2=(15*np.eye(64)-H)*(U@J@U.T)
assert np.linalg.norm(J@J+P3+P5)<1e-12
assert np.linalg.norm(C2@U-U@J/2)<1e-12
d=pts[:,2]; q=pts[:,0]*pts[:,1]; D=ns['C']@d; Q=ns['C']@q
u=2*P3@(D*Q); w=P5@(Q*Q); overlap=u@J@w
assert abs(overlap-np.linalg.norm(u)*np.linalg.norm(w))<1e-10
jidx=np.arange(N); rev=(-jidx)%N

def kernels(th):
    L=ns['clock_laplacian'](np.full(N,th),2)
    T3=np.linalg.inv(18*np.eye(N)+r*r*L); T5=np.linalg.inv(16*np.eye(N)+r*r*L)
    c=2*r*r*(1-np.cos(2*np.pi*jidx/N-2*th)); a=1/(18+c); b=1/(16+c)
    F=np.exp(2j*np.pi*np.outer(jidx,jidx)/N)/np.sqrt(N)
    assert np.linalg.norm(T3-(F*a)@F.conj().T)<1e-12
    assert np.linalg.norm(T5-(F*b)@F.conj().T)<1e-12
    k=np.arange(1,N//2); km=(-k)%N
    quot=np.abs(a[k]*b[k]-a[km]*b[km])/np.sqrt((a[k]**2+a[km]**2)*(b[k]**2+b[km]**2))
    return T3,T5,a,b,float(max(quot)/2),int(k[np.argmax(quot)])

def measure(f,g,th):
    # Independent real all-five preparation, no hidden-sector gains fitted.
    # g is positive, f arbitrary. h3=f*u, h5=g*w via a=f/sqrt(g), b=sqrt(g).
    b=np.sqrt(g); a=f/b; x=a[:,None]*d+b[:,None]*q
    h=np.array([ns['hidden_source'](P.T@row) for row in x]); h3,h5=h[:,0],h[:,1]
    assert np.linalg.norm(h3-f[:,None]*u)<1e-10 and np.linalg.norm(h5-g[:,None]*w)<1e-10
    assert np.max(np.abs(np.imag(np.einsum('ij,jk,ik->i',h3.conj(),J,h5))))<1e-12
    T3,T5,A,B,bound,k=kernels(th)
    z3=T3@h3;z5=T5@h5; y=(z3+z5)@U.T
    norm=np.vdot(y,y).real
    direct=np.einsum('ij,jk,ik->',y.conj(),1j*C2,y).real/norm
    predicted=-overlap*np.imag(np.vdot(f,T3@T5@g))/norm
    ff=np.fft.fft(f,norm='ortho'); gg=np.fft.fft(g,norm='ortho')
    fourier=-overlap*np.sum(A*B*np.imag(ff.conj()*gg))/norm
    assert abs(direct-predicted)<1e-12 and abs(direct-fourier)<1e-12
    assert abs(direct)<=bound+1e-12
    return direct

T3,T5,A,B,bound,k=kernels(theta)
print('native theta, real-source current upper bound, maximizing frequency:',format(theta,'.15g'),format(bound,'.15g'),k)
print('vacuum bound:',format(kernels(0)[4],'.15g'))
# All nontrivial Fourier pairs, independent fixed amplitudes.
values=[]; errors=[]
for m in range(1,N//2):
    f=np.sin(2*np.pi*m*jidx/N);g=2+np.cos(2*np.pi*m*jidx/N)
    v=measure(f,g,theta); values.append(v)
    for other in (measure(f,g,0),measure(f,g,-theta)+v,measure(f[rev],g[rev],theta)+v,measure(g,g,theta)):
        errors.append(abs(other))
print('11 prepared texture currents:',','.join(format(v,'.12g') for v in values))
assert max(abs(v) for v in values)>1e-4 and max(errors)<1e-12
# General sharp bound for unrestricted real face-source profiles: saturate in
# maximizing pair with equal filtered sector norms; not necessarily realizable
# by the quadratic preparation above, and not used as physical initial data.
f=np.sin(2*np.pi*k*jidx/N);g=np.cos(2*np.pi*k*jidx/N)
f=f*np.linalg.norm(T5@g)/np.linalg.norm(T3@f)
y=(np.outer(T3@f,u/np.linalg.norm(u))+np.outer(T5@g,w/np.linalg.norm(w)))@U.T
sharp=np.einsum('ij,jk,ik->',y.conj(),1j*C2,y).real/np.vdot(y,y).real
assert abs(abs(sharp)-bound)<1e-12
print('unrestricted real-source saturation:',format(sharp,'.15g'))
rng=np.random.default_rng(20261208); randomvals=[]
for _ in range(32):
    f=rng.normal(size=N);g=1+rng.random(N)
    v=measure(f,g,theta);randomvals.append(v)
    errors.append(abs(measure(f[rev],g[rev],theta)+v))
assert max(errors)<1e-12
print('32 random prepared texture current range:',format(min(randomvals),'.12g'),format(max(randomvals),'.12g'))
print('max zero/sign-reversal control residual:',format(max(errors),'.12g'))
print('ALL ASSERTIONS PASSED (local numerical diagnostics; bound proven analytically)')
