"""Finite certificates for virtual-node elimination in Maxwell constitutive data.

Run: python research/check_virtual_nodes.py
Requires NumPy and SymPy. Exact ranks certify the stated linear model;
the numerical check exercises its perturbation bound, not an apparatus.
"""

import json

import numpy as np
import sympy as sp

from check_source_tomography import block, electric_probes, null_probes, wedge_matrix


def design_from_jets(jets):
    basis4 = sp.eye(4)
    out = []
    for jet in jets:
        result = sp.zeros(4, 36)
        for mu in range(4):
            result += sp.kronecker_product(wedge_matrix(basis4[:, mu]), jet[mu, :])
        out.append(result)
    return sp.Matrix.vstack(*out)


def main():
    base_probes = null_probes()[1:] + [electric_probes()[0]]
    groups = [(0, 1, 5, 9), (2, 3, 6, 7), (4, 10, 8, 11)]
    jets9 = []
    for group in groups:
        k0, f0 = base_probes[group[-1]]
        for i in group[:-1]:
            k, f = base_probes[i]
            jets9.append(k * f.T + k0 * f0.T)
    a9 = design_from_jets(jets9)
    assert a9.rank() == 35

    # Six nonzero constant-field references, then nine nonzero augmentations.
    values = sp.eye(6).row_join(sp.eye(6)[:, 0] * sp.ones(1, 9))
    jets = [sp.zeros(4, 6) for _ in range(6)] + jets9
    field_design = design_from_jets(jets)
    nuisance_design = sp.Matrix.vstack(
        *(sp.kronecker_product(sp.eye(4), values[:, s].T) for s in range(15))
    )
    joint = field_design.row_join(nuisance_design)
    assert values.rank() == 6
    assert nuisance_design.rank() == 24
    assert joint.shape == (60, 60)
    assert joint.rank() == 59
    null_vector = sp.Matrix(list(sp.eye(6))).col_join(sp.zeros(24, 1))
    assert joint * null_vector == sp.zeros(60, 1)

    mixes = sp.zeros(15, 9)
    mixes[0, :] = -sp.ones(1, 9)
    mixes[6:, :] = sp.eye(9)
    assert values * mixes == sp.zeros(6, 9)
    mixed_design = sp.kronecker_product(mixes.T, sp.eye(4)) * field_design
    assert mixed_design == a9
    assert sp.kronecker_product(mixes.T, sp.eye(4)) * nuisance_design == sp.zeros(36, 24)

    # Material derivatives can realize every 4x6 nuisance map at one point.
    w = [wedge_matrix(sp.eye(4)[:, mu]) for mu in range(4)]
    alternation = sp.Matrix.hstack(*w)
    assert alternation.rank() == 4
    assert sp.kronecker_product(sp.eye(6), alternation).rank() == 24

    rng = np.random.default_rng(20261214)
    v = np.asarray(values, dtype=float)
    p = np.asarray([np.asarray(jet, dtype=float) for jet in jets])
    wn = np.asarray([np.asarray(wi, dtype=float) for wi in w])
    k = rng.normal(size=(6, 6))
    k -= np.trace(k) * np.eye(6) / 6
    dk = rng.normal(size=(4, 6, 6))
    b = sum(wn[mu] @ dk[mu] for mu in range(4))
    y = np.column_stack([
        sum(wn[mu] @ k @ p[s, mu] for mu in range(4)) + b @ v[:, s]
        for s in range(15)
    ])
    y_nodes = y @ np.asarray(mixes, dtype=float)
    node_prediction = (np.asarray(a9, dtype=float) @ k.ravel()).reshape(9, 4).T
    cancellation_error = np.linalg.norm(y_nodes - node_prediction)
    assert cancellation_error < 1e-12

    # An orthonormal trace-free basis removes the unobservable scalar column.
    identity = np.eye(6).ravel()
    _, _, trace_vt = np.linalg.svd(identity.reshape(1, -1), full_matrices=True)
    tracefree_basis = trace_vt[1:].T

    value_noise = 1e-6 * rng.normal(size=v.shape)
    jet_noise = 1e-6 * rng.normal(size=p.shape)
    source_noise = 1e-6 * rng.normal(size=y.shape)
    vhat = v + value_noise
    _, _, vt = np.linalg.svd(vhat, full_matrices=True)
    nhat = vt[6:].T
    assert np.linalg.norm(vhat @ nhat) < 1e-12

    def numeric_design(actual_jets):
        blocks = []
        for jet in actual_jets:
            blocks.append(sum(np.kron(wn[mu], jet[mu].reshape(1, 6)) for mu in range(4)))
        return np.vstack(blocks)

    mix_operator = np.kron(nhat.T, np.eye(4))
    ahat = mix_operator @ numeric_design(p + jet_noise) @ tracefree_basis
    a_actual = mix_operator @ numeric_design(p) @ tracefree_basis
    source_vector = ((y + source_noise) @ nhat).T.ravel()
    estimated_coordinates = np.linalg.lstsq(ahat, source_vector, rcond=None)[0]
    khat = (tracefree_basis @ estimated_coordinates).reshape(6, 6)
    sigma = np.linalg.svd(ahat, compute_uv=False)[-1]
    actual_design_error = np.linalg.norm(ahat - a_actual, ord=2)
    sufficient_design_error = np.sqrt(3) * np.linalg.norm(jet_noise)
    assert actual_design_error <= sufficient_design_error
    bound = (
        np.linalg.norm(source_noise)
        + np.linalg.norm(b, ord=2) * np.linalg.norm(value_noise)
        + sufficient_design_error * np.linalg.norm(k)
    ) / sigma
    error = np.linalg.norm(khat - k)
    assert error <= bound
    assert abs(np.trace(khat)) < 1e-12

    print(json.dumps({
        "raw_profiles": 15,
        "field_value_rank": 6,
        "nuisance_parameter_rank": 24,
        "joint_matrix_shape": list(joint.shape),
        "exact_joint_rank": 59,
        "exact_virtual_rank": 35,
        "exact_nuisance_cancellation": True,
        "arbitrary_material_derivative_nuisance_rank": 24,
        "nonconstant_material_cancellation_error": float(cancellation_error),
        "measured_virtual_sigma_min": float(sigma),
        "perturbed_reconstruction_error": float(error),
        "perturbation_bound": float(bound),
        "value_noise_norm": float(np.linalg.norm(value_noise)),
        "actual_design_error": float(actual_design_error),
        "sufficient_design_error": float(sufficient_design_error),
    }, indent=2))


if __name__ == "__main__":
    main()
