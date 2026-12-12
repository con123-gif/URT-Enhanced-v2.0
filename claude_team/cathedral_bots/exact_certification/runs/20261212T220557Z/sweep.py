import subprocess,sys,time
lo=int(sys.argv[1]);hi=int(sys.argv[2]);rate=int(sys.argv[3]); failed=[]
for i in range(hi-1,lo-1,-1):
 a,b=f'{i/100:.2f}',f'{(i+1)/100:.2f}'
 try:
  r=subprocess.run(['./cone',a,b,str(rate)],capture_output=True,text=True,timeout=5)
  if r.returncode==0: print(r.stdout.strip(),flush=True)
  else: print('FAILED',a,b,r.returncode,r.stderr[-300:],flush=True);failed.append(i)
 except subprocess.TimeoutExpired: print('TIMEOUT',a,b,flush=True);failed.append(i)
print('COMPLETE',lo,hi,'FAILED',failed,flush=True)
