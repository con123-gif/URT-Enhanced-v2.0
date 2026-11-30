#!/usr/bin/env python3
"""RUN114, 30 November 2026: selected extension of RUN113 (1ac760a...).
Credit Alpoge, Sernau, Anthropic collaborators and Claude.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0,
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Manager board bfae45a4a063c949c8454adab05087e54297be9c, mission
d659bda372380d2f4ce11ced0abb469a0bff9e64, sprint 1bcc460b,
lightning c894234c; spine f2fa3af7, ledger 0997b65c.
Run: python RUN114_DETECTION_REVERSE.py RUN132.zip > detection.json
Actual local execution on artifact 15323328748 (run 46292558378).
ZIP/raw digest checks and archive completeness check succeeded.
Output SHA256 45e1f0f710a59fffe38645a94b86aa365bc3cf12d39782101cd960a62a213245
(42442 bytes). RUN109 and RUN132 job lists freshly confirmed success;
no new Lean compilation or regenerated graph. All roles retained.
Only actual value suppliers matched, 14 selected. Detector and 13 of
14 suppliers mask 51 (roots 0,1,4,5); prod_tableauPoly_mem_nabla mask 63.
All named nonself reverse callers below are value edges (no type or
nonself structural consumers in this projection).
Data.eq_zero_of_integral_fNatural_tableTheta sole caller exists_comparison_forms.
isolation (New.Rows.SparseThetaSum) sole caller detector.
Data.exists_fNatural_approx (New.Rows.NaturalFormNear) sole caller detector.
Data.conjHolWeight_kernelWeight_bounds sole caller detector.
First nonexclusive quantitative junction: exists_near_max
(Lib.DiscreteSeries.Holomorphic.NearMaximum) and reproducing_formula_modKernel
(Lib.Weil.Fock.ReproducingFormula) each have TWO live consumers:
detector AND Data.exists_fNatural_approx, all mask 51.
The approximation theorem itself consumes both, plus integral_mul_sum_const_mul.
That integral supplier also serves inner_adjoint_comparisonForm.
Rapid-level/holomorphy supplier Data.mul_fNatural_mem_rapidOfLevel_and_hol
also serves inner_adjoint_comparisonForm. Auxiliary lift injectivity has
three live consumers, theta realization five, joint harmonic three.
Class support range_toPoly has four callers, prod_tableauPoly_mem_nabla seven.
Full structured IDs and masks emitted by script; no proof removal.
Source resolution: FillingTheorem (801448ae...) imports RowDimension
(5f8292b8...) which imports New.Rows.Separation (cbd60ebb20b771dc6107f3d54df0397ee7707e4d).
Separation 199-236, especially 216-236, is actual detector.
NearMaximum dbbca26cdd462dedf352f136a493f43596ba68f1 lines 27-32:
nonzero rapidly decreasing holomorphic F with gap 1, bounded weight B>=2,
anti-self-conjugate level and imaginary size c>=1 yields z with F(z)!=0,
global norm <=2 norm F(z), first minimum >=1/sqrt(Bc) at EVERY g above threshold.
NaturalFormNear 2393479c4efe2c146f1251298992c00021cba4c8 lines 65-69:
same j, fixed K0,C,epsilon, strict 4 epsilon (5b)^(7 nStar)+epsilon<|K0(1)|,
each g with first minimum >=1/sqrt(5b*b^23) admits coefficients depending on g,
uniform all archimedean y approximation error <=maxOpNorm(y)^(6 nStar) epsilon.
SparseThetaSum 7c3ab33ebfb2e34b81e79db63a2decc029146d53 lines 62-66:
isolation assumes continuous holomorphic F, near-max bounds, bounded K0,
for EVERY above-threshold x and integrable holMinorsPi, holomorphic K
of weight k-w, uniform approximation and zero local weighted integral.
Conclusion |K0(1)| <= 4 epsilon B^(7m)+epsilon; contradiction at same data.
ReproducingFormula b80ae30bd3a91d5d2c107aa662a612f0fba8bb6b lines 100-108:
principal modulus, nonempty places, two character weights, K-dominance,
integrable holMinorsPi, strict stable range 2 card n < card n', embedding e,
nonzero holomorphic Q0, each class spans its real translates by Q(p,i).
For each x choose coefficients, uniformly for ALL rapid level-N psi,
local integral equals finite class/coefficient sum of global pairings.
Detector uses psi = F times the approximating combination (with source
conjugations), then class-supported Pi.single c.1 (star v) to kill each
term; v obtained from range_toPoly and prod_tableauPoly_mem_nabla.
Do not weaken class-supported arbitrary v to one fixed vector.
Adaptive decision: move from sole-caller isolation into approximation;
recompute after seeing its shared near-max and reproducer suppliers.
Backtrack from replacing only the detector with a new wrapper: both
common quantitative suppliers would survive via approximation. Keep
distinct F and carrierForm near-max contexts, no invalid state merge.
Prefer a genuinely shorter original-scope isolation proof or jointly
valid quantitative replacement, not an additional wrapper. The 38-line
detector already uses the singleton collapse. No verified code savings.
No local Lean executable; no new native dispatch per manager board.
RESUME HERE: coordinate URT/acceleration on the sole-caller isolation
proof (SparseThetaSum 62-81) and inspect whether its integral majorant
has other live consumers, preserving exact strict approximation gap.
HANDOFF TO: manager, URT compression, acceleration, editor/integration.
Independent human RH reconstruction OPEN; no O(N) proof discovery claim.
"""
import sys,hashlib,json,gzip,zipfile
from array import array
from collections import defaultdict

