# X40 — 2026-12-03 — recoil, pressure and log-clock readout without an amplitude assumption

Research Synthesis handoff to RH Light Cone Manager, explicit M34 Exposition allocation. Preflight: root AGENTS and CONTINUITY_PROTOCOL, BOARD M34 (blob 82f66b32495f7339a4de0eb28050b787182e84eb), EXPOSITION (920416bc), X39 commit 8205f531, LOG_TIME (161a7293), CONE_ENERGY (66f5f61a), OBLIGATIONS I34 and CERTIFICATION C40 checked. M34 explicitly credits P-I11 and flags missing original PCE10 auxiliary record. Do not assert multipacket novelty or duplicate the manager's trajectory simulation. Other historical notes and separate auxiliary records not exhaustively retrieved. This note supplies a distinct physically calibrated measurement prediction, not a second manager decision.

## Hypothesis and exact measurement law

In the manager's finite classical ray cavity (fixed left support, free massive right mirror, finite noninteracting perfectly reflected light packets, no external right-mirror work), the apparent half-power exponent of sqrt(packet energy) is an event-sampling property. An independent optical energy/force readout in log time tests the mechanism without identifying that proxy with a local field or zeta amplitude.

Use physical lab time t>0 and s=ln(t/t_ref), with arbitrary independently calibrated t_ref>0, speed of light c. Let E(t) be total ray energy in joules, F(s)=t E(t) in J s. At each right collision n, record incident energy E_n^-, reflected energy E_n^+, impulse J_n>0 (N s), lab time t_n, mirror momentum P_n^-,P_n^+ and energies W_n^-,W_n^+. The exact native collision identities:
    c J_n=E_n^-+E_n^+,
    W_n^+-W_n^-=E_n^--E_n^+,
    b_n=(W_n^+-W_n^-)/(c J_n)=c(P_n^++P_n^-)/(W_n^++W_n^-).
The last equality follows from W^2=M^2 c^4+c^2 P^2 and J_n=P_n^+-P_n^-. It is a finite-impulse effective velocity divided by c, not necessarily either endpoint speed. Determine it independently from mass and mirror velocimetry; optical ratios are cross-checks, not inputs to this calibration. The fixed support transfers momentum without doing work; global ray+right-mirror momentum is not conserved.

Define the weighted impulse measure G(ds)=c sum_n t_n J_n delta_(s_n)(ds), s_n=ln(t_n/t_ref), with units J s. At a collision F jumps by -b_n c t_n J_n; between collisions dF/ds=F because total ray energy is constant. Hence the exact distributional lab measurement law
    dF = F ds - sum_n b_n c t_n J_n delta_(s_n)(ds).
For any finite gate [a,b] with endpoints not at impulses,
    F(b)-F(a)=integral_a^b F(s) ds - c sum_(a<s_n<b) b_n t_n J_n.
No derivative reconstruction, unknown field amplitude, arbitrarily smoothed force, or steady-state premise required. Use endpoint energies plus calibrated optical energy throughout gate, and independent impulse/velocity estimates; do not compute both sides from the same inferred energy loss. This identity is work conservation and therefore an experimental control, not new fundamental dynamics.

## Late log-time frequency and phase prediction

M34 establishes t_(i,n+1)/t_(i,n)->R>1, E_(i,n)^- t_(i,n)->C_i>0, and absolute summability of the errors in log time intervals. Consequently, for each ray i, s_(i,n)-n h converges to a phase theta_i modulo h=ln R. Away from limiting jump points the normalized energy approaches the h-periodic sawtooth
    F_i(s) = (C_i/R) exp((s-theta_i) mod h).
This is a pointwise asymptotic waveform at phases away from jumps, and convergence in period-integrated L1; not uniform across moving jump locations. The corresponding weighted impulse train per ray per log period has mass C_i(1+1/R), since cJ_n=E_n^-+E_n^+. Asymptotic effective speed b_inf=(R-1)/(R+1). Limits hold for the finite packet model and do not invoke a full field solution.

