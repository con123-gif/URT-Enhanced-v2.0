from solver import Tube
for case in [(5,2,1,1,2,True),(6,2,1,1,2,True),(2,3,1,1,2,True),(3,2,2,1,2,True),(2,2,1,2,2,True),(2,2,1,1,3,True)]:
 T=Tube(*case);print('case',case,T.dim,T.run(),flush=True)
