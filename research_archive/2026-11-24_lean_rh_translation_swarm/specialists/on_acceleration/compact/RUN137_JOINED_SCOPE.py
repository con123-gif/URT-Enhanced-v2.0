"""RUN137: join authenticated RUN136 manifest and RUN112 census; no source deletion.
Reproduce: python RUN136_ROOT_CONDITIONED_SCOPE.py failed.zip accepted.zip corrected.zip scope.json
python ../../kernel_extractor/compact/RUN112_MODULE_CENSUS.py accepted.zip corrected.zip > census.json
python RUN137_JOINED_SCOPE.py scope.json census.json joined.json
Input ZIP IDs 15327006219, 15323328748, 15329551327. Credit Alpoege, Sernau,
Anthropic collaborators and Claude. Original pin 72fead102f663d5c7a407964a13dc0cf9d977207.

29 Nov 2026, board 6d2aa3b24b577e96b7b218998a780c8f226a35b4.
Actual local Python independent recovery of 794 original blobs against corrected
manifest, 42 stage source/object hashes, constructor-inclusive three-root census
from raw graph a448aa317dfeb20358ecd49758b08be5703d0baa3cc5c2609b3bdc9b69b8afff.
Exact source manifest digest matches RUN136. All three root totals match RUN112,
standard axiom roster checked in each. Full independent joined scan elapsed 21.94s,
peak RSS 365280 KiB; graph phase 19.34s. This script's exact join tested on projections
of those independently recomputed maps: joined SHA256
4fec9c68655322cfd5b338d6ceca111dba7ddf49e765988b85c673744f6622a4.
No native Lean run or new graph generation. Original comparator 76149 code lines,
alternate 81138. Each single board edge and first two LongForms edges cut zero
modules. All three LongForms edges together disconnect 10 modules/1302 code
lines, of which 9 modules contain 440 terminal-live declarations. LongForms
itself 58 code lines and zero live, but its children remain mathematically needed.
Adding the board FitTwistsExist edge does not change the result: two other
direct imports remain (C2ValueFamilyTransport, LongForms). All six target edges
cut 71 modules/7749 code lines with 2928 live declarations, so invalid as deletion.
This is header sensitivity, NOT a proof replacement. Actual source inspection:
C2SquaredStarMinimal lines 120-135, 183, 223-249 explicitly copy old
Data.integral_forms_long proof body and check old types and dependencies.
Dep94DirectRelativeChainHeight 237-250 names old volume and height declarations
in its negative controls. EditorSignedEventualDeterminant 189-199 uses
heightLe_volume_ratio_sq and 215-232 checks original Data.integral_forms_long
type and old names. Therefore replacing imports with children alone cannot
preserve existing source elaboration/guards. Do not delete or hide old proof
construction in metaprograms. The least-resistance route changes from
individual header cuts to genuine in-place comparison-form simplification,
already assigned to URT/kernel lanes; no new overlay or duplicate CI.

Fresh immutable Git blob reads of last three metadata-only modules, independently
hashed with SHA1 Git framing and recounted (physical/nonblank/code):
C2DirectRealMatching aaec88856a302d40e1e501395da463f7a0f28d50 98/88/82;
C2DirectDeterminantTransport 1c1c1a5370e06e831e900cae35cdc68cb0eebd37 67/63/56;
C2ValueFamilyTransport 7e912b212aa0a365106cca2e7a0c30a17eb65ff6 64/60/50.
All three matched captured headers/counts; previous ten retained from RUN136.
The manifest metadata_only flag means not contained in the downloaded RUN132 ZIP,
not a claim of missing source on GitHub. Full baseline frozen; A1-C3 remain open.
RESUME HERE: send exact three elaboration blockers and nine live dependency
modules to manager; await reviewed positive in-place supplier change before
recomputing incremental invalidation; never dispatch a duplicate native job.
HANDOFF TO manager, integration, kernel and URT compression.
"""
import hashlib,json,sys
from pathlib import Path

def need(x,m):
    if not x:raise ValueError(m)
def digest(x):return hashlib.sha256(x).hexdigest()
def module(n):return n.removesuffix('.lean').replace('/','.')
raw=Path(sys.argv[1]).read_bytes();need(digest(raw)=='638289e4462a3b03a02d0960bd7413e1b6925d9de13d859c29e94c2fb4c3df1d','RUN136 manifest');s=json.loads(raw)
c=json.loads(Path(sys.argv[2]).read_text());need(c['roots']==['urt_native_zeta_line','run119_a2_b4_paired_relative_zeta_line','run132_same_q_zeta_line'],'root roster')
need([(x['nodes'],x['edges'],x['source_modules'],x['source_declarations']) for x in c['counts']]==[(207825,8747620,792,37524),(207937,8760375,791,37475),(208027,8775954,790,37461)],'census totals')
orig={n for n,v in s.items() if v['original']};alt={n for n,v in s.items() if v['accepted']};g={n:v['imports'] for n,v in s.items()}
live={module(n):v for n,v in c['source_module_counts'].items()};need(set(live)==orig,'source join');ov={module(n):v for n,v in c['nonmanifest_module_counts'].items()}
terminal={n:live[n][-1] if n in orig else ov.get(n,0) for n in s};need(sum(terminal[n] for n in orig)==37461,'original live count')
def reach(root,removed=()):
    removed=set(removed);seen=set();q=[root]
    for n in q:
        if n in seen or n not in g:continue
        seen.add(n);q.extend(d for d in g[n] if (n,d) not in removed)
    return seen
def effect(es):
    cut=alt-reach('Run132SameQTerminal',es)
    return dict(edges=sorted(es),modules=sorted(cut),code=sum(s[n]['counts'][2] for n in cut),terminal_live=sum(terminal[n] for n in cut))
need(reach('Main')==orig and reach('Run132SameQTerminal')==alt,'header closure')
L='New.Endgame.LongForms';F='New.Selmer.FitTwistsExist';e=[('C2SquaredStarMinimal',L),('Dep94DirectRelativeChainHeight',L),('EditorSignedEventualDeterminant',L),('C1FiniteBudgetMinimal',F)];need(all(v in g[u] for u,v in e),'board edges')
all_e=sorted((u,v) for u in alt for v in g[u] if v in (L,F));p=[effect([x]) for x in e]+[effect(e[:k]) for k in (2,3,4)]+[effect(all_e)]
need([(x['code'],x['terminal_live']) for x in p]==[(0,0)]*5+[(1302,440),(1302,440),(7749,2928)],'probe drift')
need(effect([('Main',L)])['code']==0 and {n for n in orig if terminal[n]==0}=={'Main','New.Main',L,F},'negative controls')
rows={n:{**v,'live_original_roots':live.get(n),'terminal_live':terminal[n]} for n,v in s.items()}
r=dict(rows=rows,probes=p,all_direct_importers=all_e,original_code=sum(s[n]['counts'][2] for n in orig),alternate_code=sum(s[n]['counts'][2] for n in alt),verified_net_reduction=False,native_replay=False)
b=json.dumps(r,sort_keys=True,separators=(',',':')).encode();Path(sys.argv[3]).write_bytes(b);print('joined_sha256',digest(b));print('probes',[(x['code'],x['terminal_live']) for x in p])
