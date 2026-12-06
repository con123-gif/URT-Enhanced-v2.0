# PSI106 — finite-duration loading of long-lived wave modes: an exact projection bound
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped delay-line theorem and executed finite certificate. P1/G1 OPEN. Manager handoff; no substantial fundamental discovery notification.

Preflight: root AGENTS.md, openings of RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL, current BOARD tail through M118 (blob f420bad6), SPIRAL_INTERACTIONS tail, exact PSI105 commit 2f3a88d80ebaeec925b56139c855a898ea037d7d. Prior native CI summary a9ec07fe, 16:15:34Z, PASS for prior native checks only. Recovered chat summaries PSI77 already show detuning-squared late escaping energy, PSI69 ensemble dependence, SC62 dark modes inaccessible from incoming radiation. Full historical transcripts and raw certificates not exhaustively retrieved. Distinct result below is an exact optimal finite-duration single-mode projection bound for arbitrary incident waveform, including attenuation, with full time-domain energy accounting; not a repeat of pole-width fits. No old project, gate, registry, workflow or schedule changes.

## Exact model and theorem
Use PSI105 equal-impedance three-port S=2J/3-I, two delay arms of durations tau1=N dt, tau2=M dt, with dt=1/N in units of measured tau1. This is exact for piecewise-constant complex traveling-wave signals, integer sample delays, and lossless uniform propagation. State x contains the N+M outgoing history bins, newest first in each arm; normalize each bin by sqrt(dt) so its squared modulus is physical energy. Incoming/outgoing lead bins a,y have the same normalization. One step applies orthogonal S to a and the two oldest internal bins, and shifts the other internal bins by one. Therefore [x_next,y]=U[x,a] for a unitary (real orthogonal) finite matrix U=[[A,b],[d,e]]. Both U*U=I and UU*=I hold; in particular AA*+bb*=I. This is a conservative model, not a stochastic ensemble.

For a normalized left eigenvector w, A*w=conj(lambda)w, one has exactly |w*b|²=1-|lambda|². Its projection z=w*x obeys z_next=lambda z+(w*b)a. Starting from rest and using L input samples of total incident energy E_in=sum |a_j|², Cauchy-Schwarz gives

|z_L|² / E_in <= 1-|lambda|^(2L) = 1-exp(-2 kappa Tload),

where lambda=exp(s dt), kappa=-Re(s)>=0, Tload=L dt. Equality is attained by the conjugated impulse-response weighting a_j proportional conj(lambda)^(L-1-j), if the overlap is nonzero. For a dark mode |lambda|=1, overlap vanishes identically and no finite incident pulse can excite this projection. A direct internal preparation x=w would instead have unit projection. This projection is a norm-one linear observable, not an orthogonal decomposition of total energy: nonnormal right modes may overlap, and |z|²<=||x||². Do not infer total ringdown from a single mode or sum such bounds without a frame estimate.

After T_wait with no incident field, the maximum possible delayed projection energy fraction is [1-exp(-2 kappa Tload)] exp(-2 kappa T_wait). Optimizing over all kappa>=0 gives for T_wait>0 the exact envelope Tload/(Tload+T_wait) * [T_wait/(Tload+T_wait)]^(T_wait/Tload), asymptotic Tload/(e T_wait) at fixed loading time and large wait. Thus an arbitrarily narrow resonance cannot itself yield large late *externally prepared* projection with fixed incident energy and finite loading time, even with optimally matched pulse. This is a constraint on access, not a universal total-energy tail. Substituting the PSI105 golden or sqrt2 near-dark kappa~C/q² gives optimal projection loading O(Tload/q²) for fixed Tload; narrowness competes with access. An ordinary non-golden rational or random geometry is subject to the identical bound.

Uniform amplitude attenuation g>=0 per unit propagation time modifies the step to x_next=r A x+b a, y=r d x+e a, r=exp(-g dt). Exact energy budget E_next+|y|²=r² E+|a|²; heat=(1-r²)E. The same w gives lambda_g=r lambda and overlap unchanged. Exact optimum loading fraction is (1-|lambda|²)*(1-|lambda_g|^(2L))/(1-|lambda_g|²), with the geometric-sum limit at unit modulus. Source-free wait multiplies by |lambda_g|^(2K), K=T_wait/dt. In particular attenuation cannot improve this optimal delayed projection and adds at least exp(-2g T_wait) suppression relative to lossless bound. A finite bandwidth/pulse-shape restriction can only lower the unrestricted optimal bound. Our matched pulse is complex-valued and phase-sensitive, not a claim of real-valued single-channel optimal control without a quadrature receiver.

Derive w without numerical eigensolver: within each arm w_j=conj(lambda)^j w0 (j=0..N_i-1). Last-bin equation B^T w0=diag(conj(lambda)^N,conj(lambda)^M)w0, B=[[-1,2],[2,-1]]/3. Use w0=(2/3,conj(lambda)^N+1/3), normalize full vector. This recovers PSI105 characteristic D. Near odd pairs use its centered pole equation and complex Newton, independently check full adjoint residual and |w*b|² identity.

Physical discriminator: two equal-impedance stubs, calibrated delays and loss, one lead, I/Q pulse source, directional internal probes. Prepare fixed incident energy with pulse lengths 8 and 32 measured tau1 units; compare time-reversed matched and smooth sinusoidal-envelope carrier pulses, also baseband pulse. Measure w-weighted complex field integral and total internal energy separately, emitted energy and material heat. Predict the exact duration dependence and exponential post-drive projection, with strict suppression of exact dark-mode access. Vary delay ratio and attenuation, not fit constants. The rational delay approximations are exact finite geometries, not asymptotic irrational results; no zeta amplitudes or prime delays inserted. Samples are mathematical simulations, not laboratory measurements. No independent audit, CI replay, dispersion, arbitrary real-pulse optimum or total-energy uniform decay theorem. Related loading limits are standard control/passivity physics; no scientific novelty or RH law claimed.