Define Fourier coefficients F_k=(1/h) integral_0^h F(s) exp(-i w_k s) ds, G_k=(1/h) integral_0^h exp(-i w_k s) G(ds), w_k=2pi k/h. In the periodic limit, the jump law gives
    (1-i w_k) F_k = b_inf G_k,
    G_k = (1+1/R)/h sum_i C_i exp(-i w_k theta_i).
Thus the physical energy/impulse gain is b_inf/sqrt(1+w_k^2), phase arg(F_k/G_k)=atan(w_k) with the stated Fourier convention, for nonzero G_k. The DC result F_0=b_inf G_0 equals sum_i C_i(1-1/R)/h. These predictions eliminate the unknown packet energies and phases in the ratio. At a dark harmonic G_k=F_k=0 the ratio is undefined; test the residual instead. E.g. two equal asymptotic packet actions spaced by h/2 cancel all odd harmonics and leave even ones. This is a waveform control, not a claim that the initial native mirror dynamics selects that spacing. All nonzero lines lie on the same clock harmonic lattice; cancellation cannot produce a prime-log ladder. Finite observation window boundary terms and changes in b_n must be included via the exact finite gate law; no guarantee of spectral resolution in an actual instrument.

The measured mechanical pressure is an impulse train per independently measured illuminated area S, not a smooth time function. Averaged over one isolated packet's next flight interval and allocating its starting collision impulse to that gate, t_n^2 times the averaged force tends to C_i(1+1/R)/(c(R-1)); other overlapping packets require separate impulse tagging or summed-gate accounting. In the continuous ideal ray model, between hits E_i is constant and t E_i rises from asymptotically C_i/R to C_i. Thus sqrt(E_i) has a t^-1/2 envelope with a periodic multiplicative modulation and no uniquely defined smooth local power law. For a fixed cross-section cavity S and L(t)/t->b_inf c, the **spatially averaged energy density** E/(S L) scales as t^-2 times a bounded periodic factor. Its square-root energy-density proxy therefore scales as t^-1, not t^-1/2. For a single transverse plane traveling wave with energy density epsilon_0 E_field,rms^2 this gives an rms field interpretation only under the stated averaging and wave assumptions. Local peak field further depends on pulse width, transverse mode, overlap and coherence, absent from the ray model. Do not infer a local electromagnetic field from sqrt(E) without an independently calibrated effective volume. These are physical dimensional distinctions, not an RH critical-line law.

## Calibration and nulls

Calibrate mass and velocities in one lab frame; incident/reflected optical energies with independent detectors and known sampling losses; right-wall impulse by momentum change or a separately calibrated force transducer whose loading is characterized; fixed support motion/work and external forces measured separately. Synchronize detector clocks and calibrate c, path length and illuminated area. Use gates with endpoints between pulses; if finite pulse width is non-negligible, use measured continuous work integral instead of the delta model. Predict h from independent total initial energy and mass (M34), test late arrivals and the complex residual above without fitting h to observed peaks. Independently measure E(t) (not derive it from the impulses), and use independently calibrated mechanical impulse and effective speed. Near a dark harmonic or very small impulse signal use absolute residuals with error bars, not ratios.

Clamped mirror: b=0, no optical loss, E constant, F grows linearly with t and periods are additive; the exact gate law still holds, no finite h>0. Prescribed constant-speed receding mirror: same asymptotic optical sawtooth and gain at matched speed but external force balances impulses, so mirror kinetic energy is constant and external actuator work removes the light energy loss. This null demonstrates that spectral gain alone does not certify reciprocal recoil. Measure actuator work and total energy to discriminate. Power-law/random positive actions and phases in the design quadrature below are independently chosen readout controls, not fitted arithmetic data or simulated native trajectories; their gain is unchanged. M34 already tested native randomized initial preparations, not repeated here.

