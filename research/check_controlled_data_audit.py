#!/usr/bin/env python3
"""Exact checks for controlled-data-audit.md; no numerical PDE simulation.

Run from the repository root:
    python research/check_controlled_data_audit.py

Requires SymPy. The calculations check:
  * div[(Delta f) I - Hess f] = 0 for an arbitrary smooth scalar f;
  * a compactly supported smooth bump makes that perturbation nontrivial;
  * the harmonic quartic has a rank-five Hessian design at isotropy;
  * its exact anisotropic ball solution loses the xy sensitivity at
    t = 3 + sqrt(11), leaving a positive definite one-parameter ambiguity.

The support and positivity conclusions use the stated mathematical
assumptions. The program does not simulate electrodes, measurement noise,
charge trapping, or the perturbative inhomogeneous control theorem.
"""

from __future__ import annotations

import json

import sympy as sp


def require_zero(expression: sp.Expr, label: str) -> None:
    """Raise a useful error if an exact symbolic identity fails."""
    reduced = sp.factor(sp.simplify(expression))
    if reduced != 0:
        raise AssertionError(f"{label}: residual {reduced}")


def divergence_free_material_check() -> dict[str, object]:
    x, y, z = sp.symbols("x y z", real=True)
    coordinates = (x, y, z)
    f = sp.Function("f")(*coordinates)
    hessian = sp.hessian(f, coordinates)
    perturbation = sp.trace(hessian) * sp.eye(3) - hessian

    # For a symmetric tensor, row and column divergence agree. These are the
    # divergences of the columns entering div(epsilon grad(x_j)).
    divergence = sp.Matrix(
        [
            sum(sp.diff(perturbation[i, j], coordinates[i]) for i in range(3))
            for j in range(3)
        ]
    )
    for j, value in enumerate(divergence):
        require_zero(value, f"Material perturbation divergence, column {j}")
    if perturbation != perturbation.T:
        raise AssertionError("Material perturbation is not symmetric")

    # An explicit smooth compactly supported example is
    #   f = exp[-1/(1-r^2)] for r<1, and f=0 for r>=1.
    # Its extension is C-infinity and flat at r=1. On a sample ball B_R with
    # R>1 it vanishes in a full boundary collar. We evaluate the interior
    # expression at the origin to certify that the perturbation is nonzero.
    r_squared = x * x + y * y + z * z
    bump_inside = sp.exp(-1 / (1 - r_squared))
    bump_hessian = sp.hessian(bump_inside, coordinates)
    origin = {x: 0, y: 0, z: 0}
    bump_perturbation_at_origin = (
        sp.trace(bump_hessian) * sp.eye(3) - bump_hessian
    ).subs(origin)
    expected = -4 * sp.exp(-1) * sp.eye(3)
    if sp.simplify(bump_perturbation_at_origin - expected) != sp.zeros(3):
        raise AssertionError("Unexpected compact-bump perturbation at origin")

    return {
        "arbitrary_smooth_f_divergence": [0, 0, 0],
        "explicit_bump_T_at_origin": "-4*exp(-1)*I_3",
        "boundary_assumption": "support(f) lies strictly inside the sample",
        "positivity_condition": "abs(tau)*sup_x ||T(x)||_op < epsilon_0",
        "consequence": (
            "epsilon_0*I_3 + tau*T has the same three linear-potential "
            "solutions and boundary displacement fluxes as epsilon_0*I_3"
        ),
    }


def quartic_isotropic_rank_check() -> dict[str, object]:
    x, y, z = sp.symbols("x y z", real=True)
    a = sp.symbols("a", positive=True)
    coordinates = (x, y, z)
    quartic = x**4 + y**4 + z**4 - 3 * (x*x*y*y + x*x*z*z + y*y*z*z)
    hessian = sp.hessian(quartic, coordinates)
    require_zero(sp.trace(hessian), "Quartic harmonicity")

    # All points are strictly inside B_R whenever 0<a<R/sqrt(2).
    points = ((a, 0, 0), (0, a, 0), (a, a, 0), (a, 0, a), (0, a, a))
    rows = []
    for point in points:
        matrix = hessian.subs(dict(zip(coordinates, point)))
        # Coordinates of a general symmetric tensor are
        # (epsilon_xx,epsilon_yy,epsilon_zz,epsilon_xy,epsilon_xz,epsilon_yz).
        rows.append(
            [
                matrix[0, 0], matrix[1, 1], matrix[2, 2],
                2 * matrix[0, 1], 2 * matrix[0, 2], 2 * matrix[1, 2],
            ]
        )
    design = sp.Matrix(rows)
    identity_coordinates = sp.Matrix([1, 1, 1, 0, 0, 0])
    if design * identity_coordinates != sp.zeros(5, 1):
        raise AssertionError("Identity is not in the source-free kernel")
    # Omitting the zz column gives a nonzero rank-five certificate.
    minor = sp.factor(design[:, [0, 1, 3, 4, 5]].det())
    if minor == 0 or design.rank() != 5:
        raise AssertionError("Quartic Hessian design does not have rank five")

    return {
        "laplacian": 0,
        "sample_condition": "0<a<R/sqrt(2)",
        "five_by_five_minor": str(minor),
        "rank": 5,
        "kernel": "span(I_3)",
        "scope": (
            "Exact at isotropy; rank persists near isotropy by continuous "
            "dependence of the constant-coefficient Dirichlet solution"
        ),
    }


