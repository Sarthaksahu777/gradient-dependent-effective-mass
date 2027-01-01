"""Independent clock-gauge elimination and exact quadrupole enclosures."""
from sympy import Matrix, Rational, factor, hessian, symbols, solve, sqrt, diff, N

if not __debug__:
    raise RuntimeError("Enable assertions")
# a^3 = volume, R = mu*m, C = volume*kappa^2. Use the on-shell relations.
C, R, tau, L = symbols("C R tau L", positive=True)
G = (C+R)/(2*tau)
s = tau*L
zeta, velocity, lapse, shift, v, y, dy, delta, da, V, tr = symbols(
    "zeta velocity lapse shift v y dy delta da V tr")
potential = C + R/2
gravity = G/2*(-6*velocity**2 - 4*s*velocity*shift - 2*s*tau*shift**2
               + 6*tau*(zeta**2/2+lapse*zeta) + 2*s*zeta**2 + 4*s*lapse*zeta)
clock = C/2*(9*zeta**2/2-3*lapse*zeta+lapse**2) - potential*(3*lapse*zeta+9*zeta**2/2)
dust = R*(delta*(dy-lapse)+s*v*y+s*(v+shift)**2/2)
total = gravity + clock + dust - (V+C/2)*lapse**2 + tr*da**2/4
aux = solve([diff(total,var) for var in (v,shift)], (v,shift), dict=True)[0]
assert factor(aux[v]+aux[shift]+y) == 0
assert factor(tau*aux[shift]+velocity+R*y/(2*G)) == 0
W = 3*C-2*G*s
p = symbols("p")
reduced = total.subs(aux).subs(delta,(p-W*zeta)/R) + W*(velocity*y+zeta*dy)
D = 2*G*(L-3)
d = C*(L-3)
H = 2*C*R*s/(C+R)
expected = D/2*(velocity**2+tau*zeta**2) - d*velocity*y - H*y**2/4 + p*(dy-lapse) - V*lapse**2 + tr*da**2/4
assert factor(reduced-expected) == 0
ordinary = reduced.subs({tr:0,lapse:dy})
assert hessian(ordinary,(velocity,dy)).applyfunc(factor) == Matrix.diag(D,-2*V).applyfunc(factor)
tuned = ordinary.subs({V:0,y:-2*d*velocity/H})
assert factor(diff(tuned,velocity,2)-D-2*d**2/H) == 0
print("Shift/current elimination, boundary term, spatial Hessian and tuned kinetic coefficient verified.")

# Unique positive roots follow from coefficient signs. Exact rational endpoints
# enclose the squared rates. Rational interval propagation bounds the time change.
z = symbols("z")
control = 2*z**2+11*z-8
coupled = z**3+369*z**2+2555*z-1800
def enclose(poly):
    low, high = Rational(0), Rational(1)
    assert poly.subs(z, low)<0<poly.subs(z, high)
    for _ in range(100):
        middle = (low+high)/2
        if poly.subs(z,middle)<0:
            low = middle
        else:
            high = middle
    return low, high

a,b = enclose(control)
c,d = enclose(coupled)
assert (1+Rational("0.46035940")/100)**2 < a/d
assert b/c < (1+Rational("0.46035942")/100)**2
print("Exact enclosure: 0.46035940 < percent e-fold change < 0.46035942")
print("Rates in inverse-radius units:", N(sqrt(a),16),N(sqrt(c),16))