## Executed certificate
Executed the following standalone JavaScript in local tool runtime. 6 geometries x 8 input/attenuation/duration cases = 48 complete time-domain trajectories. Integer-bin delay recurrence with independent direct history projections and stored-energy sums at three snapshots; incident energy normalized to one. Golden and sqrt2 rational approximations, generic 2^(2/3) approximation, fixed finite random control 173/101 (selected by investigator, not a random ensemble), exact dark odd/odd and opposite-parity controls. All assertions passed. Numerical Newton is not interval-enclosed; exact dark case has roundoff-level overlap. No pure modal-energy identification.
Raw measured results:
```json
[
 {
  "name": "golden approximation",
  "N": 144,
  "M": 233,
  "q": 13,
  "p": 21,
  "k": 0.00033152734135028747,
  "omega": 40.79903718126026,
  "delta": -0.04166568506087164,
  "loss": 0.0000046045358067353425,
  "adjointResidual": 8.995611769668935e-16,
  "runs": [
   {
    "kind": "matched",
    "load": 8,
    "hold": 1000,
    "g": 0,
    "bound": 0.0052903937754699565,
    "records": [
     {
      "t": 0,
      "project": 0.005290393775470068,
      "energy": 0.08063009390958119
     },
     {
      "t": 500,
      "project": 0.0037975850040727456,
      "energy": 0.0037992010780046746
     },
     {
      "t": 1000,
      "project": 0.002726007264341339,
      "energy": 0.002727135259672273
     }
    ],
    "maxbal": 2.19824158875781e-14,
    "maxproj": 3.7130487314834684e-13,
    "maxstate": 4.484260185400046e-16
   },
   {
    "kind": "smooth",
    "load": 8,
    "hold": 1000,
    "g": 0,
    "bound": 0.0052903937754699565,
    "records": [
     {
      "t": 0,
      "project": 0.003526925859350109,
      "energy": 0.003990302569498546
     },
     {
      "t": 500,
      "project": 0.002531720949780101,
      "energy": 0.0025327584589891292
     },
     {
      "t": 1000,
      "project": 0.001817336463300795,
      "energy": 0.0018180812148252334
     }
    ],
    "maxbal": 9.547918011776346e-15,
    "maxproj": 3.0115999111451805e-13,
    "maxstate": 5.637851296924623e-17
   },
   {
    "kind": "baseband",
    "load": 8,
    "hold": 1000,
    "g": 0,
    "bound": 0.0052903937754699565,
    "records": [
     {
      "t": 0,
      "project": 5.00947763675261e-16,
      "energy": 0.06548278196492566
     },
     {
      "t": 500,
      "project": 3.5959359409275645e-16,
      "energy": 4.456096449895993e-12
     },
     {
      "t": 1000,
      "project": 2.581258217146511e-16,
      "energy": 1.346959175733351e-14
     }
    ],
    "maxbal": 4.709566070459914e-13,
    "maxproj": 8.283650342294756e-17,
    "maxstate": 5.134781488891349e-16
   },
   {
    "kind": "matched",
    "load": 8,
    "hold": 1000,
    "g": 0.002,
    "bound": 0.00520678915530827,
    "records": [
     {
      "t": 0,
      "project": 0.005206789155308352,
      "energy": 0.08161370941373397
     },
     {
      "t": 500,
      "project": 0.0005058252826452901,
      "energy": 0.0005060405604458018
     },
     {
      "t": 1000,
      "project": 0.000049139538577690134,
      "energy": 0.000049159872638244855
     }
    ],
    "maxbal": 1.532107773982716e-14,
    "maxproj": 4.8179032588845185e-14,
    "maxstate": 8.243405957841787e-15
   },
   {
    "kind": "smooth",
    "load": 8,
    "hold": 1000,
    "g": 0.002,
    "bound": 0.00520678915530827,
    "records": [
     {
      "t": 0,
      "project": 0.003471030959181566,
      "energy": 0.003933975359556859
     },
     {
      "t": 500,
      "project": 0.00033720113559975655,
      "energy": 0.0003373393219517778
     },
     {
      "t": 1000,
      "project": 0.00003275816527910655,
      "energy": 0.00003277158970216298
     }
    ],
    "maxbal": 2.6201263381153694e-14,
    "maxproj": 3.941884526189365e-14,
    "maxstate": 8.782037597132586e-15
   },
   {
    "kind": "baseband",
    "load": 8,
    "hold": 1000,
    "g": 0.002,
    "bound": 0.00520678915530827,
    "records": [
     {
      "t": 0,
      "project": 4.945296603323056e-16,
      "energy": 0.06486669106881866
     },
     {
      "t": 500,
      "project": 4.804219972350083e-17,
      "energy": 5.941223389625032e-13
     },
     {
      "t": 1000,
      "project": 4.667167908895697e-18,
      "energy": 2.430641677887717e-16
     }
    ],
    "maxbal": 3.5715874702191286e-13,
    "maxproj": 9.325354505062442e-17,
    "maxstate": 2.7644553313166398e-14
   },
   {
    "kind": "matched",
    "load": 32,
    "hold": 1000,
    "g": 0,
    "bound": 0.020994236996538854,
    "records": [
     {
      "t": 0,
      "project": 0.020994236996539895,
      "energy": 0.03969612314054383
     },
     {
      "t": 500,
      "project": 0.015070220284863843,
      "energy": 0.01507644171666511
     },
     {
      "t": 1000,
      "project": 0.010817803927418306,
      "energy": 0.010822250518818792
     }
    ],
    "maxbal": 7.105427357601002e-15,
    "maxproj": 7.466695119879531e-13,
    "maxstate": 1.3530843112619095e-16
   },
   {
    "kind": "smooth",
    "load": 32,
    "hold": 1000,
    "g": 0,
    "bound": 0.020994236996538854,
    "records": [
     {
      "t": 0,
      "project": 0.013995946927311232,
      "energy": 0.014002868476387135
     },
     {
      "t": 500,
      "project": 0.010046662011322646,
      "energy": 0.010050779172194643
     },
     {
      "t": 1000,
      "project": 0.007211760525669863,
      "energy": 0.007214715932965695
     }
    ],
    "maxbal": 1.7763568394002505e-14,
    "maxproj": 6.077649607205983e-13,
    "maxstate": 1.734723475976807e-17
   }
  ]
 },
 {
  "name": "sqrt2 approximation",
  "N": 169,
  "M": 239,
  "q": 5,
  "p": 7,
  "k": 0.0017677742432904895,
  "omega": 15.615549477297487,
  "delta": -0.09239978392911088,
  "loss": 0.000020920186415889476,
  "adjointResidual": 2.309724214262959e-16,
  "runs": [
   {
    "kind": "matched",
    "load": 8,
    "hold": 282.84023668639054,
    "g": 0,
    "bound": 0.02788812935927927,
    "records": [
     {
      "t": 0,
      "project": 0.027888129359279545,
      "energy": 0.09927268626619608
     },
     {
      "t": 141.42011834319527,
      "project": 0.01691504465028355,
      "energy": 0.016951277609894285
     },
     {
      "t": 282.84023668639054,
      "project": 0.010259516937656555,
      "energy": 0.010281183240714798
     }
    ],
    "maxbal": 7.882583474838611e-15,
    "maxproj": 3.296551577664062e-15,
    "maxstate": 2.7755575615628914e-16
   },
   {
    "kind": "smooth",
    "load": 8,
    "hold": 282.84023668639054,
    "g": 0,
    "bound": 0.02788812935927927,
    "records": [
     {
      "t": 0,
      "project": 0.0185915880011953,
      "energy": 0.018986732276985642
     },
     {
      "t": 141.42011834319527,
      "project": 0.011276394236003287,
      "energy": 0.011299752173259405
     },
     {
      "t": 282.84023668639054,
      "project": 0.0068394946659528395,
      "energy": 0.006853661894037122
     }
    ],
    "maxbal": 1.3988810110276972e-14,
    "maxproj": 2.6120120267701262e-15,
    "maxstate": 3.0184188481996443e-16
   },
   {
    "kind": "baseband",
    "load": 8,
    "hold": 282.84023668639054,
    "g": 0,
    "bound": 0.02788812935927927,
    "records": [
     {
      "t": 0,
      "project": 4.002187409580133e-12,
      "energy": 0.05025479305127053
     },
     {
      "t": 141.42011834319527,
      "project": 2.4274549883961857e-12,
      "energy": 7.634158572460322e-12
     },
     {
      "t": 282.84023668639054,
      "project": 1.4723292834129196e-12,
      "energy": 2.9520350532509325e-12
     }
    ],
    "maxbal": 1.3389289676979388e-13,
    "maxproj": 2.221329840476077e-17,
    "maxstate": 9.506284648352903e-16
   },
   {
    "kind": "matched",
    "load": 8,
    "hold": 282.84023668639054,
    "g": 0.002,
    "bound": 0.027449035998518386,
    "records": [
     {
      "t": 0,
      "project": 0.02744903599851872,
      "energy": 0.09982132657414772
     },
     {
      "t": 141.42011834319527,
      "project": 0.009456032429132417,
      "energy": 0.009476289017501199
     },
     {
      "t": 282.84023668639054,
      "project": 0.003257547890047185,
      "energy": 0.0032644274698684843
     }
    ],
    "maxbal": 1.0436096431476471e-14,
    "maxproj": 1.4072092234069365e-14,
    "maxstate": 2.1859250520783746e-14
   },
   {
    "kind": "smooth",
    "load": 8,
    "hold": 282.84023668639054,
    "g": 0.002,
    "bound": 0.027449035998518386,
    "records": [
     {
      "t": 0,
      "project": 0.018297129780948714,
      "energy": 0.018690721357943692
     },
     {
      "t": 141.42011834319527,
      "project": 0.006303254240988009,
      "energy": 0.006316310809829454
     },
     {
      "t": 282.84023668639054,
      "project": 0.0021714342359806563,
      "energy": 0.0021759321127390947
     }
    ],
    "maxbal": 8.43769498715119e-15,
    "maxproj": 1.1004465681739463e-14,
    "maxstate": 1.582588227133641e-14
   },
   {
    "kind": "baseband",
    "load": 8,
    "hold": 282.84023668639054,
    "g": 0.002,
    "bound": 0.027449035998518386,
    "records": [
     {
      "t": 0,
      "project": 3.9440514329819116e-12,
      "energy": 0.0497893581301634
     },
     {
      "t": 141.42011834319527,
      "project": 1.358702660969322e-12,
      "energy": 4.279195821362432e-12
     },
     {
      "t": 282.84023668639054,
      "project": 4.680651234661848e-13,
      "energy": 9.384756058285423e-13
     }
    ],
    "maxbal": 2.324807013565078e-13,
    "maxproj": 1.6418399901023103e-17,
    "maxstate": 1.9963197761541096e-14
   },
   {
    "kind": "matched",
    "load": 32,
    "hold": 282.84023668639054,
    "g": 0,
    "bound": 0.1069721857110462,
    "records": [
     {
      "t": 0,
      "project": 0.10697218571104745,
      "energy": 0.12242083109194761
     },
     {
      "t": 141.42011834319527,
      "project": 0.06488206054733854,
      "energy": 0.06501663149589809
     },
     {
      "t": 282.84023668639054,
      "project": 0.039353050074527635,
      "energy": 0.039434621368699935
     }
    ],
    "maxbal": 4.551914400963142e-15,
    "maxproj": 9.210095062679096e-15,
    "maxstate": 4.718447854656915e-16
   },
   {
    "kind": "smooth",
    "load": 32,
    "hold": 282.84023668639054,
    "g": 0,
    "bound": 0.1069721857110462,
    "records": [
     {
      "t": 0,
      "project": 0.07128422239813632,
      "energy": 0.07143545700203738
     },
     {
      "t": 141.42011834319527,
      "project": 0.04323616651340599,
      "energy": 0.04332572523157446
     },
     {
      "t": 282.84023668639054,
      "project": 0.026224121297616067,
      "energy": 0.02627844152907602
     }
    ],
    "maxbal": 9.325873406851315e-15,
    "maxproj": 7.593635855104328e-15,
    "maxstate": 3.642919299551295e-16
   }
  ]
 },
 {
  "name": "generic 2^(2/3) approximation",
  "N": 80,
  "M": 127,
  "q": 17,
  "p": 27,
  "k": 0.00004450870972234197,
  "omega": 53.42225196381698,
  "delta": 0.01517677610430197,
  "loss": 0.000001112717123988391,
  "adjointResidual": 1.1792831494714623e-15,
  "runs": [
   {
    "kind": "matched",
    "load": 8,
    "hold": 1000,
    "g": 0,
    "bound": 0.0007118858445085741,
    "records": [
     {
      "t": 0,
      "project": 0.0007118858445079321,
      "energy": 0.07684958318924072
     },
     {
      "t": 500,
      "project": 0.0006808955098872565,
      "energy": 0.0006809927167709748
     },
     {
      "t": 1000,
      "project": 0.0006512542691518982,
      "energy": 0.0006512938621919881
     }
    ],
    "maxbal": 1.2656542480726785e-14,
    "maxproj": 1.9247614962646227e-13,
    "maxstate": 9.71445146547012e-17
   },
   {
    "kind": "smooth",
    "load": 8,
    "hold": 1000,
    "g": 0,
    "bound": 0.0007118858445085741,
    "records": [
     {
      "t": 0,
      "project": 0.00047459055494276166,
      "energy": 0.0009042375480065498
     },
     {
      "t": 500,
      "project": 0.00045393033221326554,
      "energy": 0.000453955123653577
     },
     {
      "t": 1000,
      "project": 0.0004341695053920686,
      "energy": 0.000434193217475152
     }
    ],
    "maxbal": 5.773159728050814e-15,
    "maxproj": 1.5756723381536077e-13,
    "maxstate": 1.371515748194163e-16
   },
   {
    "kind": "baseband",
    "load": 8,
    "hold": 1000,
    "g": 0,
    "bound": 0.0007118858445085741,
    "records": [
     {
      "t": 0,
      "project": 1.7906941031950634e-18,
      "energy": 0.06297385819463291
     },
     {
      "t": 500,
      "project": 1.7127403883882479e-18,
      "energy": 1.2175159724740452e-13
     },
     {
      "t": 1000,
      "project": 1.6381801226321263e-18,
      "energy": 3.298951726087087e-15
     }
    ],
    "maxbal": 2.7056135110115065e-13,
    "maxproj": 5.31926570940612e-17,
    "maxstate": 2.220446049250313e-16
   },
   {
    "kind": "matched",
    "load": 8,
    "hold": 1000,
    "g": 0.002,
    "bound": 0.0007006350464623799,
    "records": [
     {
      "t": 0,
      "project": 0.0007006350464617469,
      "energy": 0.07788384825359483
     },
     {
      "t": 500,
      "project": 0.00009069284098376297,
      "energy": 0.00009070580951985975
     },
     {
      "t": 1000,
      "project": 0.000011739623142238314,
      "energy": 0.000011740337207968118
     }
    ],
    "maxbal": 1.4432899320127035e-14,
    "maxproj": 3.8681457658360253e-14,
    "maxstate": 3.677613769070831e-15
   },
   {
    "kind": "smooth",
    "load": 8,
    "hold": 1000,
    "g": 0.002,
    "bound": 0.0007006350464623799,
    "records": [
     {
      "t": 0,
      "project": 0.0004670732881109836,
      "energy": 0.0008965038890996586
     },
     {
      "t": 500,
      "project": 0.00006045972672981683,
      "energy": 0.00006046302874259451
     },
     {
      "t": 1000,
      "project": 0.000007826134889939495,
      "energy": 0.000007826562312773792
     }
    ],
    "maxbal": 7.216449660063518e-15,
    "maxproj": 3.146647684631286e-14,
    "maxstate": 3.808043290420837e-15
   },
   {
    "kind": "baseband",
    "load": 8,
    "hold": 1000,
    "g": 0.002,
    "bound": 0.0007006350464623799,
    "records": [
     {
      "t": 0,
      "project": 1.794321062341225e-18,
      "energy": 0.062383763387357585
     },
     {
      "t": 500,
      "project": 2.3226369125151453e-19,
      "energy": 1.6233875855743095e-14
     },
     {
      "t": 1000,
      "project": 3.006508755642868e-20,
      "energy": 5.953050839960682e-17
     }
    ],
    "maxbal": 1.4011014570769476e-13,
    "maxproj": 5.469181360174907e-17,
    "maxstate": 1.1435297153639112e-14
   },
   {
    "kind": "matched",
    "load": 32,
    "hold": 1000,
    "g": 0,
    "bound": 0.002844504132125977,
    "records": [
     {
      "t": 0,
      "project": 0.0028445041321235555,
      "energy": 0.021925606224925495
     },
     {
      "t": 500,
      "project": 0.002720675100313783,
      "energy": 0.0027208616112898106
     },
     {
      "t": 1000,
      "project": 0.0026022366843746723,
      "energy": 0.0026023852747761554
     }
    ],
    "maxbal": 8.104628079763643e-15,
    "maxproj": 3.900257730458423e-13,
    "maxstate": 2.0816681711721685e-17
   },
   {
    "kind": "smooth",
    "load": 32,
    "hold": 1000,
    "g": 0,
    "bound": 0.002844504132125977,
    "records": [
     {
      "t": 0,
      "project": 0.001896335572628059,
      "energy": 0.001896894615019717
     },
     {
      "t": 500,
      "project": 0.001813782907193981,
      "energy": 0.0018138819665118153
     },
     {
      "t": 1000,
      "project": 0.0017348239846968888,
      "energy": 0.0017349187316887612
     }
    ],
    "maxbal": 1.0658141036401503e-14,
    "maxproj": 3.194275098005818e-13,
    "maxstate": 6.505213034913027e-17
   }
  ]
 },
 {
  "name": "random finite ratio",
  "N": 101,
  "M": 173,
  "q": 31,
  "p": 53,
  "k": 0.0024215682153901517,
  "omega": 97.27467913997339,
  "delta": -0.11465666618940656,
  "loss": 0.00004795069617792612,
  "adjointResidual": 2.9323477473722716e-15,
  "runs": [
   {
    "kind": "matched",
    "load": 8,
    "hold": 206.47524752475246,
    "g": 0,
    "bound": 0.0380041011221372,
    "records": [
     {
      "t": 0,
      "project": 0.038004101122136626,
      "energy": 0.11173693678046541
     },
     {
      "t": 103.23762376237623,
      "project": 0.023050793211546607,
      "energy": 0.023128821516140898
     },
     {
      "t": 206.47524752475246,
      "project": 0.013981098144483327,
      "energy": 0.01402504636295049
     }
    ],
    "maxbal": 5.218048215738236e-15,
    "maxproj": 3.7479424281148846e-13,
    "maxstate": 1.6653345369377348e-16
   },
   {
    "kind": "smooth",
    "load": 8,
    "hold": 206.47524752475246,
    "g": 0,
    "bound": 0.0380041011221372,
    "records": [
     {
      "t": 0,
      "project": 0.025334793385904258,
      "energy": 0.0260250460213508
     },
     {
      "t": 103.23762376237623,
      "project": 0.015366422732086507,
      "energy": 0.015413420254524947
     },
     {
      "t": 206.47524752475246,
      "project": 0.009320263401578018,
      "energy": 0.009348769546017635
     }
    ],
    "maxbal": 4.440892098500626e-15,
    "maxproj": 3.075225981318637e-13,
    "maxstate": 9.540979117872439e-17
   },
   {
    "kind": "baseband",
    "load": 8,
    "hold": 206.47524752475246,
    "g": 0,
    "bound": 0.0380041011221372,
    "records": [
     {
      "t": 0,
      "project": 1.4050097441686247e-16,
      "energy": 0.07401087752038321
     },
     {
      "t": 103.23762376237623,
      "project": 8.521866953191634e-17,
      "energy": 5.04803360403518e-10
     },
     {
      "t": 206.47524752475246,
      "project": 5.168805131921489e-17,
      "energy": 1.897191218963964e-10
     }
    ],
    "maxbal": 8.215650382226158e-15,
    "maxproj": 1.163235887106099e-16,
    "maxstate": 2.4620832771185374e-16
   },
   {
    "kind": "matched",
    "load": 8,
    "hold": 206.47524752475246,
    "g": 0.002,
    "bound": 0.03740707504749458,
    "records": [
     {
      "t": 0,
      "project": 0.03740707504749393,
      "energy": 0.11222820171699695
     },
     {
      "t": 103.23762376237623,
      "project": 0.015012984608261866,
      "energy": 0.015063811578882796
     },
     {
      "t": 206.47524752475246,
      "project": 0.006025322925188127,
      "energy": 0.006044264054451888
     }
    ],
    "maxbal": 1.0880185641326534e-14,
    "maxproj": 2.1120504548153384e-13,
    "maxstate": 2.2180174363839456e-14
   },
   {
    "kind": "smooth",
    "load": 8,
    "hold": 206.47524752475246,
    "g": 0.002,
    "bound": 0.03740707504749458,
    "records": [
     {
      "t": 0,
      "project": 0.024933869604230288,
      "energy": 0.025621040380715172
     },
     {
      "t": 103.23762376237623,
      "project": 0.010006978629508731,
      "energy": 0.010037584532634916
     },
     {
      "t": 206.47524752475246,
      "project": 0.004016208590200336,
      "energy": 0.0040284922153315215
     }
    ],
    "maxbal": 8.104628079763643e-15,
    "maxproj": 1.7257217803114326e-13,
    "maxstate": 1.597333376679444e-14
   },
   {
    "kind": "baseband",
    "load": 8,
    "hold": 206.47524752475246,
    "g": 0.002,
    "bound": 0.03740707504749458,
    "records": [
     {
      "t": 0,
      "project": 1.3842792752707222e-16,
      "energy": 0.07330566354238204
     },
     {
      "t": 103.23762376237623,
      "project": 5.555677258700953e-17,
      "energy": 3.2906690000572763e-10
     },
     {
      "t": 206.47524752475246,
      "project": 2.229719834212451e-17,
      "energy": 8.183290158821605e-11
     }
    ],
    "maxbal": 4.551914400963142e-15,
    "maxproj": 1.3026390625153927e-16,
    "maxstate": 1.7458257062230587e-14
   },
   {
    "kind": "matched",
    "load": 32,
    "hold": 206.47524752475246,
    "g": 0,
    "bound": 0.1435680073115604,
    "records": [
     {
      "t": 0,
      "project": 0.14356800731156213,
      "energy": 0.15922352106842627
     },
     {
      "t": 103.23762376237623,
      "project": 0.08707892965806531,
      "energy": 0.08734678413024684
     },
     {
      "t": 206.47524752475246,
      "project": 0.05281636300724438,
      "energy": 0.05297813490142582
     }
    ],
    "maxbal": 5.218048215738236e-15,
    "maxproj": 7.726157683626337e-13,
    "maxstate": 4.718447854656915e-16
   },
   {
    "kind": "smooth",
    "load": 32,
    "hold": 206.47524752475246,
    "g": 0,
    "bound": 0.1435680073115604,
    "records": [
     {
      "t": 0,
      "project": 0.09563504521902197,
      "energy": 0.09593449162074762
     },
     {
      "t": 103.23762376237623,
      "project": 0.05800594109661586,
      "energy": 0.05818335223914917
     },
     {
      "t": 206.47524752475246,
      "project": 0.035182596450896324,
      "energy": 0.03529020240979323
     }
    ],
    "maxbal": 1.3322676295501878e-14,
    "maxproj": 6.323207932291129e-13,
    "maxstate": 4.649058915617843e-16
   }
  ]
 },
 {
  "name": "exact dark odd/odd",
  "N": 60,
  "M": 100,
  "q": 3,
  "p": 5,
  "k": 0,
  "omega": 9.424777960769378,
  "delta": 0,
  "loss": 0,
  "adjointResidual": 5.72889117377131e-16,
  "runs": [
   {
    "kind": "matched",
    "load": 8,
    "hold": 1000,
    "g": 0,
    "bound": 0,
    "records": [
     {
      "t": 0,
      "project": 2.634560657111733e-31,
      "energy": 0.07537173388886016
     },
     {
      "t": 500,
      "project": 6.302764954018836e-34,
      "energy": 8.690070000833771e-34
     },
     {
      "t": 1000,
      "project": 6.302764954018759e-34,
      "energy": 8.690070000833663e-34
     }
    ],
    "maxbal": 9.547918011776346e-15,
    "maxproj": 3.717520075397488e-15,
    "maxstate": 8.743006318923108e-16
   },
   {
    "kind": "smooth",
    "load": 8,
    "hold": 1000,
    "g": 0,
    "bound": 0,
    "records": [
     {
      "t": 0,
      "project": 2.1165437002127624e-34,
      "energy": 0.00048643988333348543
     },
     {
      "t": 500,
      "project": 2.6294208196298214e-34,
      "energy": 5.676862559151306e-34
     },
     {
      "t": 1000,
      "project": 2.6294208196297936e-34,
      "energy": 5.676862559151257e-34
     }
    ],
    "maxbal": 8.770761894538737e-15,
    "maxproj": 3.034126476659218e-15,
    "maxstate": 1.0733601507606494e-17
   },
   {
    "kind": "baseband",
    "load": 8,
    "hold": 1000,
    "g": 0,
    "bound": 0,
    "records": [
     {
      "t": 0,
      "project": 1.0438119471601224e-32,
      "energy": 0.06970444732966759
     },
     {
      "t": 500,
      "project": 2.556843212723641e-35,
      "energy": 6.6621896947749105e-34
     },
     {
      "t": 1000,
      "project": 2.556843212723612e-35,
      "energy": 6.662189694774839e-34
     }
    ],
    "maxbal": 1.4765966227514582e-14,
    "maxproj": 1.0216711541196226e-16,
    "maxstate": 1.5404344466674047e-15
   },
   {
    "kind": "matched",
    "load": 8,
    "hold": 1000,
    "g": 0.002,
    "bound": 0,
    "records": [
     {
      "t": 0,
      "project": 2.6818521421336887e-31,
      "energy": 0.07647265246458237
     },
     {
      "t": 500,
      "project": 9.448472689343776e-35,
      "energy": 1.7616312880200467e-34
     },
     {
      "t": 1000,
      "project": 1.2787117275656712e-35,
      "energy": 2.384108693226588e-35
     }
    ],
    "maxbal": 1.099120794378905e-14,
    "maxproj": 3.171365938776294e-15,
    "maxstate": 2.1788126858268697e-15
   },
   {
    "kind": "smooth",
    "load": 8,
    "hold": 1000,
    "g": 0.002,
    "bound": 0,
    "records": [
     {
      "t": 0,
      "project": 6.997104868508223e-34,
      "energy": 0.0004862634158804694
     },
     {
      "t": 500,
      "project": 7.285236058450462e-35,
      "energy": 1.3303354386823899e-34
     },
     {
      "t": 1000,
      "project": 9.859494854159223e-36,
      "energy": 1.8004132339377487e-35
     }
    ],
    "maxbal": 1.0325074129013956e-14,
    "maxproj": 3.0118771641718282e-15,
    "maxstate": 2.086709711274226e-15
   },
   {
    "kind": "baseband",
    "load": 8,
    "hold": 1000,
    "g": 0.002,
    "bound": 0,
    "records": [
     {
      "t": 0,
      "project": 1.1862759850080295e-32,
      "energy": 0.0690460893306441
     },
     {
      "t": 500,
      "project": 9.097977071659657e-38,
      "energy": 5.996416829522951e-35
     },
     {
      "t": 1000,
      "project": 1.23127730387319e-38,
      "energy": 8.115267700282364e-36
     }
    ],
    "maxbal": 1.765254609153999e-14,
    "maxproj": 1.0892075969371173e-16,
    "maxstate": 8.021361352916756e-15
   },
   {
    "kind": "matched",
    "load": 32,
    "hold": 1000,
    "g": 0,
    "bound": 0,
    "records": [
     {
      "t": 0,
      "project": 7.617015941920466e-32,
      "energy": 0.019505203411613672
     },
     {
      "t": 500,
      "project": 1.4810497249357579e-33,
      "energy": 1.821130546258635e-33
     },
     {
      "t": 1000,
      "project": 1.4810497249357431e-33,
      "energy": 1.8211305462586137e-33
     }
    ],
    "maxbal": 2.4980018054066022e-14,
    "maxproj": 7.434812170796485e-15,
    "maxstate": 2.185751579730777e-16
   },
   {
    "kind": "smooth",
    "load": 32,
    "hold": 1000,
    "g": 0,
    "bound": 0,
    "records": [
     {
      "t": 0,
      "project": 5.354400566303391e-34,
      "energy": 3.946533516912003e-7
     },
     {
      "t": 500,
      "project": 5.343112554113897e-34,
      "energy": 8.794221367796016e-34
     },
     {
      "t": 1000,
      "project": 5.3431125541138615e-34,
      "energy": 8.794221367795966e-34
     }
    ],
    "maxbal": 9.658940314238862e-15,
    "maxproj": 6.0683081536084436e-15,
    "maxstate": 1.1573065649144115e-16
   }
  ]
 },
 {
  "name": "opposite parity",
  "N": 60,
  "M": 90,
  "q": 1,
  "p": 1,
  "k": 0.07781663643147865,
  "omega": 2.5084973091559983,
  "delta": -0.6283185307179586,
  "loss": 0.0025905266607172124,
  "adjointResidual": 5.594315114139762e-17,
  "runs": [
   {
    "kind": "matched",
    "load": 8,
    "hold": 15,
    "g": 0,
    "bound": 0.7120781480040097,
    "records": [
     {
      "t": 0,
      "project": 0.7120781480040095,
      "energy": 0.7234340553511647
     },
     {
      "t": 7.5,
      "project": 0.2216142188608904,
      "energy": 0.2412585309543495
     },
     {
      "t": 15,
      "project": 0.06897116859854274,
      "energy": 0.07533017082478338
     }
    ],
    "maxbal": 2.1094237467877974e-15,
    "maxproj": 1.2777365979954788e-14,
    "maxstate": 4.163336342344337e-16
   },
   {
    "kind": "smooth",
    "load": 8,
    "hold": 15,
    "g": 0,
    "bound": 0.7120781480040097,
    "records": [
     {
      "t": 0,
      "project": 0.4510599973743342,
      "energy": 0.495945181139648
     },
     {
      "t": 7.5,
      "project": 0.14037968902388698,
      "energy": 0.15356033117598153
     },
     {
      "t": 15,
      "project": 0.04368921475004768,
      "energy": 0.04778566565789187
     }
    ],
    "maxbal": 9.992007221626409e-16,
    "maxproj": 1.1158984115245488e-14,
    "maxstate": 5.273559366969494e-16
   },
   {
    "kind": "baseband",
    "load": 8,
    "hold": 15,
    "g": 0,
    "bound": 0.7120781480040097,
    "records": [
     {
      "t": 0,
      "project": 0.000022258458481965422,
      "energy": 0.05629634641169214
     },
     {
      "t": 7.5,
      "project": 0.000006927316760604307,
      "energy": 0.000015179872208130232
     },
     {
      "t": 15,
      "project": 0.0000021559317569377662,
      "energy": 0.000004575774860349863
     }
    ],
    "maxbal": 1.4432899320127035e-15,
    "maxproj": 1.1630735535711725e-16,
    "maxstate": 1.6653345369377348e-16
   },
   {
    "kind": "matched",
    "load": 8,
    "hold": 15,
    "g": 0.002,
    "bound": 0.703099155034513,
    "records": [
     {
      "t": 0,
      "project": 0.7030991550345134,
      "energy": 0.7151926247032232
     },
     {
      "t": 7.5,
      "project": 0.2123526595308453,
      "energy": 0.23117354131270665
     },
     {
      "t": 15,
      "project": 0.06413555141821994,
      "energy": 0.0700505241209689
     }
    ],
    "maxbal": 1.9984014443252818e-15,
    "maxproj": 1.4295738180265723e-14,
    "maxstate": 2.1649348980190553e-14
   },
   {
    "kind": "smooth",
    "load": 8,
    "hold": 15,
    "g": 0.002,
    "bound": 0.703099155034513,
    "records": [
     {
      "t": 0,
      "project": 0.44420763073463576,
      "energy": 0.48841538205483637
     },
     {
      "t": 7.5,
      "project": 0.13416126458829997,
      "energy": 0.14675816530527033
     },
     {
      "t": 15,
      "project": 0.04051989130885587,
      "energy": 0.04431918923592306
     }
    ],
    "maxbal": 2.3314683517128287e-15,
    "maxproj": 1.1378702806441057e-14,
    "maxstate": 1.3947176746853529e-14
   },
   {
    "kind": "baseband",
    "load": 8,
    "hold": 15,
    "g": 0.002,
    "bound": 0.703099155034513,
    "records": [
     {
      "t": 0,
      "project": 0.000022177738461069944,
      "energy": 0.0557725333206981
     },
     {
      "t": 7.5,
      "project": 0.000006698204244544194,
      "energy": 0.000014681998804288631
     },
     {
      "t": 15,
      "project": 0.000002023016917635085,
      "energy": 0.000004294269516152715
     }
    ],
    "maxbal": 4.3298697960381105e-15,
    "maxproj": 7.434054183774782e-17,
    "maxstate": 5.731526364627371e-15
   },
   {
    "kind": "matched",
    "load": 32,
    "hold": 15,
    "g": 0,
    "bound": 0.9931277569833281,
    "records": [
     {
      "t": 0,
      "project": 0.9931277569833267,
      "energy": 0.9931324202698877
     },
     {
      "t": 7.5,
      "project": 0.30908297454409284,
      "energy": 0.3365076515763101
     },
     {
      "t": 15,
      "project": 0.0961933492254896,
      "energy": 0.10496966180792242
     }
    ],
    "maxbal": 2.3314683517128287e-15,
    "maxproj": 2.1464734519483678e-14,
    "maxstate": 6.661338147750939e-16
   },
   {
    "kind": "smooth",
    "load": 32,
    "hold": 15,
    "g": 0,
    "bound": 0.9931277569833281,
    "records": [
     {
      "t": 0,
      "project": 0.3363827385231731,
      "energy": 0.36795538063790795
     },
     {
      "t": 7.5,
      "project": 0.1046896299866238,
      "energy": 0.1144953797120145
     },
     {
      "t": 15,
      "project": 0.032581691542359514,
      "energy": 0.0356333071579478
     }
    ],
    "maxbal": 2.1094237467877974e-15,
    "maxproj": 2.0285224673586636e-14,
    "maxstate": 4.579669976578771e-16
   }
  ]
 }
]
```

