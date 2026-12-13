#!/usr/bin/env python3
"""Exact checks for spatial tomography restricted by wedge self-adjointness.

Run: python research/check_skewon_free_spatial.py
Dependencies: numpy, sympy.  All rank, nullspace, determinant, polynomial,
phasor-realization and quadrature-realification checks are exact.  Singular
values and the sharp noise example are floating point.
"""

from __future__ import annotations

import json

import numpy as np
import sympy as sp


I3 = sp.eye(3)
ZERO3 = sp.zeros(3)
AXES = [I3[:, i] for i in range(3)]
PAIRING = sp.BlockMatrix([[ZERO3, I3], [I3, ZERO3]]).as_explicit()


def unit(i: int, j: int) -> sp.Matrix:
    result = sp.zeros(3)
    result[i, j] = 1
    return result


def law(a: sp.Matrix, b: sp.Matrix, c: sp.Matrix) -> sp.Matrix:
    return sp.Matrix.vstack(sp.Matrix.hstack(a, b), sp.Matrix.hstack(c, a.T))


def vec(matrix: sp.Matrix) -> sp.Matrix:
    return sp.Matrix(list(matrix))


def symmetric_basis() -> list[sp.Matrix]:
    result = []
    for i in range(3):
        for j in range(i, 3):
            matrix = sp.zeros(3)
            matrix[i, j] = matrix[j, i] = 1
            result.append(matrix)
    return result


def constitutive_basis() -> list[sp.Matrix]:
    # This integer basis is orthogonal, but not normalized.  Its Frobenius
    # metric is used explicitly when quoting singular values.
    basis = [law(unit(i, j), ZERO3, ZERO3) for i in range(3) for j in range(3)]
    basis += [law(ZERO3, b, ZERO3) for b in symmetric_basis()]
    basis += [law(ZERO3, ZERO3, c) for c in symmetric_basis()]
    return basis


def wedge(k: sp.Matrix) -> sp.Matrix:
    n = k[1:, :]
    cross_n = sp.Matrix.hstack(*(n.cross(e) for e in AXES))
    return sp.Matrix.vstack(
        sp.Matrix.hstack(sp.zeros(1, 3), n.T),
        sp.Matrix.hstack(-cross_n, k[0] * I3),
    )


def spatial_block(electric: sp.Matrix, magnetic: sp.Matrix) -> sp.Matrix:
    """Full 4x36 design for partial_i e=E[:,i], partial_i b=M[:,i]."""
    result = sp.zeros(4, 36)
    for i in range(3):
        derivative = sp.Matrix([*electric[:, i], *magnetic[:, i]])
        result += sp.kronecker_product(wedge(sp.Matrix([0, *AXES[i]])), derivative.T)
    return result


def general_six() -> list[tuple[sp.Matrix, sp.Matrix]]:
    return [(unit(i, i), ZERO3) for i in range(3)] + [
        (unit(0, 1) + unit(1, 0), unit(0, 2)),
        (unit(0, 2) + unit(2, 0), unit(2, 1)),
        (unit(1, 2) + unit(2, 1), unit(1, 0)),
    ]


def separable_seven() -> list[tuple[sp.Matrix, sp.Matrix]]:
    zero = sp.zeros(3, 1)
    data = [(AXES[i], AXES[i], zero) for i in range(3)] + [
        (AXES[0] + AXES[1], AXES[0] + AXES[1], AXES[2]),
        (AXES[0] + AXES[2], AXES[0] + AXES[2], AXES[1]),
        (AXES[1] + AXES[2], AXES[1] + AXES[2], AXES[0]),
        (AXES[0] - AXES[1], zero, AXES[0] + AXES[1]),
    ]
    result = []
    for n, e, b in data:
        assert n.cross(e) == zero
        assert n.dot(b) == 0
        result.append((e * n.T, b * n.T))
    return result


def metrics(matrix: sp.Matrix, metric: sp.Matrix) -> dict[str, float]:
    a = np.asarray(matrix, dtype=float)
    scales = np.sqrt(np.asarray(metric.diagonal(), dtype=float).ravel())
    singular = np.linalg.svd(a / scales, compute_uv=False)
    assert singular[-1] < 1e-12
    assert singular[-2] > 1e-8
    return {
        "sigma_min": float(singular[-2]),
        "sigma_max": float(singular[0]),
        "quotient_condition_number": float(singular[0] / singular[-2]),
    }


