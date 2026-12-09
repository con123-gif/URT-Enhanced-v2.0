# NOV7 neutral 2/3/4-body reciprocal recycling and slow winding transport
Run 20261209T095318Z. CONDITIONAL construction; manager independently reproduce and audit before promotion. No RH work, no notification, no physical gate closure.

## Provenance
Read AGENTS a45bff80c17a9ffcfe344ffd61366806e726226d, Claude STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00, leading docs/RESEARCH_STATE, all seven named Dec8 source archives' report openings, and the relevant hidden-exchange/native-charge and original-action reports. Private Library search and listing recovered own 085104Z, 075438Z and 065554Z reports, hidden_selector 094231Z (autonomous resonant wave pump), independent_audit 094333Z (history Gram toron), and earlier sibling hidden_selector 054029Z/source_interactions 052020Z. Hidden-selector 094231Z guessed GitHub filename 404; private archive read instead. Full historical reconciliation, queue and fresh CI not performed. Original NOV7 source path research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py, verified git blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348. Execute geometry prefix only, excluding Delta and eta. No measured inputs, target comparison or fitted quantities.

## Derivation: reciprocal spectator recoil and actual reservoir energy
This extends prior 085104Z neutral pair scattering to include single-parent decay and inverse production with a propagating opposite-charge spectator, then both decays. Conditional assumptions: canonical external Lorentzian 3+1 kinematics, native 24-clock treated as internal winding, equal stripped unit cubic gains (original relative Delta weight not used), leading Born collision approximation, rapid angular/momentum/polarization mixing on each specified macro-shell. Mixing not derived from the native dynamics. Retain all eight active vertex bands and 24 windings, hidden quartet P3/P5. With canonical fields z=sqrt(2)phi, y=sqrt(2)chi, cubic vertex is 2sqrt(2)T/sqrt(24) from -sqrt(2)(chi† P_h(R phi)^2+h.c.), R=C Plinear, T_aij=sum_f Q_fa (RU)_fi (RU)_fj. Use particle squared masses A_i(m)=lambda_i+2r²[1-cos(theta-2pi m/24)], M_s(k)^2=mu_s+2r²[1-cos(2theta-2pi k/24)], mu=(18,16); conjugate opposite physical winding has same mass. These are hypotheses for physical masses, not original time identification.

Neutral system: total spatial momentum and winding zero, charge zero; +2 cluster type a=0,1 (P3/P5 parent) or 2 (two +1 atoms), -2 cluster b similarly, winding k,-k. Also neutral +1/-1 atom-pair reservoir containing all 8x8x24 species/windings. 217 macrostates. Parent decay allows 2->3->4 bodies and inverse; parent-antiparent annihilation to atom-antiatom couples the 24 winding blocks. These are a subset of possible neutral collisions, not a complete many-particle kinetic equation. Energy E=2 max M + min M3 - min M5=9.903332390751846, chosen from native spectral extrema so every parent pair opens, not uniquely physically selected. Volume V is an explicit test input (not fitted), with physical units fixed by assumed normalization. No bath temperature or flux assigned.

For parent at rest, ordered channels (i,m),(j,k-m), q=Kallen(M²,A_i,A_j)^(1/2)/(2M), with threshold indicator. G_sij=||T_sij||²/4 averages parent polarization. Integrated decay width Γ_s(k)=(8/24) sum_ijm G_sij q/(16pi M²), including identical daughter 1/2. In moving frame rate is Γ M/E_parent. Neutral Born pair exchange as previous 085104Z: t=M_a²+A_i-2E_a E_i+2p_h p_v z; amplitude (8/24) sum_j T_aij T_blj/(t-A_j(k-m)), sum virtual polarization indices. Compute angular mean C of full polarization-summed squared amplitude retaining interference. sigma*v_rel summed over final channels =sum C p_v/(16pi E *16 E_a E_b); divide by V for unit-normalized pair box rate. Integrate angular Gauss 16/32. No virtual pole for retained masses, numerical tmax tested. Contact rescattering, other annihilation/scattering channels and higher orders excluded.

## Microcanonical density and inverse rates
Use fixed-total-momentum classical state measure proportional to V^(n-1) prod(2E_i)dPhi_n, with common shell delta, natural units. Identical daughters divided by 2 per same-charge pair. Phase space factorization dPhi_n=dPhi_2(E;u,v)dPhi_a(u)dPhi_b(v) du²/(2pi) dv²/(2pi) for composite clusters only; parent masses fixed. Phi2=p/(4pi E). Daughter pair in rest frame energies e,f, relative momentum q, invariant mass u. Its boosted angle average 4E1E2=4(E_cluster² ef - P² q²/3)/u². Define f0(u)=sum_{ijm} (d_i d_j/2) Phi2(u)4ef/u², f1(u)=sum (d_i d_j/2) Phi2(u)4q²/(3u²). Then ordinary phase-space density for composite cluster at (Ec,P) is Ec² f0-P² f1, whereas parent factor is 8Ec. Multiply both factors by Phi2(E;u,v), integrate over appropriate invariant mass squared with 1/(2pi) per variable, and multiply by V^(n-1). This gives D_x for every macrostate; atom reservoir D is sum over all distinguishable opposite-charge pairs. The same integral weighted by MΓ/Ec gives forward decay flux D_x F_xy. Reverse rate is integrated inverse golden-rule flux D_x F_xy / D_y, by Hermiticity and same energy shell under the stated rapid mixing and Born assumptions (not independent inverse quadrature). Analogous neutral annihilation edge from HH to atom-pair reservoir. This is a constructive collision closure, not a derivation of its rapid-mixing premise. All states have exactly E, charge/winding zero; no energy source needed. Hidden energy observable is integrated sum of individual parent energies, bath energy E minus hidden energy, and parent covariance computed directly from macrostate probabilities rather than product closure.

