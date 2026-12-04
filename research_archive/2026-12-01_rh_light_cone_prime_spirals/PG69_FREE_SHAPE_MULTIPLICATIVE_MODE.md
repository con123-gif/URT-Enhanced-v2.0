# P-G69 — free rectangular shape gives a native product observable, not a prime spectrum
2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact reduced-model identities; P1/G1 open. Separate prime-geometry lane. Preflight AGENTS.md, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, manager M69 BOARD 6f69335a, PRIME_GEOMETRY.md and prior P-G68 commit e941e75734a8b901ead9b4cbfbf5f84f90a866a5 inspected (commit file list); user-supplied recovered excerpts, not full historical transcripts. Board includes previous fixed-area thermal/frozen mode stiffness comparison; this is distinct, exact nonadiabatic single complex traveling mode with finite mechanical inertia, no occupation approximation. P-G65–67 winding arithmetic is distinct. Background geometry-dependent optical-mode forces standard, e.g. Phys Rev A 103 033516 (2021), https://doi.org/10.1103/PhysRevA.103.033516 . No literature-novelty claim. No changes to manager board, old archive, physical gates or schedules.

Model: material-coordinate scalar complex field on a periodic rectangle with length Lx=L exp(q), Ly=L exp(-q), physical area L². Global mechanical stretch q is a single idealized actuator coordinate, inertia I>0; constitutive restoring energy κ q²/2. At fixed material coordinate, the stipulated reciprocal action has wave kinetic term |∂t ψ|²/2 and positive spatial derivative energy with metric factors exp(∓2q). Time unit L/(2πc), field amplitude normalized to make modal kinetic energy |dot z|²/2 and all energies in one common unit; I is corresponding dimensionless inertia, κ dimensionless energy. Homogeneity makes each Fourier mode exp(2πi(mu+nv)) an invariant subspace even for time-dependent q. Complex field required for single traveling mode and conserved angular phase charge J=Im(conj(z) dot z). For p=2 native membrane dispersion W(q)=m² exp(-2q)+n² exp(2q). p=4 is a separable anisotropic bending-energy control (positive second spatial derivative squares, no mixed bending term; not a relativistic wave; requires its own constitutive frequency scale). More generally W=m^p exp(-pq)+n^p exp(pq), m,n positive. No primes or zeta amplitudes in equations. q is a global mechanical idealization; finite-speed elasticity/convective terms in a literal deforming medium are not derived.

Write z=r exp(iθ), r>0, fixed J>0. Exact reduced conserved Hamiltonian:
H=(I qdot²+rdot²+J²/r²+W(q)r²+κ q²)/2.
Equations I qddot=-r² W'(q)/2-κq, rddot=J²/r³-W(q)r, θdot=J/r². These follow by varying the original stipulated action, not by assuming conserved adiabatic action. Eliminating r in static energy at fixed J yields r²=J/sqrt(W), E(q)=J sqrt(W)+κ q²/2; equality of centrifugal and field energy gives this minimum by AM-GM. For m,n>0, W=2(mn)^(p/2) cosh(p(q-q0)), q0=log(m/n)/2. sqrt(W) is strictly convex, diverges at both ends. Thus κ>=0 yields a unique stable minimum of reduced energy, at κ=0 exactly q0. Exact native temporal frequency Ω=θdot=sqrt(2)(mn)^(p/4). In physical p=2 units, Ω_phys²=8π² c² mn/L²; the product is measured from temporal frequency only after independent calibration of L,c. Shape q0 separately measures ratio; q0 is a logarithm of ratio, not native laboratory time. One can recover m,n by combining the two observables. For p=4 the exponent becomes 1, showing sqrt-product is ordinary constitutive dispersion, not universal critical-line behavior.

