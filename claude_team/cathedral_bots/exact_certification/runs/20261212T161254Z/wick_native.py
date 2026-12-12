from pathlib import Path
exec(Path(__file__).with_name('native_replay.py').read_text().split('for label,ps,c')[0])
# full eight raw ico face coordinates, split O,E and diagonal.
x,y,z=geom['icosahedron']['points'].T
raw=C@np.column_stack([x,y,z,y*z,z*x,x*y,x*x-y*y,(x*x+y*y-2*z*z)/np.sqrt(3)])
left=np.linalg.pinv(raw); mat=left@M@left.T
print('coefficient matrix',np.array2string(mat,precision=12,suppress_small=True))
coeff=left@u; print('D coeff',coeff)
print('M covariance expansion residual',np.linalg.norm(M-raw@mat@raw.T))
print('ratio -2m01/(a*b)',-2*mat[0,3]/(coeff[0]*coeff[3]))
