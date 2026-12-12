from itertools import product, combinations
from math import prod
from sympy import Matrix, zeros, ones, eye, diag

def vote(x):
    return 1 if x >= 0 else -1

A, seen, failed = zeros(1), [], []
while A not in seen:
    seen.append(A)
    n = A.rows
    b = (A * ones(n, 1)).applyfunc(vote)
    while True:
        scores = [x*y for x, y in zip(b, A*A*b)]
        if max(scores) <= n-1:
            break
        b[scores.index(max(scores))] *= -1
    if all(0 <= z <= 2 for z in A*b):
        A = A.row_join(b).col_join(b.T.row_join(zeros(1)))
    else:
        failed.append(n)
        A = diag(*b) * A * diag(*b)

print("Growth", [a.rows for a in seen], "period", len(seen)-seen.index(A))

W = Matrix(list(product((-1, 1), repeat=n)))
I = eye(W.rows)
U = ((W*A).applyfunc(vote)*W.T).applyfunc(lambda d: int(d == n))
T = (W*W.T).applyfunc(lambda d: int(d == n-2))
H = Matrix.hstack(*(I-U-T).nullspace())
P = H * (H.T*H).inv() * H.T
print("Memories", W.rows, "hidden modes", H.cols)

m = failed[0]
B = A[:m, :m]**2
pairs = [(i,j) for i,j in combinations(range(m), 2) if B[i,j]]
f = Matrix([prod(w[i]-B[i,j]*w[j]//2 for i,j in pairs)
            if min(w[m:]) == 1 else 0 for w in W.tolist()])

single = I[:, -1]
inherited = single + I[:, -2]
for name, v in [("Single", single), ("Inherited", inherited), ("First failure", f)]:
    h = P*v
    c = h.dot(U*h)/h.dot(h)
    print(name, (1+c)/2, (1-c)/2, "overlap", c)
