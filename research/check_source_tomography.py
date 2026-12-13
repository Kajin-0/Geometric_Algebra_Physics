#!/usr/bin/env python3
"""Exact finite constitutive tomography certificates and numerical conditioning.

Run from the repository root:
    python research/check_source_tomography.py

Requires numpy and sympy.  Rank and minor certificates use exact integers;
floating point is used only for singular values and a noise-saturation example.
The observer-coordinate norms and probe amplitudes are those of the companion
source-tomography.md note.  This script does not establish laboratory control
of the prescribed local field jets or originality of the construction.
"""

from __future__ import annotations

import json

import numpy as np
import sympy as sp


E3 = sp.eye(3)
AXES = [E3[:, i] for i in range(3)]
I6 = sp.eye(6)
STAR = sp.BlockMatrix([[sp.zeros(3), E3], [-E3, sp.zeros(3)]]).as_explicit()


def vec(matrix: sp.Matrix) -> sp.Matrix:
    """Row-major vectorization, agreeing with kron(W, f.T)."""
    return sp.Matrix(list(matrix))


def wedge_matrix(k: sp.Matrix) -> sp.Matrix:
    """Represent k wedge a two-form in the note's four three-form coordinates."""
    t, n = k[0], k[1:, :]
    cross_n = sp.Matrix.hstack(*(n.cross(e) for e in AXES))
    return sp.Matrix.vstack(
        sp.Matrix.hstack(sp.zeros(1, 3), n.T),
        sp.Matrix.hstack(-cross_n, t * E3),
    )


def block(k: sp.Matrix, f: sp.Matrix) -> sp.Matrix:
    return sp.kronecker_product(wedge_matrix(k), f.T)


def null_probes() -> list[tuple[sp.Matrix, sp.Matrix]]:
    probes = []
    for i in range(3):
        for sign in (-1, 1):
            n = sign * AXES[i]
            for j in range(3):
                if i != j:
                    probes.append((sp.Matrix([1, *n]), sp.Matrix([*AXES[j], *n.cross(AXES[j])])))
    return probes


def electric_probes() -> list[tuple[sp.Matrix, sp.Matrix]]:
    return [(sp.Matrix([0, *n]), sp.Matrix([*n, 0, 0, 0])) for n in AXES]


def design(probes: list[tuple[sp.Matrix, sp.Matrix]]) -> sp.Matrix:
    return sp.Matrix.vstack(*(block(k, f) for k, f in probes))


def singular_metrics(matrix: sp.Matrix | np.ndarray) -> dict[str, float]:
    a = np.asarray(matrix, dtype=float)
    sv = np.linalg.svd(a, compute_uv=False)
    assert sv[-1] < 1e-12
    assert sv[-2] > 1e-8
    return {
        "sigma_min_on_tracefree": float(sv[-2]),
        "sigma_max": float(sv[0]),
        "quotient_condition_number": float(sv[0] / sv[-2]),
    }


def connected_components(matrix: sp.Matrix) -> list[list[int]]:
    unseen = set(range(matrix.rows))
    components = []
    while unseen:
        seed = min(unseen)
        unseen.remove(seed)
        component, stack = [seed], [seed]
        while stack:
            i = stack.pop()
            neighbors = [j for j in sorted(unseen) if matrix[i, j] != 0]
            for j in neighbors:
                unseen.remove(j)
                component.append(j)
                stack.append(j)
        components.append(sorted(component))
    return components


