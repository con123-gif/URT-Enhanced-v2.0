# PS56 — 2026-12-04 — certified infinite-chain instability via exact scattering impedance

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for existence of a positive real linearized eigenvalue in each specified infinite-chain model, using executed interval arithmetic; nonlinear instability theorem, spontaneous capture, experimental identification and P1/G1 OPEN. Manager independent audit requested. Preflight: AGENTS.md, continuity protocol, BOARD.md through M62, SCATTERING.md tail, PS54 (644576327cf368456fdf01f7c975a9bcba528be6), PS55 (fda0168cc6b47ce82c36e7ebdaf5ed6724271286) on newtons-cathedral. PS55 finite generator and nonlinear tests are prior evidence, not infinite-domain proof. This extends PS55's explicit next step and does not duplicate M62. Full historical transcripts and unrelated Cathedral ledgers/CI not exhaustively recovered. No old files, physical gates, workflows or schedules changed.

## Exact elimination of the semi-infinite bulk

Retain PS54's positive Hamiltonian and PS55's rotating equilibrium, with unit masses, w=(2,3), k=(3,4), Omega=3/2, g=2 and detuning epsilon=(13/20,13/30). Choose real perturbation growth lambda>0, and set z_j=epsilon_j^2+lambda^2+2 i omega_j lambda. For a complex spatial perturbation v=x+iy the uncoupled bulk equation is
(z_j+b_l+b_(l-1))v_l-b_l v_(l+1)-b_(l-1)v_(l-1)=0.
Here omega_j=sqrt(w_j^2-epsilon_j^2). Beyond the finite prefix the decaying surface load is
Y_j(z)=(z+sqrt(z^2+4 k_j z))/2,
with principal square root; backward recurrence Y_l=z+b_l Y_(l+1)/(b_l+Y_(l+1)). The decaying ratio in the uniform tail is k/(k+Y). Since Re z>0 and Im z>=0, the principal square root has nonnegative real part, Y has positive real part, and the ratio has modulus strictly less than one. In the prefix, Re(bY/(b+Y))>0 for Re Y>0 (multiply by conjugate denominator). No denominator vanishes. This selects the physical square-summable branch for lambda>0; it is not an oscillatory radiation condition on the real frequency axis. A real growth root is already off the imaginary essential bands.

At lambda=0 use D_j=Y_(j,0)(epsilon_j^2), d=omega2-omega1, K=g^2 d^2/[Omega^2(Omega^2-d^2)], A=sqrt(D2/K), B=sqrt(D1/K), Q=-g AB/(Omega^2-d^2), C=g^2/Omega^2. This is exactly the infinite-chain equilibrium, not a finite truncated state. For lambda>0 define Z=(Y_(1,0)(z1),Y_(2,0)(z2),Omega^2-d^2+lambda^2+2 i d lambda).

The six boundary variables are (x_a,x_b,x_q,y_a,y_b,y_q). Let R_s and I_s be the real and imaginary interaction Hessians alone, excluding diagonal bulk/mediator terms:
- both add C B^2,C A^2 to the first two diagonal entries and symmetric bq entry g A;
- R_s has symmetric ab entry g Q+2 C AB and aq entry g B;
- I_s has symmetric ab entry g Q and aq entry -g B;
- other entries zero.

Exact surface matrix H(lambda) =
[[diag(Re Z)+R_s, -diag(Im Z)],
 [diag(Im Z), diag(Re Z)+I_s]].

Elimination is reversible: a nonzero real null vector of H gives complex boundary values, propagated by b_l/(b_l+Y_(l+1)) and geometric tails. Those values form a nonzero square-summable eigenmode of the real linearized generator, with velocity lambda times position. Conversely every square-summable real-growth eigenmode gives such a null vector, since the other tail root grows. The entries are real continuous for lambda>0. A strict determinant sign change therefore certifies an infinite-chain positive real eigenvalue without extrapolating finite lattices. This is linear spectral instability, not a proof of nonlinear escape, nor an assertion of instability of every relative equilibrium.

## Executed interval certificate

Local Python mpmath.iv, 60 decimal digits, direct 720-term determinant expansion with outward-rounded interval arithmetic (not floating eigenvalue extrapolation); SciPy Brent roots and singular values are additional noncertified diagnostics. Prefix controls use decimal representations of PS55's computed power/random factors as exact rational inputs; they agree with PS55 to floating precision but are not asserted mathematically identical to irrational ideal power factors. Base uses exactly constant rational bonds. Random seed 541204, twelve modified bonds per chain, constant tails. For each row below the displayed intervals are conservatively rounded outward from the executed endpoints; lambda is in inverse model time units.

| Profile | lambda lower | det interval at lower | lambda upper | det interval at upper | approximate root |
|---|---:|---|---:|---|---:|
| base | .04135159 | [-4.275,-4.273]e-9 | .04135161 | [4.665,4.667]e-9 | .0413515995617396 |
| power | .03660420 | [-4.014,-4.012]e-9 | .03660423 | [3.527,3.529]e-9 | .036604215965179064 |
| random | .04305816 | [-7.285,-7.283]e-9 | .04305819 | [9.593,9.595]e-9 | .04305817294727852 |

