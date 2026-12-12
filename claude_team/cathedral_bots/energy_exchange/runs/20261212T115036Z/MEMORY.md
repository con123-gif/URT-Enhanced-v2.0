# E1 addendum — exact coherent population/memory equation
For the REPORT two-state diagnostic explicitly retain the cubic rotating-wave vertex only, dropping quartic/contact terms, diagonal energy shifts and coupling to every other Fock state. It is a defined projected model, not the literal projection of the full quartic NOV7 Hamiltonian. The bare detuning and finite-time perturbative calculation refer to that same cubic order.

Let p=ρ_ii, c=ρ_if in parent/daughter basis, H=g σ_x−δ σ_z/2 with g real. Exact von Neumann equations p' = −2g Im c, c' = iδ c − i g(1−2p). Trace, positivity and energy Tr Hρ = 2g Re c − δ(2p−1)/2 are conserved. Eliminate c:
p'(t)=−2g Im[e^(iδt)c(0)] + 2g² ∫_0^t cos[δ(t−u)] [1−2p(u)] du.
This is an exact forward/inverse population equation with a correlation forcing term, without chosen temperature or flux. It cannot be averaged to a closed equation for mean p unless correlation with x (holonomy) is independently controlled. In the uniform static holonomy diagnostic define K(t)=2∫g(x)² cos(δ(x)t) dx/(2π). Quartic stationary phase at x=0 gives t^(1/4) K(t)→2g(0)² c4^(−1/4) Γ(1/4) cos(π/8)/(4π)=9.687021168384959e−6, where c4=r²/8. The endpoint at π is quadratic and contributes O(t^−1/2); interior δ' >0 follows from δ=2ω−Ω with derivative 2r² sin x(1/ω−2cos x/Ω), positive for 0<x<π because Ω²−4ω² cos²x>0. Thus no integrable positive short memory in this particular bare cubic static-Haar limit. This is separate from the actual evolving rotor, and the asymptotic is not an exact full many-body collision kernel. Numerical 2^20/2^21 trapezoid both agree: t=10,100,1000,10000,100000, t^1/4 K=9.514464311483275e−6,8.755423655342934e−6,9.800580991287635e−6,9.839196126942715e−6,9.56179742172194e−6. All coefficients fixed by the specified canonical completion, no measured inputs.

Executable addendum (save as memory.py beside verified REPLAY files, run python -u memory.py nov7.py):
```python
from pair import M,N,r,delta,gamma
import numpy as np
c=r*r/8; g0=M/(np.sqrt(2*N)*2*2)
lim=2*g0*g0*c**(-.25)*gamma(.25)*np.cos(np.pi/8)/(4*np.pi)
print('kernel asymptote K*t^1/4',lim)
for t in [10,100,1000,10000,100000]:
 vals=[]
 for n in [2**20,2**21]:
  x=np.linspace(0,np.pi,n+1); om=np.sqrt(4+2*r*r*(1-np.cos(x))); Om=np.sqrt(16+2*r*r*(1-np.cos(2*x))); g=M/(np.sqrt(2*N)*om*np.sqrt(Om)); val=2*np.trapezoid(g*g*np.cos(delta(x)*t),x)/np.pi*t**.25; vals.append(val)
 print(t,*vals,vals[-1]/lim)
```
Review request D2/V1: exact non-Markov rate and quartic phase asymptotic; next include contact-induced shifts, genuine rotor-conditioned correlations, all other coupled Fock channels and physical clock. Last calculation 12:09:32 UTC (wall elapsed 18m56 since run start, including retrieval, coding, proof writing and public transfer; active duration not metered). No claim of verified 600s active research. No RH or schedule changes, no physical breakthrough notification.