def main() -> None:
    vacuum = null_probes()
    static = electric_probes()
    for k, f in vacuum + static:
        assert wedge_matrix(k) * f == sp.zeros(4, 1)
        assert wedge_matrix(k).rank() == 3
    for k, f in vacuum:
        assert wedge_matrix(k) * STAR * f == sp.zeros(4, 1)

    a_vacuum = design(vacuum)
    assert a_vacuum.rank() == 34

    # Omit n=-e1, e=e2, then append the longitudinal static electric probe.
    eleven = vacuum[1:]
    minimal = eleven + [static[0]]
    a_eleven, a_twelve = design(eleven), design(minimal)
    extra = sp.zeros(6)
    extra[1, 3] = extra[2, 0] = extra[3, 1] = -1
    extra[3, 5] = 1
    kernel_eleven = sp.Matrix.hstack(vec(I6), vec(STAR), vec(extra))
    assert kernel_eleven.rank() == 3
    assert a_eleven * kernel_eleven == sp.zeros(44, 3)
    assert a_eleven.rank() == 33
    assert block(*static[0]) * vec(STAR) == sp.Matrix([-1, 0, 0, 0])
    assert block(*static[0]) * vec(extra) == sp.Matrix([0, 0, -1, 0])
    assert a_twelve.rank() == 35
    assert a_twelve * vec(I6) == sp.zeros(48, 1)

    rows_twelve = [
        0, 2, 3, 4, 6, 7, 8, 10, 11, 12, 13, 15, 16, 17, 19, 20,
        21, 23, 24, 25, 27, 28, 29, 30, 32, 33, 34, 36, 37, 38,
        40, 41, 42, 44, 46,
    ]
    minor_twelve = a_twelve[rows_twelve, list(range(35))].det()
    assert minor_twelve == 2**15

    # Each group contains four linearly independent covectors.  Three pairwise
    # sums with the last member retain all constitutive information in the four
    # individual source readouts; see the conservation-based proof in the note.
    groups = [(0, 1, 5, 9), (2, 3, 6, 7), (4, 10, 8, 11)]
    assert sorted(i for group in groups for i in group) == list(range(12))
    determinants = []
    for group in groups:
        determinant = sp.Matrix.vstack(*(minimal[i][0].T for i in group)).det()
        assert determinant != 0
        determinants.append(int(determinant))
    blocks = [block(k, f) for k, f in minimal]
    a_nine = sp.Matrix.vstack(*(blocks[i] + blocks[group[3]] for group in groups for i in group[:3]))
    assert a_nine.rank() == 35
    assert a_nine * vec(I6) == sp.zeros(36, 1)
    minor_nine = a_nine[:35, :35].det()
    assert minor_nine == 2**17

    # Verify the mixed first jets themselves are closed, not just their matrix
    # ranks.  The 4x6 jet array has row mu equal to partial_mu F.
    basis4 = sp.eye(4)
    for group in groups:
        anchor_k, anchor_f = minimal[group[3]]
        for i in group[:3]:
            k, f = minimal[i]
            jet = k * f.T + anchor_k * anchor_f.T
            closure = sp.zeros(4, 1)
            jet_block = sp.zeros(4, 36)
            for mu in range(4):
                closure += wedge_matrix(basis4[:, mu]) * jet[mu, :].T
                jet_block += sp.kronecker_product(wedge_matrix(basis4[:, mu]), jet[mu, :])
            assert closure == sp.zeros(4, 1)
            assert jet_block == blocks[i] + blocks[group[3]]

    # Exact symbolic Gram spectrum for the stable 12-null + 3-static design.
    w, lam = sp.symbols("w lambda")
    a_static = design(static)
    gram = a_vacuum.T * a_vacuum + w * (a_static.T * a_static)
    characteristic = sp.Integer(1)
    components = connected_components(gram)
    for component in components:
        characteristic *= gram[component, component].charpoly(lam).as_expr()
    predicted = (
        lam * (lam - 8) * (lam - 6)**2 * (lam - 2)**2
        * (lam**2 - 8 * lam + 8)**6
        * (lam**2 - (w + 8) * lam + 6 * w + 8)**6
        * (lam**2 - (w + 8) * lam + 4 * w)
        * (lam**2 - (w + 8) * lam + 4 * w + 12)**2
    )
    assert sp.factor(characteristic - predicted) == 0
    optimal_w = 2 * sp.sqrt(2)
    stable = np.vstack((np.asarray(a_vacuum, dtype=float), np.sqrt(float(optimal_w)) * np.asarray(a_static, dtype=float)))
    stable_metrics = singular_metrics(stable)
    assert np.isclose(stable_metrics["sigma_min_on_tracefree"]**2, float(4 - 2 * sp.sqrt(2)))
    assert np.isclose(stable_metrics["sigma_max"]**2, float(4 + 4 * sp.sqrt(2)))
    assert np.isclose(stable_metrics["quotient_condition_number"]**2, float(4 + 3 * sp.sqrt(2)))

    # A noise direction saturating the sharp inverse bound for the 15-probe
    # design.  This checks reconstruction on the 35-dimensional quotient.
    u, singular, vt = np.linalg.svd(stable, full_matrices=False)
    rng = np.random.default_rng(20261213)
    true_k = rng.normal(size=(6, 6))
    true_k -= np.trace(true_k) * np.eye(6) / 6
    noise_size = 1e-3
    noise = noise_size * u[:, 34]
    noisy_data = stable @ true_k.ravel() + noise
    estimate = vt[:35, :].T @ ((u[:, :35].T @ noisy_data) / singular[:35])
    inverse_error = np.linalg.norm(estimate - true_k.ravel())
    inverse_bound = noise_size / singular[34]
    assert np.isclose(inverse_error, inverse_bound, rtol=1e-9, atol=1e-13)
    assert abs(estimate.reshape(6, 6).trace()) < 1e-12

    result = {
        "vacuum_null_rank": 34,
        "eleven_null_rank": 33,
        "minimal_separable_probes": {
            "count": 12,
            "rank": 35,
            "minor_determinant": int(minor_twelve),
            **singular_metrics(a_twelve),
        },
        "minimal_general_closed_jets": {
            "count": 9,
            "rank": 35,
            "group_covector_determinants": determinants,
            "top_left_35_minor_determinant": int(minor_nine),
            **singular_metrics(a_nine),
        },
        "stable_symmetric_probes": {
            "count": 15,
            "static_squared_weight": float(optimal_w),
            "symbolic_gram_characteristic_polynomial_verified": True,
            "gram_component_sizes": sorted(map(len, components)),
            **stable_metrics,
        },
        "sharp_noise_bound": {
            "current_noise_norm": noise_size,
            "reconstruction_error": float(inverse_error),
            "bound": float(inverse_bound),
        },
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
