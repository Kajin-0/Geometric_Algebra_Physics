#!/usr/bin/env python3
"""Exact temporal-profile resource frontier and complex-frequency ambiguity.

Run: python research/check_temporal_budget.py
Dependencies: numpy, sympy. Exact minors establish rank; singular values
describe only the explicitly normalized designs.
"""

from __future__ import annotations

import json

import numpy as np
import sympy as sp

from check_skewon_free_spatial import spatial_block, symmetric_basis, unit, wedge


I3, Z3 = sp.eye(3), sp.zeros(3)
AXES = [I3[:, i] for i in range(3)]
I6V = sp.Matrix(list(sp.eye(6)))
OFF = [unit(i, j) for i in range(3) for j in range(3) if i != j]


def cross(v: sp.Matrix) -> sp.Matrix:
    return sp.Matrix.hstack(*(v.cross(n) for n in AXES))


def closed_block(e: sp.Matrix, m: sp.Matrix, u: sp.Matrix) -> sp.Matrix:
    v = sp.Matrix([e[2, 1] - e[1, 2], e[0, 2] - e[2, 0], e[1, 0] - e[0, 1]])
    assert sp.trace(m) == 0
    temporal = sp.Matrix([*u, *v])
    jet = sp.Matrix.vstack(temporal.T, sp.Matrix.hstack(e.T, m.T))
    closure = sum((wedge(sp.eye(4)[:, i]) * jet[i, :].T for i in range(4)), sp.zeros(4, 1))
    assert closure == sp.zeros(4, 1)
    result = spatial_block(e, m) + sp.kronecker_product(wedge(sp.Matrix([1, 0, 0, 0])), temporal.T)
    assert result * I6V == sp.zeros(4, 1)
    return result


def check_designs() -> list[dict]:
    syms = symmetric_basis()
    static = [closed_block(e, m, sp.zeros(3, 1)) for e, m in zip(syms, OFF)]
    temporal = [closed_block(cross(n), Z3, 2 * n) for n in AXES]
    pure_e = [closed_block(e, Z3, sp.zeros(3, 1)) for e in syms]
    pure_m = [closed_block(Z3, m, sp.zeros(3, 1)) for m in [unit(0, 0) - unit(2, 2), unit(1, 1) - unit(2, 2)]]
    current_rows = [4 * i + j for i in range(6) for j in (1, 2, 3)]
    common = sp.Matrix.vstack(*static)
    assert common[current_rows, :18].rank() == 17
    assert common[current_rows, 18:] == sp.zeros(18, 18)
    selections = {
        1: (pure_e + pure_m,
            [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,23,24,25,26,27,28,32,36,40,44,48,52,56], 16),
        2: ([pure_e[0], pure_e[3], pure_e[5], pure_m[0]],
            [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,23,24,25,26,27,28,29,30,31,32,36,40,44], 64),
        3: ([],
            [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,23,24,25,26,27,28,29,30,31,32,33,34,35], 3072),
    }
    report = []
    for t, (extra, rows, determinant) in selections.items():
        blocks = static + temporal[:t] + extra
        design = sp.Matrix.vstack(*blocks)
        n = len(blocks)
        assert n == max(9, 18 - 3 * t)
        assert design * I6V == sp.zeros(4 * n, 1)
        assert design[rows, list(range(35))].det(method="domain-ge") == determinant
        # Nonzero 35-minor and identity kernel certify exact rank 35.
        # The lower 18 matrix coordinates enter N charge rows and only
        # 3*T current rows: verify the structural zeros explicitly.
        all_static_indices = list(range(6)) + list(range(6 + t, n))
        static_current = [4 * i + j for i in all_static_indices for j in (1, 2, 3)]
        assert design[static_current, 18:] == sp.zeros(len(static_current), 18)
        values = np.linalg.svd(np.asarray(design, dtype=float), compute_uv=False)
        assert values[-1] < 1e-12 and values[-2] > 1e-3
        report.append({
            "temporal_profiles": t,
            "spatial_profiles": n - t,
            "total_profiles": n,
            "exact_rank": 35,
            "integer_minor": determinant,
            "sigma_min": float(values[-2]),
            "sigma_max": float(values[0]),
            "quotient_condition_number": float(values[0] / values[-2]),
        })
    return report


def check_frequency_ambiguity() -> None:
    nu, r, l1, l2, l3 = sp.symbols("nu r l1 l2 l3", real=True)
    ell = sp.Matrix([l1, l2, l3])
    e = sp.Matrix(sp.symbols("e1:4"))
    b = sp.Matrix(sp.symbols("b1:4"))
    u, v = -sp.I * nu * e, -sp.I * nu * b
    # A general symmetric electric part and trace-free magnetic part.
    sym = sp.zeros(3)
    for coefficient, basis in zip(sp.symbols("s0:6"), symmetric_basis()):
        sym += coefficient * basis
    m = sp.Matrix(3, 3, sp.symbols("m0:9"))
    m[2, 2] = -m[0, 0] - m[1, 1]
    electric = sym + cross(v) / 2
    skewon = sp.BlockMatrix([[r * I3, Z3], [cross(ell), -r * I3]]).as_explicit()
    actual = closed_block(electric, m, u) * sp.Matrix(list(skewon))
    target = sp.Matrix.vstack(sp.Matrix([sp.I * nu * ell.dot(b)]), -sp.I * nu * cross(ell) * e + 2 * sp.I * nu * r * b)
    assert sp.simplify(actual - target) == sp.zeros(4, 1)

    # Every complex material-gradient nuisance matrix is realizable using
    # spatial derivatives alone. This includes the compensator -T_nu.
    target_nuisance = sp.Matrix(4, 6, sp.symbols("z0:24"))
    x1, x2 = sp.zeros(6), sp.zeros(6)
    x1[3, :] = target_nuisance[0, :]
    x1[2, :] = target_nuisance[2, :]
    x1[1, :] = -target_nuisance[3, :]
    x2[2, :] = -target_nuisance[1, :]
    assert wedge(sp.Matrix([0, 1, 0, 0])) * x1 + wedge(sp.Matrix([0, 0, 1, 0])) * x2 == target_nuisance


def main() -> None:
    designs = check_designs()
    check_frequency_ambiguity()
    print(json.dumps({
        "resource_frontier": designs,
        "common_spatial_upper_block_rank": 17,
        "charge_temporal_channel_lower_bound": "N + 3*T >= 18",
        "fixed_frequency_blind_map_identity": "exact",
        "arbitrary_complex_spatial_gradient_nuisance": "explicit exact right inverse",
        "frequency_no_go_scope": "complex K and complex unconstrained gradients, local first-jet data only",
    }, indent=2))


if __name__ == "__main__":
    main()
