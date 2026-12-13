#!/usr/bin/env python3
"""Exact propagation obstruction for vacuum-equivalent spatial constitutive data.

Run: python research/check_vacuum_spatial_hyperbolicity.py
Dependencies: NumPy and SymPy. Symbolic identities establish the classification;
the small numerical table checks the independently derived exact growth formula.
"""

from __future__ import annotations

import cmath
import json
import math

import numpy as np
import sympy as sp

from check_temporal_skewon import cross_matrix, hidden, source_design, wedge


def exact_checks() -> None:
    r, h, alpha, k, omega = sp.symbols("r h alpha k omega", real=True)
    z = sp.Symbol("z")
    i2, z2 = sp.eye(2), sp.zeros(2)
    j = sp.Matrix([[0, -1], [1, 0]])
    resolvent = (i2 - h * j).inv()
    symbol = sp.BlockMatrix([
        [2 * r * resolvent * j, resolvent * j],
        [-j, z2],
    ]).as_explicit()
    polynomial = (z**2 - 1)**2 + (h*z**2 + 2*r*z)**2
    assert sp.factor(symbol.charpoly(z).as_expr() - polynomial / (1 + h*h)) == 0
    assert sp.factor(symbol.det() - 1 / (1 + h*h)) == 0

    # Full symbol has the same transverse roots plus two longitudinal zeros.
    i3, z3 = sp.eye(3), sp.zeros(3)
    n = sp.Matrix([0, 0, 1])
    j3 = cross_matrix(n)
    res3 = (i3 - h*j3).inv()
    full_symbol = sp.BlockMatrix([
        [2*r*res3*j3, res3*j3], [-j3, z3]
    ]).as_explicit()
    assert sp.factor(full_symbol.charpoly(z).as_expr() - z*z*polynomial/(1+h*h)) == 0

    # Direct two-form plane-wave calculation, retaining the axion.
    vacuum = sp.BlockMatrix([[z3, i3], [-i3, z3]]).as_explicit()
    constitutive = vacuum + alpha*sp.eye(6) + hidden(r, h*n)
    ex, ey = sp.symbols("ex ey")
    electric = sp.Matrix([ex, ey, 0])
    magnetic = -k*j3*electric/omega
    field = sp.Matrix.vstack(electric, magnetic)
    covector = sp.Matrix([-omega, 0, 0, k])
    assert sp.simplify(wedge(covector)*field) == sp.zeros(4, 1)
    actual = sp.simplify(omega*wedge(covector)*constitutive*field)
    pencil = (omega**2-k**2)*i3 - (h*omega**2+2*r*k*omega)*j3
    expected = sp.Matrix([0, *(pencil*electric)])
    assert sp.simplify(actual-expected) == sp.zeros(4, 1)
    assert sp.factor(pencil[:2, :2].det() - ((omega**2-k**2)**2+(h*omega**2+2*r*k*omega)**2)) == 0
    assert not actual.has(alpha)

    # The two complex quadratics reproduce the real polynomial.
    plus = (1-sp.I*h)*z*z - 2*sp.I*r*z - 1
    minus = (1+sp.I*h)*z*z + 2*sp.I*r*z - 1
    assert sp.expand(plus*minus-polynomial) == 0

    # All real roots must solve both square factors. These endpoint and
    # exceptional-factor identities check the exact classification.
    assert sp.expand(polynomial.subs(z, 1)-(h+2*r)**2) == 0
    assert sp.expand(polynomial.subs(z, -1)-(h-2*r)**2) == 0
    assert sp.factor(polynomial.subs(r, h/2) - (z+1)**2*((z-1)**2+h*h*z*z)) == 0
    assert sp.factor(polynomial.subs(r, -h/2) - (z-1)**2*((z+1)**2+h*h*z*z)) == 0
    assert sp.simplify(sp.diff(polynomial, z, 2).subs({r:h/2,z:-1}) - (8+2*h*h)) == 0
    assert sp.simplify(sp.diff(polynomial, z, 2).subs({r:-h/2,z:1}) - (8+2*h*h)) == 0
    assert sp.expand(polynomial.subs({r:0,h:0})-(z*z-1)**2) == 0

    # For omega=0, closure and the constraints eliminate all modes.
    bx, by = sp.symbols("bx by")
    zero_frequency_field = sp.Matrix([0, 0, 0, bx, by, 0])
    zero_frequency_source = wedge(sp.Matrix([0,0,0,k]))*constitutive*zero_frequency_field
    assert zero_frequency_source == sp.Matrix([0, k*by, -k*bx, 0])

    # Directly verify that all closed spatial jets are blind to the change.
    symmetric = sp.Matrix(3,3,lambda i,j:sp.Symbol(f"e{min(i,j)}{max(i,j)}"))
    magnetic_grad = sp.Matrix(3,3,sp.symbols("m0:9"))
    magnetic_grad[2,2] = -magnetic_grad[0,0]-magnetic_grad[1,1]
    assert sp.simplify(source_design(symmetric,magnetic_grad,sp.zeros(3,1))*sp.Matrix(list(hidden(r,h*n)))) == sp.zeros(4,1)


