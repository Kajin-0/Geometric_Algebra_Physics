#!/usr/bin/env python3
"""Exact checks for finite-memory identification without resetting its state.

Run: python research/check_memory_time_reconstruction.py
Dependencies: sympy, numpy. The universal cubic-drive theorem is an analytic
coefficient argument; finite examples and its identities are checked here.
"""

from __future__ import annotations

import json

import numpy as np
import sympy as sp


I = sp.eye(3)
e1, e2, e3 = [I[:, i] for i in range(3)]
t = sp.symbols("t", real=True)


def cross(v):
    return sp.Matrix([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]])


def block(u, v, w):
    return sp.Matrix.hstack(u, v, -w, -cross(u))


def scalar_design(u1, v1, w1, u2, v2, w2):
    return sp.Matrix([
        [u1.dot(u1), u1.dot(v1), -u1.dot(w1)],
        [u2.dot(u2), u2.dot(v2), -u2.dot(w2)],
        [2 * u1.dot(u2), u2.dot(v1) + u1.dot(v2),
         -u2.dot(w1) - u1.dot(w2)],
    ])


def check_two_sample_identity():
    # This frame represents every nonparallel pair after a proper rotation.
    p, q, r = sp.symbols("p q r", real=True)
    u1, u2 = sp.Matrix([p, 0, 0]), sp.Matrix([q, r, 0])
    v1 = sp.Matrix(sp.symbols("v10:13"))
    v2 = sp.Matrix(sp.symbols("v20:23"))
    w1 = sp.Matrix(sp.symbols("w10:13"))
    w2 = sp.Matrix(sp.symbols("w20:23"))
    a6 = sp.Matrix.vstack(block(u1, v1, w1), block(u2, v2, w2))
    m3 = scalar_design(u1, v1, w1, u2, v2, w2)
    assert sp.factor(a6.det(method="domain-ge") + m3.det()) == 0

    omega = sp.Matrix(sp.symbols("om0:3"))
    res1, res2 = omega.cross(u1), omega.cross(u2)
    gram = (u1.dot(u1) + u2.dot(u2)) * I - u1 * u1.T - u2 * u2.T
    assert sp.simplify(u1.cross(res1) + u2.cross(res2) - gram * omega) == sp.zeros(3, 1)


def polynomial_coefficients(gamma, lam, beta, omega):
    g = gamma * I + cross(omega)
    v3 = beta * e1 / lam
    v2 = -3 * g * v3 / lam
    v1 = (beta * e2 - 2 * g * v2 - 6 * v3) / lam
    v0 = -(g * v1 + 2 * v2) / lam
    return [sp.simplify(v) for v in (v0, v1, v2, v3)]


def recover_polynomial_parameters(coeff):
    v0, v1, v2, v3 = coeff
    scale = v3[0]
    k = -v2 / (3 * scale)
    invlam = sp.simplify(2 * k[0] ** 2 - k.dot(k) - v1[0] / (6 * scale))
    lam = sp.simplify(1 / invlam)
    beta = sp.simplify(scale * lam)
    gamma = sp.simplify(k[0] * lam)
    omega0 = sp.Matrix([0, -k[2] * lam, k[1] * lam])
    g0 = gamma * I + cross(omega0)
    z = e1.cross(v2)
    if z != sp.zeros(3, 1):
        residual = beta * e2 - lam * v1 - 6 * v3 - 2 * g0 * v2
        om1 = sp.simplify(z.dot(residual) / (2 * z.dot(z)))
    else:
        z = e1.cross(v1)
        assert z != sp.zeros(3, 1)
        residual = -lam * v0 - 2 * v2 - g0 * v1
        om1 = sp.simplify(z.dot(residual) / z.dot(z))
    return gamma, lam, beta, omega0 + om1 * e1


def integ(v, lo, hi):
    return v.applyfunc(lambda x: sp.integrate(x, (t, lo, hi)))