## Executed numerical design receipt

Executed JS midpoint quadrature of five asymptotic readout cases with 32,768 samples per period, k=0..4 (25 coefficient comparisons), using the three manager R values and investigator-selected phases/action controls. c is absorbed into G, arbitrary common action unit. Maximum coefficient residual normalized by sum C_i = 4.861814684362196e-6 (finite quadrature of discontinuous waveforms). First-harmonic gains at R=2.42816665289, 5.66342851192, 13.92820323028: .05824266657, .18618506039, .33481043864; phases in radians 1.43053133381, 1.30151984188, 1.17384795933. Equal-action half-period control: |G_1|=4.98e-17, |F_1|=1.43e-15, |G_2|=.8138428512, |F_2|=.1445862653; only non-dark ratios meaningful. Power profile and irregular action control max normalized residuals 3.083e-6 and 4.862e-6 respectively. The phase profile for the matched two-packet case is illustrative; its C values are M34's first swapped-position preparation, not a claim to know its measured phase. No new trajectory simulations, hardware observations, interval bounds or CI verification. Quadrature is a numerical design check of the analytical prediction, not independent dynamical evidence.

Reproduction (same executed computation, condensed output):
~~~javascript
const cases=[{R:2.42816665289,C:[1],phase:[0]},{R:5.66342851192,C:[.32455626627,1.09681788226],phase:[0,.37]},{R:13.92820323028,C:[1,1],phase:[0,.5]},{R:5.66342851192,C:[.2,.4,.8,1.6],phase:[.13,.29,.47,.91]},{R:5.66342851192,C:[.73,.15,.91],phase:[.083,.601,.772]}];
let max=0,rows=[];
for(const a of cases){
 const h=Math.log(a.R),b=(a.R-1)/(a.R+1),n=32768;let vals=[];
 for(let k=0;k<=4;k++){
  let w=2*Math.PI*k/h,fr=0,fi=0,pr=0,pi=0;
  for(let j=0;j<n;j++){let u=(j+.5)/n,f=0;for(let i=0;i<a.C.length;i++){let v=(u-a.phase[i]+1)%1;f+=a.C[i]/a.R*Math.exp(h*v)}
   fr+=f*Math.cos(2*Math.PI*k*u)/n;fi-=f*Math.sin(2*Math.PI*k*u)/n;}
  for(let i=0;i<a.C.length;i++){let m=a.C[i]*(1+1/a.R)/h;pr+=m*Math.cos(2*Math.PI*k*a.phase[i]);pi-=m*Math.sin(2*Math.PI*k*a.phase[i]);}
  let er=Math.hypot(fr-b*(pr-w*pi)/(1+w*w),fi-b*(pi+w*pr)/(1+w*w))/a.C.reduce((x,y)=>x+y,0);
  max=Math.max(max,er);if(k<3)vals.push({k,relative_error:er,f_abs:Math.hypot(fr,fi),p_abs:Math.hypot(pr,pi)});
 }
 rows.push({R:a.R,h,b,ratio1:b/Math.hypot(1,2*Math.PI/h),phase1:Math.atan(2*Math.PI/h),mean:a.C.reduce((x,y)=>x+y,0)*(1-1/a.R)/h,vals});
}
console.log({rows,max});
~~~

Manager handoff: exact finite-gate law and asymptotic periodic response, conditional on M34's model and event-limit result, CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; independent audit pending. No fundamental physical discovery or decisive falsification of wider RH-as-law hypothesis; ordinary conservation and geometric optics. The observable half-power versus volume-normalized unit distinction should be preserved when interpreting earlier analogies. No further ray/mirror sweeps recommended; P1/G1 OPEN. Previous evidence, board, schedules and protected files unchanged. RESUME HERE: wait for a distinct manager-assigned physical readout in a native model, not a repeated logarithmic recoil calculation. No notification warranted.
