"""Coupling and exact derivatives of the gradient-dependent factor."""
from __future__ import annotations
from dataclasses import dataclass
import numpy as np
from numpy.typing import NDArray
from .fields import Derivatives

@dataclass(frozen=True)
class Parameters:
    alpha: float = 1.0
    beta: float = 1.0
    ell_s: float = 1.0
    tau_t: float = 1.0
    c: float = 1.0

@dataclass(frozen=True)
class Coupling:
    params: Parameters = Parameters()
    def evaluate(self, d: Derivatives) -> tuple[float, NDArray[np.float64], float]:
        p=self.params; cs=p.alpha*p.ell_s**2; ct=p.beta*(p.c*p.tau_t)**2
        F=1.0+cs*float(d.grad@d.grad)+ct*d.qt*d.qt
        gradF=2*cs*(d.hess@d.grad)+2*ct*d.qt*d.grad_qt
        Ft=2*cs*float(d.grad@d.grad_qt)+2*ct*d.qt*d.qtt
        return F, gradF, Ft
