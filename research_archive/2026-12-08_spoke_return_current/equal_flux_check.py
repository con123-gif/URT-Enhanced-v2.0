"""Exact check for a reciprocal, equal-flux scatterer on the same shell."""
from itertools import product
import sympy as sp
from microscopic_return_current_check import shell


def verify():
    edges, _, kernel = shell()
    n = kernel.rows
    ones = sp.ones(n, 1)
    uniform = ones / n
    signs = sp.Matrix(next(s for s in product((-1,1), repeat=n)
                           if sum(s) == 4 and sum(s[i]*s[j] for i,j in edges) == -6))
    mean = uniform.dot(signs)
    g = signs - mean * ones
    u = sp.symbols("u", real=True)
    # A low-field symmetric stochastic change that preserves flux at every port.
    scatter = (ones*ones.T + u*g*g.T) / n
    assert scatter == scatter.T and scatter*ones == ones
    assert min(scatter.subs(u, 0)) > 0
    transition = kernel * scatter
    assert (uniform.T * transition).applyfunc(sp.expand) == uniform.T
    plus, minus = (ones+signs)/2, (ones-signs)/2
    def pair(x, y):
        return sp.expand(x.dot(transition*y)/n)
    odds = pair(plus,plus)*pair(minus,minus)/(pair(plus,minus)*pair(minus,plus))
    calibration = sp.diff(sp.log(odds),u).subs(u,0)/4
    assert calibration > 0
    db = sp.diff(pair(signs,signs),u) / calibration
    assert db == (1-mean**2)**2
    print("All twelve port fluxes remain uniform. The sign mean remains", mean)
    print("dh/du =", calibration, "and the event pair susceptibility db/dh =", db)


if __name__ == "__main__":
    verify()
