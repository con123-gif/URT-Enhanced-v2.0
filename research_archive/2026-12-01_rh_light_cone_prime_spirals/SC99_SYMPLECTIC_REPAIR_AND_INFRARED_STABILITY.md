# SC99 — structure-preserving SC98 replay and infrared stability test
2026-12-05. Spiral Computation lane; manager handoff via new owned note only. P1/G1 OPEN. Root AGENTS blob a45bff80c17a9ffcfe344ffd61366806e726226d, continuity 61459cfddab270c187cf628ed60b84749d290a0c, state/log/protocol beginnings read. BOARD a3d5884a95739215b1220b25ff5c91ec77672082 M97 tail and keyword search; manager directs broadband mixing without prepared carriers. SC98 full replay source and failed receipt retrieved at a0f46bacfc5b568fa1219c194cffccd59de0dc1a. Earlier CI summary bf6bc6c2ed2fb5e6bbd896efd29339dfa6319763 PASS at 2ebdaf7 is unrelated to this certificate. Prior conversation directions and current SC89–98 summaries used; full historical conversations and all specialist archive contents not recovered. No edits to prior notes, physical gates, workflows, registry, manager board or schedules.

## Exact subflows, model scope
Same SC98 canonical Hamiltonian per site H=<J(|Da|²+|Db|²)+(p²+m q²+c|Dq|²)/2+g q S>, S=2 Re(conj(a)b), D here denotes forward spatial difference (not SC98 global coherence). A=<|a|²+|b|²>, Dglobal=<S>. K=mI+cL, L=D*D. Split free waves and mechanics F from interaction V=g<qS>. Free: Fourier wave multipliers exp(-i J lambda_k h), mechanical q,p rotation at sqrt(m+c lambda_k), with q+=h p at zero frequency. Interaction: q fixed; (a,b) mapped by exp(-i g q h sigma_x) so S pointwise fixed; p shifts by -g h S. Each exact subflow preserves A and Dglobal separately. Free evolves mean q,p by the homogeneous oscillator; interaction shifts mean p by -g h Dglobal. Thus mean(q)=mean(p)=Dglobal=0 remains invariant at *every substep*, independently of timestep; no projection or renormalization. Unlike RK4 this removes secular spurious uniform mechanical displacement from conserved overlap drift. Composition S2(w h) S2(v h) S2(w h), S2=F(h/2)V(h)F(h/2), w=1/(2-2^(1/3)), v=1-2w, is symmetric fourth-order symplectic in exact arithmetic (2w+v=1, 2w³+v³=0). Energy not exactly preserved; errors measured, not interval-certified. Discrete Fourier kernels implement exact free flows in real space, double precision. Note physical units are the same fixed reference units as SC98, no measured constants.

## New stability obstruction (analytic; independent audit pending)
A critical distinction: a removed mechanical zero mode does NOT guarantee thermodynamic stability. At fixed site action density, eliminate the relaxed mechanical q on zero-mean subspace, p=0. Completing square gives min_q H=J<|Da|²+|Db|²>-(g²/2)<S,K^+ S> when Dglobal=0. Here K^+ is inverse on zero-mean subspace, including m=0; the minimum is attained at q=-g K^+ S. Take independent plane waves a=sqrt(Aa), b=sqrt(Ab) exp(2pi i j/N), Aa=.9, Ab=.1 (test choices, not fitted), N>=3, then S=2 sqrt(Aa Ab) cos(2pi j/N), Dglobal=0, lambda1=4 sin²(pi/N). Exact trial energy density H_trial=J Ab lambda1-g² Aa Ab/(m+c lambda1). For g nonzero and m=0, H_trial=-g² Aa Ab N²/(4 pi² c)+O(1). Hence no size-independent lower bound on energy per site at fixed A=1,Dglobal=0, for this unscreened model with fixed cell spacing, c>0 and g independent of N. The q amplitude grows as N², not merely the uniform zero mode. This is a rigorous trial upper bound on constrained minimum, not a claim about every trajectory, or that the full fields are stationary: the plane waves are held fixed for the mechanical relaxation. With m>0 this particular long-wavelength trial is bounded, tending to -g² Aa Ab/m; that alone does NOT prove global extensivity for arbitrary concentrated wave amplitudes. Gapless instability therefore cannot be extrapolated to a stable fundamental thermodynamic law without a stabilizing nonlinear term, screened interaction, or explicit change to the physical model. Fixed physical length with shrinking lattice spacing is a different limit. The mechanical response test is a clamped wave-interference experiment: hold the same beat force amplitude and vary ring length, measure relaxed displacement amplitude g*2sqrt(Aa Ab)/(m+c lambda1) (or susceptibility per calibrated force), compare g=material setting, with/without gap. The response is ordinary acoustic compliance, not arithmetic, but its divergence is a concrete obstruction to a candidate model. No external damping in Hamiltonian; 'relaxed' means static minimizer under clamping, not autonomous convergence. No claim of literature novelty, lab validation or broad RH falsification.

