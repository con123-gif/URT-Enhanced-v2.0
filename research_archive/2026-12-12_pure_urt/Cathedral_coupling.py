"""Cathedral coupling experiment. Python 3.9+ with no third-party imports.

Question
--------
Can the one-mark update itself multiply a signal by the proposed URT
coupling at each tick? No. All its reached terminal orbits have period two.
For any nonzero observable of the current state alone, f(next) = q f(now)
implies f(now) = q^2 f(now). Thus q must be +1 or -1. Once transient data
are forgotten, any fixed-length window of the same orbit also repeats.

The following separate construction is a conditional existence result.
The choices below were made with the target known. It is an exact limiting
statistic, with no fitted numbers. It does not establish a unique law.

1. The signed plane
-------------------
Order the two memories x,y by decreasing x^T S x. Direct integer checks
over all allowed local minima give orthogonal signs x,y of norm sqrt(6)
and Sx=x+2y, Sy=2x-y. A flip on coordinate j is the difference 2e_j
between f_j=(S+I)e_j and d_j=(S-I)e_j. Since S^2=5I, the first is fixed
by the sign vote and the second reverses all its signs. Thus the unique
linear lift taking each such difference to its fixed endpoint is
H=(S+I)/2. In the orthonormal memory basis its columns are (1,1),(1,0).

2. Counting an extra response
-----------------------------
Count every proposed link word v exactly once, even when it does not win.
At a phase x the variable part of the actual cost 31-4k/sqrt(6) is given
by k=x^T S v/2. This score, rather than the winning trajectory, is used
below. Both phases have the same distribution. The components of Sx have
absolute values 1,1,1,3,3,3. Thus k is integral with variance 15/2.
The Laurent polynomial for its multiplicities is
    z^(-6) (1+z)^3 (1+z^3)^3.
Let c_m(j) be the coefficient of z^j in the m-th power. Multiplication
here assumes fresh independent trial choices at every return. For m visits
to each phase, let j,l be their two sums. Set d=15m and u=(j^2+l^2)/d.
This gives mean u=1. The new budget comparison uses the mean of the
aggregated power, not the cost of any individual growth step.

The chosen response per plane cell is proportional to the available
fraction max(1-u,0), with weight 1 for the central sum j=l=0. That sum
means zero signed correlation, not zero growth mismatch. Cell area is 1/d.
Write N=64^(2m), W(j,l)=c_m(j)c_m(l) and define
    A_m = N/(d c_m(0)^2),
    R_m = sum W(j,l) max(1-u,0) / (d c_m(0)^2).
A_m is the total area without the budget factor. R_m/A_m is the
probability-weighted mean spare fraction. The analogous mean excess
max(u-1,0) is exactly equal since mean u=1. The code verifies small
cases by independent direct convolution. For larger m it uses polynomial
coefficient recursion, partial sums and arbitrary-precision integers.

3. Why the limits are exact
---------------------------
The normalized characteristic function is
    h(t) = cos(t/2)^3 cos(3t/2)^3.
Its modulus on [-pi,pi] is strictly below one away from zero, and
log h(t) = -15 t^2/4 - 41 t^4/32 + O(t^6) near zero.
In the Fourier coefficient formula substitute t=2s/sqrt(15m).
For bounded s, h(t)^m -> exp(-s^2). Near zero the integrand is bounded
by exp(-s^2/2), and away from zero the contribution decays exponentially.
The Fourier factor has modulus one, hence the integrated error is uniform
in integer j. Using the Fourier transform of a Gaussian gives
    sqrt(15 pi m) c_m(j) / 64^m = exp(-j^2/(15m)) + o(1).
In particular A_m -> pi. On the unit disk the summand of R_m divided by
cell area thus tends uniformly to exp(-u) max(1-u,0). The Riemann sum
converges to the planar integral
    pi * integral from 0 to 1 of (1-u)exp(-u) du = pi/e.
The primitive is u exp(-u). A separate check uses the fourth-order term:
the relative central coefficient correction is -41/(600m), since the
Gaussian average of s^4 is 3/4. Thus m(A_m/pi-1) tends to 41/300.
The same limit follows by expanding to fourth order on |s| <= m^(1/12)
and bounding the Gaussian tails outside. The Gaussian law is a consequence
of this counting assumption, not an extra temperature calibration.

4. An additional wave experiment
--------------------------------
Postulate i dpsi/dt = H psi, observing the slow amplitude when the fast
mode completes one full revolution. The two eigenvalues are phi and
-1/phi. The common positive time scale cancels. T=2pi/phi gives a slow
factor exp(2pi i/phi^2). Reversing the time convention conjugates it.
The proposed complex response multiplies that factor by R_m in the limit.
For an entirely finite approximation, let (p,r)=H^m(1,0), s_m=(p+r)/p,
and t=A_m/(m s_m). Iterate (I+i t H)^(-1)(I-i t H) exactly m times.
The two matrices being divided are complex conjugates.
On an eigenline of rate lambda each step is (1-i t lambda)/(1+i t lambda),
hence this converges to exp(-2pi i lambda/phi). The direction (-r,p)
approaches the slow eigenline and (p,r) approaches the fast one. The
finite algorithm uses only rational operations before numerical display.
The wave loop uses floating point for speed. No target constant is an
input to the computation. The comparison function runs separately.

5. Scope and controls
---------------------
Using unit probability instead of unit central weight divides the limiting
magnitude by pi. Using S itself as the generator gives opposite equal
rates and hence phase one after a fast turn. Both alternatives have zero
adjustable coefficients. Counting unused budget as coherent amplitude,
driving a wave with H, and identifying one fast return with one clock
link remain physical assumptions. The same temporal turn assigned per
link or per circuit yields different global phases on a 24-link ring.
The area can exceed one. It is neither a probability nor the eigenvalue
of the original two-state permutation. No empirical coupling is predicted.

Run with python3 Cathedral_coupling.py.
"""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import isqrt

