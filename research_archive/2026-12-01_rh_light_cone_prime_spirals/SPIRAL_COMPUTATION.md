# Spiral computation — 2026-12-01, first redirected cycle

Executed in JavaScript tool sandbox; independent numerical audit pending. Reproduce with `node spiral_compute.js`. AGENTS.md, BOARD.md (c3a5883fe802b5178b4b022c49185b0b08c1f13a), SPIRAL_INTERACTIONS.md (10545d3a3e4e5332518d8ab3dd07d376ea281efc), OBLIGATIONS.md (0aaf8b0fcc5c9be232ed42750d742e473c32727b) read. Prior 23 Nov scans reported no golden-specific signal; raw receipts not retrieved. Old project untouched. JavaScript used for exact source persistence instead of proposed Python filename.

## Experiment
Use all actual prime powers n in (X,2X], a=Lambda(n)/sqrt(n), u=log(n/X), D=sum a². H=c X/log X, c=1/4,1,4. Triangular Gram normalized intensity at tau=0,H computed by exact finite sum (floating evaluation); all supported pairs positive at these centers. Independently compute at tau=0 via sliding interval width 1/H, splitting at every atomic/continuum edge, exact atomic integration and 3-point Gauss-Legendre for continuum. Center before squaring by subtracting density sqrt(X)exp(u/2). Cross and cont are normalized integrals of atomic*continuum and continuum². Check exact atomic overlap identity and centered expansion with absolute tolerance 1e-8. Centered quadrature is numerical, not certified error. 128 independent phase-scrambled replicates per row using fixed LCG seed 20261201; scramble is a computational control, not an arithmetic assumption. Exact theoretical control mean 1 and variance 1/2 sum b_ij² with b=2 a_i a_j kernel/D, by orthogonality of independent uniform phases. Sample SD measures control variability, not uncertainty in prime arithmetic. Report both. Prime sieve uses true prime powers through 131072.

Separate equal-main-expansion control: S=psi, lambda=4,phi^4,8. Evaluate v=(W(log(lambda*x))-sqrt(lambda)W(log x))/sqrt(1+lambda), W(log x)=(psi(x)-x)/sqrt(x), at 2048 equally spaced log x in [log1024,log16384]. This equals (psi(lambda*x)-lambda psi(x))/sqrt(lambda*x*(1+lambda)). Report RMS and RMS adjacent increments (divide by logStep for finite-difference rate, not classical derivative at jumps). Main term cancels for every lambda. Not a zero-mode fit or equal-radius synthetic spiral; controls have different log lags, so no significance test for golden specificity.