def curl(v: sp.Matrix, coordinates: sp.Matrix) -> sp.Matrix:
    x, y, z = coordinates
    return sp.Matrix([
        sp.diff(v[2], y) - sp.diff(v[1], z),
        sp.diff(v[0], z) - sp.diff(v[2], x),
        sp.diff(v[1], x) - sp.diff(v[0], y),
    ])


def check_phasor_potential() -> None:
    x, y, z, nu = sp.symbols("x y z nu", real=True)
    coordinates = sp.Matrix([x, y, z])
    e11, e12, e13, e22, e23, e33 = sp.symbols("e11 e12 e13 e22 e23 e33")
    e = sp.Matrix([[e11, e12, e13], [e12, e22, e23], [e13, e23, e33]])
    m11, m12, m13, m21, m22, m23, m31, m32 = sp.symbols("m11 m12 m13 m21 m22 m23 m31 m32")
    m = sp.Matrix([[m11, m12, m13], [m21, m22, m23], [m31, m32, -m11 - m22]])
    vector_potential = -coordinates.cross(m * coordinates) / 3
    scalar_potential = -(coordinates.T * e * coordinates)[0] / 2
    e_field = -sp.I * nu * vector_potential - sp.Matrix([sp.diff(scalar_potential, q) for q in coordinates])
    b_field = curl(vector_potential, coordinates)
    assert sp.simplify(b_field - m * coordinates) == sp.zeros(3, 1)
    assert sp.simplify(curl(e_field, coordinates) + sp.I * nu * b_field) == sp.zeros(3, 1)
    assert sp.simplify(sum(sp.diff(b_field[i], coordinates[i]) for i in range(3))) == 0
    origin = {x: 0, y: 0, z: 0}
    assert e_field.subs(origin) == b_field.subs(origin) == sp.zeros(3, 1)
    assert e_field.jacobian(coordinates).subs(origin) == e
    assert b_field.jacobian(coordinates).subs(origin) == m


