# SC48 — broadband passive radiation memory: integrability threshold for autonomous logarithmic expansion

2026-12-03. Physics-first Spiral Computation, following SC47 (95b50b2a2c60339abeb399454c534e9b0b4814f5; full file fetched), SC46 and SC43. SC47 had finite reflection delays with exponentially decaying memory and an endpoint-conditioned critical trajectory, not autonomous selection. Current board blob a088d721c39111b6366867c563628f835d7b2157 (M45 tail) assigns broadband interbranch transfer without prepared beat. Read AGENTS.md, state f6d32134f0dcc41d334474fd536e17dabdd21b8a, log 4124ec6100e0725b0d5b88ccdd8777d662f4e9c9, protocol, continuity and CI summary (15:54:16 UTC, run 47138913216, PASS on Cathedral only, not this project). Searched board for algebraic/nonintegrable memory, relaxation spectrum and gamma distribution; no exact match. Retrieved conversation summaries: earlier prime-delay scattering and wave-memory pitch was parameter-dependent, not an autonomous arithmetic law; full historical transcripts/raw receipts remain unrecovered. This is a distinct passive continuum relaxation model, not a prime receiver, quantum model or reconstruction of zeta. Existing files, schedules, workflows and gates untouched.

## Physically reciprocal model and energy

Use nondimensional time, length and energy with radial mass one. Let r>0, p=r_dot, effective radial potential -A/r² with A>0, angular momentum L constant, theta_dot=L/r². Link displacement f=log r; in dimensional apparatus use displacement ell0 log(r/r0), time t0, mass m and dimensional spring stiffness and string impedance (force per displacement and force per velocity, respectively), with measured units restored before comparing. Put a continuum of springs in series with independently outgoing semi-infinite strings, all driven by same linkage, initially at rest and unstrained. A branch indexed by relaxation rate lambda>0 has spring extension y_lambda, stiffness density k(dlambda)>0, string impedance k(dlambda)/lambda. For a finite branch this follows by balancing spring force k y against outgoing string traction Z x_dot, and f=y+x. Thus v=f_dot=p/r, y_dot=v-lambda y, F=int y k(dlambda). Reciprocal radial equation p_dot=-2A/r³-F/r. Each semi-infinite string is an outgoing wave channel, not energy disappearance: dE_rad/dt=int lambda y² k(dlambda), outgoing impedance times squared boundary velocity. No prepared wave, zeta amplitude, arithmetic frequency or beat. From differentiating,

d/dt [p²/2-A/r² + (1/2)int y² k(dlambda)+E_rad]=0.

This holds for finite measure with finite first moment, finite-time smooth solution away from r=0; Fubini/derivatives justified by bounded v and bounded y on each finite interval and finite int(1+lambda)k. Radial work balances spring storage and radiation exactly. Each relaxation rate is independently calibratable; the chosen continuum is a model input, not predicted by arithmetic. The common radial degree of freedom can exchange energy with every branch, but direct branch-to-branch transfer or backflow was not demonstrated in outward runs.

Take k(dlambda)=k0 lambda^(a-1) exp(-lambda) dlambda/Gamma(a), a>0 in these units (gamma integral normalization), so K(t)=int exp(-lambda t) k(dlambda)=k0(1+t)^(-a). Initially y=0 gives F(t)=int_0^t K(t-s) v(s) ds. The low-rate distribution determines the decay of memory; Z_eff=int_0^infty K(u)du is finite iff a>1, and then equals k0/(a-1). Individual finite networks always have finite Z_eff. An unbounded total static impedance is allowed here as a continuum idealization, not a finite apparatus.

## Exact conditional dichotomy

Assume an outward solution for all t>=0 with q=rp satisfying 0<m<=q<=M eventually. This is the SC47 critical regime, not an assumption of arbitrary logarithmic phase signals. Then r² has derivative 2q, hence r² is bounded above and below by positive multiples of t eventually, and c/t<=v<=C/t. Exact equation q_dot=(q²-2A)/r²-F.

For any nonnegative locally integrable relaxation kernel K with divergent integral at infinity, initially unstrained and outward v>=0, F(t)>=c/t int_0^(t/2) K(u)du for all sufficiently large t, by restricting to s=t-u>=t/2. Thus t q_dot <=C-c int_0^(t/2)K(u)du -> -infty. For large t, q_dot<=-1/t, contradicting positive bounded q. This excludes critical expansion in this passive class regardless of initial positive speed. In particular it excludes 0<a<=1. It does NOT exclude every possible unbounded angular evolution, incoming or active feedback, negative/oscillatory kernels, or other notions of criticality. Positivity is essential for the comparison. It is not an RH zero-exclusion theorem.

For a>1, if such a bounded-q trajectory exists, split F at u=t/2. The recent piece is O(1/t) since K integrable. The old piece is O(t^-a log t) since integral_0^(t/2) v(s)ds=O(log t). Therefore F=O(1/t), q_dot=O(1/t), v_dot=O(t^-2). Subtract Z_eff v(t): the recent difference is bounded by C t^-2 int_0^(t/2) u K(u)du via the mean-value bound, the old contribution by C t^-a log t, and the missing tail by C t^-a. Consequently F=Z_eff v+O(t^-min(a,2) log t). In x=log r, using r² comparable to t,

dq/dx=q-2A/q-Z_eff+O((1+x)exp(-2 delta x)), delta=min(a-1,1)>0.

