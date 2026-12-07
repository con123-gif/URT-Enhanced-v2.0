# PA129 — independent M129 audit and contact-clock phase cumulants
2026-12-07. REVIEW + scoped THEOREM/physical discriminator. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; P1/G1 OPEN.

Preflight root AGENTS a45bff80, research state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd (state/log partially read), BOARD 05e57ffc (M129), OBLIGATIONS 491fae9a, AUDIT e667c91f, PA128 commit 68af031c4ed3ff120aaba0558577a0a20c907760. Root CI ba6a11f4 PASS at c137f2d, unrelated to this result. Recovered recent conversations include earlier equal-mass ballistic spectral obstruction (Dec 6 11:04), M75 stationary collision-clock finite-mean obstruction, and finite elastic impact cancellation work (Dec 7 03:39). No direct triangle cumulant result recovered; full transcripts and auxiliary archive not exhausted. No literature priority claim. Separate RH physics lane; do not modify native queues or workflows.

## Independent review of M129: ACCEPT with stated scope
On a lift of the ring choose cyclically ordered rod coordinates x_j and x_(j+N)=x_j+L. Subtract ja, extending periodically with free length ell=L-Na. At contact, compressed points coincide and identical masses exchange velocities; following velocity tags therefore yields affine trajectories modulo ell even across the cyclic seam. Relabeling the arbitrary cyclic origin adds a common shift, irrelevant to pair phases. Distinct speeds and absence of simultaneous contacts are necessary; exceptional coincidences have measure zero in continuous independent initial tag phases. Nonlocal disjoint simultaneous events commute, but excluded here. Tagged collision frequency f_ij=|v_i-v_j|/ell has units cycles/time; angular frequency is 2 pi f_ij. With half-open window, exact floor counts imply error magnitude at most 1. J_ij=m|v_i-v_j| is impulse magnitude (not power); sum J f=2NE/ell in COM, and rate per neighbor is a spatial average, not a claim each finite-time bond has this rate. Finite-window bound follows sum of absolute count errors. Sum f^2=2NE/(m ell^2). Upper R via Cauchy and sum(2i-N+1)^2=N(N^2-1)/3; lower via nonnegative gaps and triangle inequality with sqrt(k(N-k))>=sqrt(N-1). Lower equality two velocity levels with one outlier, approached under distinct velocities (N=2 equality). Additive triple frequency relation and rational-rank upper bound follow from sorted velocity gaps; no universal many-body no-go, finite harmonic modes only, common nonzero scale required. Tagged comb line weights follow exact periodic impulse train; aggregate amplitudes may cancel. Manager's simulation not rerun; distinct ensemble experiment below.

## Exact physical prediction: pairwise independent clocks are not jointly independent
Prepare independently uniform compressed initial phases y_i/ell modulo 1 for fixed sorted distinct velocities v_i, in COM. This is an admissible physical preparation: sort the phase positions, insert rod lengths, and carry velocity labels with their positions; arbitrary common physical origin does not affect phase differences. This is a specified ensemble, not a claim that a single trajectory samples it ergodically. Independent uniform phases avoid simultaneous events almost surely. For i<j write x_ij=(y_j-y_i)/ell modulo 1, d=v_j-v_i>0, f=d/ell. Let T>0 be physical elapsed time, q=fT, r={q} fractional part. The count over (0,T] is floor(q)+B_ij with B=1{x>=1-r}, modulo null endpoints. Thus Z=B-r has mean zero. For any forest of distinct edges the oriented edge differences are jointly independent uniform: choose a root in each tree and recursively integrate independent Haar leaf phases, or use the triangular root-and-edge change of coordinates on the torus. In particular all distinct pairs of counts are independent, but three edges forming a triangle are not.

For triangle i<j<k, let a=r_ij, b=r_jk, c=r_ik={a+b}. Since x_ik=x_ij+x_jk mod 1, two independent uniform phases determine the third. If a+b<1 and B_ij=B_jk=1, write x_ij=1-u, x_jk=1-v, 0<u<a,0<v<b. Then u+v<a+b and B_ik=1 almost surely, so E[B_ij B_jk B_ik]=ab. Pairwise independence yields the exact centered triple moment
K(a,b)=ab(1-a-b) if a+b<=1,
K(a,b)=-(1-a)(1-b)(a+b-1) if a+b>=1.
For the second case complement all three Bernoulli indicators via x -> -x modulo 1, replacing fractional lengths by their complements (for nonzero fractions); three centered variables change sign. At a+b=1 the long edge count is deterministic, K=0; zero fractions give zero as well. Thus sign reverses across a fractional cycle carry, not because of a change in dynamics or a fundamental direction of time.

For integrated total contact impulse Q(T)=sum J_ij N_ij(T), its ensemble mean is 2NE T/ell. Define W=Q-EQ=sum J Z. Exact variance and third centered moment:
Var(W)=sum_e J_e^2 r_e(1-r_e),
E[W^3]=sum_e J_e^3 r_e(1-r_e)(1-2r_e)+6 sum_{i<j<k} J_ij J_jk J_ik K(r_ij,r_jk).
Proof: expand powers; repeated-edge mixed terms vanish by pairwise independence and zero mean; distinct triples form either forest or triangle. In particular Var(Q/T)<=mNE/(2 T^2), using M129 squared velocity difference identity. Units impulse squared/time squared. Independently phase-scrambling each tagged clock, keeping frequencies, marks and single-clock statistics identical, preserves mean and variance but removes the triangle correction to the third moment. This control is a surrogate independent clock data ensemble, not an alternative realizable common ring preparation. It is an exact counterexample to inferring primitive event independence from even all pairwise count statistics and mean impulse conservation. Nonzero third moment alone is not the discriminator; subtract the independently calibrated single-edge third moments. At short windows 0<T<1/max f all triangle corrections positive for distinct velocities and N>=3. At larger windows they can change sign. This is a physical higher-order coherence test without prime input and not an arithmetic spectral law.