def main() -> None:
    basis = constitutive_basis()
    embedding = sp.Matrix.hstack(*(vec(k) for k in basis))
    assert embedding.rank() == 21
    for k in basis:
        assert PAIRING * k == (PAIRING * k).T
    metric = embedding.T * embedding
    assert metric.is_diagonal()
    identity_coefficients = sp.zeros(21, 1)
    identity_coefficients[0] = identity_coefficients[4] = identity_coefficients[8] = 1
    assert embedding * identity_coefficients == vec(sp.eye(6))

    six, seven = general_six(), separable_seven()
    for electric, magnetic in six + seven:
        assert electric == electric.T
        assert sp.trace(magnetic) == 0
    six_blocks = [spatial_block(e, m) * embedding for e, m in six]
    a6 = sp.Matrix.vstack(*six_blocks)
    a7 = sp.Matrix.vstack(*(spatial_block(e, m) * embedding for e, m in seven))
    assert a6.rank() == a7.rank() == 20
    assert a6 * identity_coefficients == sp.zeros(24, 1)
    assert a7 * identity_coefficients == sp.zeros(28, 1)

    columns = [0, 1, 2, 3, 4, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
    rows6 = [0, 2, 3, 4, 5, 7, 8, 9, 10, 12, 13, 14, 15, 16, 17, 18, 19, 20, 22, 23]
    rows7 = [0, 2, 3, 4, 5, 7, 8, 9, 10, 12, 13, 15, 16, 17, 18, 20, 22, 24, 25, 27]
    assert a6[rows6, columns].det() == 8
    assert a7[rows7, columns].det() == -32

    # The six C parameters enter only the charge row of each source block.
    c_columns = list(range(15, 21))
    current_rows = [4 * i + r for i in range(6) for r in (1, 2, 3)]
    assert a6[current_rows, c_columns] == sp.zeros(18, 6)
    assert a6[[4 * i for i in range(6)], c_columns].rank() == 6

    # Full spatial closed-jet space: E symmetric (6), M trace-free (8).
    tracefree = [unit(i, j) for i in range(3) for j in range(3) if i != j]
    tracefree += [unit(0, 0) - unit(2, 2), unit(1, 1) - unit(2, 2)]
    all_jets = [(e, ZERO3) for e in symmetric_basis()] + [(ZERO3, m) for m in tracefree]
    full_spatial = sp.Matrix.vstack(*(spatial_block(e, m) for e, m in all_jets))
    assert full_spatial.rank() == 31
    assert (full_spatial * embedding).rank() == 20
    invisible_skewons = [sp.diag(1, 1, 1, -1, -1, -1)]
    for i in range(3):
        for j in range(i + 1, 3):
            skew = unit(i, j) - unit(j, i)
            invisible_skewons.append(sp.Matrix.vstack(sp.zeros(3, 6), sp.Matrix.hstack(skew, ZERO3)))
    for perturbation in invisible_skewons:
        assert PAIRING * perturbation == -(PAIRING * perturbation).T
        assert full_spatial * vec(perturbation) == sp.zeros(full_spatial.rows, 1)

    lam = sp.symbols("lambda")
    frobenius_gram = metric.inv() * a6.T * a6
    expected = (
        lam * (lam - 1)**3 * (2 * lam - 3)**2
        * (4 * lam**2 - 6 * lam + 1)**3
        * (2 * lam**3 - 9 * lam**2 + 10 * lam - 2)**3 / 2048
    )
    assert sp.factor(frobenius_gram.charpoly(lam).as_expr() - expected) == 0
    cubic = sp.Poly(2 * lam**3 - 9 * lam**2 + 10 * lam - 2, lam)
    assert cubic.count_roots(sp.Rational(1, 4), sp.Rational(1, 3)) == 1
    assert cubic.count_roots(1, 2) == 1
    assert cubic.count_roots(2, 3) == 1
    six_metrics = metrics(a6, metric)
    assert np.isclose(six_metrics["sigma_min"]**2, float((3 - sp.sqrt(5)) / 4))

    # Three complex preparations retain the six real data sets only when K
    # is known to be real and the two phase quadratures are both calibrated.
    three_complex = sp.Matrix.vstack(*(six_blocks[2 * i] + sp.I * six_blocks[2 * i + 1] for i in range(3)))
    realified = sp.Matrix.vstack(sp.re(three_complex), sp.im(three_complex))
    assert realified.rank() == 20
    assert realified.T * realified == a6.T * a6
    check_phasor_potential()

    # Noise aligned to a least-observable singular vector saturates the bound.
    normalized = np.asarray(a6, dtype=float) / np.sqrt(np.asarray(metric.diagonal(), dtype=float).ravel())
    u, singular, vt = np.linalg.svd(normalized, full_matrices=False)
    noise_size = 1e-3
    noise = noise_size * u[:, 19]
    estimate = vt[:20, :].T @ ((u[:, :20].T @ noise) / singular[:20])
    attained_error = np.linalg.norm(estimate)
    bound = noise_size * float(sp.sqrt(3 + sp.sqrt(5)))
    assert np.isclose(attained_error, bound, rtol=1e-10)

    print(json.dumps({
        "wedge_self_adjoint_dimension": 21,
        "observable_dimension": 20,
        "minimum_general_real_spatial_jets": {"count": 6, "rank": 20, "minor": 8, **six_metrics},
        "minimum_separable_real_spatial_jets": {"count": 7, "rank": 20, "minor": -32, **metrics(a7, metric)},
        "full_spatial_unrestricted_rank": 31,
        "invisible_pure_skewon_dimensions": 4,
        "six_probe_gram_polynomial_verified": True,
        "phasor_potential_and_quadrature_identity_verified": True,
        "minimum_complex_preparations_for_real_K_with_both_quadratures": 3,
        "sharp_noise_constant": float(sp.sqrt(3 + sp.sqrt(5))),
        "noise_saturation": {"current_noise_norm": noise_size, "reconstruction_error": float(attained_error), "bound": bound},
    }, indent=2))


if __name__ == "__main__":
    main()
