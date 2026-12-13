#!/usr/bin/env python3
"""Exact frequency reconstruction for a passive gyroscopic Lorentz model.

Run: python research/check_memory_frequency_reconstruction.py
Requires numpy and sympy. Universal identifiability is proved in the note;
exact finite cases include isotropy, axial bias and a current resonance.
"""

from __future__ import annotations

import json

import numpy as np
import sympy as sp


I3 = sp.eye(3)
AXES = [I3[:, i] for i in range(3)]


def cross(v: sp.Matrix) -> sp.Matrix:
    return sp.Matrix.hstack(*(v.cross(n) for n in AXES))


def realify(m: sp.Matrix) -> sp.Matrix:
    return sp.Matrix.vstack(sp.re(m), sp.im(m))


def inverse_response(a, gamma, b, omega_vector, frequency) -> sp.Matrix:
    return ((a - frequency**2 - sp.I * gamma * frequency) * I3
            - sp.I * frequency * cross(omega_vector)) / b


def response(a, gamma, b, omega_vector, epsilon, frequency, drive):
    q = inverse_response(a, gamma, b, omega_vector, frequency)
    p = (I3 + epsilon * q).inv() * drive
    e = q * p
    assert sp.simplify(epsilon * e + p - drive) == sp.zeros(3, 1)
    return sp.simplify(p), sp.simplify(e)


def record_design(p, e, frequency):
    matrix = sp.Matrix.hstack(p, -sp.I * frequency * p,
                             sp.I * frequency * cross(p), -e)
    return realify(matrix), realify(frequency**2 * p)


def five_design(p):
    return realify(sp.Matrix.hstack(p, -sp.I * p, sp.I * cross(p)))


def check_single_frequency_geometry():
    aa, bb = sp.symbols("A B", real=True)
    # charpoly creates an assumption-free polynomial variable.
    lam = sp.Symbol("lambda")
    p = sp.Matrix([aa, sp.I * bb, 0])
    m = five_design(p)
    metric = sp.diag(3, 3, 2, 2, 2)
    gram = metric.inv() * m.T * m
    n = aa**2 + bb**2
    expected = ((lam - n / 3) * (lam - aa**2 / 2) * (lam - bb**2 / 2)
                * (lam**2 - 5 * n * lam / 6 + (aa**2 - bb**2)**2 / 6))
    assert sp.factor(gram.charpoly(lam).as_expr() - expected) == 0
    assert m.subs({aa: 1, bb: 0}).rank() == 4
    assert m.subs({aa: 1, bb: 1}).rank() == 4
    assert m.subs({aa: 2, bb: 1}).rank() == 5

    # Exact scalar and cross-product inverse for an informative ellipse.
    alpha, beta, c1, c2, c3 = sp.symbols("alpha beta c1 c2 c3", real=True)
    c = sp.Matrix([c1, c2, c3])
    p = sp.Matrix([3, sp.I * sp.sqrt(2), 0])
    e = ((alpha - sp.I * beta) * I3 - sp.I * cross(c)) * p
    h = sp.simplify((p.T * e)[0] / (p.T * p)[0])
    assert h == alpha - sp.I * beta
    residual = sp.simplify(sp.I * (e - h * p))
    pr, pi = sp.re(p), sp.im(p)
    geometry = (pr.dot(pr) + pi.dot(pi)) * I3 - pr * pr.T - pi * pi.T
    recovered = geometry.inv() * (pr.cross(sp.re(residual)) + pi.cross(sp.im(residual)))
    assert sp.simplify(recovered - c) == sp.zeros(3, 1)
    optimal = five_design(p)
    optimal_gram = metric.inv() * optimal.T * optimal
    expected_eigenvalues = {sp.Rational(1): 2, sp.Rational(11, 3): 1,
                           sp.Rational(9, 2): 1, sp.Rational(49, 6): 1}
    assert optimal_gram.eigenvals() == expected_eigenvalues
    assert sp.simplify(p.dot(sp.conjugate(p)) - 11) == 0

    # The two lower branches meet at B^2/(A^2+B^2)=2/11.
    x = sp.Rational(2, 11)
    assert sp.simplify((5 - sp.sqrt(1 + 96 * x * (1 - x))) / 12 - x / 2) == 0
    assert sp.simplify(sp.sqrt(sp.Rational(49, 6)) - 7 / sp.sqrt(6)) == 0

    normalized = np.asarray(optimal, dtype=float) / np.sqrt(np.array([3, 3, 2, 2, 2]))
    u, singular, vt = np.linalg.svd(normalized, full_matrices=False)
    noise = sp.Rational(1, 1000)
    perturbation = float(noise) * u[:, -1]
    inverse_error = vt.T @ ((u.T @ perturbation) / singular)
    assert np.isclose(np.linalg.norm(inverse_error), float(noise), rtol=1e-12)
    return {
        "polarization_rank_linear": 4,
        "polarization_rank_circular": 4,
        "polarization_rank_nondegenerate_ellipse": 5,
        "frobenius_optimal_axis_ratio": "3/sqrt(2)",
        "frobenius_optimal_condition_number": float(7 / sp.sqrt(6)),
        "sharp_sigma_min": "||P||/sqrt(11)",
        "optimal_raw_polarization_norm": "sqrt(11)",
        "optimal_raw_sigma_min": float(singular[-1]),
        "noise_norm": float(noise),
        "attained_inverse_matrix_error": float(np.linalg.norm(inverse_error)),
    }