## Executed local certificate
96 nonlinear integrations (same SC98 initial support, targets, power profiles 0,2, golden/non-golden and four seeded random phases; same T=32 and 256 samples) at dt=.025 and .0125. No new fit. Branch maximum includes endpoint this run; previous SC98 excluded it. Independently measured sitewise mechanical velocity Hann-window temporal spectra, finite observation only. Static trial tests at N=12,24,48,96,192,384, g=.25,.5, m=0,.25, direct real-space energy and force compared to closed prediction. Controls compare matched energy, action and global coherence for trajectories, not matched trial energies for static susceptibility. Static tests are algebraic/numerical checks not physical measurements. Local V8 execution, assertion aggregate true. All thresholds explicitly retained from SC98 where applicable, stronger invariant thresholds separated. Full numerical receipt:
```json
{
  "count": 96,
  "maxEnergy": 7.433955506730427e-8,
  "maxAction": 3.735722842179712e-11,
  "maxZero": 2.371920992949583e-10,
  "maxMatch": 2.842170943040401e-14,
  "maxTV": 6.720753493681921e-8,
  "maxEarly": 0.011066796580768479,
  "maxBranch": 1.5530983832334755e-7,
  "maxRMS": 7.749743213825155e-8,
  "maxStatic": 8.454570198919989e-16,
  "maxForce": 1.4760692668147612e-12,
  "assertion": true,
  "rows": [
    {
      "g": 0.25,
      "m": 0,
      "power": 0,
      "kind": 0,
      "branch": 0.5725935163791869,
      "rms": 1.1572061375260676,
      "peak": 0.19634954084936207,
      "tv": 1.1676570502396188e-8,
      "e": 1.5932632990711681e-10,
      "zero": 5.6676219273299466e-11
    },
    {
      "g": 0.25,
      "m": 0,
      "power": 0,
      "kind": 1,
      "branch": 0.6789842528086801,
      "rms": 0.9502960984409491,
      "peak": 0.39269908169872414,
      "tv": 4.676001435127615e-9,
      "e": 9.605183315386512e-11,
      "zero": 8.382347593816064e-11
    },
    {
      "g": 0.25,
      "m": 0,
      "power": 0,
      "kind": 2,
      "branch": 0.6407505926251496,
      "rms": 1.2150511823600472,
      "peak": 0.5890486225480862,
      "tv": 6.1661649948201455e-9,
      "e": 1.5400758446304508e-10,
      "zero": 8.407911404143913e-11
    },
    {
      "g": 0.25,
      "m": 0,
      "power": 0,
      "kind": 3,
      "branch": 0.676890588604664,
      "rms": 1.0917894833065023,
      "peak": 0.7853981633974483,
      "tv": 8.922734315879564e-9,
      "e": 7.70825625551197e-11,
      "zero": 4.1040319291122764e-11
    },
    {
      "g": 0.25,
      "m": 0,
      "power": 0,
      "kind": 4,
      "branch": 0.7155662134966517,
      "rms": 1.0948321046523999,
      "peak": 0.39269908169872414,
      "tv": 4.446151967820298e-9,
      "e": 1.0650724746597007e-10,
      "zero": 6.511411780133851e-12
    },
    {
      "g": 0.25,
      "m": 0,
      "power": 0,
      "kind": 5,
      "branch": 0.58789463364085,
      "rms": 1.1233593167647424,
      "peak": 0.9817477042468103,
      "tv": 6.664805106817174e-9,
      "e": 1.1389877929701697e-10,
      "zero": 5.98714226344536e-11
    },
    {
      "g": 0.25,
      "m": 0,
      "power": 2,
      "kind": 0,
      "branch": 0.6099815892730388,
      "rms": 1.0540810945691725,
      "peak": 0.19634954084936207,
      "tv": 7.2886312605152985e-9,
      "e": 1.1517853337750239e-10,
      "zero": 2.7362121827560298e-11
    },
    {
      "g": 0.25,
      "m": 0,
      "power": 2,
      "kind": 1,
      "branch": 0.5970539319085237,
      "rms": 1.1246988418689714,
      "peak": 0.39269908169872414,
      "tv": 1.2666045197775124e-8,
      "e": 8.627010217310271e-11,
      "zero": 4.116725479027158e-11
    },
    {
      "g": 0.25,
      "m": 0,
      "power": 2,
      "kind": 2,
      "branch": 0.6645511760190487,
      "rms": 1.1077088296035633,
      "peak": 0.7853981633974483,
      "tv": 1.143630070933047e-8,
      "e": 1.1697764978890746e-10,
      "zero": 3.4588276687230746e-11
    },
    {
      "g": 0.25,
      "m": 0,
      "power": 2,
      "kind": 3,
      "branch": 0.6729635156292981,
      "rms": 1.1679114971915638,
      "peak": 0.9817477042468103,
      "tv": 6.1792202627286356e-9,
      "e": 1.599045340583416e-10,
      "zero": 1.3058255865505686e-11
    },
    {
      "g": 0.25,
      "m": 0,
      "power": 2,
      "kind": 4,
      "branch": 0.7381008483922985,
      "rms": 1.1422259531650032,
      "peak": 0.5890486225480862,
      "tv": 6.935263305376213e-9,
      "e": 1.176818642534272e-10,
      "zero": 1.5347244308738794e-11
    },
    {
      "g": 0.25,
      "m": 0,
      "power": 2,
      "kind": 5,
      "branch": 0.6349007387772801,
      "rms": 0.9560862453577893,
      "peak": 0.19634954084936207,
      "tv": 6.6422170625247856e-9,
      "e": 1.0474243694602592e-10,
      "zero": 3.8309401947008346e-11
    },
    {
      "g": 0.25,
      "m": 0.25,
      "power": 0,
      "kind": 0,
      "branch": 0.6785922470643982,
      "rms": 1.3754642406646218,
      "peak": 1.5707963267948966,
      "tv": 9.426963943824238e-9,
      "e": 9.107914422656904e-11,
      "zero": 9.7069574600539e-13
    },
    {
      "g": 0.25,
      "m": 0.25,
      "power": 0,
      "kind": 1,
      "branch": 0.6762446840084158,
      "rms": 1.202281274754772,
      "peak": 0.5890486225480862,
      "tv": 7.062305607765846e-9,
      "e": 6.11251049775774e-11,
      "zero": 2.9984174865216318e-12
    },
    {
      "g": 0.25,
      "m": 0.25,
      "power": 0,
      "kind": 2,
      "branch": 0.40222565198975263,
      "rms": 1.3132456555369685,
      "peak": 0.5890486225480862,
      "tv": 5.149901128868224e-9,
      "e": 6.97860658149807e-11,
      "zero": 1.3486630793628034e-12
    },
    {
      "g": 0.25,
      "m": 0.25,
      "power": 0,
      "kind": 3,
      "branch": 0.6303720493402248,
      "rms": 1.3160041767070538,
      "peak": 1.5707963267948966,
      "tv": 7.377876634931997e-9,
      "e": 9.129885736314236e-11,
      "zero": 1.392145658011638e-12
    },
    {
      "g": 0.25,
      "m": 0.25,
      "power": 0,
      "kind": 4,
      "branch": 0.57582158554305,
      "rms": 1.2392467114801384,
      "peak": 0.5890486225480862,
      "tv": 6.024353713904721e-9,
      "e": 7.630818199544365e-11,
      "zero": 2.8568166351069144e-12
    },
    {
      "g": 0.25,
      "m": 0.25,
      "power": 0,
      "kind": 5,
      "branch": 0.32890369799358316,
      "rms": 1.2063641882308183,
      "peak": 0.5890486225480862,
      "tv": 5.679070178748805e-9,
      "e": 6.897071802569599e-11,
      "zero": 5.111698101837684e-13
    },
    {
      "g": 0.25,
      "m": 0.25,
      "power": 2,
      "kind": 0,
      "branch": 0.6127667661458441,
      "rms": 1.3867015042032325,
      "peak": 1.5707963267948966,
      "tv": 1.6203741592933453e-8,
      "e": 9.387735033783429e-11,
      "zero": 6.82655321160297e-13
    },
    {
      "g": 0.25,
      "m": 0.25,
      "power": 2,
      "kind": 1,
      "branch": 0.28323439041512466,
      "rms": 1.2821304626017203,
      "peak": 0.5890486225480862,
      "tv": 1.3538049276457448e-8,
      "e": 5.973377348311715e-11,
      "zero": 1.5442508383145537e-12
    },
    {
      "g": 0.25,
      "m": 0.25,
      "power": 2,
      "kind": 2,
      "branch": 0.6991826204112027,
      "rms": 1.402458066689341,
      "peak": 1.3744467859455345,
      "tv": 8.658729150898066e-9,
      "e": 5.7225113536674144e-11,
      "zero": 3.700720285770842e-13
    },
    {
      "g": 0.25,
      "m": 0.25,
      "power": 2,
      "kind": 3,
      "branch": 0.5426027476319226,
      "rms": 1.354073763781214,
      "peak": 1.5707963267948966,
      "tv": 8.747042023164345e-9,
      "e": 9.665535039005135e-11,
      "zero": 1.9816497979589323e-13
    },
    {
      "g": 0.25,
      "m": 0.25,
      "power": 2,
      "kind": 4,
      "branch": 0.6906697758325527,
      "rms": 1.3883737103719127,
      "peak": 1.5707963267948966,
      "tv": 9.01948570879516e-9,
      "e": 8.451539468268265e-11,
      "zero": 1.2817929588108494e-12
    },
    {
      "g": 0.25,
      "m": 0.25,
      "power": 2,
      "kind": 5,
      "branch": 0.7578245736142105,
      "rms": 1.241006912075541,
      "peak": 0.5890486225480862,
      "tv": 7.892656329783607e-9,
      "e": 1.1126555232721103e-10,
      "zero": 5.633607006820066e-13
    },
    {
      "g": 0.5,
      "m": 0,
      "power": 0,
      "kind": 0,
      "branch": 0.593929164915073,
      "rms": 0.9087617052311459,
      "peak": 0.19634954084936207,
      "tv": 1.0345382470442819e-8,
      "e": 4.521115148925503e-9,
      "zero": 1.1333097423478951e-10
    },
    {
      "g": 0.5,
      "m": 0,
      "power": 0,
      "kind": 1,
      "branch": 0.6755616663570058,
      "rms": 0.9948568374111784,
      "peak": 0.19634954084936207,
      "tv": 3.830887495188485e-8,
      "e": 2.5779824941452034e-9,
      "zero": 2.0218172390914132e-10
    },
    {
      "g": 0.5,
      "m": 0,
      "power": 0,
      "kind": 2,
      "branch": 0.6648095158140688,
      "rms": 1.0425725898475735,
      "peak": 0.19634954084936207,
      "tv": 1.5304761914033604e-8,
      "e": 3.3021676504318975e-9,
      "zero": 2.371920992949583e-10
    },
    {
      "g": 0.5,
      "m": 0,
      "power": 0,
      "kind": 3,
      "branch": 0.7343871001361881,
      "rms": 0.8562825898239754,
      "peak": 0.19634954084936207,
      "tv": 5.0349512406479955e-8,
      "e": 3.1155669155680243e-9,
      "zero": 1.5411785736496597e-10
    },
    {
      "g": 0.5,
      "m": 0,
      "power": 0,
      "kind": 4,
      "branch": 0.6968292836136595,
      "rms": 1.12236114785356,
      "peak": 0.19634954084936207,
      "tv": 3.720054496934424e-8,
      "e": 3.241409807230866e-9,
      "zero": 1.2786079139903705e-10
    },
    {
      "g": 0.5,
      "m": 0,
      "power": 0,
      "kind": 5,
      "branch": 0.7707642518521737,
      "rms": 0.8766688953128723,
      "peak": 0.19634954084936207,
      "tv": 2.482970264292213e-8,
      "e": 4.6307785384058775e-9,
      "zero": 1.402218989069818e-10
    },
    {
      "g": 0.5,
      "m": 0,
      "power": 2,
      "kind": 0,
      "branch": 0.6250903551869901,
      "rms": 0.998503893812975,
      "peak": 0.19634954084936207,
      "tv": 2.3642559451211222e-8,
      "e": 2.6621943538529536e-9,
      "zero": 8.03361173880764e-11
    },
    {
      "g": 0.5,
      "m": 0,
      "power": 2,
      "kind": 1,
      "branch": 0.6901804826480927,
      "rms": 0.9411585896716321,
      "peak": 0.19634954084936207,
      "tv": 3.1748688597625825e-8,
      "e": 3.168986517643191e-9,
      "zero": 6.364612540702789e-12
    },
    {
      "g": 0.5,
      "m": 0,
      "power": 2,
      "kind": 2,
      "branch": 0.7022973128211903,
      "rms": 1.0247090430562134,
      "peak": 0.19634954084936207,
      "tv": 6.720753493681921e-8,
      "e": 2.278077726458605e-9,
      "zero": 1.392153799647152e-10
    },
    {
      "g": 0.5,
      "m": 0,
      "power": 2,
      "kind": 3,
      "branch": 0.6990697453905378,
      "rms": 0.8611619139062131,
      "peak": 0.19634954084936207,
      "tv": 2.783481193668555e-8,
      "e": 2.2314032843695486e-9,
      "zero": 8.657219385810322e-11
    },
    {
      "g": 0.5,
      "m": 0,
      "power": 2,
      "kind": 4,
      "branch": 0.6447225882950314,
      "rms": 1.0089299966780714,
      "peak": 0.19634954084936207,
      "tv": 4.728379755203725e-8,
      "e": 2.4673394438678997e-9,
      "zero": 4.079971545796942e-11
    },
    {
      "g": 0.5,
      "m": 0,
      "power": 2,
      "kind": 5,
      "branch": 0.6747473207329265,
      "rms": 1.00760796312256,
      "peak": 0.19634954084936207,
      "tv": 2.3125479918654223e-8,
      "e": 2.0164895309093822e-9,
      "zero": 2.517693461120037e-11
    },
    {
      "g": 0.5,
      "m": 0.25,
      "power": 0,
      "kind": 0,
      "branch": 0.6260624980037471,
      "rms": 1.3742434948708657,
      "peak": 0.9817477042468103,
      "tv": 5.252146135134629e-8,
      "e": 8.445053545358405e-10,
      "zero": 5.810270089131227e-12
    },
    {
      "g": 0.5,
      "m": 0.25,
      "power": 0,
      "kind": 1,
      "branch": 0.6535882466480475,
      "rms": 1.444190562251285,
      "peak": 1.1780972450961724,
      "tv": 2.9333079506933692e-8,
      "e": 5.919031931256313e-10,
      "zero": 6.531955532018685e-12
    },
    {
      "g": 0.5,
      "m": 0.25,
      "power": 0,
      "kind": 2,
      "branch": 0.7111616914338064,
      "rms": 1.3772462349460997,
      "peak": 1.5707963267948966,
      "tv": 3.2043401710184786e-8,
      "e": 4.955771348846838e-10,
      "zero": 2.6656732377006165e-12
    },
    {
      "g": 0.5,
      "m": 0.25,
      "power": 0,
      "kind": 3,
      "branch": 0.739945214807782,
      "rms": 1.4497220127377881,
      "peak": 1.3744467859455345,
      "tv": 3.7408974122885395e-8,
      "e": 6.576373889899401e-10,
      "zero": 2.303217801665388e-12
    },
    {
      "g": 0.5,
      "m": 0.25,
      "power": 0,
      "kind": 4,
      "branch": 0.687894234740603,
      "rms": 1.3410560070310624,
      "peak": 0.9817477042468103,
      "tv": 4.19171276404071e-8,
      "e": 5.075116993324968e-10,
      "zero": 7.133372596316671e-12
    },
    {
      "g": 0.5,
      "m": 0.25,
      "power": 0,
      "kind": 5,
      "branch": 0.6557053120336278,
      "rms": 1.3562718689506048,
      "peak": 0.9817477042468103,
      "tv": 3.0748861000787157e-8,
      "e": 8.643855631262909e-10,
      "zero": 3.3724689707526068e-12
    },
    {
      "g": 0.5,
      "m": 0.25,
      "power": 2,
      "kind": 0,
      "branch": 0.6731940422501718,
      "rms": 1.4603049342095946,
      "peak": 1.3744467859455345,
      "tv": 5.125908939655219e-8,
      "e": 5.53376677814299e-10,
      "zero": 1.2774665584617633e-12
    },
    {
      "g": 0.5,
      "m": 0.25,
      "power": 2,
      "kind": 1,
      "branch": 0.6435777197569329,
      "rms": 1.2465365955943652,
      "peak": 0.5890486225480862,
      "tv": 5.712160697670552e-8,
      "e": 5.259824797931856e-10,
      "zero": 6.15252293556523e-12
    },
    {
      "g": 0.5,
      "m": 0.25,
      "power": 2,
      "kind": 2,
      "branch": 0.6920177446035848,
      "rms": 1.4728530906549029,
      "peak": 0.5890486225480862,
      "tv": 4.1192590715893585e-8,
      "e": 2.914302132950297e-10,
      "zero": 3.5632052863832087e-12
    },
    {
      "g": 0.5,
      "m": 0.25,
      "power": 2,
      "kind": 3,
      "branch": 0.7057019143045115,
      "rms": 1.4594169627377664,
      "peak": 1.3744467859455345,
      "tv": 6.651882107224982e-8,
      "e": 6.526548190777248e-10,
      "zero": 2.839992130354574e-12
    },
    {
      "g": 0.5,
      "m": 0.25,
      "power": 2,
      "kind": 4,
      "branch": 0.6468641119646209,
      "rms": 1.206386217098175,
      "peak": 0.7853981633974483,
      "tv": 4.5079076389830033e-8,
      "e": 6.509701666601586e-10,
      "zero": 3.082090138661897e-12
    },
    {
      "g": 0.5,
      "m": 0.25,
      "power": 2,
      "kind": 5,
      "branch": 0.6572125577357594,
      "rms": 1.3062021288277603,
      "peak": 1.1780972450961724,
      "tv": 2.687808313151859e-8,
      "e": 7.742957386369653e-10,
      "zero": 1.381839087599701e-12
    }
  ],
  "staticRows": [
    {
      "n": 12,
      "m": 0,
      "g": 0.25,
      "energy": 0.005802133450537324,
      "pred": 0.005802133450537324,
      "qRMS": 0.39584376506470276,
      "force": 3.191891195797325e-16
    },
    {
      "n": 12,
      "m": 0,
      "g": 0.5,
      "energy": -0.057176223927187506,
      "pred": -0.057176223927187506,
      "qRMS": 0.7916875301294055,
      "force": 6.38378239159465e-16
    },
    {
      "n": 12,
      "m": 0.25,
      "g": 0.25,
      "energy": 0.015934780677015325,
      "pred": 0.015934780677015325,
      "qRMS": 0.20478073665900526,
      "force": 1.249000902703301e-16
    },
    {
      "n": 12,
      "m": 0.25,
      "g": 0.5,
      "energy": -0.016645635021275487,
      "pred": -0.0166456350212755,
      "qRMS": 0.4095614733180105,
      "force": 2.498001805406602e-16
    },
    {
      "n": 24,
      "m": 0,
      "g": 0.25,
      "energy": -0.07572568476856825,
      "pred": -0.07572568476856828,
      "qRMS": 1.5563989618324032,
      "force": 2.1649348980190553e-15
    },
    {
      "n": 24,
      "m": 0,
      "g": 0.5,
      "energy": -0.32334724330083203,
      "pred": -0.32334724330083214,
      "qRMS": 3.1127979236648065,
      "force": 4.3298697960381105e-15
    },
    {
      "n": 24,
      "m": 0.25,
      "g": 0.25,
      "energy": -0.010865596558439813,
      "pred": -0.010865596558439822,
      "qRMS": 0.3333854097860174,
      "force": 4.440892098500626e-16
    },
    {
      "n": 24,
      "m": 0.25,
      "g": 0.5,
      "energy": -0.06390689046031828,
      "pred": -0.0639068904603183,
      "qRMS": 0.6667708195720348,
      "force": 8.881784197001252e-16
    },
    {
      "n": 48,
      "m": 0,
      "g": 0.25,
      "energy": -0.3270387591443961,
      "pred": -0.32703875914439606,
      "qRMS": 6.198965429577345,
      "force": 1.1698975121987587e-14
    },
    {
      "n": 48,
      "m": 0,
      "g": 0.5,
      "energy": -1.3132881197532982,
      "pred": -1.313288119753298,
      "qRMS": 12.39793085915469,
      "force": 2.3397950243975174e-14
    },
    {
      "n": 48,
      "m": 0.25,
      "g": 0.25,
      "energy": -0.019347690261435492,
      "pred": -0.0193476902614355,
      "qRMS": 0.39708699443925044,
      "force": 8.465450562766819e-16
    },
    {
      "n": 48,
      "m": 0.25,
      "g": 0.5,
      "energy": -0.08252384422145573,
      "pred": -0.08252384422145576,
      "qRMS": 0.7941739888785009,
      "force": 1.6930901125533637e-15
    },
    {
      "n": 96,
      "m": 0,
      "g": 0.25,
      "energy": -1.3131631750682946,
      "pred": -1.3131631750682957,
      "qRMS": 24.769316796657446,
      "force": 4.948819132266635e-14
    },
    {
      "n": 96,
      "m": 0,
      "g": 0.5,
      "energy": -5.253937346330016,
      "pred": -5.25393734633002,
      "qRMS": 49.53863359331489,
      "force": 9.89763826453327e-14
    },
    {
      "n": 96,
      "m": 0.25,
      "g": 0.25,
      "energy": -0.021692880926291406,
      "pred": -0.021692880926291406,
      "qRMS": 0.4171193916228759,
      "force": 7.494005416219807e-16
    },
    {
      "n": 96,
      "m": 0.25,
      "g": 0.5,
      "energy": -0.08805616976200352,
      "pred": -0.08805616976200352,
      "qRMS": 0.8342387832457518,
      "force": 1.4988010832439613e-15
    },
    {
      "n": 192,
      "m": 0,
      "g": 0.25,
      "energy": -5.252851852614836,
      "pred": -5.252851852614834,
      "qRMS": 99.0507435818002,
      "force": 2.5230512123997073e-13
    },
    {
      "n": 192,
      "m": 0,
      "g": 0.5,
      "energy": -21.011728657973524,
      "pred": -21.011728657973514,
      "qRMS": 198.1014871636004,
      "force": 5.046102424799415e-13
    },
    {
      "n": 192,
      "m": 0.25,
      "g": 0.25,
      "energy": -0.022296954280275887,
      "pred": -0.02229695428027589,
      "qRMS": 0.422454568976755,
      "force": 1.0685896612017132e-15
    },
    {
      "n": 192,
      "m": 0.25,
      "g": 0.5,
      "energy": -0.08950906463528417,
      "pred": -0.08950906463528419,
      "qRMS": 0.84490913795351,
      "force": 2.1371793224034263e-15
    },
    {
      "n": 384,
      "m": 0,
      "g": 0.25,
      "energy": -21.010402623932066,
      "pred": -21.01040262393207,
      "qRMS": 396.1764560480101,
      "force": 7.380346334073806e-13
    },
    {
      "n": 384,
      "m": 0,
      "g": 0.5,
      "energy": -84.04169081298254,
      "pred": -84.04169081298255,
      "qRMS": 792.3529120960202,
      "force": 1.4760692668147612e-12
    },
    {
      "n": 384,
      "m": 0.25,
      "g": 0.25,
      "energy": -0.02244915818147555,
      "pred": -0.022449158181475543,
      "qRMS": 0.42381021174478284,
      "force": 8.881784197001252e-16
    },
    {
      "n": 384,
      "m": 0.25,
      "g": 0.5,
      "energy": -0.08987694998016513,
      "pred": -0.0898769499801651,
      "qRMS": 0.8476204234895657,
      "force": 1.7763568394002505e-15
    }
  ]
}
```

