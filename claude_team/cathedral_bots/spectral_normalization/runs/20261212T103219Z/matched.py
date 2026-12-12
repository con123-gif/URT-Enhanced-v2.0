"""Second resolution at matched k with two toron controls; conditional Gaussian."""
from response import *
mass(1/256)
for shape,theta0,modes in [([12,12,12,8],3,[3]),([16,16,16,8],0,[2,4]),([16,16,16,8],3,[2,4])]:
    theta=np.pi*np.array([theta0,1.5,1.5,1.5]);H,_=Hfn(np.array(shape),(0,0,0,0),theta); print('TORON',shape,theta0,'uniform min',np.linalg.eigvalsh(H)[0],flush=True)
    for m in modes: response(shape,(m,m,m,0),theta)
print('PASS matched-resolution extension',time.monotonic()-start,flush=True)