The unique positive root q*=(Z_eff+sqrt(Z_eff²+8A))/2. For bounded q, the difference w=q-q* satisfies w'=c(x)w+g(x), c(x)=1+2A/(q q*)>=1, with g given by the stated error. The bounded endpoint at infinity in the integrating-factor solution gives |w(x)|<=int_x^infty exp(-(u-x)) |g(u)|du=O((1+x)exp(-2 delta x)). In particular q tends to q*, r²/t tends to 2q*, and dtheta/dx=L/q implies theta=(L/q*) log r +constant+o(1)=(L/(2q*)) log t+constant+o(1). This generalizes SC47's finite-memory conditional slope. It does not prove existence, uniqueness, stability, attraction or dynamical selection of critical trajectories in this continuum. The root depends continuously on physical parameters and selects no arithmetic frequency.

## Independent measurable response and controls

To diagnose memory without tuning a critical trajectory, prescribe r²=1+t for a separate calibration experiment only. Then v=1/(2(1+t)), and

F(t)=(k0/2) int_0^t [(1+t-s)^(-a)/(1+s)] ds.

For 0<a<1 the early-s part (s<=t/2) is asymptotic to t^-a log t before multiplying k0/2: for s<=epsilon t bound the factor relative to t^-a between (1+1/t)^-a and (1-epsilon)^-a; the remaining interval epsilon t..t/2 contributes O_epsilon(t^-a), then send epsilon down to zero. The late-s part is O(t^-a), integrating (1+u)^-a up to t/2 with 1/(1+s)<=2/t. Thus F~(k0/2)t^-a log t. At a=1 the exact partial fraction result is F=k0 log(1+t)/(t+2). At a>1 the preceding integrable-kernel estimate yields F~k0/[2(a-1)t]. Calibration is an externally driven control, not autonomous evidence. Falsifiable physical prediction: independently measure low-rate relaxation response and linkage motion, then test the three force scalings and (only for outward trajectories that satisfy the bounded-q hypothesis) the terminal phase slope. An independently calibrated positive nonintegrable kernel with persistent bounded-q outward expansion would contradict the specified model. Radiation power can also be measured independently in low (<.01), intermediate (.01..1) and high (>=1) rate bands in the nondimensional units. These are investigator-selected diagnostic bands, not frequency eigenmodes.

## Executed local receipt

JS isolate: 28 exact-kernel calibration points (7 exponents x 4 times), each with composite Simpson refinement 2048/4096 on logarithmic integration coordinates, 28 finite-kernel comparisons, 54 autonomous RK4 trajectories (9 preparations x 3 initial speeds x 2 step sizes). Finite log-rate grid ~1e-12..20, normalized total stiffness k0=.4, A=L=1. Golden-related exponents phi and 1/phi are controls only, not assumed dynamical frequencies; generic powers .5, 1,1.2,2, one seeded random exponent, one randomized rate/stiffness profile and uncoupled controls. Initially all branches unstrained, so phase scrambling is not an independent operation. No externally prescribed critical trajectory or endpoint shooting in autonomous runs. Finite network simulations stop at first nonpositive p step endpoint or t=60. Band ledger separately trapezoid-integrated vs RK4 integrated total radiation. All final assertions succeeded twice. Maximum absolute energy-accounting error 5.610768027963786e-8; band ledger discrepancy 3.4229986789480193e-8; finite-kernel relative error on tested points 0.000111668532257303; Simpson relative refinement 1.861543141856714e-10; radius refinement 0.00002236360258223158; radiation refinement 0.00011081745032527623; event/time endpoint refinement 0.010000000000044196. No interval error bounds; event times not root-polished. At t=1e12, force/asymptote ratios for a=.5,1/phi,1,1.2,phi,2 and seeded random exponent respectively 1.0501716, 1.0767539, 1.0000000, 1.0183279, 1.0000007, 1.0000000, 1.1237325. Close-to-one exponent controls approach asymptotic slowly. All coupled preparations launched at p0=1.5 turn in sampled time; all at p0=2 or 3 remain outward to t=60, not proof of escape or basin. No arithmetic-specific feature. The finite-grid kernel agrees on the tested window only; its ultimate decay is exponential, so the infinite-continuum obstruction cannot be inferred from those trajectories. Choice of rate density, amplitude and diagnostic bands is not a law derived from first principles. Random controls use one seed and are stiffness-normalized, not impedance-matched. No laboratory validation or independent audit. No native CI claim.

