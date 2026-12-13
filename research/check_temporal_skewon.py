#!/usr/bin/env python3
"""Exact temporal resolution of the four spatially invisible skewon directions.

Run with Python, NumPy and SymPy. Symbolic checks verify identities, ranks and
spectra; numerical quantities only report the checked norm constants.
"""

from __future__ import annotations

import json

import numpy as np
import sympy as sp


I3 = sp.eye(3)
Z3 = sp.zeros(3)
AXES = [I3[:, i] for i in range(3)]
ZERO = sp.zeros(3, 1)
S = sp.BlockMatrix([[Z3, I3], [-I3, Z3]]).as_explicit()


def unit(i: int, j: int) -> sp.Matrix:
    matrix = sp.zeros(3)
    matrix[i, j] = 1
    return matrix


def cross_matrix(vector: sp.Matrix) -> sp.Matrix:
    return sp.Matrix.hstack(*(vector.cross(axis) for axis in AXES))


def matrix_curl(matrix: sp.Matrix) -> sp.Matrix:
    return sp.Matrix(
        [matrix[2, 1] - matrix[1, 2],
         matrix[0, 2] - matrix[2, 0],
         matrix[1, 0] - matrix[0, 1]]
    )


def field_curl(field: sp.Matrix, coordinates: sp.Matrix) -> sp.Matrix:
    return matrix_curl(field.jacobian(coordinates))


def wedge(covector: sp.Matrix) -> sp.Matrix:
    n = covector[1:, :]
    return sp.Matrix.vstack(
        sp.Matrix.hstack(sp.zeros(1, 3), n.T),
        sp.Matrix.hstack(-cross_matrix(n), covector[0] * I3),
    )


def hidden(r: sp.Expr, ell: sp.Matrix) -> sp.Matrix:
    return sp.BlockMatrix([[r * I3, Z3], [cross_matrix(ell), -r * I3]]).as_explicit()


HIDDEN_BASIS = [hidden(sp.Integer(1), ZERO)]
HIDDEN_BASIS += [hidden(sp.Integer(0), axis) for axis in AXES]
EMBEDDING = sp.Matrix.hstack(*(sp.Matrix(list(k)) for k in HIDDEN_BASIS))
METRIC = EMBEDDING.T * EMBEDDING
NORMALIZER = sp.diag(1 / sp.sqrt(6), 1 / sp.sqrt(2), 1 / sp.sqrt(2), 1 / sp.sqrt(2))


def source_design(e: sp.Matrix, m: sp.Matrix, u: sp.Matrix) -> sp.Matrix:
    v = matrix_curl(e)
    result = sp.kronecker_product(
        wedge(sp.Matrix([1, 0, 0, 0])), sp.Matrix.vstack(u, v).T
    )
    for i in range(3):
        derivative = sp.Matrix.vstack(e[:, i], m[:, i])
        result += sp.kronecker_product(
            wedge(sp.Matrix([0, *AXES[i]])), derivative.T
        )
    return result


def hidden_design(u: sp.Matrix, v: sp.Matrix) -> sp.Matrix:
    return sp.Matrix.vstack(
        sp.Matrix.hstack(sp.zeros(1, 1), -v.T),
        sp.Matrix.hstack(-2 * v, -cross_matrix(u)),
    )


def symmetric_basis() -> list[sp.Matrix]:
    return [unit(i, i) for i in range(3)] + [
        unit(i, j) + unit(j, i) for i in range(3) for j in range(i + 1, 3)
    ]


def traceless_basis() -> list[sp.Matrix]:
    return [unit(i, j) for i in range(3) for j in range(3) if i != j] + [
        unit(0, 0) - unit(2, 2), unit(1, 1) - unit(2, 2)
    ]


def simplify_matrix(matrix: sp.Matrix) -> sp.Matrix:
    return matrix.applyfunc(sp.simplify)


def check_general_formula() -> None:
    e = sp.Matrix(3, 3, sp.symbols("e0:9"))
    m = sp.Matrix(3, 3, sp.symbols("m0:9"))
    u = sp.Matrix(sp.symbols("u0:3"))
    v = matrix_curl(e)
    k = sp.Matrix(6, 6, sp.symbols("k0:36"))
    a, b, c, d = k[:3, :3], k[:3, 3:], k[3:, :3], k[3:, 3:]
    expected = sp.Matrix([
        sp.trace(c * e + d * m),
        *(c * u + d * v - matrix_curl(a * e + b * m)),
    ])
    assert simplify_matrix(source_design(e, m, u) * sp.Matrix(list(k)) - expected) == sp.zeros(4, 1)
    m = m.subs(m[2, 2], -m[0, 0] - m[1, 1])
    assert simplify_matrix(source_design(e, m, u) * EMBEDDING - hidden_design(u, v)) == sp.zeros(4, 4)