Replay (Node-compatible JavaScript):
```javascript
function certificate(){
 const pi=Math.PI, add=(a,b)=>[a[0]+b[0],a[1]+b[1]], sub=(a,b)=>[a[0]-b[0],a[1]-b[1]], sc=(a,k)=>[a[0]*k,a[1]*k], mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]], cj=a=>[a[0],-a[1]], abs2=a=>a[0]*a[0]+a[1]*a[1], ex=a=>[Math.exp(a[0])*Math.cos(a[1]),Math.exp(a[0])*Math.sin(a[1])], div=(a,b)=>sc(mul(a,cj(b)),1/abs2(b)), abs=a=>Math.sqrt(abs2(a));
 const check=(v,msg)=>{if(!v)throw Error(msg)};
 function pole(N,M,q,p){
   const a=M/N,T=1+a,d=pi*(p-a*q)/T,om=pi*(q+p)/T;
   let x=[-d*d/(2*T),0];
   for(let n=0;n<14;n++){
     let u=ex(add(sc(x,-1),[0,-d])),v=ex(add(sc(x,-a),[0,d])),z=ex(sc(x,-T));
     let F=sub([3,0],add(add(u,v),z)),Fp=add(add(u,sc(v,a)),sc(z,T));
     x=sub(x,div(F,Fp));
   }
   const s=add(x,[0,om]),lam=ex(sc(s,1/N)),k=-s[0],w0=[[2/3,0],add(ex(sc(cj(s),1)),[1/3,0])];
   const W=[N,M].map((n,i)=>Array.from({length:n},(_,j)=>mul(w0[i],ex(sc(cj(s),j/N)))));
   const norm=Math.sqrt(W.flat().reduce((v,x)=>v+abs2(x),0));
   for(const w of W)for(let j=0;j<w.length;j++)w[j]=sc(w[j],1/norm);
   let res=0;
   for(let i=0;i<2;i++){
     let w=W[i],other=W[1-i],b=add(sc(w[0],-1/3),sc(other[0],2/3));
     for(let j=0;j<w.length-1;j++)res=Math.max(res,abs(sub(w[j+1],mul(cj(lam),w[j]))));
     res=Math.max(res,abs(sub(b,mul(cj(lam),w[w.length-1]))));
   }
   const overlap=sc(cj(add(W[0][0],W[1][0])),2/3);
   const loss=-Math.expm1(2*s[0]/N);
   check(res<2e-12,"adjoint residual "+res);
   check(Math.abs(abs2(overlap)-loss)<2e-13,"coisometry "+[abs2(overlap),loss]);
   return {N,M,q,p,d,s,lam,k,W,overlap,loss,res};
 }
 function run(P,kind,load,hold,g){
   const {N,M,s,W,overlap,loss}=P,ns=[N,M],L=Math.round(load*N),K=Math.round(hold*N),r=Math.exp(-g/N),r2=r*r,lg=sc(P.lam,r);
   const buf=ns.map(n=>new Float64Array(2*n)),ag=ns.map(n=>Array.from({length:n},(_,j)=>Math.exp(-g*j/N)));
   let pulse=Array.from({length:L},(_,j)=>kind==="matched"?ex(sc(cj(add(s,[-g,0])),(L-1-j)/N)):sc(ex([0,kind==="smooth"?s[1]*j/N:0]),Math.sin(pi*(j+.5)/L)**2));
   const norm=Math.sqrt(pulse.reduce((v,x)=>v+abs2(x),0));pulse=pulse.map(x=>sc(x,1/norm));
   let E=0,Pr=[0,0],out=0,heat=0,input=0,maxbal=0,maxproj=0,maxstate=0,records=[];
   const step=[Math.round(K/2),K];
   for(let n=0;n<L+K;n++){
     const a=n<L?pulse[n]:[0,0];
     const ret=ns.map((m,i)=>{let j=2*(n%m);return sc([buf[i][j],buf[i][j+1]],Math.exp(-g*m/N))});
     const b1=add(sc(a,2/3),add(sc(ret[0],-1/3),sc(ret[1],2/3)));
     const b2=add(sc(a,2/3),add(sc(ret[0],2/3),sc(ret[1],-1/3)));
     const y=add(sc(a,-1/3),sc(add(ret[0],ret[1]),2/3));
     heat+=(1-r2)*E;E=r2*E-abs2(ret[0])-abs2(ret[1])+abs2(b1)+abs2(b2);
     input+=abs2(a);out+=abs2(y);
     maxbal=Math.max(maxbal,Math.abs(E+out+heat-input));
     for(let i=0;i<2;i++){let j=2*(n%ns[i]),b=i===0?b1:b2;buf[i][j]=b[0];buf[i][j+1]=b[1]}
     Pr=add(mul(lg,Pr),mul(overlap,a));
     if(n+1===L||step.includes(n+1-L)){
       let exact=[0,0],e=0;
       for(let i=0;i<2;i++)for(let j=0;j<ns[i];j++){
         let ind=2*((n-j+ns[i])%ns[i]);
         let v=sc([buf[i][ind],buf[i][ind+1]],ag[i][j]);exact=add(exact,mul(cj(W[i][j]),v));e+=abs2(v);
       }
       maxproj=Math.max(maxproj,abs(sub(exact,Pr)));maxstate=Math.max(maxstate,Math.abs(e-E));
       records.push({t:(n+1-L)/N,project:abs2(exact),energy:e});
     }
   }
   const lamLoss=-Math.expm1(2*(s[0]-g)/N);
   const factor=Math.abs(lamLoss)<1e-15?L:-Math.expm1(2*(s[0]-g)*L/N)/lamLoss;
   const bound=Math.max(0,loss)*factor;
   const end=records[0].project,last=records[records.length-1],pred=end*Math.exp(2*(s[0]-g)*K/N);
   check(maxbal<2e-8&&maxstate<2e-8&&maxproj<2e-8,"ledger "+JSON.stringify({maxbal,maxstate,maxproj}));
   check(end<=bound+1e-10&&Math.abs(last.project-pred)<1e-9,"projection law");
   if(kind==="matched")check(Math.abs(end-bound)<1e-9,"saturation");
   return {kind,load:L/N,hold:K/N,g,bound,records,maxbal,maxproj,maxstate};
 }
 const sets=[["golden approximation",144,233,13,21],["sqrt2 approximation",169,239,5,7],["generic 2^(2/3) approximation",80,127,0,0],["random finite ratio",101,173,0,0],["exact dark odd/odd",60,100,3,5],["opposite parity",60,90,1,1]];
 let results=[];
 for(let [name,N,M,q,p] of sets){
   if(q===0){let best=Infinity;for(let j=1;j<=31;j+=2){let k=2*Math.round((M*j/N-1)/2)+1,d=Math.abs(M*j/N-k);if(d<best){best=d;q=j;p=k}}}
   const P=pole(N,M,q,p);
   const hold=Math.min(1000,Math.max(15,1/(2*Math.max(P.k,1e-6))));
   let runs=[];
   for(let g of [0,.002])for(let kind of ["matched","smooth","baseband"])runs.push(run(P,kind,8,hold,g));
   for(let kind of ["matched","smooth"])runs.push(run(P,kind,32,hold,0));
   results.push({name,N,M,q,p,k:P.k,omega:P.s[1],delta:P.d,loss:P.loss,adjointResidual:P.res,runs});
 }
 return results;
}
console.log(JSON.stringify(certificate(),null,2));
```

RESUME HERE: No autonomous prime spectrum or fundamental RH-specific law. Exact finite-pulse access obstruction even for arbitrarily narrow resonances, but no global total-energy conclusion. Next distinct task: derive or falsify a multi-mode observable/frame bound for total late retained energy, accounting for nonorthogonality and source time-bandwidth, or investigate independent internal broadband preparation under same geometry. Avoid repetitive single-pole fits. Manager can independently audit from this note.