def quartic_exception_check() -> dict[str, object]:
    x, y, z, eta = sp.symbols("x y z eta", real=True)
    R, t = sp.symbols("R t", positive=True)
    h, j, ell = sp.symbols("h j ell", real=True)
    coordinates = (x, y, z)
    radius_squared = x*x + y*y + z*z
    quartic = x**4 + y**4 + z**4 - 3 * (x*x*y*y + x*x*z*z + y*y*z*z)

    # Derive the correction coefficients from the PDE rather than merely
    # substituting the expressions printed in the proof note.
    correction = h * (x*x + y*y) + j * z*z + R*R * ell
    trial = quartic + (R*R - radius_squared) * correction
    residual = sp.Poly(
        sp.diff(trial, x, 2) + sp.diff(trial, y, 2) + t * sp.diff(trial, z, 2),
        x, y, z,
    )
    solutions = sp.solve(residual.coeffs(), (h, j, ell), dict=True)
    if len(solutions) != 1:
        raise AssertionError("Anisotropic correction is not uniquely determined")
    solution = {key: sp.factor(value) for key, value in solutions[0].items()}
    potential = sp.expand(trial.subs(solution))

    denominator = 3*t*t + 24*t + 8
    require_zero(
        solution[h] + 3*(t - 1)*(4*t + 1)/denominator,
        "Derived h coefficient",
    )
    require_zero(
        solution[j] - 3*(t - 1)*(t + 9)/denominator,
        "Derived j coefficient",
    )
    require_zero(
        solution[ell] - (2*solution[h] + t*solution[j])/(2 + t),
        "Derived constant correction",
    )
    require_zero(
        sp.diff(potential, x, 2)
        + sp.diff(potential, y, 2)
        + t * sp.diff(potential, z, 2),
        "Anisotropic quartic PDE",
    )

    mixed_coefficient = sp.factor(
        sp.Poly(potential, x, y, z).coeff_monomial(x*x*y*y)
    )
    expected_mixed = 15*(t*t - 6*t - 2)/denominator
    require_zero(mixed_coefficient - expected_mixed, "Mixed quartic coefficient")

    exceptional_t = 3 + sp.sqrt(11)
    exceptional_potential = potential.subs(t, exceptional_t)
    require_zero(
        sp.diff(exceptional_potential, x, y), "Exceptional mixed Hessian"
    )
    epsilon = sp.Matrix([[1, eta, 0], [eta, 1, 0], [0, 0, exceptional_t]])
    exceptional_hessian = sp.hessian(exceptional_potential, coordinates)
    require_zero(
        sp.trace(epsilon * exceptional_hessian),
        "Entire off-diagonal family shares the same source-free potential",
    )

    # Its eigenvalues are 1-eta, 1+eta, and exceptional_t. Therefore every
    # member with abs(eta)<1 is strictly positive definite.
    lam = sp.symbols("lam", real=True)
    require_zero(
        (lam * sp.eye(3) - epsilon).det()
        - (lam - exceptional_t) * ((lam - 1)**2 - eta**2),
        "Positive-definite family characteristic polynomial",
    )

    return {
        "h": str(solution[h]),
        "j": str(solution[j]),
        "ell": str(solution[ell]),
        "x2_y2_coefficient": str(mixed_coefficient),
        "exceptional_t": str(exceptional_t),
        "exceptional_u_xy": 0,
        "family_eigenvalues": ["1-eta", "1+eta", str(exceptional_t)],
        "positive_definite_condition": "abs(eta)<1",
        "shared_data": "entire internal potential and imposed boundary voltage",
        "excluded_claim": "boundary displacement flux need not be equal",
    }


def main() -> None:
    results = {
        "sympy_version": sp.__version__,
        "method": "exact symbolic algebra; no numerical PDE simulation",
        "material_counterexample": divergence_free_material_check(),
        "quartic_isotropic_design": quartic_isotropic_rank_check(),
        "quartic_exceptional_anisotropy": quartic_exception_check(),
        "status": "all exact checks passed",
    }
    print(json.dumps(results, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