Columns L_yx=F_xy, L_xy=D_x F_xy/D_y, diagonals negative exits. π=D/sum D, exact detailed balance. Symmetric H=diag(π)^(-1/2) L diag(π)^(1/2); nonpositive and kernel one-dimensional if graph connected. Dirichlet form -sum_edges π_x F_xy(f_x-f_y)^2, hence unique stable π with spectral gap. Numerical connectivity and all final assertions passed. Midpoint invariant-mass quadratures 128/256/512, all DOS positive. Max relative discrepancy 256 vs 512=.0016456393, angular 16/32 relative discrepancy 9.50714e-10. Widths P3 .01465661-.01838403, P5 .00110621-.00123038, relative .06637-.08238. Four inequivalent equal-energy starts HH33, HH55, four atoms, neutral atom pair converge at 20 gap-times TV <=1.7e-9. Energy residual <=2.7e-14 in final computation. Initial run failed norm tolerance at V=4 from multiplying numerical stationary eigenvalue error by huge time; corrected by exact analytic null vector and symmetric orthogonal-complement eigensolve, reran, did not loosen tolerance. Numerical gaps not interval certified.

At V=.25,1,4: predicted conditional hidden P5 fraction .5945311111,.6051693831,.6083876701; mean hidden counts .2188941981,.1509394539,.04631046877. At V=1 hidden energy .70128907, bath 9.20204332, covariance N3,N5=-.0034061550. Model supports self-consistent energy-conserving relaxation and reservoir recycling, but not a selected universal physical occupation. No target used in computing these numbers.

## Constructive repair: emergent separated winding kinetics
Remove only neutral annihilation as control, leaving 25 connected components: 24 nine-state reciprocal decay/recombination blocks and isolated atom-pair reservoir. Restore the original rates. Let B have orthonormal columns sqrt(π_x/π_block) within each block, plus reservoir unit vector. H0 B=0 exactly in theory. Project H_eff=B†HB, a 25-state symmetric star whose forward block rate is a_k=sum_{HH in k}π(HH|k) Γ_ann/V and reverse fixed by block weights. This is the Galerkin approximation of rapid intra-block recycling and slow winding redistribution, not an additional chosen transition rate. By Rayleigh-Ritz g_eff>=g_full; under finite fast gap and small cross coupling, standard Schur elimination gives eigenvalue corrections of order ||(I-BB†)HB||² / fast gap for modes much slower than fast block; no uniform volume limit asserted here. At V=.25,1,4,16 fast gaps .00113421,.00109273,.00105815,.00104911 and exact computed full slow gaps 3.20553e-7,7.49678e-9,1.32586e-10,2.14110e-12. Relative star gap errors .0012208,.0003063,.00007584,.00001796. Cross coupling / fast gap .00511,.0007885,.0001889,.00004737. Thus the actual amplitudes give a metastable memory mechanism: internal energy/particle recycling is much faster than neutral transport between windings. First-event neutral annihilation probability at V=1 ranges 5.23196e-5 to 3.68008e-4 (competing rates for two moving parent decays); not a stationary reverse amplitude. This follows from rate competition, not a selected initial condition. A mechanism to autonomously populate coherent resonant P3 daughter correlations remains required; incoherent macro-shell mixing destroys them. Next: replace each block with invariant-mass/polarization-resolved coherent recycling (sibling 094231Z pump), derive intercluster collisions from actual amplitudes that break separate pair invariant masses, test slow-manifold survival and winding selection in wavepacket continuum, and independently derive time/relative gain normalization. Do not infer a fundamental attractor from this conditional test. No Q161 charge gate closure, laboratory validation, manager reproduction or CI.

## Reproduction
Python NumPy SciPy git. `git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py`; `OPENBLAS_NUM_THREADS=1 python -u certificate.py nov7.py`. Exact final stdout in results.txt. Archive code.tgz SHA256 4610d0508d154b59bd2ffe9a1d0f2212648c9ceb18496edd23a89fe2eb4fc82d. Manager: audit phase-space normalization, inverse flux and mixing hypothesis, and verify reduced-star result independently. No original files, RH archive or schedules changed.

## Reproduction payload
Save the base64 lines between the markers into code.b64; base64 -d code.b64 > code.tgz; sha256sum code.tgz; tar xzf code.tgz.
BEGIN_PAYLOAD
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

END_PAYLOAD