def growth_rate(r: float, h: float) -> float:
    root = cmath.sqrt(1-r*r-1j*h)
    return (abs(r)+abs(root.imag+h*root.real))/(1+h*h)


def numerical_checks() -> list[dict[str, float]]:
    samples = [(0.0,0.0),(0.1,0.0),(0.0,0.1),(0.1,0.2),
               (-0.1,0.2),(0.3,0.7),(1.0,0.0),(1.5,0.0),(2.0,3.0)]
    report = []
    for r,h in samples:
        j = np.array([[0.,-1.],[1.,0.]])
        resolvent = np.linalg.inv(np.eye(2)-h*j)
        symbol = np.block([[2*r*resolvent@j, resolvent@j],[-j,np.zeros((2,2))]])
        roots = np.linalg.eigvals(symbol)
        expected = growth_rate(r,h)
        actual = max(float(root.imag) for root in roots)
        # Double complex roots at r=+-1 require the usual sqrt(eps)
        # eigenvalue accuracy. The polynomial proof is exact.
        assert math.isclose(actual,expected,rel_tol=1e-7,abs_tol=1e-7)
        if r != 0 or h != 0:
            assert expected > 0
        if h == 0:
            scalar_expected = abs(r) if abs(r)<=1 else abs(r)+math.sqrt(r*r-1)
            assert math.isclose(expected,scalar_expected,rel_tol=1e-12,abs_tol=1e-12)
        if r == 0:
            vector_expected = math.sqrt((math.sqrt(1+h*h)-1)/(2*(1+h*h)))
            assert math.isclose(expected,vector_expected,rel_tol=1e-12,abs_tol=1e-12)
        if h != 0 and (h == 2*r or h == -2*r):
            assert math.isclose(expected,abs(h)/(1+h*h),rel_tol=1e-12,abs_tol=1e-12)
        report.append({"r":r,"h":h,"maximum_imaginary_phase_velocity":expected})
    return report


def main() -> None:
    exact_checks()
    samples=numerical_checks()
    print(json.dumps({
        "status":"all vacuum-spatial hyperbolicity checks passed",
        "transverse_characteristic_polynomial":"((z^2-1)^2+(h*z^2+2*r*z)^2)/(1+h^2)",
        "full_symbol_extra_roots":"two zero longitudinal constraint modes",
        "zero_frequency_transverse_mode":"excluded exactly",
        "axion_independence":True,
        "exceptional_real_roots":"h=2r: z=-1 double; h=-2r: z=+1 double",
        "weak_hyperbolicity_within_family":"if and only if r=0 and ell=0",
        "growth_rate":"exp(k*Gamma*tau), Gamma=(|r|+|Im(w)+h*Re(w)|)/(1+h^2)",
        "spatial_invisibility":"exact",
        "growth_samples":samples,
        "method":"exact algebra plus numerical evaluation of the exact root formula",
    },indent=2))


if __name__=="__main__":
    main()