def check_lower_polynomial_degrees():
    """Every fixed polynomial input of degree <= 2 has an invisible family.

    A proper rotation puts the highest nonzero vector coefficient on e1;
    all lower coefficients remain arbitrary, so these are generic identities.
    The construction assumes lam > beta > 0, as in the physical theorem.
    """
    rho, lam, beta, eps = sp.symbols("rho lam beta eps", positive=True)
    gamma, zeta, oy, oz = sp.symbols("gamma zeta oy oz", real=True)
    r0 = sp.Matrix(sp.symbols("r0_0:3", real=True))
    r1 = sp.Matrix(sp.symbols("r1_0:3", real=True))
    r2 = rho * e1
    scale = beta / lam

    def verify_same_fields(R, V, omega):
        g = gamma * I + cross(omega)
        assert sp.simplify(V.diff(t, 2) + g * V.diff(t) + lam * V - beta * R) == sp.zeros(3, 1)
        assert sp.simplify(V.diff(zeta)) == sp.zeros(3, 1)
        E = integ(R - V, 0, t) / eps
        assert sp.simplify(E.diff(zeta)) == sp.zeros(3, 1)
        P = sp.simplify((eps * beta * E - V.diff(t) - g * V) / (lam - beta))
        assert sp.simplify(P.diff(t) - V) == sp.zeros(3, 1)
        assert sp.simplify(P.diff(t, 2) + g * P.diff(t)
                           + (lam - beta) * P - eps * beta * E) == sp.zeros(3, 1)
        assert sp.simplify(eps * E.diff(t) + P.diff(t) - R) == sp.zeros(3, 1)
        assert sp.simplify(P.diff(zeta).diff(t)) == sp.zeros(3, 1)

    # Any quadratic input: select the transverse gyroscopic part to cancel
    # the transverse linear coefficient of the polarization current.
    omega = lam * r2.cross(r1) / (2 * r2.dot(r2)) + zeta * e1
    g = gamma * I + cross(omega)
    v2 = scale * r2
    v1 = sp.simplify(scale * r1 - 2 * g * v2 / lam)
    v0 = sp.simplify((beta * r0 - g * v1 - 2 * v2) / lam)
    assert sp.simplify(v1.cross(r2)) == sp.zeros(3, 1)
    V = v2 * t ** 2 + v1 * t + v0
    verify_same_fields(r2 * t ** 2 + r1 * t + r0, V, omega)

    # Any linear input: its particular-response derivative already has
    # a fixed direction, without tuning the transverse gyroscopic part.
    omega = zeta * e1 + oy * e2 + oz * e3
    g = gamma * I + cross(omega)
    linear_r1 = rho * e1
    linear_v1 = scale * linear_r1
    linear_v0 = (beta * r0 - g * linear_v1) / lam
    verify_same_fields(linear_r1 * t + r0, linear_v1 * t + linear_v0, omega)

    # Constant input, including zero: every gyroscopic component is hidden
    # on the constant particular polarization-current trajectory.
    verify_same_fields(r0, scale * r0, omega)