Raw output:
```json
{
  "response": [
    {
      "a": 0.5,
      "t": 100,
      "F": 0.1150089361972561,
      "ratio": 1.2486936590007869,
      "ref": 3.97237798210881e-13
    },
    {
      "a": 0.5,
      "t": 10000,
      "F": 0.021151457068878065,
      "ratio": 1.148245136153409,
      "ref": 4.789946217442775e-12
    },
    {
      "a": 0.5,
      "t": 100000000,
      "F": 0.00039613549844138424,
      "ratio": 1.0752466316192961,
      "ref": 4.800160269269327e-11
    },
    {
      "a": 0.5,
      "t": 1000000000000,
      "F": 0.00000580346269547177,
      "ratio": 1.0501715935728175,
      "ref": 1.7460211054753927e-10
    },
    {
      "a": 0.6180339887498948,
      "t": 100,
      "F": 0.07217234696773199,
      "ratio": 1.3494696630852105,
      "ref": 4.0090153419214403e-13
    },
    {
      "a": 0.6180339887498948,
      "t": 10000,
      "F": 0.007588142653109739,
      "ratio": 1.221703353838513,
      "ref": 4.9215076458608564e-12
    },
    {
      "a": 0.6180339887498948,
      "t": 100000000,
      "F": 0.00004670273772522091,
      "ratio": 1.1150095276333798,
      "ref": 5.060107888255061e-11
    },
    {
      "a": 0.6180339887498948,
      "t": 1000000000000,
      "F": 2.2810537385367815e-7,
      "ratio": 1.0767538948519761,
      "ref": 1.861543141856714e-10
    },
    {
      "a": 1,
      "t": 100,
      "F": 0.018098511830750532,
      "ratio": 0.9825104773444593,
      "ref": 3.9757086511826856e-13
    },
    {
      "a": 1,
      "t": 10000,
      "F": 0.00036834394588998947,
      "ratio": 0.9998108946405774,
      "ref": 4.4004799804042705e-12
    },
    {
      "a": 1,
      "t": 100000000,
      "F": 7.368272154235766e-8,
      "ratio": 0.9999999805456183,
      "ref": 4.125688679579298e-11
    },
    {
      "a": 1,
      "t": 1000000000000,
      "F": 1.1052408446457782e-11,
      "ratio": 1.000000000007814,
      "ref": 1.465594312577423e-10
    },
    {
      "a": 1.2,
      "t": 100,
      "F": 0.00978051561342381,
      "ratio": 0.9780515613423808,
      "ref": 3.766986722553156e-13
    },
    {
      "a": 1.2,
      "t": 10000,
      "F": 0.00011454936139432526,
      "ratio": 1.1454936139432523,
      "ref": 2.864375403532904e-12
    },
    {
      "a": 1.2,
      "t": 100000000,
      "F": 1.0693706110572184e-8,
      "ratio": 1.0693706110572183,
      "ref": 9.153899860336878e-12
    },
    {
      "a": 1.2,
      "t": 1000000000000,
      "F": 1.018327909834468e-12,
      "ratio": 1.0183279098344677,
      "ref": 8.322453837195098e-12
    },
    {
      "a": 1.618033988749895,
      "t": 100,
      "F": 0.0036970917463603164,
      "ratio": 1.1424641793886905,
      "ref": 2.62456723021387e-13
    },
    {
      "a": 1.618033988749895,
      "t": 10000,
      "F": 0.00003300378572373406,
      "ratio": 1.0198730667343097,
      "ref": 5.92526028242446e-13
    },
    {
      "a": 1.618033988749895,
      "t": 100000000,
      "F": 3.236498148798043e-9,
      "ratio": 1.0001329302416526,
      "ref": 4.293343458527943e-12
    },
    {
      "a": 1.618033988749895,
      "t": 1000000000000,
      "F": 3.236070134498248e-13,
      "ratio": 1.0000006665491805,
      "ref": 2.2746138306217745e-11
    },
    {
      "a": 2,
      "t": 100,
      "F": 0.0021188069981465728,
      "ratio": 1.0594034990732863,
      "ref": 1.9240165016753963e-13
    },
    {
      "a": 2,
      "t": 10000,
      "F": 0.000020030828428885387,
      "ratio": 1.0015414214442693,
      "ref": 1.5827339439056232e-12
    },
    {
      "a": 2,
      "t": 100000000,
      "F": 2.0000006768311015e-9,
      "ratio": 1.0000003384155507,
      "ref": 2.923994379955275e-11
    },
    {
      "a": 2,
      "t": 1000000000000,
      "F": 2.0000000001253083e-13,
      "ratio": 1.000000000062654,
      "ref": 1.5589218804734628e-10
    },
    {
      "a": 1.090983425686136,
      "t": 100,
      "F": 0.013527520859238328,
      "ratio": 0.6153900944070819,
      "ref": 3.9102054927298013e-13
    },
    {
      "a": 1.090983425686136,
      "t": 10000,
      "F": 0.00020576091444457086,
      "ratio": 0.9360416434239492,
      "ref": 3.7948533204712476e-12
    },
    {
      "a": 1.090983425686136,
      "t": 100000000,
      "F": 2.4822652679007916e-8,
      "ratio": 1.1292249876766398,
      "ref": 2.552458244764466e-11
    },
    {
      "a": 1.090983425686136,
      "t": 1000000000000,
      "F": 2.4701916376717322e-12,
      "ratio": 1.1237324864831022,
      "ref": 5.913436407212203e-11
    }
  ],
  "kernel": [
    {
      "a": 0.5,
      "t": 0,
      "relative": 1.1102230246251565e-16
    },
    {
      "a": 0.5,
      "t": 1,
      "relative": 4.669575712767937e-7
    },
    {
      "a": 0.5,
      "t": 100,
      "relative": 0.000010207210778712117
    },
    {
      "a": 0.5,
      "t": 10000,
      "relative": 0.000111668532257303
    },
    {
      "a": 0.6180339887498948,
      "t": 0,
      "relative": 5.551115123125783e-16
    },
    {
      "a": 0.6180339887498948,
      "t": 1,
      "relative": 2.245541841361387e-8
    },
    {
      "a": 0.6180339887498948,
      "t": 100,
      "relative": 6.979566276044125e-7
    },
    {
      "a": 0.6180339887498948,
      "t": 10000,
      "relative": 0.00001264293263303351
    },
    {
      "a": 1,
      "t": 0,
      "relative": 2.220446049250313e-16
    },
    {
      "a": 1,
      "t": 1,
      "relative": 1.959674422735702e-9
    },
    {
      "a": 1,
      "t": 100,
      "relative": 1.860838594325287e-9
    },
    {
      "a": 1,
      "t": 10000,
      "relative": 8.02267619004482e-9
    },
    {
      "a": 1.2,
      "t": 0,
      "relative": 1.1102230246251565e-16
    },
    {
      "a": 1.2,
      "t": 1,
      "relative": 3.9467005219506746e-9
    },
    {
      "a": 1.2,
      "t": 100,
      "relative": 3.945791693382716e-9
    },
    {
      "a": 1.2,
      "t": 10000,
      "relative": 3.719250907252558e-9
    },
    {
      "a": 1.618033988749895,
      "t": 0,
      "relative": 2.220446049250313e-16
    },
    {
      "a": 1.618033988749895,
      "t": 1,
      "relative": 1.4607955067802436e-8
    },
    {
      "a": 1.618033988749895,
      "t": 100,
      "relative": 1.4607954179624016e-8
    },
    {
      "a": 1.618033988749895,
      "t": 10000,
      "relative": 1.4607879572636762e-8
    },
    {
      "a": 2,
      "t": 0,
      "relative": 2.220446049250313e-16
    },
    {
      "a": 2,
      "t": 1,
      "relative": 4.229057393168034e-8
    },
    {
      "a": 2,
      "t": 100,
      "relative": 4.229057282145732e-8
    },
    {
      "a": 2,
      "t": 10000,
      "relative": 4.2290576818260206e-8
    },
    {
      "a": 1.090983425686136,
      "t": 0,
      "relative": 2.220446049250313e-16
    },
    {
      "a": 1.090983425686136,
      "t": 1,
      "relative": 2.7146560555024735e-9
    },
    {
      "a": 1.090983425686136,
      "t": 100,
      "relative": 2.7029036786530014e-9
    },
    {
      "a": 1.090983425686136,
      "t": 10000,
      "relative": 9.222589358870437e-10
    }
  ],
  "rows": [
    {
      "name": "power 0.5",
      "p0": 1.5,
      "t": 5.289999999999932,
      "event": "first turn (step endpoint)",
      "r": 3.351925185188754,
      "p": -0.0007460175058765055,
      "theta": 0.984799459698965,
      "radiated": 0.11678015651890156,
      "band": [
        0.0007266627313746611,
        0.09980022591553937,
        0.016253233642000736
      ],
      "maxerr": 7.234450968840456e-9,
      "bandErr": 3.4229986789480193e-8,
      "coarseEvent": "first turn (step endpoint)",
      "rRef": 0.000014198883383720329,
      "tRef": 0.010000000000043308,
      "energyRef": 0.00011081745032527623
    },
    {
      "name": "power 0.5",
      "p0": 2,
      "t": 59.99999999999663,
      "event": "time limit",
      "r": 29.507480640108263,
      "p": 0.1186760811057576,
      "theta": 0.7408995628662413,
      "radiated": 0.765513764846864,
      "band": [
        0.05489023208335736,
        0.6716469896193239,
        0.03897654185774276
      ],
      "maxerr": 1.5735955649631705e-8,
      "bandErr": 1.2864398435397106e-9,
      "coarseEvent": "time limit",
      "rRef": 0.000015708926028423775,
      "tRef": 7.148059921746608e-12,
      "energyRef": 1.1661659460315832e-7
    },
    {
      "name": "power 0.5",
      "p0": 3,
      "t": 59.99999999999663,
      "event": "time limit",
      "r": 120.49641116737828,
      "p": 1.8205496704784567,
      "theta": 0.37456061780322536,
      "radiated": 1.369305752876222,
      "band": [
        0.10108043642741943,
        1.1993112328273907,
        0.06891408096533154
      ],
      "maxerr": 5.39180611269785e-8,
      "bandErr": 2.6560804666786453e-9,
      "coarseEvent": "time limit",
      "rRef": 0.00002236360258223158,
      "tRef": 7.148059921746608e-12,
      "energyRef": 5.815782788687329e-8
    },
    {
      "name": "power 0.6180339887498948",
      "p0": 1.5,
      "t": 5.789999999999921,
      "event": "first turn (step endpoint)",
      "r": 3.469027837957105,
      "p": -0.00011679798104507664,
      "theta": 1.0173057913873151,
      "radiated": 0.13287013093132424,
      "band": [
        0.0005551968462165476,
        0.11111978422597386,
        0.02119511961620515
      ],
      "maxerr": 7.174819544042421e-9,
      "bandErr": 3.024292868913925e-8,
      "coarseEvent": "first turn (step endpoint)",
      "rRef": 0.000007063701450427118,
      "tRef": 0.010000000000043308,
      "energyRef": 0.00009772167417895772
    },
    {
      "name": "power 0.6180339887498948",
      "p0": 2,
      "t": 59.99999999999663,
      "event": "time limit",
      "r": 39.281941643820666,
      "p": 0.395688052760077,
      "theta": 0.7148762519348719,
      "radiated": 0.7605542890161426,
      "band": [
        0.03916987758560711,
        0.6703291050137928,
        0.05105530499681508
      ],
      "maxerr": 1.5630259864174434e-8,
      "bandErr": 1.4199276199278188e-9,
      "coarseEvent": "time limit",
      "rRef": 0.00001419470654440147,
      "tRef": 7.148059921746608e-12,
      "energyRef": 9.066186201778237e-8
    },
    {
      "name": "power 0.6180339887498948",
      "p0": 3,
      "t": 59.99999999999663,
      "event": "time limit",
      "r": 126.15644512000252,
      "p": 1.9615795585135007,
      "theta": 0.3733377953219971,
      "radiated": 1.2922165252248723,
      "band": [
        0.06662894465456189,
        1.1367619544748744,
        0.08882562309464989
      ],
      "maxerr": 5.365739896845412e-8,
      "bandErr": 3.0007862861225476e-9,
      "coarseEvent": "time limit",
      "rRef": 0.000021661957703145163,
      "tRef": 7.148059921746608e-12,
      "energyRef": 4.699290001575207e-8
    },
    {
      "name": "power 1",
      "p0": 1.5,
      "t": 8.239999999999869,
      "event": "first turn (step endpoint)",
      "r": 3.971341226963875,
      "p": -0.000042069161129462034,
      "theta": 1.1480817464621142,
      "radiated": 0.1609191829937543,
      "band": [
        0.00019745780974534194,
        0.12253934373527946,
        0.03818236898686117
      ],
      "maxerr": 6.957090570303137e-9,
      "bandErr": 1.246186831505014e-8,
      "coarseEvent": "first turn (step endpoint)",
      "rRef": 0.0000015234420907006552,
      "tRef": 4.440892098500626e-14,
      "energyRef": 3.552236715886892e-8
    },
    {
      "name": "power 1",
      "p0": 2,
      "t": 59.99999999999663,
      "event": "time limit",
      "r": 57.150554620331036,
      "p": 0.8422934655315923,
      "theta": 0.6795189562217743,
      "radiated": 0.6085086918830513,
      "band": [
        0.008754625687986536,
        0.5086415939916071,
        0.09111247021152315
      ],
      "maxerr": 1.5243439954737426e-8,
      "bandErr": 1.9919345062291427e-9,
      "coarseEvent": "time limit",
      "rRef": 0.000012119987019332257,
      "tRef": 7.148059921746608e-12,
      "energyRef": 4.341706938415513e-8
    },
    {
      "name": "power 1",
      "p0": 3,
      "t": 59.99999999999663,
      "event": "time limit",
      "r": 137.56033880180817,
      "p": 2.2241710556759524,
      "theta": 0.3705848046280258,
      "radiated": 0.9730644297215189,
      "band": [
        0.01333152299612403,
        0.8060506285605701,
        0.15368227377871277
      ],
      "maxerr": 5.270913039367997e-8,
      "bandErr": 4.3861119181087815e-9,
      "coarseEvent": "time limit",
      "rRef": 0.000020340093357162914,
      "tRef": 7.148059921746608e-12,
      "energyRef": 1.532385629499089e-8
    },
    {
      "name": "power 1.2",
      "p0": 1.5,
      "t": 10.369999999999823,
      "event": "first turn (step endpoint)",
      "r": 4.348392096525485,
      "p": -0.0002217453776540855,
      "theta": 1.2354852229741002,
      "radiated": 0.16380052287657912,
      "band": [
        0.00011118065098725378,
        0.11675685303604832,
        0.04693248284083126
      ],
      "maxerr": 6.82825132547471e-9,
      "bandErr": 6.348712278114732e-9,
      "coarseEvent": "first turn (step endpoint)",
      "rRef": 0.000006063849365745,
      "tRef": 0.010000000000044196,
      "energyRef": 0.00002059234137968824
    },
    {
      "name": "power 1.2",
      "p0": 2,
      "t": 59.99999999999663,
      "event": "time limit",
      "r": 62.316223645158075,
      "p": 0.9574878417117746,
      "theta": 0.6702687326308686,
      "radiated": 0.5256350031437715,
      "band": [
        0.0035127094251735675,
        0.4115776482862484,
        0.11054464305327642
      ],
      "maxerr": 1.5014098075916138e-8,
      "bandErr": 2.379073160696521e-9,
      "coarseEvent": "time limit",
      "rRef": 0.000011638402511948698,
      "tRef": 7.148059921746608e-12,
      "energyRef": 2.905882512393987e-8
    },
    {
      "name": "power 1.2",
      "p0": 3,
      "t": 59.99999999999663,
      "event": "time limit",
      "r": 141.11153291710386,
      "p": 2.299280868568571,
      "theta": 0.3695835372681267,
      "radiated": 0.8343196281728574,
      "band": [
        0.00521024253927323,
        0.6443365331967409,
        0.18477284710530592
      ],
      "maxerr": 5.21499661232383e-8,
      "bandErr": 5.331537322739166e-9,
      "coarseEvent": "time limit",
      "rRef": 0.00001994769209545666,
      "tRef": 7.148059921746608e-12,
      "energyRef": 1.3468212101130916e-9
    },
    {
      "name": "power 1.618033988749895",
      "p0": 1.5,
      "t": 19.37000000000023,
      "event": "first turn (step endpoint)",
      "r": 5.652284076415963,
      "p": -0.0000901405929263944,
      "theta": 1.4743067807500974,
      "radiated": 0.15412672136962252,
      "band": [
        0.000035090161257790566,
        0.09098234727257722,
        0.06310928162849443
      ],
      "maxerr": 6.526696294528733e-9,
      "bandErr": 2.3072930788181623e-9,
      "coarseEvent": "first turn (step endpoint)",
      "rRef": 0.000006770451514981346,
      "tRef": 0.00999999999944734,
      "energyRef": 0.0000023210802703177436
    },
    {
      "name": "power 1.618033988749895",
      "p0": 2,
      "t": 59.99999999999663,
      "event": "time limit",
      "r": 69.0054969448492,
      "p": 1.0969728391855325,
      "theta": 0.6579870746188474,
      "radiated": 0.3956481127155134,
      "band": [
        0.00044603659896124597,
        0.2517790665216438,
        0.1434230061980054
      ],
      "maxerr": 1.4476529197615662e-8,
      "bandErr": 3.396902981123162e-9,
      "coarseEvent": "time limit",
      "rRef": 0.000011073573105591095,
      "tRef": 7.148059921746608e-12,
      "energyRef": 7.773105437092198e-9
    },
    {
      "name": "power 1.618033988749895",
      "p0": 3,
      "t": 59.99999999999663,
      "event": "time limit",
      "r": 145.90353956971154,
      "p": 2.3951139111938637,
      "theta": 0.3680299332844211,
      "radiated": 0.6280319655167342,
      "band": [
        0.0006411885281010621,
        0.39042643916951586,
        0.23696433007779144
      ],
      "maxerr": 5.084528442722558e-8,
      "bandErr": 7.741325913634967e-9,
      "coarseEvent": "time limit",
      "rRef": 0.000019423460770440215,
      "tRef": 7.148059921746608e-12,
      "energyRef": 2.5340271436746775e-8
    },
    {
      "name": "power 2",
      "p0": 1.5,
      "t": 48.03999999999901,
      "event": "first turn (step endpoint)",
      "r": 8.58525868308281,
      "p": -0.000009920486603111503,
      "theta": 1.807479758299613,
      "radiated": 0.1384245868014354,
      "band": [
        0.000015386345558708487,
        0.06412440175617222,
        0.07428479611104126
      ],
      "maxerr": 6.2136434053616796e-9,
      "bandErr": 2.5886632004645804e-9,
      "coarseEvent": "first turn (step endpoint)",
      "rRef": 0.000019663459649876813,
      "tRef": 2.8990143619012088e-12,
      "energyRef": 2.9503765264227155e-8
    },
    {
      "name": "power 2",
      "p0": 2,
      "t": 59.99999999999663,
      "event": "time limit",
      "r": 72.58717204897401,
      "p": 1.1671727249498642,
      "theta": 0.6509527520020464,
      "radiated": 0.3184051385732243,
      "band": [
        0.00005976888775227174,
        0.15594268534490924,
        0.16240267980462575
      ],
      "maxerr": 1.3917680674602195e-8,
      "bandErr": 4.5359370148823075e-9,
      "coarseEvent": "time limit",
      "rRef": 0.000010792601528919477,
      "tRef": 7.148059921746608e-12,
      "energyRef": 7.237601462595222e-9
    },
    {
      "name": "power 2",
      "p0": 3,
      "t": 59.99999999999663,
      "event": "time limit",
      "r": 148.57577062554915,
      "p": 2.4458319516953075,
      "theta": 0.3670100227647583,
      "radiated": 0.5082149014905848,
      "band": [
        0.00008458518946645436,
        0.24131989436759205,
        0.2668104115602119
      ],
      "maxerr": 4.949534515574783e-8,
      "bandErr": 1.0373314429656944e-8,
      "coarseEvent": "time limit",
      "rRef": 0.000019126410563785612,
      "tRef": 7.148059921746608e-12,
      "energyRef": 4.920625717996785e-8
    },
    {
      "name": "power 1.090983425686136",
      "p0": 1.5,
      "t": 9.10999999999985,
      "event": "first turn (step endpoint)",
      "r": 4.130047836134375,
      "p": -0.0002210807195995746,
      "theta": 1.1861271716521504,
      "radiated": 0.16306072766099772,
      "band": [
        0.00015214324573130418,
        0.12069505438918568,
        0.042213520769788425
      ],
      "maxerr": 6.899731189169422e-9,
      "bandErr": 9.256292315962256e-9,
      "coarseEvent": "first turn (step endpoint)",
      "rRef": 0.000006132738527675485,
      "tRef": 0.010000000000044196,
      "energyRef": 0.00003092593011042033
    },
    {
      "name": "power 1.090983425686136",
      "p0": 2,
      "t": 59.99999999999663,
      "event": "time limit",
      "r": 59.725910872743945,
      "p": 0.9005253188690024,
      "theta": 0.6749050516550589,
      "radiated": 0.5693117136936603,
      "band": [
        0.005822706328929695,
        0.46330641791027394,
        0.10018258729485285
      ],
      "maxerr": 1.5141368714388648e-8,
      "bandErr": 2.15960382909941e-9,
      "coarseEvent": "time limit",
      "rRef": 0.000011874462792604845,
      "tRef": 7.148059921746608e-12,
      "energyRef": 3.637206280604488e-8
    },
    {
      "name": "power 1.090983425686136",
      "p0": 3,
      "t": 59.99999999999663,
      "event": "time limit",
      "r": 139.31568206584328,
      "p": 2.261724037383724,
      "theta": 0.3701023306653145,
      "radiated": 0.9063770112080815,
      "band": [
        0.008749038362039604,
        0.7294100279682418,
        0.16821794008005272
      ],
      "maxerr": 5.246003365044771e-8,
      "bandErr": 4.7977473105476065e-9,
      "coarseEvent": "time limit",
      "rRef": 0.00002014533259853124,
      "tRef": 7.148059921746608e-12,
      "energyRef": 8.80644002165809e-9
    },
    {
      "name": "random rate and stiffness controls",
      "p0": 1.5,
      "t": 10.95999999999981,
      "event": "first turn (step endpoint)",
      "r": 4.455359757779865,
      "p": -0.00027552972777952084,
      "theta": 1.2548393306536725,
      "radiated": 0.16235272032040696,
      "band": [
        0.00011667736852108868,
        0.11527950317107247,
        0.04695653421551932
      ],
      "maxerr": 6.7661817260145085e-9,
      "bandErr": 5.565294086684602e-9,
      "coarseEvent": "first turn (step endpoint)",
      "rRef": 0.000002287695862079886,
      "tRef": 4.440892098500626e-14,
      "energyRef": 3.665697481669561e-8
    },
    {
      "name": "random rate and stiffness controls",
      "p0": 2,
      "t": 59.99999999999663,
      "event": "time limit",
      "r": 63.111034300191065,
      "p": 0.9730134704255359,
      "theta": 0.6684311838330096,
      "radiated": 0.5103706652065906,
      "band": [
        0.0034219486417370977,
        0.39728357435186523,
        0.10966513960918046
      ],
      "maxerr": 1.490341383636462e-8,
      "bandErr": 2.6038077249879166e-9,
      "coarseEvent": "time limit",
      "rRef": 0.000011570974933761136,
      "tRef": 7.148059921746608e-12,
      "energyRef": 2.562198198052812e-8
    },
    {
      "name": "random rate and stiffness controls",
      "p0": 3,
      "t": 59.99999999999663,
      "event": "time limit",
      "r": 141.6963183499885,
      "p": 2.310277729929621,
      "theta": 0.36934380674445205,
      "radiated": 0.8087003820745257,
      "band": [
        0.005055288430441199,
        0.6203542661270395,
        0.18329082166991842
      ],
      "maxerr": 5.188150886681342e-8,
      "bandErr": 5.847126560709626e-9,
      "coarseEvent": "time limit",
      "rRef": 0.000019880669327676515,
      "tRef": 7.148059921746608e-12,
      "energyRef": 3.606638654396477e-9
    },
    {
      "name": "uncoupled",
      "p0": 1.5,
      "t": 59.99999999999663,
      "event": "time limit",
      "r": 32.87856358839555,
      "p": 0.5018467130286473,
      "theta": 1.1856953729471005,
      "radiated": 0,
      "band": [
        0,
        0,
        0
      ],
      "maxerr": 7.739609328427655e-9,
      "bandErr": 0,
      "coarseEvent": "time limit",
      "rRef": 0.000012846664425580911,
      "tRef": 7.148059921746608e-12,
      "energyRef": 0
    },
    {
      "name": "uncoupled",
      "p0": 2,
      "t": 59.99999999999663,
      "event": "time limit",
      "r": 86.26123045117379,
      "p": 1.4143085758698062,
      "theta": 0.6150281580185809,
      "radiated": 0,
      "band": [
        0,
        0,
        0
      ],
      "maxerr": 1.665165294539861e-8,
      "bandErr": 0,
      "coarseEvent": "time limit",
      "rRef": 0.000010491583779526081,
      "tRef": 7.148059921746608e-12,
      "energyRef": 0
    },
    {
      "name": "uncoupled",
      "p0": 3,
      "t": 59.99999999999663,
      "event": "time limit",
      "r": 159.87807727473694,
      "p": 2.645766076580862,
      "theta": 0.3595859438029567,
      "radiated": 0,
      "band": [
        0,
        0,
        0
      ],
      "maxerr": 5.610768027963786e-8,
      "bandErr": 0,
      "coarseEvent": "time limit",
      "rRef": 0.000018965770578915908,
      "tRef": 7.148059921746608e-12,
      "energyRef": 0
    }
  ],
  "maxQuadratureRef": 1.861543141856714e-10,
  "maxKernelError": 0.000111668532257303,
  "maxEnergyError": 5.610768027963786e-8,
  "maxBandError": 3.4229986789480193e-8,
  "maxRadiusRef": 0.00002236360258223158,
  "maxTimeRef": 0.010000000000044196,
  "maxRadiationRef": 0.00011081745032527623
}
```

