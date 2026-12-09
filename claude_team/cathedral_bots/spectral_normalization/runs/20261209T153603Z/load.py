from pathlib import Path
import numpy as np
import sys
# Supply the root of the original repository checkout (or Dec8 archive's charged_native directory).
root=Path(sys.argv[1]).resolve()
p=root/'research_archive/2026-11-17_q161_thermodynamic_photon/Q161_THERMODYNAMIC_PHOTON_NATIVE_CERT.py'
s=p.read_text().split('# Fix: source-native KMS transfer scale')[0]
d={'__file__':str(p),'__name__':'n1_source'}
exec(compile(s,str(p),'exec'),d)
np.savez('native.npz',er=d['er'],el=d['el'],D=d['D'],F=d['F'],B=d['B'],g5=d['g5'],r=d['r'],M=float(d['v'].M_EXACT))