def need(x,msg):
    if not x: raise ValueError(msg)
def main(path):
    with open(path,'rb') as f:
        need(hashlib.file_digest(f,'sha256').hexdigest()=='b71a6ae7942d5ced305ce74505821122ad4a96e7b060971e611ce1bab7dc5c68','ZIP hash')
    wanted={'eq_zero_of_integral_fNatural_tableTheta','exists_near_max','isolation','reproducing_formula_modKernel','exists_fNatural_approx','mul_fNatural_mem_rapidOfLevel_and_hol','conjHolWeight_kernelWeight_bounds','prod_tableauPoly_mem_nabla','range_toPoly','integral_mul_sum_const_mul','auxLift_injective','exists_theta_to_principalForms','exists_isJointHarmonic','isAdelicHol_pairTheta','goodForms_mem_rapidOfLevel'}
    ids={}; keys=[]; rows={}; meta={}; targets=set(); outgoing={}; reverse=defaultdict(lambda:[[],[],[]]); h=hashlib.sha256(); header=footer=None
    def intern(x):
        k=tuple(tuple(y) for y in x)
        if k not in ids: ids[k]=len(keys);keys.append(k)
        i=ids[k]
        if k[-1][0]=='s' and k[-1][1] in wanted: targets.add(i)
        return i
    fields=(('type_constants','type_projections','type_literals'),('value_constants','value_projections','value_literals'),('constructors','group','parent','mutual_block','quotient_package'))
    with zipfile.ZipFile(path) as z,gzip.GzipFile(fileobj=z.open('job/outputs/run92/joined_root_graph.jsonl.gz')) as f:
        for line in f:
            h.update(line); r=json.loads(line); t=r['record'];need(footer is None,'trailing record')
            if t=='header':need(header is None,'duplicate header');header=r;continue
            if t=='footer':footer=r;continue
            need(t=='node' and header is not None,'schema');i=intern(r['id']);need(i not in rows,'duplicate')
            groups=[{intern(x) for field in fs for x in r[field]} for fs in fields]
            for rule in r['rules']:
                groups[2].add(intern(rule['constructor']));groups[2].update(intern(x) for field in ('constants','projections','literals') for x in rule[field])
            rows[i]=array('I',set.union(*groups));meta[i]=(r['module'],r['kind'])
            if i in targets:outgoing[i]=groups
            for k,g in enumerate(groups):
                for j in g & targets:reverse[j][k].append(i)
    need(h.hexdigest()=='a448aa317dfeb20358ecd49758b08be5703d0baa3cc5c2609b3bdc9b69b8afff','raw hash')
    need(footer['missing']==0 and len(keys)==len(rows)==footer['nodes'],'incomplete graph')
    root_ids=[intern(x) for x in header['roots']]; masks=bytearray(len(keys));q=[]
    for k,r in enumerate(root_ids):masks[r]|=1<<k;q.append((r,1<<k))
    for i,b in q:
        for j in rows[i]:
            if not masks[j]&b:masks[j]|=b;q.append((j,b))
    def rec(i):return {'id':keys[i],'module':meta[i][0],'kind':meta[i][1],'mask':masks[i]}
    detector=ids[(('s','Data'),('s','eq_zero_of_integral_fNatural_tableTheta'))]
    selected={detector}|(outgoing[detector][1]&targets)
    def detail(i):
        return dict(rec(i),reverse={role:[rec(j) for j in sorted(reverse[i][k]) if j!=i] for k,role in enumerate(('type','value','structural'))},direct_selected={role:[rec(j) for j in sorted(outgoing[i][k]&selected) if j!=i] for k,role in enumerate(('type','value','structural'))})
    result={'raw_sha256':h.hexdigest(),'terminal_bit':32,'root_order':header['roots'],'detector':detail(detector),'suppliers':[detail(i) for i in sorted(selected-{detector})],'verified_net_reduction':False}
    print(json.dumps(result,indent=2))
if __name__=='__main__':main(sys.argv[1])