At κ=0, replacing m,n by any positive pair of same product and shifting q by q0 gives identical entire reduced Hamiltonian, including finite inertia, and hence identical relative time traces for matched shifted initial conditions and J. This is stronger than matching equilibrium frequency: factor multiplicity cannot be inferred from a single shifted local trajectory. Absolute equilibrium shape distinguishes the prepared pairs, but no dynamics selects a factor or changes Fourier indices in this homogeneous field. Linearized radial and stretch frequencies at the minimum are 2Ω and sqrt(J p² Ω/(2I)), respectively, because W'=0 and W''=p²W there. For κ>0, unique equilibrium between q0 and 0; derivative at κ=0 is dq/dκ=-2q0/(J p² Ω). Energy slope dE_min/dκ=q0²/2 by the envelope theorem; identical products split in energy according to absolute factor-ratio logarithm. This is a controlled, independently measurable splitting, not spontaneous prime selection. For any finite set of populated modes with fixed positive charges, reduced E(q)=Σ J_j sqrt(W_j(q))+κq²/2 is strictly convex (positive second derivative), hence unique compromise q. At κ=0 lower bound Σ J_j sqrt2 (m_j n_j)^(p/4) attained iff all m_j/n_j coincide. Otherwise geometry cannot separately optimize all factor pairs. No attracting relaxation in isolated Hamiltonian; small releases oscillate.

Executed finite certificate in local JS runtime: 12 prepared pairs (including four deterministic randomized pairs), p=2 and p=4, κ=0 and 1, two RK4 resolutions each, total 96 trajectories. I=2.3,J=.8, q perturbation .005 and radial equilibrium, no initial velocities. Integration spans eight stretch periods estimated using the unstrained frequency formula evaluated at the equilibrium, 321 samples. Maximum normalized energy error 3.251066083009846e-12; max absolute fine/coarse trace difference 3.6568643113632504e-9; same-product shifted trace difference 1.2323475573339238e-14; product equilibrium relative discrepancy 2.220446049250313e-16; max absolute normalized harmonic stretch discrepancy 0.0007299104630139499. All stated assertions passed. Initial JS submission failed to parse unary minus before exponentiation; corrected and rerun. No long-time nonlinear stability proof, no full deformable-field/elastic simulation, no laboratory validation, no CI or independent replay. Random controls are prepared mode pairs, not a statistical model of spontaneous selection.