def check_controlled_cases():
    eps = sp.Rational(1)
    w1, w2 = sp.Rational(1), sp.Rational(2)
    cases = [
        ("isotropic", sp.Rational(2), sp.Rational(1, 3), sp.Rational(1), sp.zeros(3, 1)),
        ("bias_along_first_drive", sp.Rational(2), sp.Rational(1, 2), sp.Rational(3, 2),
         sp.Matrix([sp.Rational(4, 5), 0, 0])),
        ("current_resonance_at_second_tone", sp.Rational(2), sp.Rational(1, 3), sp.Rational(2),
         sp.Matrix([sp.Rational(1, 2), sp.Rational(-1, 3), sp.Rational(2, 5)])),
        ("general_bias", sp.Rational(3, 2), sp.Rational(2, 5), sp.Rational(7, 6),
         sp.Matrix([sp.Rational(2, 3), sp.Rational(-1, 4), sp.Rational(3, 5)])),
    ]
    result = []
    for name, a, gamma, b, om in cases:
        blocks, rhs = [], []
        for w, drive in [(w1, AXES[0]), (w2, AXES[1])]:
            p, e = response(a, gamma, b, om, eps, w, drive)
            # The dissipative identity and the exclusion of circular P.
            beta = gamma * w / b
            assert sp.simplify(sp.im((sp.conjugate(p).T * drive)[0])
                               + eps * beta * (sp.conjugate(p).T * p)[0]) == 0
            assert sp.simplify((p.T * p)[0]) != 0
            block, target = record_design(p, e, w)
            blocks.append(block)
            rhs.append(target)
        matrix, target = sp.Matrix.vstack(*blocks), sp.Matrix.vstack(*rhs)
        theta = sp.Matrix([a, gamma, *om, b])
        assert sp.simplify(matrix * theta - target) == sp.zeros(12, 1)
        assert matrix.rank() == 6
        rows = list(matrix.T.rref()[1])
        certificate = sp.factor(matrix[rows, :].det(method="domain-ge"))
        assert certificate != 0
        recovered = matrix[rows, :].inv() * target[rows, :]
        assert sp.simplify(recovered - theta) == sp.zeros(6, 1)
        values = np.linalg.svd(np.asarray(matrix, dtype=float), compute_uv=False)
        result.append({
            "case": name,
            "exact_rank": 6,
            "six_row_minor": str(certificate),
            "minor_rows_zero_based": rows,
            "sigma_min_in_displayed_scaled_units": float(values[-1]),
            "condition_number_in_displayed_scaled_units": float(values[0] / values[-1]),
            "exact_parameters_recovered": True,
        })
    return result


def check_obstructions():
    a, gamma, b, omega, scale = sp.symbols("a gamma b omega scale", positive=True)
    om = sp.Matrix(sp.symbols("ox oy oz", real=True))
    q = inverse_response(a, gamma, b, om, omega)
    q2 = inverse_response(omega**2 + scale * (a - omega**2),
                          scale * gamma, scale * b, scale * om, omega)
    assert sp.simplify(q2 - q) == sp.zeros(3)

    # A fixed elliptical current can yield a linear internal polarization.
    drive = sp.Matrix([2, sp.I, 0])
    p, e = response(1, sp.Rational(3, 5), 1, sp.Matrix([0, 0, -sp.Rational(4, 5)]),
                    1, 1, drive)
    assert p == (1 + sp.I) * sp.Matrix([2, 1, 0]) / 2
    assert sp.re(p).cross(sp.im(p)) == sp.zeros(3, 1)
    assert five_design(p).rank() == 4

    # Parallel drives leave the parallel bias component invisible at all tones.
    records = []
    for w in [sp.Rational(1), sp.Rational(2)]:
        p0, e0 = response(2, sp.Rational(1, 3), 1, sp.zeros(3, 1), 1, w, AXES[0])
        p1, e1 = response(2, sp.Rational(1, 3), 1, 3 * AXES[0], 1, w, AXES[0])
        assert p0 == p1 and e0 == e1
        records.append(record_design(p0, e0, w)[0])
    assert sp.Matrix.vstack(*records).rank() == 5

    # Two real independent drives at one frequency identify five combinations,
    # while the full six-parameter matrix retains the scale kernel.
    records5, records6 = [], []
    for drive in AXES[:2]:
        p, e = response(2, sp.Rational(1, 3), 1, sp.Matrix([1, 2, 3]), 1, 1, drive)
        records5.append(five_design(p))
        records6.append(record_design(p, e, 1)[0])
    assert sp.Matrix.vstack(*records5).rank() == 5
    assert sp.Matrix.vstack(*records6).rank() == 5


def main():
    geometry = check_single_frequency_geometry()
    cases = check_controlled_cases()
    check_obstructions()
    print(json.dumps({
        "status": "all frequency-memory reconstruction checks passed",
        "model": "a,b,gamma,epsilon_inf > 0; Omega real; known epsilon_inf",
        "minimal_frequency_records": 2,
        "controlled_design": "distinct positive frequencies, nonparallel real D directions",
        "single_frequency_geometry": geometry,
        "exact_controlled_cases": cases,
        "one_frequency_scale_ambiguity": "exact symbolic identity",
        "parallel_tone_failure_rank": 5,
        "fixed_elliptical_drive_counterexample": "exact linear internal polarization",
        "same_frequency_two_direction_rank": 5,
        "scope": "ideal homogeneous periodic-box bulk-current control and steady phasor readout",
    }, indent=2))


if __name__ == "__main__":
    main()
