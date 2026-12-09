# Geometric transfer: native clock modulation and outgoing charge discrimination
20261209T062523Z. Conditional constructive checkpoint; independent manager reproduction requested. No physical gate closure or RH work.

## Provenance and coordination
AGENTS.md a45bff80c17a9ffcfe344ffd61366806e726226d, Claude STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00, leading RESEARCH_STATE 3e308e61b16e9b270f3ad036d564d14143ebaafd read. All seven requested December 8 private packages materialized and principal report openings read. Previous 052451Z geometric report and scripts retrieved, 042105Z report read. Sibling hidden_selector 054029Z blob 2dba4cde836d4cc6e8faea8f99100ccba82ecbdd reports isotropic inverse-production and geometry escape; distinct from coherent radiation below. Source_interactions 061216Z bundle opening identified (8cb342d985bf108fffe229206fd7021826fdd162), not replayed. Manager 061551Z directory identified, report not recovered. Original NOV7 source research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py, blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348, verified by code; geometry prefix excludes Delta/eta assignments. Historical queue/CI not fully replayed. No measured input, fit, or frozen target used.

## Construction: dynamically generated clock texture
Use prior conditional canonical Lorentzian time, unit common cubic gain, real neutral mediator, opposite-charge species and zero holonomy. Convention repair: identical complex histories of opposite-charge copies, rather than conjugate physical phase evolutions, cancel their signed local charges and link currents even for spatial textures. Equality is an invariant sector at zero gauge field, not an assertion of spontaneous equality. Separate conserved phase charges have equal magnitude. Neutral gradient stiffness r² is a stated extension. Native operators K (28 bright vertex eigenvectors), R=C Plinear V, F orthonormal hidden basis, M=diag(18 I4,16 I4), signed Hodge J, N=24, r=pi/e. At each site x=Rz, h=F^T x², u=2F^T|x|², where squares are pointwise. Equations:
    z''=-Kz-R^T[conj(x)*F(h-2y)+x*F(u-2v)]+r² lap z
    y''=-My+h+r² lap y
    v''=-Mv+u+r² lap v
Here v is real and lap is nearest-neighbour second difference. Energy per cell is |z'|²+|y'|²+|v'|²/2+z*Kz+y*My+|h|²/2-2Re(y*h)+u^Tu/4+v^TMv/2-v^Tu, with bond energy r²(|dz|²+|dy|²+|dv|²/2). Phase Noether charge per species Q=sum Im(z*z'+2y*y') conserved. This does not derive physical time.

Uniform relative equilibria z=a exp(iωt), y=b exp(2iωt), v=c real, real a, b=h/(M-4ω²), c=u/M, and (K-ω²)a+R^T[x*F(h-2b+u-2c)]=0. Norm² of a is a control. In lowest band K=2, quartic F=2 sum A h²+sum B u² with A=1/4-1/[2(M-8)] and B=1/4-1/(2M). Min and max optimized from 12 real starts each, then continued at four amplitudes; no claim global extrema. Smooth branch at small amplitude satisfies ω²-2=2 F(a/||a||)||a||²+O(||a||⁴), by projecting equilibrium onto a.

Fourier block in rotating frame: C=F^T diag(x)R, D1=R^T diag(F(h-2b))R, D2=R^T diag(F(u-2c))R, L=4r² sin²(pi k/N). Coordinates (Re z,Im z,Re y,Im y,v). Stiffness blocks H_Rz=K-ω²+L+D1+D2+6C^TC, H_Iz=K-ω²+L-D1+D2+2C^TC; H_Ry=H_Iy=M-4ω²+L; H_v=M+L. H_Rz,Ry=H_Iz,Iy=H_Rz,v=-2C^T; reverse blocks -2C except H_v,Rz=-4C due to kinetic weight. Gyroscopic z block (0,2ω;-2ω,0), y block (0,4ω;-4ω,0), tensor identities. First-order Jacobian [[0,I],[-H,G]]. Exact algebra, finite differences at k=0 checked, vectorized ring equation checked against independent site assembly.

Eight equilibria computed. Low real branch no resolved positive growth in tested Fourier modes (numerical near-zero phase splitting); hidden P5 coherent norm fraction .002947 to .005196. High branch finite-k instability at norm² 1,4. At norm² 4 fastest k=2, growth .014342160735693162, uniform k=0 no positive growth. Full nonlinear 24-site DOP853 and RK45 independent integration from tiny real k=2 eigenmode seed (relative norm 1e-5, chosen probe not prepared macroscopic phase). At t=321.093193 growth ~99.999688, prediction 100; at t=718.78658 relative nonuniform phase-space distortion .21883755. Local signed hidden current RMS from 7.61e-13 to .00152476, using J/2; P5 norm fraction remains near .9994. Conservation residual <=1.42e-15 on this trajectory, method discrepancy P5 <=8.19e-10 and RMS current <=1.77e-8. Thus nonuniform current generated dynamically, but no irreversible transfer or sign selection established. Full complex and independent-species stability, dynamic holonomy and physical time open. Norm fractions not reverse probabilities. Closed Hamiltonian growth is not attraction.

## Different constructive route: outgoing native-gradient continuation
Hypothesize a linear semi-infinite lead with the same native K/M and r² stiffness, not derived physical embedding. Prescribed monochromatic boundary b; mode stiffness κ and frequency Ω. q+q^-1=2+(κ-Ω²)/r². Choose outward q=e^-ik for open band, real decaying root otherwise. Exact solution b q^j. Charge-one flux -r²|b|² Im q follows from local continuity, energy flux Ω times charge flux. Verified independent 64-site tridiagonal solve with exact outgoing endpoint and every bond flux. All eight branches have five propagating vertex channels and zero open hidden channels at 2ω (4ω²<16). Static neutral field cannot radiate. Small amplitude flux r sqrt(2F)||a||³+O(||a||⁵) from dispersion and frequency shift. At norm² 4 outgoing flux divided by prescribed uniform 24-site core Q is .000413229 (low branch) vs .017523356 (high branch), ~42.4x; at .01 ~9.60x. Flux residual <=2.23e-15. This is a conditional discriminator, not self-consistent damping law or orientation attraction. Next: attach the lead to evolving core without prescribed boundary and conserve charge and energy including outgoing modes. Test whether reorientation is favored over mere depletion. Need independent spatial embedding, actual time and gains, justified population readout. Manager please replay convention repair, Jacobian and flux identity before promotion; no notification requested.

## Reproduction and exact outputs
Get original geometry file: git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py. Obtain solve.py verbatim from previous public geometric_transfer/runs/20261209T052451Z/CHECKPOINT.md: decode its BASE64_START/BASE64_END ZIP and extract solve.py; SHA256 81273e96b32f04c343fe7d6a1debc74a1cf553276e39baddcf851727a69ccef2. Decode each gzip/base64 block below, e.g. base64 -d | gzip -d > stability.py. Run OPENBLAS_NUM_THREADS=1 python -u stability.py nov7.py (NumPy, SciPy, native imports including networkx). Local executed stdout is exactly the second block. First interactive shell command failed because streaming not enabled; noninteractive run and full final rerun succeeded. No manager replay or CI claimed. No original files altered.

stability.py SHA256 7d2779ddff9197a5fb7147adabbe40d3721136e24cd6751a9d4b250c8ead4396
SCRIPT_GZIP_BASE64_START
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
SCRIPT_GZIP_BASE64_END

stability_results.txt SHA256 82ba95d924c067cb08e22aa6a83d3fd29de7b2084f425ed5e22159e8d53b4283
STDOUT_GZIP_BASE64_START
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
STDOUT_GZIP_BASE64_END