def dot(x, y):
    return sum(a*b for a, b in zip(x, y))

def echo(S, x):
    return tuple(dot(row, x) for row in S)

def less(a, n, b):
    # Exact test for a*sqrt(n) < b, even for negative inputs.
    return n*a*abs(a) < b*abs(b)

def grow(keep, S=((0,),), x=(1,), history=()):
    state = (S, x)
    if state in history:
        yield history[history.index(state):]
        return
    history += (state,)
    n = len(x)
    trials = {}
    for v in product((-1, 1), repeat=n):
        z = echo(S, v)
        trials[v] = dot(z, z), 2*dot(x, z)

    # Cost = q + 1 - c/sqrt(n). Keep every local minimum.
    for v, (q, c) in trials.items():
        if any(dot(v, w) >= n-4 and less(r-q, n, d-c)
               for w, (r, d) in trials.items()):
            continue
        if less(n-q-1, n, -c):  # Cost exceeds n
            yield from grow(keep, S, v, history)
        else:
            rows = tuple(row+(a,) for row, a in zip(S, v))
            new_S = rows + (v+(0,),)
            new_x = (x if keep else v) + (1,)
            yield from grow(keep, new_S, new_x, history)


def vote(S, x):
    v = echo(S, x)
    assert 0 not in v
    return tuple(1 if a > 0 else -1 for a in v)