## Executed receipt
```json
{
  "rows": [
    {
      "X": 1024,
      "c": 0.25,
      "n": 142,
      "pairs": 732,
      "raw0": 5.830117285055145,
      "rawH": 5.411708875197607,
      "centered": 0.395453578914992,
      "scrMean": 0.9978404628989674,
      "scrSD": 0.1516068465797447,
      "exactScrSD": 0.14848420388255715,
      "cross": 5.468252588723595,
      "cont": 5.501841471307013
    },
    {
      "X": 1024,
      "c": 1,
      "n": 142,
      "pairs": 163,
      "raw0": 1.9211521440966053,
      "rawH": 1.8157091554421068,
      "centered": 0.5468082780256535,
      "scrMean": 0.9973375283998427,
      "scrSD": 0.059328411571980225,
      "exactScrSD": 0.06029797107675972,
      "cross": 1.3819708272061644,
      "cont": 1.3895977883413821
    },
    {
      "X": 1024,
      "c": 4,
      "n": 142,
      "pairs": 23,
      "raw0": 1.07210772919211,
      "rawH": 1.0548340785753658,
      "centered": 0.729089276807141,
      "scrMean": 1.0012643835446204,
      "scrSD": 0.011714609774972502,
      "exactScrSD": 0.011567084093794307,
      "cross": 0.345651207063493,
      "cont": 0.3482839617420332
    },
    {
      "X": 4096,
      "c": 0.25,
      "n": 474,
      "pairs": 2551,
      "raw0": 5.968683353008512,
      "rawH": 5.529719988645866,
      "centered": 0.4630676569271491,
      "scrMean": 1.0053605497603393,
      "scrSD": 0.0807113959795282,
      "exactScrSD": 0.08181189607698264,
      "cross": 5.542556403740473,
      "cont": 5.579497111399532
    },
    {
      "X": 4096,
      "c": 1,
      "n": 474,
      "pairs": 550,
      "raw0": 1.9556231488478113,
      "rawH": 1.851038876527304,
      "centered": 0.5754598112874141,
      "scrMean": 0.9991229568645783,
      "scrSD": 0.03199480381279249,
      "exactScrSD": 0.033921481569149335,
      "cross": 1.3896510012624175,
      "cont": 1.399138664964424
    },
    {
      "X": 4096,
      "c": 4,
      "n": 474,
      "pairs": 79,
      "raw0": 1.0915682535407152,
      "rawH": 1.0729919777440833,
      "centered": 0.7462305805987315,
      "scrMean": 1.000624841928432,
      "scrSD": 0.007365041416218373,
      "exactScrSD": 0.008014996895771086,
      "cross": 0.3476944738551582,
      "cont": 0.35005127476838693
    },
    {
      "X": 16384,
      "c": 0.25,
      "n": 1629,
      "pairs": 8837,
      "raw0": 6.028038127307992,
      "rawH": 5.586505571362511,
      "centered": 0.45959017795513474,
      "scrMean": 0.9962346813138835,
      "scrSD": 0.04270551103059629,
      "exactScrSD": 0.04441240465619854,
      "cross": 5.583578239422834,
      "cont": 5.598708529492877
    },
    {
      "X": 16384,
      "c": 1,
      "n": 1629,
      "pairs": 1918,
      "raw0": 1.9974671638881034,
      "rawH": 1.8951688717474848,
      "centered": 0.6054668583279704,
      "scrMean": 0.9998396934273338,
      "scrSD": 0.018710582920064247,
      "exactScrSD": 0.018918845326174556,
      "cross": 1.3964611394053095,
      "cont": 1.4009219732505562
    },
    {
      "X": 16384,
      "c": 4,
      "n": 1629,
      "pairs": 290,
      "raw0": 1.1155005405503926,
      "rawH": 1.0957896372957603,
      "centered": 0.7675327451842118,
      "scrMean": 1.0003242730002797,
      "scrSD": 0.005750119238595124,
      "exactScrSD": 0.005302736402113809,
      "cross": 0.3491380492141942,
      "cont": 0.35030830306202193
    },
    {
      "X": 65536,
      "c": 0.25,
      "n": 5735,
      "pairs": 31430,
      "raw0": 6.124926958228454,
      "rawH": 5.68165696924809,
      "centered": 0.5216318370990756,
      "scrMean": 1.0009519804438598,
      "scrSD": 0.025092529195956427,
      "exactScrSD": 0.023940724592385443,
      "cross": 5.597191698913508,
      "cont": 5.591088276698375
    },
    {
      "X": 65536,
      "c": 1,
      "n": 5735,
      "pairs": 7034,
      "raw0": 2.0496817531866425,
      "rawH": 1.9435425055091253,
      "centered": 0.6482878480276054,
      "scrMean": 0.9992363196886523,
      "scrSD": 0.009838615410182263,
      "exactScrSD": 0.010376975876430751,
      "cross": 1.3997604448616119,
      "cont": 1.3981269845636723
    },
    {
      "X": 65536,
      "c": 4,
      "n": 5735,
      "pairs": 1033,
      "raw0": 1.1285437164909933,
      "rawH": 1.1094568129907179,
      "centered": 0.7781050607516249,
      "scrMean": 0.9996657019027421,
      "scrSD": 0.0033481761431056758,
      "exactScrSD": 0.003153165218321412,
      "cross": 0.3499962923385395,
      "cont": 0.3495539289384966
    }
  ],
  "dilation": [
    {
      "lambda": 4,
      "rms": 0.2247642558649625,
      "deltaRMS": 0.0856880227190546,
      "baseRMS": 0.2233051334392057,
      "logStep": 0.0013544644466242214
    },
    {
      "lambda": 6.854101966249686,
      "rms": 0.24094611938143543,
      "deltaRMS": 0.08497775206637227,
      "baseRMS": 0.2233051334392057,
      "logStep": 0.0013544644466242214
    },
    {
      "lambda": 8,
      "rms": 0.22462680704062485,
      "deltaRMS": 0.08601317996050109,
      "baseRMS": 0.2233051334392057,
      "logStep": 0.0013544644466242214
    }
  ],
  "maxerr": 7.909228827429615e-13,
  "seed": 20261201,
  "replicates": 128
}
```

## Scope and next step
Finite numerical evidence only. Raw intensity includes coherent positive mean and is not a signed RH diagnostic. Centering removes that mean in the measured cases; it does not establish any cutoff-uniform estimate. Randomized control omits deterministic arithmetic and is not a model of RH. No physical identification, no fitted constants, no claim of proof. RESUME HERE: derive and test the centered local residual at nonzero tau using complex interval sums and a second independent quadrature resolution; compare scaling across larger dyadic cutoffs before attempting a bound. No edits to peers or protected workflows.
