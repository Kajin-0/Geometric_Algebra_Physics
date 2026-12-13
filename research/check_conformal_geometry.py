"""Reproduce chapter 6 checks. Requires NumPy and SymPy.

These are algebra and implementation checks, not measurements or a prior-art
review. The Ricci tensor is assembled from Christoffel symbols independently
of the conformal-transformation formula used in the proof.
"""
from itertools import combinations, permutations

import numpy as np
import sympy as sp


def numerical_hodge_checks():
    pairs = list(combinations(range(4), 2))
    epsilon = np.zeros((4, 4, 4, 4))
    for perm in permutations(range(4)):
        inversions = sum(
            perm[i] > perm[j] for i in range(4) for j in range(i + 1, 4)
        )
        epsilon[perm] = (-1) ** inversions

    def hodge(g):
        inv = np.linalg.inv(g)
        tensor = np.sqrt(abs(np.linalg.det(g))) * np.einsum(
            "abcd,ci,dj->abij", epsilon, inv, inv
        )
        return np.array(
            [[tensor[a, b, i, j] for i, j in pairs] for a, b in pairs]
        )

    rng = np.random.default_rng(2026121306)
    eta = np.diag([1.0, -1.0, -1.0, -1.0])
    max_scaling_error = 0.0
    max_square_error = 0.0
    for _ in range(256):
        q, _ = np.linalg.qr(rng.normal(size=(4, 4)))
        frame = q @ np.diag(np.exp(rng.uniform(-0.6, 0.6, size=4)))
        g = frame.T @ eta @ frame
        omega = np.exp(rng.uniform(-2.0, 2.0))
        star = hodge(g)
        transformed = hodge(omega**2 * g)
        max_scaling_error = max(
            max_scaling_error,
            np.linalg.norm(transformed - star) / np.linalg.norm(star),
        )
        max_square_error = max(
            max_square_error,
            np.linalg.norm(star @ star + np.eye(6)) / np.linalg.norm(np.eye(6)),
        )
    assert max_scaling_error < 2e-11
    assert max_square_error < 2e-11
    print("General Lorentz metrics tested: 256")
    print(f"Max relative conformal Hodge error: {max_scaling_error:.6e}")
    print(f"Max relative Hodge-square error: {max_square_error:.6e}")


def symbolic_curvature_checks():
    coords = sp.symbols("t x y z", real=True)
    t = coords[0]  # x^0, a length coordinate; c=1 in this check.
    f = sp.Function("f")(t)
    metric = sp.diag(1, -1, -1, -1) / f**2
    inverse = sp.diag(1, -1, -1, -1) * f**2
    gamma = [
        [
            [
                sp.simplify(
                    sum(
                        inverse[rho, sigma]
                        * (
                            sp.diff(metric[sigma, nu], coords[mu])
                            + sp.diff(metric[sigma, mu], coords[nu])
                            - sp.diff(metric[mu, nu], coords[sigma])
                        )
                        for sigma in range(4)
                    )
                    / 2
                )
                for nu in range(4)
            ]
            for mu in range(4)
        ]
        for rho in range(4)
    ]
    ricci = sp.zeros(4)
    for mu in range(4):
        for nu in range(4):
            ricci[mu, nu] = sp.simplify(
                sum(
                    sp.diff(gamma[rho][mu][nu], coords[rho])
                    - sp.diff(gamma[rho][mu][rho], coords[nu])
                    + sum(
                        gamma[rho][rho][sigma] * gamma[sigma][mu][nu]
                        - gamma[rho][nu][sigma] * gamma[sigma][mu][rho]
                        for sigma in range(4)
                    )
                    for rho in range(4)
                )
            )
    flat_tangent = sp.Matrix([1, 0, 0, 1])
    null_ricci = sp.simplify((flat_tangent.T @ ricci @ flat_tangent)[0])
    assert sp.simplify(null_ricci - 2 * sp.diff(f, t, 2) / f) == 0

    physical_tangent = f**2 * flat_tangent
    acceleration = []
    for rho in range(4):
        value = sum(
            physical_tangent[mu] * sp.diff(physical_tangent[rho], coords[mu])
            for mu in range(4)
        ) + sum(
            gamma[rho][mu][nu] * physical_tangent[mu] * physical_tangent[nu]
            for mu in range(4)
            for nu in range(4)
        )
        acceleration.append(sp.simplify(value))
    assert acceleration == [0, 0, 0, 0]

    # A positive finite-regularity test bump for delta>0. Extending by 1 outside
    # [-1,1] gives a C^3 metric, enough for Ricci and the integrated identity.
    # The smooth-class sharpness statement is proved in the accompanying note.
    delta = sp.symbols("delta", positive=True)
    profile = 1 + delta * (1 - t**2) ** 4
    contracted = null_ricci.subs(sp.diff(f, t, 2), sp.diff(profile, t, 2))
    contracted = contracted.subs(sp.diff(f, t), sp.diff(profile, t)).subs(f, profile)
    direct_average = sp.integrate(sp.expand(contracted * profile**2), (t, -1, 1))
    derivative_energy = sp.integrate(sp.diff(profile, t) ** 2, (t, -1, 1))
    assert sp.simplify(direct_average + 2 * derivative_energy) == 0
    # L=2, hence the optimal -I_R lower coefficient is 4*delta^2.
    bound_ratio = sp.simplify(-direct_average / (4 * delta**2))
    assert bool(bound_ratio > 1)

    print("Direct Christoffel/Ricci contraction: exactly 2 f''/f")
    print("Physical affine null geodesic equation: all four components exactly zero")
    print(f"Exact test-profile averaged null curvature: {sp.factor(direct_average)}")
    print(f"Ratio to sharp contrast bound (L=2): {bound_ratio}")
    print("Exact integration-by-parts and contrast checks passed")


if __name__ == "__main__":
    numerical_hodge_checks()
    symbolic_curvature_checks()
