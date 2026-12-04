# X61 — shotwise energy-matched classical work discriminator (2026-12-04)

Research Synthesis/Exposition lane; status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact finite scope. P1/G1 OPEN. Read root AGENTS, continuity, Cathedral protocol (separate project), M58 BOARD blob 43b1464a7e7bfebd086864f04786c4e07c3abc12, X60 commit 88ea3527702633f671cec8985adc16f2f8f32f5b, C64 CERTIFICATION 60b9c88b and I57 OBLIGATIONS cbfbea49. Main exposition early section read; auxiliary historical archive not exhaustively searched. Manager asks to specify shotwise vs mean energy, phase calibration and reciprocal work without repeating dynamical sweeps. This note adds a stricter experimental preparation control; not a competing manager or independent audit of M58 integrator.

Physical hypothesis: M58's differing classical mechanical work persists when the two ensembles match total initial energy on EVERY shot rather than only in expectation. Choose a reciprocal bipartite ring of n=4m sites, with independent positive mechanical masses M_j, stiffnesses k_j, q_j=p_j=0, equal static hopping within each adjacent edge pair J_(2l)(0)=J_(2l+1)(0)>0. Their displacement slopes D_j need not match. Real bounded smooth hopping laws can realize these values, e.g. J_j(q)=J_j(0)exp(a_j tanh q), a_j=D_j/J_j(0), or J_j(0)(1+b_j tanh q)^2 for 0<b_j<1, b_j=D_j/(2J_j(0)). Positive common carrier larger than max possible row sum; subtract carrier for wave dynamics. No RH, golden constants or arithmetic spectrum encoded. Classical Hamiltonian as M58, kinetic energy p_j²/(2M_j).

Independently sample signs r_l=±1 and set edge products e_(2l)=r_l, e_(2l+1)=-r_l. Their product is (-1)^(n/2)=1, so a site sign sequence s_0=1, s_(j+1)=e_j s_j closes consistently. Prepare psi_j=s_j/sqrt(n) on even sites and exp(i theta)s_j/sqrt(n) on odd sites. Each shot has identical site intensity and total wave norm. Its hopping energy is (2 cos theta/n) sum J_j(0)e_j=0 exactly, hence carrier-only initial total energy for every theta and every shot. Unlike M58's unconditioned signs, the density matrix is not generally I/n. But it is exactly the same for all theta: simultaneous sign reversal of all r_l maps s_j to (-1)^j s_j, making all cross-sublattice expectations zero, while same-sublattice entries do not depend on theta. Thus the entire initial first-order coherence, site intensities, total initial energy and geometry are matched. This is a classical nonlinear evolution ensemble, not a quantum density-matrix experiment.

Initial force F_j=-2 D_j cos(theta)e_j/n. Mean zero, covariance diagonal 4 D_j² cos²(theta)/n², within each pair off-diagonal -4 D_i D_j cos²(theta)/n², otherwise zero by independent signs. Dark theta=pi/2 is M57 C-real invariant, with all mechanics stationary forever in the ideal real inter-sublattice model; bright theta=0 yields nonzero early work whenever D_j nonzero. Smooth Hamiltonian evolution implies p_j=F_j tau+O(tau²), q_j=F_j tau²/(2M_j)+O(tau³); mechanical energy divided by tau² tends to A(theta)=2 cos²(theta)/n² sum D_j²/M_j on EVERY shot, independent of r. Energy transfer equals wave energy decrease exactly in the model. Intermediate theta=pi/3 gives A(0)/4. This is a short-time prediction, not a simulated finite-time work claim. With M58 units tau=g t_lab, energy E_unit, physical work coefficient E_unit g² A(theta).

Calibration tolerance: static pair mismatch delta_l=J_(2l)(0)-J_(2l+1)(0) makes shotwise bright-dark initial energy discrepancy bounded by (2/n) sum |delta_l|, or multiplied by |cos theta| for intermediate comparison. It does not alter the phase reversal argument for initial density; it does not guarantee the same later dynamics. Measure carrier-demodulated amplitudes, full first-order coherence, independently calibrated slopes/masses and initial total energy per shot. Use paired sign preparation, theta=0,pi/3,pi/2, wave-off and unconditioned sign controls; measure early mechanical kinetic plus elastic energy and independent wave-energy decrease, and pair anticorrelation of accelerations after mass scaling. Distinguish this from energy injection during preparation (excluded only after release), onsite dispersive forces, phase errors, losses and detector noise. This is a preparation protocol requiring engineered pair equality, not a spontaneous physical law.

Executed deterministic JS finite enumeration below across 12 configurations, n=4,8,12,16 and uniform, generic power and seeded random static pair values/slopes/masses. The control enumerates unconditioned site signs and checks its nonzero shot-energy RMS, not a dynamical simulation. Pair mismatch test uses chosen small independent errors. Exact prediction compared against direct initial forces and shotwise energy from site sign preparations; no repeated manager time sweeps. All programmed assertions passed. No numerical dynamics, CI replay, interval certification, laboratory data or independent review. Investigator-selected parameters and phase preparations; no arithmetic structure emerges. This is a stronger scoped physical measurement discriminator, not a fundamental discovery or decisive broad falsification. No user notification.