Executed source (Node-compatible):
```javascript
function experiment(){
  const phi=(1+Math.sqrt(5))/2,k0=.4,A=1,L=1;
  let seed=481203;const rand=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)+.5)/4294967296;
  const powers=[.5,1/phi,1,1.2,phi,2,.8+.4*rand()];
  function force(a,t,n){
    const zmax=Math.log1p(t/2),h=zmax/n;
    let sum=0;
    for(let i=0;i<=n;i++){
      const z=i*h,e=Math.exp(z);
      const f=(t+2-e)**(-a)+Math.exp((1-a)*z)/(t+2-e);
      sum+=(i===0||i===n?1:i%2?4:2)*f;
    }
    return k0/2*h*sum/3;
  }
  const response=[];
  for(const a of powers){
    for(const t of [1e2,1e4,1e8,1e12]){
      const f=force(a,t,4096),coarse=force(a,t,2048);
      const pred=a<1?k0/2*t**(-a)*Math.log(t):a===1?k0*Math.log(t)/t:k0/(2*(a-1)*t);
      response.push({a,t,F:f,ratio:f/pred,ref:Math.abs(f/coarse-1)});
    }
  }
  function network(a,random=false){
    let rates=[],weights=[];
    for(let x=Math.log(1e-12)+.1;x<Math.log(20);x+=.2){
      const lam=Math.exp(x+(random?.2*(rand()-.5):0));
      rates.push(lam);weights.push(lam**a*Math.exp(-lam)*(random?.5+rand():1));
    }
    const sum=weights.reduce((s,v)=>s+v,0);
    return {rates,weights:weights.map(w=>k0*w/sum)};
  }
  const models=powers.map(a=>({name:"power "+a,a,...network(a)}));
  models.push({name:"random rate and stiffness controls",a:1.2,...network(1.2,true)});
  models.push({name:"uncoupled",a:null,rates:[],weights:[]});
  function run(model,p0,h){
    const {rates,weights}=model,n=rates.length,dim=4+n;
    let s=new Float64Array(dim);s[0]=1;s[1]=p0;
    let a=new Float64Array(dim),b=new Float64Array(dim),c=new Float64Array(dim),d=new Float64Array(dim),tmp=new Float64Array(dim);
    let e0=p0*p0/2-A,maxerr=0,t=0,band=[0,0,0],event="time limit";
    function deriv(s,out){
      let r=s[0],p=s[1],v=p/r,F=0,P=0;
      for(let j=0;j<n;j++){const y=s[4+j],k=weights[j],lam=rates[j];F+=k*y;P+=k*lam*y*y;out[4+j]=v-lam*y;}
      out[0]=p;out[1]=-2*A/r**3-F/r;out[2]=L/r**2;out[3]=P;
    }
    function bands(s){let b=[0,0,0];for(let j=0;j<n;j++)b[rates[j]<.01?0:rates[j]<1?1:2]+=weights[j]*rates[j]*s[4+j]**2;return b;}
    for(let i=0;i<Math.round(60/h);i++){
      deriv(s,a);const prev=bands(s);
      for(let j=0;j<dim;j++)tmp[j]=s[j]+h*a[j]/2;deriv(tmp,b);
      for(let j=0;j<dim;j++)tmp[j]=s[j]+h*b[j]/2;deriv(tmp,c);
      for(let j=0;j<dim;j++)tmp[j]=s[j]+h*c[j];deriv(tmp,d);
      for(let j=0;j<dim;j++)s[j]+=h*(a[j]+2*b[j]+2*c[j]+d[j])/6;
      t+=h;const now=bands(s);for(let j=0;j<3;j++)band[j]+=h*(prev[j]+now[j])/2;
      let spring=0;for(let j=0;j<n;j++)spring+=weights[j]*s[4+j]**2/2;
      maxerr=Math.max(maxerr,Math.abs(s[1]**2/2-A/s[0]**2+spring+s[3]-e0));
      if(s[1]<=0){event="first turn (step endpoint)";break;}
      if(!Number.isFinite(maxerr))throw Error("nonfinite");
    }
    return {t,event,r:s[0],p:s[1],theta:s[2],radiated:s[3],band,maxerr,bandErr:Math.abs(band.reduce((x,y)=>x+y,0)-s[3])};
  }
  const rows=[],kernel=[];
  for(const model of models){
    if(model.rates.length&&!model.name.startsWith("random")){
      for(const t of [0,1,100,1e4]){
        const val=model.weights.reduce((s,k,i)=>s+k*Math.exp(-model.rates[i]*t),0);
        kernel.push({a:model.a,t,relative:Math.abs(val/(k0*(1+t)**(-model.a))-1)});
      }
    }
    for(const p0 of [1.5,2,3]){
      const coarse=run(model,p0,.02),fine=run(model,p0,.01);
      rows.push({name:model.name,p0,...fine,coarseEvent:coarse.event,rRef:Math.abs(fine.r-coarse.r),tRef:Math.abs(fine.t-coarse.t),energyRef:Math.abs(fine.radiated-coarse.radiated)});
    }
  }
  const summary={response,kernel,rows,maxQuadratureRef:Math.max(...response.map(r=>r.ref)),maxKernelError:Math.max(...kernel.map(r=>r.relative)),maxEnergyError:Math.max(...rows.map(r=>r.maxerr)),maxBandError:Math.max(...rows.map(r=>r.bandErr)),maxRadiusRef:Math.max(...rows.map(r=>r.rRef)),maxTimeRef:Math.max(...rows.map(r=>r.tRef)),maxRadiationRef:Math.max(...rows.map(r=>r.energyRef))};
  if(summary.maxQuadratureRef>1e-6||summary.maxKernelError>.003||summary.maxEnergyError>1e-5||summary.maxBandError>1e-4||summary.maxRadiusRef>.02||summary.maxTimeRef>.021||!rows.every(r=>r.event===r.coarseEvent))throw Error(JSON.stringify(summary));
  return summary;
}
console.log(JSON.stringify(experiment(),null,2));
```

## RESUME HERE / manager handoff

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact energy identity, nonintegrable positive-memory obstruction and conditional integrable-kernel slope. P1 OPEN for autonomous arithmetic selection. The result extends SC47 in a deliberately selected classical relaxation model; not a new fundamental discovery, nor decisive falsification of the broad RH-as-physics hypothesis. Next: investigate a genuinely reciprocal oscillatory memory with sign-changing kernel, calibrated by spectral density of lossless internal oscillators coupled to outgoing continua; determine whether passive but non-completely-monotone impedance permits self-selection without prepared beats. Avoid repeating positive relaxation-rate sweep. Manager independent audit requested. Do not infer prime spectrum from the rate density that was put into the model.