def check_inverse_and_spectrum() -> None:
    u = sp.Matrix(sp.symbols("u0:3"))
    v = sp.Matrix(sp.symbols("v0:3"))
    r = sp.symbols("r")
    ell = sp.Matrix(sp.symbols("ell0:3"))
    t = hidden_design(u, v)
    s = u.dot(v)
    assert sp.expand(t.det() + 2 * s**2) == 0
    y = t * sp.Matrix([r, *ell])
    q, j = y[0], y[1:, :]
    assert sp.expand(-u.dot(j) - 2 * s * r) == 0
    assert simplify_matrix(v.cross(j) - q * u - s * ell) == ZERO
    normal = t * NORMALIZER
    assert sp.simplify(sp.trace(normal.T * normal) - u.dot(u) - sp.Rational(7, 6) * v.dot(v)) == 0

    # Rotational invariance permits v along z and u in the xz plane.
    x, z, b = sp.symbols("x z b", real=True)
    lam = sp.Symbol("lam")
    ur, vr = sp.Matrix([x, 0, z]), sp.Matrix([0, 0, b])
    normal = hidden_design(ur, vr) * NORMALIZER
    gram = sp.simplify(normal.T * normal)
    aa, bb, ss = ur.dot(ur), vr.dot(vr), ur.dot(vr)
    expected = (
        lam**2 - (aa / 2 + 2 * bb / 3) * lam + ss**2 / 3
    ) * (
        lam**2 - (aa + bb) * lam / 2 + ss**2 / 4
    )
    assert sp.expand(gram.charpoly(lam).as_expr() - expected) == 0
    assert hidden_design(AXES[0], AXES[1]).rank() == 2
    assert hidden_design(ZERO, AXES[1]).rank() == 2
    assert hidden_design(AXES[0], ZERO).rank() == 2
    assert hidden_design(ZERO, ZERO).rank() == 0


def check_full_ranks() -> dict[str, int]:
    spatial = [(e, Z3, ZERO) for e in symmetric_basis()]
    spatial += [(Z3, m, ZERO) for m in traceless_basis()]
    a_spatial = sp.Matrix.vstack(*(source_design(*jet) for jet in spatial))
    identity = sp.Matrix(list(sp.eye(6)))
    assert a_spatial * identity == sp.zeros(a_spatial.rows, 1)
    assert a_spatial * EMBEDDING == sp.zeros(a_spatial.rows, 4)
    assert a_spatial.rank() == 31
    e = cross_matrix(AXES[2]) / 2
    extra = source_design(e, Z3, AXES[2])
    combined = a_spatial.col_join(extra)
    assert combined.rank() == 35
    null = combined.nullspace()
    assert len(null) == 1
    assert sp.Matrix.hstack(null[0], identity).rank() == 1
    return {"spatial_rank": 31, "after_one_temporal_jet": 35, "remaining_kernel": 1}