Executable code (node x61.js):
~~~javascript
function experiment(){
 let seed=611204;const rng=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
 const assert=(b,m)=>{if(!b)throw Error(m)};
 let rows=[],maxEnergyMismatch=0,maxRhoMismatch=0,maxCovError=0,maxWorkError=0,maxCalibrationViolation=0,preparations=0;
 for(const n of [4,8,12,16])for(const kind of ["uniform","power","random"]){
  const J=Array.from({length:n/2},(_,j)=>kind==="uniform"?1:kind==="power"?(.8+j/(n/2))**.6:.7+.6*rng()).flatMap(x=>[x,x]);
  const D=J.map((x,j)=>x*(kind==="uniform"?.45:kind==="power"?.6*(1+j/n)**.4:.2+.5*rng()));
  const mass=J.map((_,j)=>kind==="uniform"?1:kind==="power"?(1+j/n)**.7:.8+.5*rng());
  const err=J.map(()=>.003*(2*rng()-1)),cap=2/n*Array.from({length:n/2},(_,j)=>Math.abs(err[2*j]-err[2*j+1])).reduce((a,b)=>a+b,0);
  let P=2**(n/2),rho0=new Float64Array(n*n),rho1=new Float64Array(n*n),imag=new Float64Array(n*n),cov=new Float64Array(n*n),forceMean=new Float64Array(n),work=0,energyControl=0,maxShotError=0,calibration=0;
  for(let mask=0;mask<P;mask++){
   let e=Array.from({length:n/2},(_,j)=>(mask>>j)&1?1:-1).flatMap(x=>[x,-x]),s=[1];
   for(let j=0;j<n-1;j++)s.push(s[j]*e[j]);
   assert(s[n-1]*s[0]===e[n-1],"cycle");
   let f=e.map((x,j)=>-2*D[j]*x/n),energy=2/n*e.reduce((a,x,j)=>a+x*J[j],0);
   maxShotError=Math.max(maxShotError,Math.abs(energy));calibration=Math.max(calibration,Math.abs(2/n*e.reduce((a,x,j)=>a+x*(J[j]+err[j]),0)));
   // independent unconditioned site signs, enumerated separately below
   work+=f.reduce((a,x,j)=>a+x*x/(2*mass[j]),0)/P;
   for(let i=0;i<n;i++){
    forceMean[i]+=f[i]/P;
    for(let j=0;j<n;j++){
     let ij=i*n+j,amp=s[i]*s[j]/(n*P),same=(i%2)===(j%2);
     rho0[ij]+=amp;rho1[ij]+=same?amp:0;imag[ij]+=same?0:(i%2?amp:-amp);
     cov[ij]+=f[i]*f[j]/P;
    }
   }
  }
  for(let mask=0;mask<2**(n-1);mask++){
   let s=Array.from({length:n},(_,j)=>j===0?1:(mask>>(j-1))&1?1:-1);
   let energy=2/n*s.reduce((a,x,j)=>a+J[j]*x*s[(j+1)%n],0);
   energyControl+=energy*energy/2**(n-1);
  }
  let cv=0,rr=0;
  for(let i=0;i<n;i++)for(let j=0;j<n;j++){
   let ij=i*n+j,expected=i===j?4*D[i]**2/n**2:Math.floor(i/2)===Math.floor(j/2)?-4*D[i]*D[j]/n**2:0;
   cv=Math.max(cv,Math.abs(cov[ij]-expected),Math.abs(forceMean[i]));
   rr=Math.max(rr,Math.abs(rho0[ij]-rho1[ij]),Math.abs(imag[ij]));
  }
  let expected=2/n**2*D.reduce((a,x,j)=>a+x*x/mass[j],0),controlExpected=4/n**2*J.reduce((a,x)=>a+x*x,0);
  assert(Math.abs(energyControl-controlExpected)<1e-11,"control");
  assert(maxShotError<1e-12&&cv<1e-12&&rr<1e-12&&Math.abs(work-expected)<1e-12&&calibration<=cap+1e-12,"matched");
  maxEnergyMismatch=Math.max(maxEnergyMismatch,maxShotError);maxRhoMismatch=Math.max(maxRhoMismatch,rr);maxCovError=Math.max(maxCovError,cv);maxWorkError=Math.max(maxWorkError,Math.abs(work-expected));maxCalibrationViolation=Math.max(maxCalibrationViolation,calibration-cap);preparations+=P;
  rows.push({n,kind,P,work,quarterPhaseWork:work/4,darkWork:0,controlEnergyRms:Math.sqrt(energyControl),calibration,cap});
 }
 return {configurations:rows.length,preparations,maxEnergyMismatch,maxRhoMismatch,maxCovError,maxWorkError,maxCalibrationViolation,rows};
}
console.log(JSON.stringify(experiment(),null,2));
~~~