def experiment():
    """Construct the actual two-cycle and check every tied growth history."""
    runs = list(grow(True))
    records = []
    for cycle in runs:
        assert len(cycle) == 2
        S, a = cycle[0]
        R, b = cycle[1]
        n = len(a)
        assert R == S and all(dot(r, t) == (n-1)*(i == j)
                              for i, r in enumerate(S) for j, t in enumerate(S))
        x, y = sorted((a, b), key=lambda v: -dot(v, echo(S, v)))
        assert vote(S, x) == y and vote(S, y) == x and dot(x, y) == 0
        assert echo(S, x) == tuple(i+2*j for i, j in zip(x, y))
        assert echo(S, y) == tuple(2*i-j for i, j in zip(x, y))
        words = list(product((-1, 1), repeat=n))
        fixed = {v for v in words if vote(S, v) == v}
        reverse = {v for v in words if vote(S, v) == tuple(-u for u in v)}
        columns = [tuple(S[j][i]+int(i == j) for j in range(n)) for i in range(n)]
        anti = [tuple(S[j][i]-int(i == j) for j in range(n)) for i in range(n)]
        assert all(col in fixed and alt in reverse for col, alt in zip(columns, anti))
        # Check the matching of each fixed pattern to a unique one-flip reversing word.
        assert all(sum(dot(v,w) == n-2 for w in reverse) == 1 for v in fixed)
        # A=(I+S)/2 maps the contrast 2e_i to its fixed endpoint.
        basis = [x, y]
        H = tuple(tuple(Fraction(dot(u,v)+dot(u,echo(S,v)), 2*n) for v in basis)
                  for u in basis)
        # All binary proposals, including the ones that do not win.
        def scores(u):
            values = [dot(u,echo(S,w)) for w in words]
            assert all(v % 2 == 0 for v in values)
            return Counter(v//2 for v in values)
        counts = scores(x)
        assert scores(y) == counts
        assert all(less(n-1-dot(echo(S,w),echo(S,w)),n,-2*dot(u,echo(S,w)))
                   for u in basis for w in words)
        records.append((H, counts))
    assert all(r == records[0] for r in records)
    H, counts = records[0]
    assert H == ((1,1),(1,0))
    assert sum(counts.values())==64
    # The second tested generator, S on the orbit plane, squares to 5I.
    A = tuple(tuple(2*H[i][j]-int(i==j) for j in range(2)) for i in range(2))
    assert all(dot(a,b)==5*int(i==j) for i,a in enumerate(A) for j,b in enumerate(A))
    return len(runs), H, counts

def coarse_counts(counts, m):
    """Exact multiplicities for m repetitions of a single phase.

    The full one-step histogram is checked against the product polynomial.
    Q(z)=(1+z)(1+z^3). The m-step polynomial is Q(z)^(3m).
    Use Q P'=(3m) Q' P to obtain coefficients up to the middle.
    """
    assert m > 0
    base = Counter({0:1})
    for _ in range(3):
        base = Counter({k:sum(base[k-j] for j in (0,1,3,4))
                        for k in range(max(base)+5)})
    assert base == Counter({k+6:v for k,v in counts.items()})
    # Store the small central window only.
    d = 2*m*sum(i*i*v for i,v in counts.items())//sum(counts.values())
    assert d == 15*m
    top = isqrt(d)
    center = max(counts)*m
    tail = []
    a = [0,0,0,1]
    for i in range(1,center+1):
        v = ((3*m+1-i)*a[-1]+(9*m+3-i)*a[-3]+(12*m+4-i)*a[-4])
        a = a[1:]+[v//i]
        if i >= center-top:
            tail.append(a[-1])
    assert len(tail) == top+1
    c = tail[::-1]
    # Independent binomial expression for the central coefficient.
    # A 3-weight and a 1-weight block each contain 3m binary signs.
    if m <= 128:
        from math import comb
        direct = sum(comb(3*m,i)*comb(3*m,6*m-3*i)
                     for i in range(m,2*m+1))
        assert direct == c[0]
    return d,c

def count_areas(counts,m):
    """Exact summation on a disk by prefix sums. No density is assumed."""
    d,c = coarse_counts(counts,m)
    h = [c[0]]+[2*x for x in c[1:]]
    masses, moments = [], []
    mass = moment = 0
    for i, v in enumerate(h):
        mass += v
        moment += i*i*v
        masses.append(mass)
        moments.append(moment)
    total = 0
    for i,v in enumerate(h):
        b = d-i*i
        j = isqrt(b)
        total += v*(b*masses[j]-moments[j])
    all_pairs = sum(counts.values())**(2*m)
    unit = c[0]**2
    # Area, spare-budget area, probability-normalized spare budget.
    return (Fraction(all_pairs, d*unit), Fraction(total, d*d*unit),
            Fraction(total, d*all_pairs))

def small_check(counts):
    """Independent small cases, literal convolution followed by a double sum."""
    h = Counter({0:1})
    for m in range(1, 6):
        nxt = Counter()
        for i,x in h.items():
            for j,y in counts.items():
                nxt[i+j] += x*y
        h = nxt
        d = 15*m
        plus = sum(x*y*max(d-i*i-j*j,0) for i,x in h.items() for j,y in h.items())
        minus = sum(x*y*max(i*i+j*j-d,0) for i,x in h.items() for j,y in h.items())
        assert plus == minus
        area,spare,mean = count_areas(counts,m)
        assert spare == Fraction(plus,d*d*h[0]**2) and spare == area*mean

def finite_return(H,m,area):
    """Cayley evolution with the fast rate inferred from the matrix.
    All finite steps can use rational real and imaginary parts. Here the two
    scalar ratios are converted to floats only for the propagation.
    """
    p,r = 1,0
    for _ in range(m):
        p,r = int(H[0][0])*p+int(H[0][1])*r, int(H[1][0])*p+int(H[1][1])*r
    fast = Fraction(p+r,p)
    t = float(area / (m*fast))
    # (I+i t H)^(-1)(I-i t H) for the verified two-by-two H.
    den = 1+t*t+1j*t
    a,b,c = (1-t*t-1j*t)/den, -2j*t/den, (1-t*t+1j*t)/den
    def evolve(z,w):
        for _ in range(m):
            z,w = a*z+b*w,b*z+c*w
        return z,w
    r0 = r/p
    z,w = evolve(-r0,1.0)
    slow = (-r0*z+w)/(1+r0*r0)
    z,w = evolve(1.0,r0)
    rapid = (z+r0*w)/(1+r0*r0)
    return slow,rapid

def calculate(levels):
    count,H,hist = experiment()
    small_check(hist)
    print('Identical plane and histogram across',count,'growth paths')
    print('One-phase scores, with multiplicities:',sorted(hist.items()))
    print('Original binary return has period two. Following rows use the extra observable.')
    print('m      area         spare area    mean spare    real part      imag part      fast error')
    out = []
    for m in levels:
        area,spare,mean = count_areas(hist,m)
        slow,fast = finite_return(H,m,area)
        z = float(spare)*slow
        out.append((m,float(area),float(spare),float(mean),z,abs(fast-1)))
        print(f'{m:5d}  {float(area):.9f}  {float(spare):.9f}   {float(mean):.9f}   '
              f'{z.real:+.9f}   {z.imag:+.9f}   {abs(fast-1):.3g}')
    return out

def comparison(rows):
    # External target introduced only after finite counts and returns.
    import cmath
    from math import pi, e, sqrt
    phi = (1+sqrt(5))/2
    q = (pi/e)*cmath.exp(2j*pi/(phi*phi))
    print('Target for comparison:',q)
    print('Last complex error:',abs(rows[-1][4]-q))
    # Fourth cumulant correction from the measured one-step score histogram.
    # Symmetry makes the third cumulant vanish.
    _,_,hist = experiment()
    mu2=sum(k*k*h for k,h in hist.items())/sum(hist.values())
    mu4=sum(k**4*h for k,h in hist.items())/sum(hist.values())
    first_correction=(3-mu4/(mu2*mu2))/4
    print('Predicted limit of m*(area/pi-1):',first_correction)
    print('Last observed m*(area/pi-1):',rows[-1][0]*(rows[-1][1]/pi-1))
    print('If assigned per link, 24-link principal angle:',cmath.phase(q**24))
    print('If assigned per circuit, principal angle:',cmath.phase(q))
    print('Conjugate phase for reversed evolution:',q.conjugate())
    print('Probability normalization instead of center normalization:',q/pi)
    assert abs(rows[-1][4]-q)<abs(rows[0][4]-q)

if __name__=='__main__':
    comparison(calculate([1,2,4,8,16,32,64,128,256,512,1024,2048,4096,8192,16384]))
