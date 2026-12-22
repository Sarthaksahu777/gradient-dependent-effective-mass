"""Analytic synthetic scalar backgrounds and derivative interface.

Coordinates are dimensionless in the numerical examples (c=1). Each field
returns q, grad(q), q_t, Hessian(q), grad(q_t), q_tt exactly.
"""
from __future__ import annotations

from dataclasses import dataclass
import numpy as np
from numpy.typing import NDArray

FloatArray = NDArray[np.float64]


@dataclass(frozen=True)
class Derivatives:
    q: float
    grad: FloatArray
    qt: float
    hess: FloatArray
    grad_qt: FloatArray
    qtt: float


class Uniform1D:
    dim = 1
    def __init__(self, q0: float = 1.0): self.q0 = q0
    def evaluate(self, x: FloatArray, t: float) -> Derivatives:
        return Derivatives(self.q0, np.zeros(1), 0.0, np.zeros((1, 1)), np.zeros(1), 0.0)


class Linear1D:
    dim = 1
    def __init__(self, q0: float = 1.0, slope: float = 0.2): self.q0, self.a = q0, slope
    def evaluate(self, x: FloatArray, t: float) -> Derivatives:
        return Derivatives(self.q0 + self.a*x[0], np.array([self.a]), 0.0, np.zeros((1,1)), np.zeros(1), 0.0)


class Sinusoidal1D:
    dim = 1
    def __init__(self, q0: float = 1.0, amplitude: float = 0.5, k: float = 1.0): self.q0, self.A, self.k = q0, amplitude, k
    def evaluate(self, x: FloatArray, t: float) -> Derivatives:
        z=self.k*x[0]; A=self.A; k=self.k
        return Derivatives(self.q0+A*np.cos(z), np.array([-A*k*np.sin(z)]), 0.0,
                           np.array([[-A*k*k*np.cos(z)]]), np.zeros(1), 0.0)


class Temporal1D:
    dim = 1
    def __init__(self, q0: float = 1.0, amplitude: float = 0.5, omega: float = 1.0): self.q0, self.A, self.w = q0, amplitude, omega
    def evaluate(self, x: FloatArray, t: float) -> Derivatives:
        z=self.w*t; A=self.A; w=self.w
        return Derivatives(self.q0+A*np.cos(z), np.zeros(1), -A*w*np.sin(z),
                           np.zeros((1,1)), np.zeros(1), -A*w*w*np.cos(z))


class TravelingWave1D:
    dim = 1
    def __init__(self, q0: float = 1.0, amplitude: float = 0.5, k: float = 1.0, omega: float = 0.5): self.q0, self.A, self.k, self.w = q0, amplitude, k, omega
    def evaluate(self, x: FloatArray, t: float) -> Derivatives:
        A=self.A; k=self.k; w=self.w; z=k*x[0]-w*t
        return Derivatives(self.q0+A*np.cos(z), np.array([-A*k*np.sin(z)]), A*w*np.sin(z),
                           np.array([[-A*k*k*np.cos(z)]]), np.array([A*k*w*np.cos(z)]), -A*w*w*np.cos(z))


class Gaussian1D:
    dim = 1
    def __init__(self, amplitude: float = 0.8, sigma: float = 1.0): self.A, self.sigma = amplitude, sigma
    def evaluate(self, x: FloatArray, t: float) -> Derivatives:
        X=x[0]; A=self.A; s=self.sigma; q=A*np.exp(-X*X/(2*s*s))
        qx=-X*q/(s*s); qxx=(X*X/(s**4)-1/(s*s))*q
        return Derivatives(q, np.array([qx]), 0.0, np.array([[qxx]]), np.zeros(1), 0.0)


class Periodic2D:
    dim = 2
    def __init__(self, q0: float = 1.5, amplitude: float = 0.4, kx: float = 1.0, ky: float = 1.3): self.q0, self.A, self.kx, self.ky = q0, amplitude, kx, ky
    def evaluate(self, x: FloatArray, t: float) -> Derivatives:
        X,Y=x; A=self.A; kx=self.kx; ky=self.ky
        return Derivatives(self.q0+A*(np.cos(kx*X)+np.cos(ky*Y)),
            np.array([-A*kx*np.sin(kx*X),-A*ky*np.sin(ky*Y)]),0.0,
            np.diag([-A*kx*kx*np.cos(kx*X),-A*ky*ky*np.cos(ky*Y)]),np.zeros(2),0.0)


class PeriodicND:
    """Separable N-dimensional static cosine field; supports 3D directly."""
    def __init__(self, q0: float, amplitude: float, wave_numbers):
        self.q0=float(q0); self.A=float(amplitude); self.ks=np.asarray(wave_numbers,dtype=float); self.dim=self.ks.size
        if self.dim < 1: raise ValueError("at least one spatial dimension is required")
    def evaluate(self, x: FloatArray, t: float) -> Derivatives:
        z=self.ks*np.asarray(x); q=self.q0+self.A*float(np.cos(z).sum())
        grad=-self.A*self.ks*np.sin(z)
        hess=np.diag(-self.A*self.ks**2*np.cos(z))
        return Derivatives(q,grad,0.0,hess,np.zeros(self.dim),0.0)