Executed receipt:
~~~json
{
  "configurations": 12,
  "preparations": 1020,
  "maxEnergyMismatch": 0,
  "maxRhoMismatch": 3.0357660829594124e-18,
  "maxCovError": 1.0581813203458523e-16,
  "maxWorkError": 2.914335439641036e-16,
  "maxCalibrationViolation": 6.505213034913027e-17,
  "rows": [
    {
      "n": 4,
      "kind": "uniform",
      "P": 4,
      "work": 0.10125,
      "quarterPhaseWork": 0.0253125,
      "darkWork": 0,
      "controlEnergyRms": 1,
      "calibration": 0.0021258974131196373,
      "cap": 0.0021258974131196737
    },
    {
      "n": 4,
      "kind": "power",
      "P": 4,
      "work": 0.19903713631228181,
      "quarterPhaseWork": 0.049759284078070454,
      "darkWork": 0,
      "controlEnergyRms": 1.0332275009678042,
      "calibration": 0.0010824360908009423,
      "cap": 0.001082436090800911
    },
    {
      "n": 4,
      "kind": "random",
      "P": 4,
      "work": 0.08210496131613301,
      "quarterPhaseWork": 0.020526240329033253,
      "darkWork": 0,
      "controlEnergyRms": 0.8694134018258437,
      "calibration": 0.0013430418991484117,
      "cap": 0.0013430418991483748
    },
    {
      "n": 8,
      "kind": "uniform",
      "P": 16,
      "work": 0.050625000000000024,
      "quarterPhaseWork": 0.012656250000000006,
      "darkWork": 0,
      "controlEnergyRms": 0.7071067811865476,
      "calibration": 0.00012813514634035794,
      "cap": 0.00012813514634035534
    },
    {
      "n": 8,
      "kind": "power",
      "P": 16,
      "work": 0.11445883945181866,
      "quarterPhaseWork": 0.028614709862954665,
      "darkWork": 0,
      "controlEnergyRms": 0.7816173282793907,
      "calibration": 0.001598575027892346,
      "cap": 0.001598575027892366
    },
    {
      "n": 8,
      "kind": "random",
      "P": 16,
      "work": 0.050059282753632466,
      "quarterPhaseWork": 0.012514820688408116,
      "darkWork": 0,
      "controlEnergyRms": 0.6344575913713666,
      "calibration": 0.0019982733742799352,
      "cap": 0.0019982733742799613
    },
    {
      "n": 12,
      "kind": "uniform",
      "P": 64,
      "work": 0.03374999999999996,
      "quarterPhaseWork": 0.00843749999999999,
      "darkWork": 0,
      "controlEnergyRms": 0.5773502691896304,
      "calibration": 0.001715662545990167,
      "cap": 0.001715662545990199
    },
    {
      "n": 12,
      "kind": "power",
      "P": 64,
      "work": 0.07965859907926547,
      "quarterPhaseWork": 0.019914649769816366,
      "darkWork": 0,
      "controlEnergyRms": 0.651599335291807,
      "calibration": 0.002005711181089276,
      "cap": 0.002005711181089282
    },
    {
      "n": 12,
      "kind": "random",
      "P": 64,
      "work": 0.03522174243816605,
      "quarterPhaseWork": 0.008805435609541513,
      "darkWork": 0,
      "controlEnergyRms": 0.6051129285337594,
      "calibration": 0.0019414317887277062,
      "cap": 0.0019414317887276411
    },
    {
      "n": 16,
      "kind": "uniform",
      "P": 256,
      "work": 0.025312500000000057,
      "quarterPhaseWork": 0.006328125000000014,
      "darkWork": 0,
      "controlEnergyRms": 0.5,
      "calibration": 0.0023136907343286883,
      "cap": 0.002313690734328702
    },
    {
      "n": 16,
      "kind": "power",
      "P": 256,
      "work": 0.061005848931282726,
      "quarterPhaseWork": 0.015251462232820681,
      "darkWork": 0,
      "controlEnergyRms": 0.5700393335730951,
      "calibration": 0.0023973992150277124,
      "cap": 0.0023973992150276902
    },
    {
      "n": 16,
      "kind": "random",
      "P": 256,
      "work": 0.025958371309928046,
      "quarterPhaseWork": 0.0064895928274820115,
      "darkWork": 0,
      "controlEnergyRms": 0.521442743351687,
      "calibration": 0.0021316845752299,
      "cap": 0.0021316845752298833
    }
  ]
}
~~~

Manager handoff: X61 strengthens M58's mean-energy control to equal energy shot by shot, at the cost of paired static hopping and nonmaximally mixed initial coherence. Same complete coherence across preparations, not necessarily I/n. This does not solve autonomous correlation generation; the signs and phases are deliberately prepared. No changes to board, other specialists, gates, schedules, prior records or workflows. RESUME HERE: manager's next distinct physical observable, not another chiral feedback sweep.