All six endpoint sign assertions and all three singular-value assertions passed. Smallest singular values at approximate roots: 3.92e-16, 4.35e-16, 3.03e-16. The three positive roots agree with the PS55 N=128 finite results within 2e-14. Interval arithmetic is software-certified subject to the implementation of mpmath.iv, not a formally verified proof assistant or independent interval implementation. No CI replay or new nonlinear time integration claimed in PS56. No energy drift is measured in an algebraic eigenmode calculation. The exact Hamiltonian conservation is inherited, not re-tested.

Reproduction (executed with OPENBLAS_NUM_THREADS=1; Python NumPy, SciPy, mpmath):
~~~python
import itertools
import numpy as np
from mpmath import iv
from scipy.optimize import brentq
iv.dps=60
I=iv.mpf
w=[I(2),I(3)]; k=[I(3),I(4)]; Om=I('1.5');g=I(2);C=g*g/Om**2
rng=np.random.default_rng(541204); rand=rng.uniform(.75,1.25,(2,12))
def bonds(name,j):
    if name=='base':return [k[j]]*12
    if name=='power':return [k[j]*I(str((1+l/5)**(-.4))) for l in range(12)]
    return [k[j]*I(str(v)) for v in rand[j]]
def csqrt(z):
    a,b=z.real,z.imag
    if b==0:return iv.mpc(iv.sqrt(a),0)
    assert b>0
    r=iv.sqrt(a*a+b*b); x=iv.sqrt((r+a)/2)
    return iv.mpc(x,b/(2*x))
def load(z,j,name):
    y=(z+csqrt(z*z+4*k[j]*z))/2
    for b in reversed(bonds(name,j)):y=z+b*y/(b+y)
    return y
def matrix(e,lam,name):
    ep=[I(e),I(e)*2/3]; gap=[v*v for v in ep]; om=[iv.sqrt(w[j]**2-gap[j]) for j in range(2)];d=om[1]-om[0];kap=g*g*d*d/(Om**2*(Om**2-d*d))
    D=[load(iv.mpc(gap[j],0),j,name).real for j in range(2)]
    A,B=[iv.sqrt(D[j]/kap) for j in [1,0]]; Q=-g*A*B/(Om**2-d*d)
    l=I(lam); Z=[load(iv.mpc(gap[j]+l*l,2*om[j]*l),j,name) for j in range(2)]+[iv.mpc(Om**2-d*d+l*l,2*d*l)]
    H=[[I(0) for _ in range(6)] for _ in range(6)]
    for j,z in enumerate(Z):H[j][j]=H[j+3][j+3]=z.real; H[j][j+3]=-z.imag;H[j+3][j]=z.imag
    for off in [0,3]:
        H[off][off]+=C*B*B;H[off+1][off+1]+=C*A*A
        H[off+1][off+2]=H[off+2][off+1]=g*A
    H[0][1]=H[1][0]=g*Q+2*C*A*B;H[3][4]=H[4][3]=g*Q
    H[0][2]=H[2][0]=g*B;H[3][5]=H[5][3]=-g*B
    return H
perms=[(p,(-1)**sum(p[i]>p[j] for i in range(6) for j in range(i+1,6))) for p in itertools.permutations(range(6))]
def det(H):
    out=I(0)
    for p,s in perms:
        v=I(s)
        for j in range(6):v*=H[j][p[j]]
        out+=v
    return out
for name,lo,hi in [('base','.04135159','.04135161'),('power','.03660420','.03660423'),('random','.04305816','.04305819')]:
    a=det(matrix('.65',lo,name));b=det(matrix('.65',hi,name)); print(name,lo,a,hi,b,flush=True);assert (a<0 and b>0) or (a>0 and b<0)
for name in ['base','power','random']:
    def f(t):return np.linalg.det(np.array([[float(v.mid) for v in row] for row in matrix('.65',str(t),name)]))
    root=brentq(f,.02,.07,xtol=1e-13);H=np.array([[float(v.mid) for v in row] for row in matrix('.65',str(root),name)]); sv=np.linalg.svd(H,compute_uv=False);print(name,'root',root,'svmin',sv[-1],flush=True);assert sv[-1]<1e-10
~~~

## Physical significance and limitations

Concrete falsifiable prediction: with the independently calibrated PS54 reciprocal mixer and long chains, prepare the specified below-band equilibrium and measure small perturbation ring-up before reflections return. Predicted e-folding times about 24.18,27.32,23.22 in model time units (multiply by physical reference time). Increasing chain length cannot remove the isolated unstable mode in the infinite limit. Finite-prefix softening changes the rate; the PS55 finite nonlinear results provide prior controlled dynamical checks. Require weak perturbations with a nonzero unstable-mode component, calibration of material losses, finite chain termination, actual dispersion and coupling. A damped laboratory system is not this conservative model. The instability is ordinary local reciprocal scattering; it rules out the scoped claim that the prepared PS54 states are stabilized merely by coupling to infinite radiative channels, not all trapping mechanisms or the broad RH-as-physics hypothesis. No prime frequencies, logarithmic spacing or zeta amplitudes emerge. No claim of external novelty. I retained the elastic-chain model, not a hyperbolic continuum, to finish the specifically open PS55 question.

RESUME HERE: use localized launches with zero and nonzero independently set phase charges and matched energy, without initializing either bound frequency or tail; derive necessary capture energy/charge inequalities from the freely propagating continuum, and measure outgoing flux and local energy over an expanding observation window. Keep finite recurrence and infinite-time escape distinct. Manager audit requested via this note. No routine notification.
