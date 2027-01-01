"""Independent normalized polynomial and discriminant checks."""
from fractions import Fraction
import numpy as np
import matplotlib.pyplot as plt

LABELS = ("One real pair and a quartet", "One real and two imaginary pairs",
          "Three real pairs", "Double root", "Triple root")


def exact_class(d, h, j):
    # Preserve rational inputs. Floating-point values denote their exact binary values.
    d, h, j = (Fraction(x) for x in (d, h, j))
    if h <= 0 or j <= 0:
        raise ValueError("Positive-B classification requires h,j > 0")
    u, v, w = d-1, h+j-d, -h
    p = u*u-3*v
    q = 2*u**3-9*u*v+27*w
    determinant = 4*p**3-q*q
    if not determinant:
        return 4 if p == q == 0 else 3
    if determinant < 0:
        return 0
    return 1 if u > 0 or v < 0 else 2


def classify(d, h, j):
    if all(np.isscalar(value) for value in (d, h, j)):
        return exact_class(d, h, j)
    arrays = np.broadcast_arrays(d, h, j)
    if any(np.iscomplexobj(a) for a in arrays):
        raise TypeError("Expected real parameters")
    # A float conversion can erase a rational offset before the fallback.
    if any(a.dtype.kind == "O" or a.dtype.itemsize > 8 or
           (a.dtype.kind in "iu" and a.dtype.itemsize == 8 and
            ((a > 2**53) | (a < -2**53)).any()) for a in arrays):
        return np.vectorize(exact_class, otypes=[int])(*arrays)
    d, h, j = (a.astype(float, copy=False) for a in arrays)
    if not all(np.isfinite(a).all() for a in (d, h, j)) or (h <= 0).any() or (j <= 0).any():
        raise ValueError("Expected finite d,h,j with h,j > 0")
    u, v, w = d-1, h+j-d, -h
    with np.errstate(over="ignore", invalid="ignore"):
        delta = u*u*v*v-4*v**3-4*u**3*w-27*w*w+18*u*v*w
        # Bound cancellation in the coefficient construction as well as in delta.
        a, b = abs(d)+1, abs(h)+abs(j)+abs(d)
        scale = a*a*b*b+4*b**3+4*a**3*abs(w)+27*w*w+18*a*b*abs(w)
        close = ~np.isfinite(delta) | (abs(delta) <= 128*np.finfo(float).eps*scale)
    result = np.where(delta < 0, 0, np.where((u > 0) | (v < 0), 1, 2))
    for i in np.flatnonzero(close):
        result.flat[i] = exact_class(d.flat[i], h.flat[i], j.flat[i])
    return result


def coefficients(x, y, A, B, ell):
    """Static polynomial in z, in scan units, including its spatial specialization."""
    x, y, A, B, ell = map(Fraction, (x, y, A, B, ell))
    s = ell*(ell+2)
    weight = 2*x/(y+Fraction(3, 2)+x/2)**2
    temporal = weight*B
    spatial = 1-weight*A*s
    return list(map(float, (temporal, spatial-temporal, s-3/(1+x)-spatial, -x*s/(1+x))))


def audit(cases):
    from audit_grid import match
    worst = (0., None)
    for key, exponents in cases.items():
        roots = np.sqrt(np.roots(coefficients(*key)).astype(complex))
        pairs = np.r_[roots, -roots]
        exponents = np.array(exponents)
        error, _ = match(exponents, pairs)
        if error > worst[0]:
            worst = error, key
    assert worst[0] < 2e-8, worst
    return worst


def branches(path):
    fig, axes = plt.subplots(1, 2, figsize=(6.6, 3.1), layout="constrained")
    ell = np.unique(np.round(np.geomspace(2, 3000, 260)).astype(int))
    k = np.sqrt(ell*(ell+2))
    rates = []
    for l in ell:
        roots = np.sort(np.roots(coefficients(1, 1, .1, -.01, int(l))))
        assert roots[0] < 0 < roots[1] < 1 < roots[2]
        rates.append(np.sqrt(abs(roots)))
    omega, low, high = np.array(rates).T
    for data, name, color in zip((low, high, omega),
            ("Lower growth", "Upper growth", "Oscillation"), ("#00685f", "#b64922", "#374d8a")):
        axes[0].loglog(k, data, ".", ms=2.6, label=name, color=color)
    axes[0].legend(fontsize=8, frameon=False, markerscale=2)
    axes[0].set_ylabel(r"$a|\sigma|$")
    axes[1].semilogx(k, omega**2/(10*k**2), ".", color="#374d8a", ms=3)
    axes[1].axhline(1, ls="--", lw=1, color="#444444")
    axes[1].set_ylabel(r"$\omega^2/(10 k_l^2)$")
    for ax in axes:
        ax.set_xlabel(r"$a k_l$")
        ax.grid(alpha=.2)
    fig.savefig(path, metadata={"CreationDate": None})
    plt.close(fig)
