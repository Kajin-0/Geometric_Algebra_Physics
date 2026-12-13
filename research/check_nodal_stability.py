"""Exact checks for nodal stability, phasor-node rank, and axion gradients.

Run: python research/check_nodal_stability.py
Requires SymPy. All checks use exact arithmetic; no random rank tolerances.
The perturbation inequality itself is proved in the companion Markdown note.
"""

import sympy as sp


def cross_matrix(n):
    return sp.Matrix(
        [[0, -n[2], n[1]], [n[2], 0, -n[0]], [-n[1], n[0], 0]]
    )


def wedge_matrix(k):
    """k wedge F in the repository's signed three-form ordering."""
    n = k[1:4, :]
    result = sp.zeros(4, 6)
    result[0, 3:6] = n.T
    result[1:4, 0:3] = -cross_matrix(n)
    result[1:4, 3:6] = k[0] * sp.eye(3)
    return result


I4 = sp.eye(4)
I6 = sp.eye(6)
W = [wedge_matrix(I4[:, mu]) for mu in range(4)]

# Alternation maps a 24-component first jet into four closure components.
# Its exact Gram matrix proves the sqrt(3) observer-Euclidean norm.
alternation = sp.Matrix.hstack(*W)
assert alternation * alternation.T == 3 * I4
assert alternation.rank() == 4
print("Alternation operator: exact squared norm 3; closed full-jet dimension 20")

# A full fixed-frequency phasor node has zero time derivative. Build every
# admissible spatial first jet, then observe an arbitrary 6-by-6 K on it.
spatial_closure = sp.Matrix.hstack(*W[1:])
spatial_jets = spatial_closure.nullspace()
assert spatial_closure.rank() == 4
assert len(spatial_jets) == 14
spatial_observation_blocks = []
for jet_vector in spatial_jets:
    jet = jet_vector.reshape(3, 6)
    block = sp.zeros(4, 36)
    for mu in range(3):
        block += sp.kronecker_product(W[mu + 1], jet[mu, :])
    spatial_observation_blocks.append(block)
spatial_observation = sp.Matrix.vstack(*spatial_observation_blocks)
assert spatial_observation.shape == (56, 36)
assert spatial_observation.rank() == 31

kernel_basis = []
electric_scale = sp.zeros(6, 6)
electric_scale[:3, :3] = sp.eye(3)
kernel_basis.append(electric_scale)
magnetic_scale = sp.zeros(6, 6)
magnetic_scale[3:, 3:] = sp.eye(3)
kernel_basis.append(magnetic_scale)
for axis in range(3):
    skew = sp.zeros(6, 6)
    skew[3:, :3] = cross_matrix(sp.eye(3)[:, axis])
    kernel_basis.append(skew)
kernel_vectors = sp.Matrix.hstack(*(sp.Matrix(list(K)) for K in kernel_basis))
assert kernel_vectors.rank() == 5
assert spatial_observation * kernel_vectors == sp.zeros(56, 5)
print("Complete spatial nodal design: exact rank 31; exact kernel dimension 5")
print("Static kernel: [[a Id, 0], [C, d Id]], C skew symmetric")

# The obstruction shrinks for wedge-self-adjoint (skewon-free) laws. This
# wedge-pairing property must not be conflated with ordinary port reciprocity.
wedge_pairing = sp.zeros(6, 6)
wedge_pairing[:3, 3:] = sp.eye(3)
wedge_pairing[3:, :3] = sp.eye(3)
wedge_symmetry_constraints = sp.Matrix.hstack(
    *(sp.Matrix(list(wedge_pairing * K - (wedge_pairing * K).T))
      for K in kernel_basis)
)
assert wedge_symmetry_constraints.rank() == 4
assert wedge_pairing * I6 == (wedge_pairing * I6).T
print("Static kernel for wedge-self-adjoint laws: dimension 1, scalar identity")

# General axion-gradient map p -> p wedge F and its exact inverse numerator.
ex, ey, ez, bx, by, bz = sp.symbols("ex ey ez bx by bz", real=True)
e = sp.Matrix([ex, ey, ez])
b = sp.Matrix([bx, by, bz])
field = e.col_join(b)
M = sp.Matrix.hstack(*(Wmu * field for Wmu in W))
expected_M = sp.zeros(4, 4)
expected_M[0, 1:] = b.T
expected_M[1:, 0] = b
expected_M[1:, 1:] = cross_matrix(e)
assert M == expected_M

s = e.dot(b)
S = e.dot(e) + b.dot(b)
inverse_numerator = sp.zeros(4, 4)
inverse_numerator[0, 1:] = e.T
inverse_numerator[1:, 0] = e
inverse_numerator[1:, 1:] = -cross_matrix(b)
assert sp.factor(M.det()) == -s**2
assert sp.simplify(M * inverse_numerator - s * I4) == sp.zeros(4)
assert sp.simplify(inverse_numerator * M - s * I4) == sp.zeros(4)
lam = sp.Symbol("lambda")
gram_polynomial = (M.T * M).charpoly(lam).as_expr()
assert sp.expand(gram_polynomial - (lam**2 - S * lam + s**2)**2) == 0
print("Axion-gradient determinant: -(e dot b)^2")
print("Axion-gradient inverse: exact symbolic left and right checks passed")
print("Exact Gram polynomial: [lambda^2 - S lambda + (e dot b)^2]^2")

# Limits that distinguish non-nullness from the condition actually needed.
pure_electric = M.subs({ex: 1, ey: 0, ez: 0, bx: 0, by: 0, bz: 0})
balanced_parallel = M.subs({ex: 1, ey: 0, ez: 0, bx: 1, by: 0, bz: 0})
assert pure_electric.rank() == 2
assert balanced_parallel.T * balanced_parallel == I4
print("Pure electric background: rank 2; balanced parallel background: all singular values 1")

# Exact nearly-nodal counterexample: K = M0*x0*Id, F = delta*dx1 wedge dx2.
# The only nonzero contribution is (partial_0 K)*F; no field jets exist.
M0, delta = sp.symbols("M0 delta", real=True)
residual_field = delta * I6[:, 5]
counterexample_source = W[0] * (M0 * residual_field)
assert counterexample_source == sp.Matrix([0, 0, 0, M0 * delta])
print("Approximate-node counterexample: source amplitude M0*delta at zero constitutive value")
print("All exact checks passed.")