Numerical rows (dimensionless):
```json
[
 {
  "p": 2,
  "m": 1,
  "n": 12,
  "k": 0,
  "q": -1.242453324894,
  "w": 4.898979485566356,
  "energy": 2.220446049250313e-16,
  "referr": 6.400213692359102e-11,
  "harm": 0.0001776518742494407
 },
 {
  "p": 2,
  "m": 1,
  "n": 12,
  "k": 1,
  "q": -1.1010738087937804,
  "w": 4.996582985773007,
  "energy": 3.219646771412954e-14,
  "referr": 3.6568643113632504e-9,
  "harm": 0
 },
 {
  "p": 2,
  "m": 2,
  "n": 6,
  "k": 0,
  "q": -0.5493061443340548,
  "w": 4.898979485566356,
  "energy": 2.220446049250313e-16,
  "referr": 6.400485697000136e-11,
  "harm": 0.00017765187285055968
 },
 {
  "p": 2,
  "m": 2,
  "n": 6,
  "k": 1,
  "q": -0.4870852715954127,
  "w": 4.917933398127935,
  "energy": 7.438494264988549e-15,
  "referr": 1.617568023970506e-9,
  "harm": 0
 },
 {
  "p": 2,
  "m": 3,
  "n": 4,
  "k": 0,
  "q": -0.14384103622589045,
  "w": 4.898979485566356,
  "energy": 2.220446049250313e-16,
  "referr": 6.400568963726982e-11,
  "harm": 0.00017765187284500856
 },
 {
  "p": 2,
  "m": 3,
  "n": 4,
  "k": 1,
  "q": -0.12756514579598321,
  "w": 4.9002771905349025,
  "energy": 8.881784197001252e-16,
  "referr": 4.639676420836736e-10,
  "harm": 0
 },
 {
  "p": 2,
  "m": 1,
  "n": 13,
  "k": 0,
  "q": -1.2824746787307681,
  "w": 5.0990195135927845,
  "energy": 2.220446049250313e-16,
  "referr": 5.5443594160209386e-11,
  "harm": 0.00017610784410481168
 },
 {
  "p": 2,
  "m": 1,
  "n": 13,
  "k": 1,
  "q": -1.1416435610859983,
  "w": 5.199824358202117,
  "energy": 2.6756374893466273e-14,
  "referr": 3.151172212056963e-9,
  "harm": 0
 },
 {
  "p": 2,
  "m": 1,
  "n": 16,
  "k": 0,
  "q": -1.3862943611198904,
  "w": 5.656854249492381,
  "energy": 4.440892098500626e-16,
  "referr": 6.754186099300341e-11,
  "harm": 0.00017380477872374096
 },
 {
  "p": 2,
  "m": 1,
  "n": 16,
  "k": 1,
  "q": -1.247595486824098,
  "w": 5.765336713734863,
  "energy": 2.653433028854124e-14,
  "referr": 2.960676648289251e-9,
  "harm": 0
 },
 {
  "p": 2,
  "m": 2,
  "n": 8,
  "k": 0,
  "q": -0.6931471805599452,
  "w": 5.656854249492381,
  "energy": 4.440892098500626e-16,
  "referr": 6.754047321422263e-11,
  "harm": 0.00017380477923444355
 },
 {
  "p": 2,
  "m": 2,
  "n": 8,
  "k": 1,
  "q": -0.6240859651449384,
  "w": 5.683813023548084,
  "energy": 1.0325074129013956e-14,
  "referr": 1.915192837653734e-9,
  "harm": 0
 },
 {
  "p": 2,
  "m": 4,
  "n": 4,
  "k": 0,
  "q": 0,
  "w": 5.656854249492381,
  "energy": 2.220446049250313e-16,
  "referr": 6.753680947824137e-11,
  "harm": 0.00017380477951284227
 },
 {
  "p": 2,
  "m": 4,
  "n": 4,
  "k": 1,
  "q": 0,
  "w": 5.656854249492381,
  "energy": 4.440892098500626e-16,
  "referr": 6.810185748662434e-11,
  "harm": 0
 },
 {
  "p": 2,
  "m": 1,
  "n": 17,
  "k": 0,
  "q": -1.416606672028108,
  "w": 5.830951894845301,
  "energy": 2.220446049250313e-16,
  "referr": 5.810901759772946e-11,
  "harm": 0.00017254850481572854
 },
 {
  "p": 2,
  "m": 1,
  "n": 17,
  "k": 1,
  "q": -1.2787033693630172,
  "w": 5.941497810080637,
  "energy": 2.864375403532904e-14,
  "referr": 3.191513109346289e-9,
  "harm": 0
 },
 {
  "p": 2,
  "m": 1,
  "n": 1,
  "k": 0,
  "q": 0,
  "w": 1.4142135623730951,
  "energy": 9.992007221626409e-16,
  "referr": 1.763440061631886e-10,
  "harm": 0.0003031561590874704
 },
 {
  "p": 2,
  "m": 1,
  "n": 1,
  "k": 1,
  "q": 0,
  "w": 1.4142135623730951,
  "energy": 3.885780586188048e-15,
  "referr": 4.370471000755176e-10,
  "harm": 0
 },
 {
  "p": 2,
  "m": 6,
  "n": 4,
  "k": 0,
  "q": 0.2027325540540822,
  "w": 6.928203230275509,
  "energy": 2.220446049250313e-16,
  "referr": 6.480127545671621e-11,
  "harm": 0.000169022431914512
 },
 {
  "p": 2,
  "m": 6,
  "n": 4,
  "k": 1,
  "q": 0.18595573213352973,
  "w": 6.930153163063463,
  "energy": 4.440892098500626e-16,
  "referr": 3.596747899514696e-10,
  "harm": 0
 },
 {
  "p": 2,
  "m": 4,
  "n": 3,
  "k": 0,
  "q": 0.1438410362258904,
  "w": 4.898979485566356,
  "energy": 2.220446049250313e-16,
  "referr": 6.400330265776688e-11,
  "harm": 0.00017765187284500856
 },
 {
  "p": 2,
  "m": 4,
  "n": 3,
  "k": 1,
  "q": 0.12756514579598321,
  "w": 4.9002771905349025,
  "energy": 5.551115123125783e-16,
  "referr": 3.349848176625869e-10,
  "harm": 0
 },
 {
  "p": 2,
  "m": 6,
  "n": 2,
  "k": 0,
  "q": 0.5493061443340548,
  "w": 4.898979485566356,
  "energy": 2.220446049250313e-16,
  "referr": 6.400380225812796e-11,
  "harm": 0.00017765187285055968
 },
 {
  "p": 2,
  "m": 6,
  "n": 2,
  "k": 1,
  "q": 0.4870852715954127,
  "w": 4.917933398127935,
  "energy": 6.106226635438361e-15,
  "referr": 1.4873680065363715e-9,
  "harm": 0
 },
 {
  "p": 4,
  "m": 1,
  "n": 12,
  "k": 0,
  "q": -1.242453324894,
  "w": 16.97056274847714,
  "energy": 5.551115123125783e-16,
  "referr": 1.267116689351866e-10,
  "harm": 0.0007299104608157084
 },
 {
  "p": 4,
  "m": 1,
  "n": 12,
  "k": 1,
  "q": -1.2311163485825318,
  "w": 16.979286705628184,
  "energy": 4.6629367034256575e-15,
  "referr": 6.674785169025199e-10,
  "harm": 0
 },
 {
  "p": 4,
  "m": 2,
  "n": 6,
  "k": 0,
  "q": -0.5493061443340548,
  "w": 16.97056274847714,
  "energy": 5.551115123125783e-16,
  "referr": 1.2671225180227452e-10,
  "harm": 0.0007299104627919053
 },
 {
  "p": 4,
  "m": 2,
  "n": 6,
  "k": 1,
  "q": -0.5442945911718884,
  "w": 16.972267627816183,
  "energy": 1.6653345369377348e-15,
  "referr": 3.6761674260255006e-10,
  "harm": 0
 },
 {
  "p": 4,
  "m": 3,
  "n": 4,
  "k": 0,
  "q": -0.14384103622589045,
  "w": 16.97056274847714,
  "energy": 5.551115123125783e-16,
  "referr": 1.2671211302439644e-10,
  "harm": 0.0007299104622256916
 },
 {
  "p": 4,
  "m": 3,
  "n": 4,
  "k": 1,
  "q": -0.14252875393644637,
  "w": 16.97067964733605,
  "energy": 6.661338147750939e-16,
  "referr": 1.8996215711553077e-10,
  "harm": 0
 },
 {
  "p": 4,
  "m": 1,
  "n": 13,
  "k": 0,
  "q": -1.2824746787307681,
  "w": 18.384776310850235,
  "energy": 9.992007221626409e-16,
  "referr": 1.1524273202390134e-10,
  "harm": 0.0007153864748036145
 },
 {
  "p": 4,
  "m": 1,
  "n": 13,
  "k": 1,
  "q": -1.2716652662479864,
  "w": 18.393368200882673,
  "energy": 3.9968028886505635e-15,
  "referr": 5.928435797830645e-10,
  "harm": 0
 },
 {
  "p": 4,
  "m": 1,
  "n": 16,
  "k": 0,
  "q": -1.3862943611198904,
  "w": 22.627416997969522,
  "energy": 7.771561172376096e-16,
  "referr": 1.349552969376333e-10,
  "harm": 0.0006950236249848476
 },
 {
  "p": 4,
  "m": 1,
  "n": 16,
  "k": 1,
  "q": -1.3767860404852508,
  "w": 22.6355993176622,
  "energy": 4.6629367034256575e-15,
  "referr": 6.257800666542579e-10,
  "harm": 0
 },
 {
  "p": 4,
  "m": 2,
  "n": 8,
  "k": 0,
  "q": -0.6931471805599452,
  "w": 22.627416997969522,
  "energy": 5.551115123125783e-16,
  "referr": 1.3495485284842346e-10,
  "harm": 0.0006950236230530596
 },
 {
  "p": 4,
  "m": 2,
  "n": 8,
  "k": 1,
  "q": -0.688393446781707,
  "w": 22.62946230326404,
  "energy": 1.5543122344752192e-15,
  "referr": 3.8196379392729796e-10,
  "harm": 0
 },
 {
  "p": 4,
  "m": 4,
  "n": 4,
  "k": 0,
  "q": 0,
  "w": 22.627416997969522,
  "energy": 5.551115123125783e-16,
  "referr": 1.3495551898223823e-10,
  "harm": 0.0006950236240513543
 },
 {
  "p": 4,
  "m": 4,
  "n": 4,
  "k": 1,
  "q": 0,
  "w": 22.627416997969522,
  "energy": 5.551115123125783e-16,
  "referr": 1.3502887696859034e-10,
  "harm": 0
 },
 {
  "p": 4,
  "m": 1,
  "n": 17,
  "k": 0,
  "q": -1.416606672028108,
  "w": 24.041630560342615,
  "energy": 5.551115123125783e-16,
  "referr": 1.2359346879264876e-10,
  "harm": 0.0006876341032738711
 },
 {
  "p": 4,
  "m": 1,
  "n": 17,
  "k": 1,
  "q": -1.4074583782722017,
  "w": 24.049678410693822,
  "energy": 3.9968028886505635e-15,
  "referr": 5.633119803949427e-10,
  "harm": 0
 },
 {
  "p": 4,
  "m": 1,
  "n": 1,
  "k": 0,
  "q": 0,
  "w": 1.4142135623730951,
  "energy": 6.694644838489694e-14,
  "referr": 1.85357076459532e-9,
  "harm": 0.0006287590282442802
 },
 {
  "p": 4,
  "m": 1,
  "n": 1,
  "k": 1,
  "q": 0,
  "w": 1.4142135623730951,
  "energy": 1.0180745135812685e-13,
  "referr": 2.42886661139057e-9,
  "harm": 0
 },
 {
  "p": 4,
  "m": 6,
  "n": 4,
  "k": 0,
  "q": 0.2027325540540822,
  "w": 33.94112549695428,
  "energy": 5.551115123125783e-16,
  "referr": 1.296127927208346e-10,
  "harm": 0.0006633030481978277
 },
 {
  "p": 4,
  "m": 6,
  "n": 4,
  "k": 1,
  "q": 0.20180353833382159,
  "w": 33.94124267118389,
  "energy": 4.440892098500626e-16,
  "referr": 8.256384464999655e-11,
  "harm": 0
 },
 {
  "p": 4,
  "m": 4,
  "n": 3,
  "k": 0,
  "q": 0.1438410362258904,
  "w": 16.97056274847714,
  "energy": 5.551115123125783e-16,
  "referr": 1.267111415792499e-10,
  "harm": 0.0007299104621757316
 },
 {
  "p": 4,
  "m": 4,
  "n": 3,
  "k": 1,
  "q": 0.14252875393644637,
  "w": 16.97067964733605,
  "energy": 4.440892098500626e-16,
  "referr": 6.362743665278003e-11,
  "harm": 0
 },
 {
  "p": 4,
  "m": 6,
  "n": 2,
  "k": 0,
  "q": 0.5493061443340548,
  "w": 16.97056274847714,
  "energy": 5.551115123125783e-16,
  "referr": 1.2671277915821122e-10,
  "harm": 0.0007299104630139499
 },
 {
  "p": 4,
  "m": 6,
  "n": 2,
  "k": 1,
  "q": 0.5442945911718884,
  "w": 16.972267627816183,
  "energy": 3.3306690738754696e-16,
  "referr": 1.1439688085701505e-10,
  "harm": 0
 }
]
```
Reproduction, executed as written:
```javascript
function certificate(){
const rows=[],rng=(()=>{let s=691204;return()=>((s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296)})();
const W=(m,n,p,q)=>[m**p*Math.exp(-p*q)+n**p*Math.exp(p*q),p*(-(m**p)*Math.exp(-p*q)+n**p*Math.exp(p*q))];
function eq(m,n,p,J,k){
 let q0=.5*Math.log(m/n),lo=Math.min(0,q0),hi=Math.max(0,q0);
 for(let j=0;j<70;j++){let q=(lo+hi)/2,[w,d]=W(m,n,p,q);if(k*q+J*d/(2*Math.sqrt(w))>0)hi=q;else lo=q}
 let q=(lo+hi)/2,[w,d]=W(m,n,p,q);return [q,Math.sqrt(w),Math.sqrt(J/Math.sqrt(w))];
}
function sim(m,n,p,J,I,k,ref){
 let [q,w,r]=eq(m,n,p,J,k),a=.005,y=[q+a,0,r,0],t=0,maxerr=0,maxharm=0,trace=[];
 function f(z){let [q,v,r,u]=z,[w,d]=W(m,n,p,q);return [v,-(.5*r*r*d+k*q)/I,u,J*J/r**3-w*r]}
 function H(z){let [q,v,r,u]=z;return .5*(I*v*v+u*u+J*J/(r*r)+W(m,n,p,q)[0]*r*r+k*q*q)}
 let E=H(y),om=Math.sqrt(J*p*p*w/(2*I)),T=8*2*Math.PI/om,ns=320,steps=Math.ceil(T/ns*Math.max(om,2*w)*20)*ref,h=T/(ns*steps);
 for(let i=0;i<=ns;i++){maxerr=Math.max(maxerr,Math.abs(H(y)/E-1));trace.push([y[0]-q,y[2]]);if(k===0)maxharm=Math.max(maxharm,Math.abs((y[0]-q)/a-Math.cos(om*t)));
 if(i===ns)break;
 for(let j=0;j<steps;j++){let A=f(y),B=f(y.map((x,l)=>x+h*A[l]/2)),C=f(y.map((x,l)=>x+h*B[l]/2)),D=f(y.map((x,l)=>x+h*C[l]));y=y.map((x,l)=>x+h*(A[l]+2*B[l]+2*C[l]+D[l])/6);t+=h}
 }
 if(maxerr>1e-7)throw Error("energy "+maxerr);
 return {q,w,maxerr,maxharm,trace};
}
let maxenergy=0,maxref=0,maxdeg=0,maxharm=0,maxproduct=0,groups={};
let pairs=[[1,12],[2,6],[3,4],[1,13],[1,16],[2,8],[4,4],[1,17]];
for(let j=0;j<4;j++)pairs.push([1+Math.floor(6*rng()),1+Math.floor(6*rng())]);
for(let p of [2,4])for(let [m,n] of pairs)for(let k of [0,1]){
 const J=.8,I=2.3,A=sim(m,n,p,J,I,k,1),B=sim(m,n,p,J,I,k,2);
 let referr=Math.max(...A.trace.map((x,j)=>Math.max(Math.abs(x[0]-B.trace[j][0]),Math.abs(x[1]-B.trace[j][1]))));
 maxenergy=Math.max(maxenergy,A.maxerr,B.maxerr);maxref=Math.max(maxref,referr);
 if(k===0){maxharm=Math.max(maxharm,B.maxharm);maxproduct=Math.max(maxproduct,Math.abs(B.w/(Math.SQRT2*(m*n)**(p/4))-1));let key=p+":"+m*n;if(groups[key])maxdeg=Math.max(maxdeg,...B.trace.map((x,j)=>Math.max(Math.abs(x[0]-groups[key][j][0]),Math.abs(x[1]-groups[key][j][1]))));else groups[key]=B.trace}
 rows.push({p,m,n,k,q:B.q,w:B.w,energy:B.maxerr,referr,harm:B.maxharm});
}
if(maxref>1e-5||maxdeg>1e-9||maxproduct>1e-12||maxharm>.02)throw Error(JSON.stringify({maxref,maxdeg,maxproduct,maxharm}));
return {rows,maxenergy,maxref,maxdeg,maxharm,maxproduct,trajectories:rows.length*2};
}
console.log(JSON.stringify(certificate()));
```

Physical discriminator: independently measure area, wave speed, actuator inertia and elastic stiffness in a compliant periodic wave apparatus; prepare single traveling modes (1,12),(2,6),(3,4) and prime-product (1,13), then measure equilibrium shape, temporal phase rate and free stretch ringdown after small release. At zero calibrated shear stiffness, same products have identical phase rates and shifted dynamics but distinct absolute shape. Add controlled positive stiffness: slopes above split degeneracy. In a real apparatus nonuniform deformation, material convection, mode scattering and elastic wave propagation can change result, so verify mode preservation and actuator energy first. This is a candidate bridge between multiplication and measured physics, but only multiplication of prepared labels; not an emergent logarithmic spectrum, arithmetic cone, zeta modes or fundamental RH law. No routine user notification. Manager handoff: audit exact reduction and ask whether local translation-breaking interactions can select mode occupations without imposing factor pairs, using conservation and generic controls rather than more static arithmetic counting.