Physical protocol: calibrated equal rods on ring, repeat preparations with independent random compressed phases at fixed velocities and free length, tag carriers by imaging and sum absolute collision impulses (or independent calibrated force detectors). Compare ensemble centered third moments and matched pairwise statistics against independently shuffled pair-clock records across independent preparations, vary T. Alternatively test the single triangle centered moment directly. Requires complete tagged observations, no force saturation, accurate short impact approximation; total signed vector impulse is a different observable. Conservation is exact analytically; no claim the phase ensemble exists in generic nonintegrable systems. Independent phase-scrambling should not be confused with a physically realizable hard-rod state. No proof of prime frequency generation or of any fundamental RH law.

## Executed numerical certificate
Local container NumPy, OPENBLAS_NUM_THREADS=1 python /tmp/pa129.py, exit 0. Twelve settings: N=5,9; even, inverse-power and one seeded Gaussian velocity profile per size; two physical windows .19,.73 in units ell=1, velocity RMS=1, m=1. Each 64 batches of 4096 independent preparations per actual/scrambled phase ensemble; 6,291,456 total draws across both ensembles and all settings. Exact floor-count reduction (not direct event-driven simulation, which manager already executed). All 96 mean/variance/third moment/selected triangle comparisons passed chosen seven estimated-SE tolerance; maximum standardized deviation 2.2283572458978136. Statistical batch SE is not rigorous confidence or error certification. Conservation follows unchanged velocity multiset in ideal dynamics; checked squared velocity-gap budget in code, not an independent physical energy measurement. No parameter fit, no direct experimental measurement, no independent CI. Selected windows and profiles for controls, no universal velocity ensemble assertion.
Representative rows N, profile, T: predicted variance; independent third; triangle correction; measured physical third; measured scrambled third:
5 even .19: 5.56582106; 1.36149758; 3.67409312; 5.13941733; 1.43201224.
5 random .73: 3.19584211; .97661916; -.91119402; -.00190484; .98352111.
9 even .19: 17.97394634; 4.09917724; 22.49343735; 26.07310782; 3.39958055.
9 power .19: 18.62723139; -9.13463687; 11.40432139; 2.13945599; -9.18074954.
9 power .73: 15.92144114; 12.66763849; -5.32740325; 7.41487128; 13.32179993.
Replay:
~~~python
import numpy as np
from itertools import combinations
rng=np.random.default_rng(12901)
B=64; M=4096
maxz=0.; ncases=0
for n in (5,9):
    edges=list(combinations(range(n),2)); i,j=np.array(edges).T
    eidx={e:k for k,e in enumerate(edges)}
    tri=np.array([(eidx[a,b],eidx[b,c],eidx[a,c]) for a,b,c in combinations(range(n),3)])
    a,b,c=tri.T
    for name,v in [('even',np.arange(n,dtype=float)),('power',1/np.arange(1,n+1)**1.5),('random',rng.normal(size=n))]:
        v=np.sort(v-v.mean());v/=np.sqrt(np.mean(v*v)); f=v[j]-v[i]
        assert abs(f@f-n*n)<1e-10
        for T in (.19,.73):
            r=np.mod(f*T,1); ra,rb=r[a],r[b]; rc=r[c]; s=ra+rb
            assert np.max(abs(rc-np.mod(s,1)))<1e-12
            kappa=np.where(s<=1,ra*rb*(1-s),-(1-ra)*(1-rb)*(s-1))
            var=np.sum(f*f*r*(1-r)); base=np.sum(f**3*r*(1-r)*(1-2*r)); delta=6*np.sum(f[a]*f[b]*f[c]*kappa)
            pred=np.array([0.,var,base+delta,kappa[0],0.,var,base,0.]); rows=[]
            for _ in range(B):
                y=rng.random((M,n)); x=np.mod(y[:,j]-y[:,i],1)
                z=(x>=1-r).astype(float)-r; w=z@f
                z0=(rng.random((M,len(edges)))>=1-r).astype(float)-r; w0=z0@f
                rows.append([w.mean(),(w*w).mean(),(w**3).mean(),np.prod(z[:,tri[0]],axis=1).mean(),w0.mean(),(w0*w0).mean(),(w0**3).mean(),np.prod(z0[:,tri[0]],axis=1).mean()])
            rows=np.array(rows); means=rows.mean(0); se=rows.std(0,ddof=1)/np.sqrt(B); zz=abs(means-pred)/np.maximum(se,1e-14);maxz=max(maxz,max(zz));ncases+=1
            print(n,name,T,'variance',round(var,8),'third_ind',round(base,8),'triangle_delta',round(delta,8),'third_measured',round(means[2],8),'third_control',round(means[6],8),'maxz',round(max(zz),4))
            assert max(zz)<7
print('cases',ncases,'samples per case/control',B*M,'max standardized deviation',maxz)
~~~

RESUME HERE / manager handoff: ACCEPT M129 and add exact triangle cumulant as a diagnostic of shared-phase event geometry even when pair statistics and conserved budgets agree. Do not confuse it with new frequencies. For the manager's independently assigned integrability-breaking mechanism, next audit whether triangle closure of event phases persists at fixed physical time after independently calibrated small mass mismatch or finite compliance, with uncertainty and controls; avoid another equal-mass contact-rate sweep. Manager owns BOARD; no edits made. No substantial fundamental discovery or broad decisive falsification, no notification. Historical evidence, native gates, protected workflows and schedules unchanged.