def check_optimal_and_separable() -> dict[str, object]:
    u = v = AXES[2]
    t = hidden_design(u, v) * NORMALIZER
    gram = sp.simplify(t.T * t)
    assert gram == sp.diag(sp.Rational(2, 3), sp.Rational(1, 2), sp.Rational(1, 2), sp.Rational(1, 2))
    e = cross_matrix(v) / 2
    m = Z3
    budget = u.dot(u) + v.dot(v) + sp.trace(e.T * e) + sp.trace(m.T * m)
    assert budget == sp.Rational(5, 2)
    assert sp.Rational(1, 2) == budget / 5

    # The vacuum-compatible optimum spends additional derivative budget on M.
    m_vac = -cross_matrix(u) / 2
    source_vac = source_design(e, m_vac, u) * sp.Matrix(list(S))
    assert source_vac == sp.zeros(4, 1)
    vacuum_budget = u.dot(u) + v.dot(v) + sp.trace(e.T * e) + sp.trace(m_vac.T * m_vac)
    assert vacuum_budget == 3
    assert sp.Rational(1, 2) == vacuum_budget / 6

    plus_k, minus_k = sp.Matrix([1, 0, 0, 1]), sp.Matrix([1, 0, 0, -1])
    plus_f, minus_f = sp.Matrix([*AXES[0], *AXES[1]]), sp.Matrix([*AXES[1], *AXES[0]])
    for k, f in [(plus_k, plus_f), (minus_k, minus_f)]:
        assert wedge(k) * f == sp.zeros(4, 1)
        assert wedge(k) * S * f == sp.zeros(4, 1)
    t_plus = hidden_design(AXES[0], AXES[1]) * NORMALIZER
    t_minus = hidden_design(AXES[1], AXES[0]) * NORMALIZER
    pair = t_plus.col_join(t_minus)
    assert t_plus.rank() == t_minus.rank() == 2
    assert pair.rank() == 4
    expected = sp.diag(sp.Rational(4, 3), 1, 1, 1)
    assert sp.simplify(pair.T * pair) == expected
    summed = hidden_design(AXES[0] + AXES[1], AXES[0] + AXES[1]) * NORMALIZER
    assert sp.simplify(summed.T * summed) == expected

    true = np.array([0.7, -0.2, 0.9, 0.3])
    tn = np.array(t, dtype=float)
    noise = np.array([0.001, 0.0, 0.0, 0.0])
    estimate = np.linalg.solve(tn, tn @ true + noise)
    error = float(np.linalg.norm(estimate - true))
    bound = float(np.sqrt(2) * np.linalg.norm(noise))
    assert np.isclose(error, bound, rtol=1e-10, atol=1e-14)
    return {
        "one_profile_sigma_min": float(1 / sp.sqrt(2)),
        "one_profile_sigma_max": float(sp.sqrt(sp.Rational(2, 3))),
        "optimal_condition_number": float(2 / sp.sqrt(3)),
        "full_closed_jet_budget_squared": str(budget),
        "sharp_closed_budget_noise_coefficient": "sqrt(5)/J",
        "full_vacuum_jet_budget_squared": str(vacuum_budget),
        "sharp_vacuum_budget_noise_coefficient": "sqrt(6)/J",
        "separable_minimum": 2,
        "separable_pair_gram": str(expected),
        "coherent_sum_has_same_gram": True,
        "noise_norm": float(np.linalg.norm(noise)),
        "noise_error": error,
        "sharp_noise_bound": bound,
    }


def check_field_realizations() -> None:
    tau, x, y, z, nu = sp.symbols("tau x y z nu", real=True)
    position = sp.Matrix([x, y, z])
    u, v = sp.Matrix(sp.symbols("u0:3")), sp.Matrix(sp.symbols("v0:3"))
    electric = tau * u + v.cross(position) / 2
    magnetic = tau * v
    assert simplify_matrix(sp.diff(magnetic, tau) - field_curl(electric, position)) == ZERO
    assert sp.trace(magnetic.jacobian(position)) == 0
    magnetic_vac = magnetic - u.cross(position) / 2
    assert simplify_matrix(sp.diff(electric, tau) + field_curl(magnetic_vac, position)) == ZERO
    assert sp.trace(electric.jacobian(position)) == 0

    plus_f, minus_f = sp.Matrix([*AXES[0], *AXES[1]]), sp.Matrix([*AXES[1], *AXES[0]])
    f = plus_f * sp.sin(nu * (tau + z)) + minus_f * sp.sin(nu * (tau - z))
    electric, magnetic = f[:3, :], f[3:, :]
    origin = {tau: 0, x: 0, y: 0, z: 0}
    assert f.subs(origin) == sp.zeros(6, 1)
    eu, bv = sp.diff(electric, tau).subs(origin), sp.diff(magnetic, tau).subs(origin)
    assert eu == bv == nu * (AXES[0] + AXES[1])
    assert eu.dot(bv) == 2 * nu**2
    assert simplify_matrix(sp.diff(magnetic, tau) - field_curl(electric, position)) == ZERO
    assert simplify_matrix(sp.diff(electric, tau) + field_curl(magnetic, position)) == ZERO
    assert sp.trace(electric.jacobian(position)) == sp.trace(magnetic.jacobian(position)) == 0


def main() -> None:
    assert METRIC == sp.diag(6, 2, 2, 2)
    check_general_formula()
    check_inverse_and_spectrum()
    ranks = check_full_ranks()
    metrics = check_optimal_and_separable()
    check_field_realizations()
    print(json.dumps({
        "status": "all exact temporal-skewon checks passed",
        "determinant": "-2*(u dot v)**2",
        "hidden_family_frobenius_metric": [6, 2, 2, 2],
        "general_temporal_minimum": 1,
        "singular_nonzero_temporal_map_rank": 2,
        "gram_polynomial": "two exact quadratic factors verified",
        "closed_affine_and_vacuum_affine_fields": "verified",
        "monochromatic_instantaneous_node": "verified; not a full phasor node",
        **ranks,
        **metrics,
    }, indent=2))


if __name__ == "__main__":
    main()