def main():
    check_two_sample_identity()
    check_lower_polynomial_degrees()
    gamma, lam, beta = sp.Integer(1), sp.Integer(2), sp.Integer(1)
    omega = sp.Matrix([1, 2, 3])
    eps = sp.Integer(1)
    aa, bb = lam - beta, eps * beta
    g = gamma * I + cross(omega)
    coeff = polynomial_coefficients(gamma, lam, beta, omega)
    v0, v1, v2, v3 = coeff
    V = v0 + v1 * t + v2 * t ** 2 + v3 * t ** 3
    R = t ** 3 * e1 + t * e2
    assert sp.simplify(V.diff(t, 2) + g * V.diff(t) + lam * V - beta * R) == sp.zeros(3, 1)
    E = (R - V).applyfunc(lambda x: sp.integrate(x, (t, 0, t))) / eps
    P = sp.simplify((bb * E - V.diff(t) - g * V) / aa)
    assert sp.simplify(P.diff(t) - V) == sp.zeros(3, 1)
    assert sp.simplify(P.diff(t, 2) + g * P.diff(t) + aa * P - bb * E) == sp.zeros(3, 1)
    assert sp.simplify(eps * E.diff(t) + P.diff(t) - R) == sp.zeros(3, 1)
    assert P.subs(t, 0) != sp.zeros(3, 1)

    # Weak data computed directly from E and the known source R.
    records = []
    for lo, hi in [(0, 1), (1, 2)]:
        phi = (t - lo) ** 3 * (hi - t) ** 3
        for order in range(3):
            assert sp.diff(phi, t, order).subs(t, lo) == 0
            assert sp.diff(phi, t, order).subs(t, hi) == 0
        u = -integ(sp.diff(phi, t) * R + eps * sp.diff(phi, t, 2) * E, lo, hi)
        v = integ(phi * R + eps * sp.diff(phi, t) * E, lo, hi)
        w = integ(phi * R, lo, hi)
        y = -integ(sp.diff(phi, t, 2) * R + eps * sp.diff(phi, t, 3) * E, lo, hi)
        assert sp.simplify(u - integ(phi * V.diff(t), lo, hi)) == sp.zeros(3, 1)
        assert sp.simplify(v - integ(phi * V, lo, hi)) == sp.zeros(3, 1)
        assert sp.simplify(y + integ(phi * V.diff(t, 2), lo, hi)) == sp.zeros(3, 1)
        records.append((u, v, w, y))

    design = sp.Matrix.vstack(*(block(u, v, w) for u, v, w, y in records))
    rhs = sp.Matrix.vstack(*(y for u, v, w, y in records))
    theta = sp.Matrix([gamma, lam, beta, *omega])
    assert design.det() != 0
    assert design * theta == rhs
    assert design.inv() * rhs == theta
    m = scalar_design(*records[0][:3], *records[1][:3])
    assert design.det() == -m.det()

    # Weak reconstruction of the nonzero initial polarization.
    phi = t ** 3 * (1 - t) ** 3
    psi = 140 * phi
    assert sp.integrate(psi, (t, 0, 1)) == 1
    S = sp.simplify(P - P.subs(t, 0))
    recovered_P0 = (bb * integ(psi * E, 0, 1)
                    + integ(sp.diff(psi, t) * V, 0, 1)
                    - g * integ(psi * V, 0, 1)
                    - aa * integ(psi * S, 0, 1)) / aa
    assert sp.simplify(recovered_P0 - P.subs(t, 0)) == sp.zeros(3, 1)

    # Both branches in the universal coefficient reconstruction.
    cases = [
        (sp.Rational(1, 2), 3, 1, sp.Matrix([0, 0, 0])),
        (0, 2, 1, sp.Matrix([5, 0, 0])),
        (1, 2, 1, sp.Matrix([1, 2, 3])),
        (sp.Rational(3, 2), 5, 2, sp.Matrix([-2, 1, -3])),
    ]
    for gg, ll, be, om in cases:
        recovered = recover_polynomial_parameters(polynomial_coefficients(gg, ll, be, om))
        assert recovered[:3] == (gg, ll, be)
        assert recovered[3] == om

    # General scalar-invariant identity used in the universal proof.
    gg, ox, oy, oz = sp.symbols("gg ox oy oz", real=True)
    C = gg * I + cross(sp.Matrix([ox, oy, oz]))
    k = C * e1
    assert sp.expand((e1.T * C ** 2 * e1)[0] - (2 * k[0] ** 2 - k.dot(k))) == 0

    # Error-design Frobenius coefficient is exactly 3|du|²+|dv|².
    du, dv = sp.Matrix(sp.symbols("du0:3")), sp.Matrix(sp.symbols("dv0:3"))
    error = block(du, dv, sp.zeros(3, 1))
    assert sp.expand(sp.trace(error.T * error) - 3 * du.dot(du) - dv.dot(dv)) == 0

    singular = np.linalg.svd(np.asarray(design, dtype=float), compute_uv=False)
    print(json.dumps({
        "status": "all memory-time reconstruction checks passed",
        "differentiated_gyroscopic_term": "Omega cross V_prime",
        "two_data_set_determinant": "det(A6) = -det(M3), exact",
        "gyroscopic_cross_inverse": "exact",
        "known_current_drive": "R(t) = t^3 e1 + t e2",
        "weak_window_count_in_example": 2,
        "weak_design_determinant": str(design.det()),
        "weak_design_sigma_min": float(singular[-1]),
        "weak_design_sigma_max": float(singular[0]),
        "weak_design_condition_number": float(singular[0] / singular[-1]),
        "parameters_recovered": list(map(str, theta)),
        "unknown_initial_polarization_recovered": list(map(str, recovered_P0)),
        "polynomial_uniqueness_formula": "exact, both missing-axis branches tested",
        "minimal_polynomial_degree_for_uniform_guarantee": 3,
        "lower_degree_obstruction": "generic exact quadratic, linear, and constant indistinguishable families",
        "state_elimination_and_recovery": "exact",
        "noise_design_factor": "3*|delta_u|^2 + |delta_v|^2",
        "scope": "finite-state, homogeneous uniform current model; full-trajectory theorem is analytic",
    }, indent=2))


if __name__ == "__main__":
    main()
