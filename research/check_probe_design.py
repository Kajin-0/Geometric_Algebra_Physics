"""Independent chapter-5 algebra checks; NumPy only, deterministic seed.

These check matrix identities, not physical sensing or the analytic minimality proof.
Run with: python research/check_probe_design.py
"""

import numpy as np


def response_matrix(probes):
    """Map k to stacked (k cross z_j), assembled by basis action."""
    return np.stack(
        [np.cross(e, probes).reshape(-1) for e in np.eye(3)], axis=-1
    )


rng = np.random.default_rng(20261213)
max_error = 0.0
for _ in range(500):
    z = rng.normal(size=(2, 3)) + 1j * rng.normal(size=(2, 3))
    matrix = response_matrix(z)
    gram = matrix.conj().T @ matrix
    a, b = np.sum(abs(z) ** 2, axis=1)
    total = a + b
    overlap = np.vdot(z[0], z[1])
    predicted_gram = total * np.eye(3) - sum(np.outer(x, x.conj()) for x in z)
    gap = np.sqrt((a - b) ** 2 + 4 * abs(overlap) ** 2)
    predicted_spectrum = np.array([(total - gap) / 2, (total + gap) / 2, total])
    max_error = max(
        max_error,
        float(np.max(abs(gram - predicted_gram)) / total),
        float(np.max(abs(np.linalg.eigvalsh(gram) - predicted_spectrum)) / total),
    )

n = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / np.sqrt(3)
electric = np.array([1.0, 0.0, 0.0]) - n[:, 0, None] * n
electric /= np.linalg.norm(electric, axis=1, keepdims=True)
z = (electric + 1j * np.cross(n, electric)) / np.sqrt(2)
matrix = response_matrix(z)
gram = matrix.conj().T @ matrix
tetra_error = float(np.max(abs(gram - 8 / 3 * np.eye(3))))
projector_error = 0.0
for direction, probe in zip(n, z):
    cross_matrix = np.stack([np.cross(direction, e) for e in np.eye(3)], axis=-1)
    expected = (np.eye(3) - np.outer(direction, direction) + 1j * cross_matrix) / 2
    projector_error = max(
        projector_error, float(np.max(abs(np.outer(probe, probe.conj()) - expected)))
    )

assert max_error < 1e-12
assert np.max(abs(np.sum(z * z, axis=1))) < 1e-12
assert np.max(abs(np.sum(abs(z) ** 2, axis=1) - 1)) < 1e-12
assert np.max(abs(np.sum(n, axis=0))) < 1e-12
assert np.max(abs(n.T @ n - 4 / 3 * np.eye(3))) < 1e-12
assert tetra_error < 1e-12
assert projector_error < 1e-12
print(f"500 random pairs: max normalized Gram/spectrum error = {max_error:.16e}")
print(f"Unit-strength tetrahedral Gram error = {tetra_error:.16e}")
print(f"Null-projector identity error = {projector_error:.16e}")
print(f"Tetrahedral squared singular values = {np.linalg.eigvalsh(gram)}")
