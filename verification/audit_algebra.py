"""Cross-check the reconstructed equations and quoted example."""
import sympy as sp

z, sigma = sp.symbols("z sigma")
tau, D, d, H, V, tr = sp.symbols("tau D d H V tr", nonzero=True)
euler = sp.Matrix([
    [D * (z - tau), -d * sigma],
    [d * sigma, H / 2 - 2 * V * z - tr * z**2 / 2],
])
actual = sp.expand(-2 * euler.det() / D).subs(sigma**2, z)
expected = (z - tau) * (tr * z**2 + 4 * V * z - H) - 2 * d**2 * z / D
assert sp.factor(actual - expected) == 0
assert sp.factor(expected.subs(z, 0) - tau * H) == 0
assert sp.factor(expected.subs(z, tau) + 2 * d**2 * tau / D) == 0

L = sp.symbols("L")
unit_coefficients = {tau: 1, 2 * d**2 / D: L - 3, H: L, V: L / 90 - sp.Rational(1, 2),
                     tr: -sp.Rational(1, 225)}
unit = ((z - tau) * (tr * z**2 + 4 * V * z - H) - sp.Symbol("J") * z)
unit = unit.subs(unit_coefficients).subs("J", L - 3)
example = z**3 + (449 - 10 * L) * z**2 + (460 * L - 1125) * z - 225 * L
assert sp.expand(-225 * unit - example) == 0
control = ((z - 1) * (-2 * z - L) - (L - 3) * z).subs(L, 8)
assert sp.expand(control + (2 * z**2 + 11 * z - 8)) == 0

discriminant = sp.discriminant(example, z)
shifted = sp.Poly(discriminant.subs(L, L + 8), L)
assert list(map(sp.sign, shifted.all_coeffs())) == [1, -1, 1, 1, 1]
assert [sp.sign(discriminant.subs(L, level)) for level in [24, 25, 83, 84]] == [1, -1, -1, 1]

def positive_rate(expression):
    return max(sp.sqrt(r) for r in sp.nroots(expression, n=30) if r.is_real and r > 0)

reference = positive_rate(control)
coupled = positive_rate(example.subs(L, 8))
rate5 = max(sp.re(sp.sqrt(r)) for r in sp.nroots(example.subs(L, 35), n=30))
change = (reference / coupled - 1) * 100
gain = sp.exp(rate5 / coupled)
assert abs(change - sp.Rational("0.46036")) < sp.Rational("0.00001")
assert abs(gain - 1839) < 1
print("Dust determinant, endpoint signs, exact example cubics and discriminant intervals agree.")
print("Quadrupole rate (control, coupled):", reference.evalf(11), coupled.evalf(11))
print("E-fold increase (%):", change.evalf(8), "l=5 gain:", gain.evalf(8))