Replay (standalone JS):
```javascript
function experiment(){
 const N=24,J=1,c=1,T=32,M=256,phi=(1+Math.sqrt(5))/2,ka=[0,2,3,5,8,11,14,17,19,21],kb=Array.from({length:N},(_,k)=>k).filter(k=>!ka.includes(k));
 const d=Array.from({length:N},(_,k)=>2-2*Math.cos(2*Math.PI*k/N)),avg=x=>x.reduce((a,b)=>a+b,0)/x.length;
 function initial(power,kind){
  const y=new Float64Array(6*N);let seed=985120+kind*201;const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/2**32};
  for(const [ks,target,A,o] of [[ka,.65,.9,0],[kb,1.5,.1,2*N]]){
   function weights(z){const w=ks.map(k=>Math.exp(z*d[k])/(1+Math.min(k,N-k))**power),s=w.reduce((a,b)=>a+b,0);return w.map(x=>x/s)}
   let lo=-40,hi=40;for(let i=0;i<80;i++){let z=(lo+hi)/2,w=weights(z);if(w.reduce((a,b,j)=>a+b*d[ks[j]],0)>target)hi=z;else lo=z}
   const w=weights((lo+hi)/2);
   for(let j=0;j<ks.length;j++){let k=ks[j],ph=kind===0?2*Math.PI*(k+o/N)**2/phi**2:kind===1?2*Math.PI*Math.sqrt(2)*(k+o/N)**2:2*Math.PI*rnd(),r=Math.sqrt(A*w[j]);for(let n=0;n<N;n++){let a=2*Math.PI*k*n/N+ph;y[o+n]+=r*Math.cos(a);y[o+N+n]+=r*Math.sin(a)}}
  }return y
 }
 function inv(y,g,m){let A=0,D=0,H=0,B=0,Em=0,Q=0,P=0,C2=0;for(let n=0;n<N;n++){let j=(n+1)%N,a=y[n],b=y[N+n],u=y[2*N+n],v=y[3*N+n],q=y[4*N+n],p=y[5*N+n],C=a*u+b*v;
 A+=a*a+b*b+u*u+v*v;B+=u*u+v*v;D+=2*C;C2+=C*C;Q+=q;P+=p;for(let k=0;k<4;k++)H+=J*(y[k*N+j]-y[k*N+n])**2;
 let E=.5*(p*p+m*q*q+c*(y[4*N+j]-q)**2);Em+=E;H+=E+2*g*q*C}
 return [A/N,D/N,H/N,B/N,Em/N,Q/N,P/N,C2/N]}
 const ct=Array.from({length:M/2+1},(_,k)=>Float64Array.from({length:M},(_,i)=>Math.cos(2*Math.PI*k*i/M))),st=Array.from({length:M/2+1},(_,k)=>Float64Array.from({length:M},(_,i)=>Math.sin(2*Math.PI*k*i/M))),hann=Float64Array.from({length:M},(_,i)=>.5-.5*Math.cos(2*Math.PI*i/(M-1)));
 function spectrum(s){let P=new Float64Array(M/2+1);for(let n=0;n<N;n++){let mu=avg(s[n]),z=s[n].map((v,i)=>(v-mu)*hann[i]);for(let k=1;k<P.length;k++){let a=0,b=0;for(let i=0;i<M;i++){a+=z[i]*ct[k][i];b+=z[i]*st[k][i]}P[k]+=(a*a+b*b)*(k===M/2?1:2)}}let sum=P.reduce((a,b)=>a+b,0),rms=0,peak=1;for(let k=1;k<P.length;k++){P[k]/=sum;rms+=P[k]*(2*Math.PI*k/T)**2;if(P[k]>P[peak])peak=k}return {P:Array.from(P),rms:Math.sqrt(rms),peak:2*Math.PI*peak/T}}
 const cos=Array.from({length:N},(_,j)=>Array.from({length:N},(_,k)=>Math.cos(2*Math.PI*j*k/N)));
 function kernel(h,m){const K=Array.from({length:5},()=>new Float64Array(N));for(let j=0;j<N;j++)for(let k=0;k<N;k++){let w=Math.sqrt(m+c*d[k]),co=cos[j][k]/N,sw=w?Math.sin(w*h)/w:h;
 K[0][j]+=co*Math.cos(J*d[k]*h);K[1][j]+=-co*Math.sin(J*d[k]*h);K[2][j]+=co*Math.cos(w*h);K[3][j]+=co*sw;K[4][j]+=-co*w*w*sw}return K}
 function run(g,m,power,kind,dt){
  let y=initial(power,kind),tmp=new Float64Array(6*N),base=inv(y,g,m),signal=Array.from({length:N},()=>[]),e=0,a=0,zero=0,bmax=0,early=0;
  const w=1/(2-Math.cbrt(2)),v=1-2*w,hs=[w/2,(w+v)/2,(w+v)/2,w/2].map(x=>x*dt),kernels=hs.map(h=>kernel(h,m));
  function free(K){for(let n=0;n<N;n++){let ar=0,ai=0,br=0,bi=0,q=0,p=0;for(let j=0;j<N;j++){let k=(n-j+N)%N,x=K[0][k],z=K[1][k],u=K[2][k],v=K[3][k],w=K[4][k];ar+=x*y[j]-z*y[N+j];ai+=z*y[j]+x*y[N+j];br+=x*y[2*N+j]-z*y[3*N+j];bi+=z*y[2*N+j]+x*y[3*N+j];q+=u*y[4*N+j]+v*y[5*N+j];p+=w*y[4*N+j]+u*y[5*N+j]}tmp[n]=ar;tmp[N+n]=ai;tmp[2*N+n]=br;tmp[3*N+n]=bi;tmp[4*N+n]=q;tmp[5*N+n]=p}[y,tmp]=[tmp,y]}
  function interact(h){for(let n=0;n<N;n++){let ar=y[n],ai=y[N+n],br=y[2*N+n],bi=y[3*N+n],theta=g*y[4*N+n]*h,co=Math.cos(theta),si=Math.sin(theta);y[5*N+n]-=2*g*h*(ar*br+ai*bi);y[n]=co*ar+si*bi;y[N+n]=co*ai-si*br;y[2*N+n]=co*br+si*ai;y[3*N+n]=co*bi-si*ar}}
  const stride=Math.round(T/M/dt),steps=Math.round(T/dt);
  for(let i=0;i<=steps;i++){if(i%stride===0){let z=inv(y,g,m);e=Math.max(e,Math.abs(z[2]-base[2]));a=Math.max(a,Math.abs(z[0]-base[0]),Math.abs(z[1]-base[1]));zero=Math.max(zero,Math.abs(z[5]),Math.abs(z[6]));bmax=Math.max(bmax,z[3]);if(i<steps)for(let n=0;n<N;n++)signal[n].push(y[5*N+n])}if(i===steps)break;
  free(kernels[0]);interact(w*dt);free(kernels[1]);interact(v*dt);free(kernels[2]);interact(w*dt);free(kernels[3]);
  if(i===0)early=inv(y,g,m)[4]/(2*g*g*base[7]*dt*dt)}
  return {base,e,a,zero,bmax,early,...spectrum(signal)}
 }
 let rows=[],maxEnergy=0,maxAction=0,maxZero=0,maxMatch=0,maxTV=0,maxEarly=0,maxBranch=0,maxRMS=0;for(let g of [.25,.5])for(let m of [0,.25])for(let power of [0,2])for(let kind=0;kind<6;kind++){
  let a=run(g,m,power,kind,.025),b=run(g,m,power,kind,.0125),tv=.5*a.P.reduce((s,x,i)=>s+Math.abs(x-b.P[i]),0);
  maxEnergy=Math.max(maxEnergy,a.e,b.e);maxAction=Math.max(maxAction,a.a,b.a);maxZero=Math.max(maxZero,a.zero,b.zero);maxMatch=Math.max(maxMatch,Math.abs(b.base[0]-1),Math.abs(b.base[1]),Math.abs(b.base[2]-.735),Math.abs(b.base[3]-.1));maxTV=Math.max(maxTV,tv);maxEarly=Math.max(maxEarly,Math.abs(b.early-1));maxBranch=Math.max(maxBranch,Math.abs(a.bmax-b.bmax));maxRMS=Math.max(maxRMS,Math.abs(a.rms-b.rms));rows.push({g,m,power,kind,branch:b.bmax,rms:b.rms,peak:b.peak,tv,e:b.e,zero:b.zero})
 }
 const staticRows=[];let maxStatic=0,maxForce=0;for(let n of [12,24,48,96,192,384])for(let m of [0,.25])for(let g of [.25,.5]){let l=4*Math.sin(Math.PI/n)**2,aa=.9,bb=.1,amp=2*Math.sqrt(aa*bb),q=Array.from({length:n},(_,i)=>-g*amp*Math.cos(2*Math.PI*i/n)/(m+c*l)),p=Array.from({length:n},(_,i)=>amp*Math.cos(2*Math.PI*i/n)),mech=avg(q.map((v,i)=>.5*(m*v*v+c*(q[(i+1)%n]-v)**2))),int=avg(q.map((v,i)=>g*v*p[i])),energy=J*bb*l+mech+int,pred=J*bb*l-g*g*aa*bb/(m+c*l),force=Math.max(...q.map((v,i)=>Math.abs(m*v+c*(2*v-q[(i+n-1)%n]-q[(i+1)%n])+g*p[i])));maxStatic=Math.max(maxStatic,Math.abs(energy-pred)/Math.max(1,Math.abs(pred)));maxForce=Math.max(maxForce,force);staticRows.push({n,m,g,energy,pred,qRMS:Math.sqrt(avg(q.map(v=>v*v))),force})}
 let assertion=maxEnergy<1e-4&&maxAction<1e-9&&maxZero<1e-8&&maxMatch<1e-12&&maxTV<.02&&maxEarly<.06&&maxBranch<.02&&maxRMS<.02&&maxStatic<1e-9&&maxForce<1e-8;
 return {count:96,maxEnergy,maxAction,maxZero,maxMatch,maxTV,maxEarly,maxBranch,maxRMS,maxStatic,maxForce,assertion,rows,staticRows};
}
const r=experiment(); console.log(JSON.stringify(r,null,2)); if(!r.assertion)throw Error("certificate tolerance failure");
```

RESUME HERE / manager handoff: audit exact split and trial stability argument. SC98's failed receipt is preserved, not retroactively marked passed. SC99 independent integrator meets stated finite-window tolerances. Physical next step: use bounded local wave density or a saturation energy plus a mechanically stable reciprocal strain coupling (force must carry a spatial derivative), then test whether the infrared response survives with fixed microscopic units; derive stability before further size sweeps. No claim that ordinary wave mixing or an infrared divergence discovers prime/zeta physics. No user notification warranted.
