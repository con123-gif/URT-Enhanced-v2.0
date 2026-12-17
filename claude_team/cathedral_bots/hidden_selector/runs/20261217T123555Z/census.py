from collections import Counter
from fractions import Fraction
D={0:2,10:12,16:30,18:20}
c=Counter({0:1})
for n in range(1,9):
 c=Counter({e:sum(c.get(e-h,0)*d for h,d in D.items()) for e in range(18*n+1)})
 a,b=c[18],c[16]
 assert a==n*20*2**(n-1) and b==n*30*2**(n-1)
 print(n,a,b,Fraction(b,a+b))
 if n>=2: print('excess36',c[36],c[34],Fraction(c[34],c[36]+c[34]))

# H2 conditional finite reservoir census. Source: Dec 8 private native_exchange.py and docs/RESEARCH_STATE.md Q164–165: H64 spectrum 0(2),10(12),16(30),18(20), hidden ranks 4 each, energies 3,5. For n independent H64 copies the coefficient c_n(E) of (2+12x^10+30x^16+20x^18)^n counts bath states. Under explicitly additional uniform microcanonical mixing, p5=c_n(E-2)/(c_n(E)+c_n(E-2)). At E=18 the odds are 3/2 for all n. At E=36, c_n(34)=600 n(n-1)2^(n-2), c_n(36)=400 binom(n,2)2^(n-2)+4320 n binom(n-1,2)2^(n-3) (the latter term is 16+10+10). Correction: coefficient for 16+10+10 is 30*12^2=4320. Thus p5=15/(20+27(n-2)) for n>=2. Executed Python output for n=2..8: 3/4,15/47,15/74,15/101,15/128,3/31,15/182. E=18 all 3/5. No Delta or target used. This is a state-counting result, not an attractor: native swap only connects rank-four supports and does not establish ergodicity. Alternative E=18 shows dependence on conserved energy. Next: owner Hidden Selector, checker Exact Certification, construct connectivity of actual pair and NOV7 vertices on these shells and test irreducibility and stationary measure; closure requires derived energy preparation and rate gap. Original repository state, programme, registry and initial allocation fetched; latest handoff and remaining packages not reviewed in this limited run. No independent review, no physical closure, no RH changes. Reproduce with python census.py. Active duration not measured; ten-minute target not established.
