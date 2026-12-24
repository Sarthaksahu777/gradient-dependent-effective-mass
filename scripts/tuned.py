"""Zonal S3 perturbation series from the exact radial ADM Hamiltonian.

Unit-volume averages, dimensionless a=M=kappa=m=rho_d=rho_star=1.
The five rows are zeta, P, theta, J0-1, N-1. No homogeneous dust variation.
"""
import json
from pathlib import Path
import numpy as np
from scipy.special import roots_chebyu, eval_chebyu, eval_gegenbauer


def radial_grid(maximum, nodes):
    x, weights = roots_chebyu(nodes)
    weights *= 2/np.pi
    levels = np.arange(0, maximum+1, 2)
    basis = eval_chebyu(levels[:, None], x)
    diff = np.array([2*eval_gegenbauer(l-1, 2, x) if l else np.zeros(nodes)
                     for l in levels])
    # w=(1-x^2)u solves 2[(1-x^2)u'-5xu]=source, for odd source.
    powers = np.arange(0, 2*maximum, 2)[:, None]
    trial = eval_chebyu(powers, x)
    derivative = np.array([2*eval_gegenbauer(l-1, 2, x) if l else np.zeros(nodes)
                           for l in powers[:, 0]])
    operator = 2*((1-x*x)*derivative-5*x*trial)
    inverse = np.linalg.pinv(operator) @ (trial*(1-x*x))
    mask = np.ones((5, len(levels)), bool)
    mask[2:4, 0] = False

    def hamiltonian(data):
        z, P, theta, dust, lapse = np.moveaxis(data @ basis, -2, 0)
        dz, dP, dt, _, dn = np.moveaxis(data @ diff, -2, 0)
        n = 1+lapse
        j = 1+dust
        w = (-dP/3+P*dz+j*dt) @ inverse
        slope = -1/(n**3*(2.5+.5/n**2))
        grad = np.exp(-2*z)*(1-x*x)
        mass = 1+9/16*grad*(slope*dn)**2
        gravity = n*np.exp(-3*z)*(3*w*w-P*P/12)
        curvature = -np.exp(z)*(3*n+(1-x*x)*(2*dn*dz+n*dz*dz))
        scalar = np.exp(3*z)*(1.5*n-.5/n)
        matter = j*(n*np.sqrt(mass**2+grad*dt**2)-1)
        return (gravity+curvature+scalar+matter) @ weights

    identity = np.eye(mask.size).reshape(-1,*mask.shape)

    def equations(data, rate, step):
        # Differentiate on a small circle, suppressing finite-difference cancellation.
        offsets = step*np.exp(2j*np.pi*np.arange(10)/10)
        gradient = np.mean([hamiltonian(data+offset*identity)/offset
                            for offset in offsets],axis=0).reshape(mask.shape)
        result = np.array([rate*data[0]-gradient[1], rate*data[1]+gradient[0],
                           rate*data[2]-gradient[3], rate*data[3]+gradient[2],
                           gradient[4]])
        return result[mask], gradient[3, 0]

    return mask, hamiltonian, equations


def series(nodes=36, radius=.018, step=.006, degree=3):
    assert degree in (3,4)
    mask, energy, equations = radial_grid(2*degree, nodes)
    rate = np.sqrt(8/13)
    circle = radius*np.exp(2j*np.pi*np.arange(40)/40)

    def unpack(vector):
        matrix = np.zeros(mask.shape)
        matrix[mask] = vector
        return matrix

    def evaluate(terms, t):
        return sum(term*t**order for order,term in enumerate(terms, 1))

    def coefficient(terms, order):
        samples = []
        for t in circle:
            data = evaluate(terms, t)
            residual, drift = equations(data, 0, step)
            samples.append(np.r_[residual, drift]/t**order)
        return np.mean(samples, axis=0).real

    zero = np.zeros(mask.shape)
    linear = np.zeros((mask.size,mask.size))
    for i, s in enumerate([0,8,24,48,80][:degree+1]):
        K = 1/(4*(s-3))
        b = -s/(2*(s-3))
        c = s/2+3*s/(4*(s-3))
        U, W, V = 3-s, 3-2*s, -.5+s/16
        indices = np.arange(i,mask.size,degree+1)
        linear[np.ix_(indices,indices)] = [[0,-2*K,-b,0,0],[2*U,0,0,0,W],
            [0,0,0,0,-1],[0,b,2*c,0,0],[W,0,0,1,2*V]]
    linear = linear[np.ix_(mask.ravel(),mask.ravel())]
    kinetic = np.ones_like(zero)
    kinetic[-1] = 0
    mass = np.diag(kinetic[mask])
    # P is the canonical curvature momentum. Tuning implies p_theta=13*zeta.
    terms = [zero.copy()]
    # Solve the normalized null vector independently of the frequency prediction.
    unit = zero.copy()
    unit[0, 1] = 1
    matrix = linear+rate*mass
    normalized = np.vstack([matrix, unit[mask]])
    terms[0] = unpack(np.linalg.lstsq(normalized, np.r_[np.zeros(mask.sum()),1],rcond=None)[0])
    assert np.max(abs(matrix @ terms[0][mask])) < 1e-7
    assert abs(terms[0][3,1]-13)<1e-7
    # Use exact linear selection rules to avoid seeding forbidden harmonics.
    terms[0][:] = 0
    terms[0][:,1] = [1,0,-10/(13*rate),13,-10/13]
    for order in range(2,degree+1):
        source = coefficient(terms,order)[:-1]
        operator = linear+order*rate*mass
        response = unpack(np.linalg.solve(operator,-source.astype(float)))
        response[:,order+1:] = 0
        terms.append(response)
    residuals = []
    shifts = []
    charges = []
    if degree==4:
        circle = .0045*np.exp(2j*np.pi*np.arange(128)/128)
    for order, term in enumerate(terms,1):
        check = coefficient(terms,order)
        residuals.append(float(max(abs(check[:-1]+order*rate*mass@term[mask]))))
        shifts.append(float(check[-1]/(order*rate)))
        charges.append(float(abs(np.mean([(energy(evaluate(terms,t))-energy(zero))/t**order
                                         for t in circle]))))
    return np.array(terms), shifts, residuals, charges


def run(path):
    values, shifts, residuals, charges = series()
    reference = series(48,.022,.004)
    difference = float(np.max(abs(values-reference[0])))
    print("Zonal jet", values, shifts, residuals, charges, difference)
    assert difference < 2e-5 and max(residuals+charges)<2e-5
    Path(path).write_text(json.dumps(dict(levels=[0,2,4,6], fields=["zeta","P","theta","dust","alpha"],
        coefficients=values.tolist(), mean_potential=shifts, equation_errors=residuals,
        charge_errors=charges, refinement_error=difference),indent=2))


if __name__ == "__main__":
    run("zonal.json")
