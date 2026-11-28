#!/usr/bin/env python3
"""RUN107: exact RUN103 unknownIdentifier diagnostic repair, run 46149589337.
12 future-name checked quotations become raw Name literals. Seven names.
No proof body, type, axiom, or graph guard changes; fallback to distinct RUN106.
Prepared, not native replay. Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207.
"""
from pathlib import Path
import hashlib,re,sys
HERE=Path(__file__).resolve().parent
BASE=HERE/"RUN103_A2_ACCEPTED_CALLER_QUEUE.py"
CALLER=HERE/"RUN102_A2_ACCEPTED_LEAF_CALLER_TRANSPORT.lean"
BASE_BLOB="ba352e9c36009b7f6c1813cacf1577d666bcc521"
CALLER_BLOB="c25427b67f11a43fcb427294ea3911f6310a4ac6"
PATTERN=r"``(Data\.[\w.]+_run84)\b"
NAMES=["Data.card_classAut_dvd_chosenGroupOrder_run84","Data.classAut_columnLevel_eq_bot_run84","Data.finrank_ker_one_sub_centralGen_le_run84","Data.exists_chain_eq_sum_run84","Data.ramifyingOp_finrank_comap_and_short_run84","Data.span_short_ramifiedColumns_run84","Data.IsGoodDatum.gaugeLe_chain_run84"]
def blob(p):
    d=p.read_bytes()
    return hashlib.sha1(f"blob {len(d)}\0".encode()+d).hexdigest()
def require(ok,msg):
    if not ok: raise RuntimeError(msg)
def repair(s):
    m=re.findall(PATTERN,s)
    require(len(m)==12 and set(m)==set(NAMES),"future-name roster changed")
    fixed=re.sub(PATTERN,r"`\1",s)
    require(re.sub(r"(?<!`)`(Data\.[\w.]+_run84)\b",r"``\1",fixed)==s,"round trip failed")
    return fixed
def main():
    require(blob(BASE)==BASE_BLOB and blob(CALLER)==CALLER_BLOB,"input changed")
    src=BASE.read_text()
    old="shutil.copyfile(CALLER,path)"
    require(src.count(old)==1,"caller staging changed")
    repair(CALLER.read_text())
    if sys.argv[1:]==["--self-test"]:
        print("12 future quotations repaired; exact round trip; no Lean replay")
        return
    src=src.replace(old,"path.write_text(repair(CALLER.read_text()))")
    src=src.replace('"run103.json"','"run107.json"')
    scope={"__file__":str(BASE),"__name__":"theta107_runner","repair":repair}
    exec(compile(src,str(BASE),"exec"),scope)
    scope["main"]()
if __name__=="__main__":main()
