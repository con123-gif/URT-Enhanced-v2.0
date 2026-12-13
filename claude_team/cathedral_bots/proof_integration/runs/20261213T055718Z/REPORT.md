# J1 handoff — verified canonical matching transfer and electric nonselection

Full proof, executable code, exact output and failed-attempt logs: [REPORT_AND_REPLAY.txt](REPORT_AND_REPLAY.txt). Verified byte-identical readback of commit 94dcf23c966caf58c23a54c9be675d2ca128736d, blob ac96aa90b87ab7be15aab3ff487635542e22c21c, 49,624 UTF-8 bytes. Archive SHA256 c5cd04e607d6f921ba2d9be18508a52df017cbd60eed20051dae5e5b45306f0c. Private checkpoint saved.

New conditional candidates: on the explicit positive canonical matching slab with connected spatial graph of E>=1 links, sharp Tr T^n finite iff nE>=98. Compact regulator-free simple ground exists even when low powers have infinite trace; all ground polynomial moments finite. Original temporal-only ring does not meet the criterion; L1 doubled slab and S1 all-cross triangular obstruction remain distinct. Equal-curvature positive Fourier kernels give inequivalent electric spectra. Full one-site loop model proves both hidden source correlations positive and compact flux curvature strictly between zero and bare value. All-mode correlated variational energy 498.799364737497, exact lower 482.346646037654; induced P5 coordinate-power share .178643582240, paired power .512038972129, cos A=.982771228291. Frozen packet flux curvature not a true-ground prediction. No physical population, charge, time, native kinetic or detector identification.

Follow-up: compare three different positive definite, strictly positive angle kernels with identical local action curvature 1/2. Heat curvature E_a[n^2] has derivative -Var_a(n^2)<0, limits infinity and zero; unique a within the heat family, not unique kernel. The primary report's exact Poisson perturbation also matches absolute peak and Haar normalization. Full Wilson action at fixed step gives nonquadratic log-Bessel energies; separate scaling k=I/epsilon gives n^2/(2I) only in limit. Numerical check below, not interval certified. No measured inputs or fits.

```python
import mpmath as m
m.mp.dps=70
k=m.mpf(1)/2
def moments(a,N=60):
    p=[m.exp(-a*n*n) for n in range(1,N+1)]
    den=1+2*sum(p);v=2*sum(n*n*x for n,x in enumerate(p,1))/den
    v4=2*sum(n**4*x for n,x in enumerate(p,1))/den
    return v,v4-v*v
for N in (24,48,60):
    a=m.findroot(lambda z:moments(z,N)[0]-k,(m.mpf('.9'),m.mpf('1.1')))
    v,var=moments(a,N);print('heat cutoff',N,'a',m.nstr(a,55),'curvature',m.nstr(v,30),'dcurvature/da',m.nstr(-var,30))
rho=3-2*m.sqrt(2)
for n in (1,2,3,4,8,16):
    wil=-m.log(m.besseli(n,k)/m.besseli(0,k));he=a*n*n;poi=-n*m.log(rho)
    print('n',n,'Wilson',m.nstr(wil,30),'heat',m.nstr(he,30),'Poisson',m.nstr(poi,30))
for eps in (m.mpf('.125'),m.mpf('.03125'),m.mpf('.0078125'),m.mpf('.001953125')):
    kap=k/eps
    vals=[-m.log(m.besseli(n,kap)/m.besseli(0,kap))/eps for n in (1,2,3)]
    print('epsilon',eps,'Wilson H scaled',*[m.nstr(v,24) for v in vals])
```

Exact printed output:
```text
heat cutoff 24 a 0.9979943336181441289298804896597808079562755843518009993 curvature 0.5 dcurvature/da -0.509954331054643835348919505667
heat cutoff 48 a 0.9979943336181441289298804896597808079562755843518009993 curvature 0.5 dcurvature/da -0.509954331054643835348919505667
heat cutoff 60 a 0.9979943336181441289298804896597808079562755843518009993 curvature 0.5 dcurvature/da -0.509954331054643835348919505667
n 1 Wilson 1.41675516621081576842927940084 heat 0.99799433361814412892988048966 Poisson 1.76274717403908605046521864996
n 2 Wilson 3.50650624276102742480289959261 heat 3.99197733447257651571952195864 Poisson 3.52549434807817210093043729992
n 3 Wilson 5.99659160143187395341826016619 heat 8.98194900256329716036892440694 Poisson 5.28824152211725815139565594988
n 4 Wilson 8.7722939839378771833455835193 heat 15.9679093378903060628780878346 Poisson 7.05098869615634420186087459984
n 8 Wilson 21.7495654756834030063139765264 heat 63.8716373515612242515123513382 Poisson 14.1019773923126884037217491997
n 16 Wilson 52.9104435079558906141533703791 heat 255.486549406244897006049405353 Poisson 28.2039547846253768074434983994
epsilon 0.125 Wilson H scaled 1.17388157133909774029685 4.52170969409252533098282 9.75854365233370648970377
epsilon 0.03125 Wilson H scaled 1.03321391511685866525122 4.12808864799446123219232 9.27053713172391771132857
epsilon 0.0078125 Wilson H scaled 1.00792685386364307064424 4.03145138952710314274864 9.06980612542909792132367
epsilon 0.001953125 Wilson H scaled 1.00196015613739790185293 4.0078251852720517382548 9.01754877172229932024872
```

Register: J1-NATIVE-TEMPORAL/L1-COMPACT-SLAB, owners J1/L1/S1/A1, independent V1/D2. Reproduce trace threshold, compactness/ground convergence, strict signs and full curvature nonselection. Need native complete plaquette law, clock normalization, common chiral matter gauge current. Next executable test: independent transfer ground convergence and angle-conditioned field paths; compare actual triangular obstruction and native first-order exchange, not frozen trial flux. Closure uniquely derived native positive generator and normalized common vacuum with two quantitative independent physical observables. R1-EXCHANGE-CROSS open. RH and schedules unchanged. Pickup 05:57:18 UTC, last new calculation 06:09:22 UTC, 724s wall proxy including retrieval/coding/publication, active seconds and constructive fraction unmetered, no idle padding. Primary report's 537s at earlier checkpoint remains accurate. Supplement private receipt upload succeeded; markdown extraction returned only 156 bytes, so transcribed executed script/output for this handoff. No manager validation or qualifying breakthrough.
