"""Exact controlled electrostatic tomography checks. Requires SymPy.

Run: python research/check_controlled_electrostatics.py
All algebraic certificates use exact arithmetic. No fitted ranks or random
conditioning tests are used. See controlled-electrostatic-tomography.md.
"""

import sympy as sp


def inner(A, B):
    return sp.trace(A.T * B)


def matrix_simplify(A):
    return A.applyfunc(sp.simplify)


I3 = sp.eye(3)
x, y, z, R = sp.symbols("x y z R", real=True)
position = sp.Matrix([x, y, z])
e11, e22, e33, e12, e13, e23 = sp.symbols("e11 e22 e33 e12 e13 e23", real=True)
q11, q22, q33, q12, q13, q23 = sp.symbols("q11 q22 q33 q12 q13 q23", real=True)
epsilon = sp.Matrix([[e11, e12, e13], [e12, e22, e23], [e13, e23, e33]])
Q = sp.Matrix([[q11, q12, q13], [q12, q22, q23], [q13, q23, q33]])
rho = sp.Symbol("rho", real=True)
t = sp.trace(epsilon)
c = (inner(epsilon, Q) + rho) / t
boundary_polynomial = (position.T * Q * position)[0] / 2
phi = boundary_polynomial + c * (R**2 - position.dot(position)) / 2
H = sp.hessian(phi, (x, y, z))
electric = -sp.Matrix([sp.diff(phi, coord) for coord in position])
assert matrix_simplify(H - (Q - c * I3)) == sp.zeros(3)
assert sp.simplify(inner(epsilon, H) + rho) == 0
assert electric.subs({x: 0, y: 0, z: 0}) == sp.zeros(3, 1)
assert sp.simplify(phi - boundary_polynomial - c * (R**2 - position.dot(position)) / 2) == 0
print("Exact forward solution: boundary correction, Poisson sign, and automatic center node verified")

# The homogeneous forward shape reduces each preparation to one scalar
# potential reading at the center, or one field-component reading off-center.
# Potential is measured against the specified Dirichlet voltage reference.
h = sp.Symbol("h", real=True, nonzero=True)
dphi, dfield = sp.symbols("dphi dfield", real=True)
center_potential = phi.subs({x: 0, y: 0, z: 0})
offcenter_component = electric[0].subs({x: h, y: 0, z: 0})
assert sp.simplify(2 * center_potential / R**2 - c) == 0
assert sp.simplify(Q[0, 0] + offcenter_component / h - c) == 0
assert sp.simplify(2 * (center_potential + dphi) / R**2 - c - 2 * dphi / R**2) == 0
assert sp.simplify(Q[0, 0] + (offcenter_component + dfield) / h - c - dfield / h) == 0
print("One-scalar potential/field readouts and exact error transfers: verified")

# Frobenius-orthonormal basis of symmetric trace-free matrices.
basis = [sp.diag(1, -1, 0) / sp.sqrt(2), sp.diag(1, 1, -2) / sp.sqrt(6)]
for i, j in ((0, 1), (0, 2), (1, 2)):
    element = sp.zeros(3)
    element[i, j] = element[j, i] = 1 / sp.sqrt(2)
    basis.append(element)
assert all(B == B.T and sp.trace(B) == 0 for B in basis)
assert sp.Matrix(5, 5, lambda i, j: inner(basis[i], basis[j])) == sp.eye(5)

# Helmert frame: columns orthonormal and perpendicular to the constant vector.
T = sp.zeros(6, 5)
for j in range(1, 6):
    scale = sp.sqrt(j * (j + 1))
    for i in range(j):
        T[i, j - 1] = 1 / scale
    T[j, j - 1] = -j / scale
V = sp.sqrt(6) * T
ones = sp.ones(6, 1)
assert matrix_simplify(V.T * V) == 6 * sp.eye(5)
assert matrix_simplify(V * V.T) == 6 * sp.eye(6) - ones * ones.T
assert matrix_simplify(V.T * ones) == sp.zeros(5, 1)
D = ones.row_join(V)
assert matrix_simplify(D.T * D) == 6 * sp.eye(6)
assert matrix_simplify(D * D.T) == 6 * sp.eye(6)
controls = [sum((V[s, a] * basis[a] for a in range(5)), sp.zeros(3)) for s in range(6)]
assert matrix_simplify(sum(controls, sp.zeros(3))) == sp.zeros(3)
assert sp.Matrix(6, 6, lambda s, r: sp.simplify(inner(controls[s], controls[r]))) == 6 * sp.eye(6) - ones * ones.T
print("Six fixed simplex controls: exact normalized Gram 6 Id; normalized condition number 1")

# Symbolic actual Hessian design and its physical inverse differential.
beta, q = sp.symbols("beta q", positive=True)
zz = sp.Matrix(sp.symbols("z1:6", real=True))
ydata = ones * beta + V * zz
A = (-sp.sqrt(3) * q * ydata).row_join(q * V)
B = sp.zeros(6)
B[0, 0] = -sp.sqrt(3) * beta
B[1:, 0] = -sp.sqrt(3) * zz
B[1:, 1:] = sp.eye(5)
assert matrix_simplify(A.T * A / (6 * q**2) - B.T * B) == sp.zeros(6)
assert sp.simplify((B.T * B).det() - 3 * beta**2) == 0
inverse_differential = sp.zeros(6)
inverse_differential[0, 0] = -1 / (sp.sqrt(3) * beta)
inverse_differential[1:, 0] = -zz / beta
inverse_differential[1:, 1:] = sp.eye(5)
assert matrix_simplify(B * inverse_differential) == sp.eye(6)
print("Measured-Hessian Gram and physical inverse differential: exact identity checks passed")

# Rotate the five-dimensional z direction to its first axis; four directions
# retain unit singular value. The remaining two-dimensional Gram is exact.
r = sp.Symbol("r", nonnegative=True)
lam = sp.Symbol("lambda")
reduced_gram = sp.Matrix([[3 * beta**2 + r**2, -r], [-r, 1]])
expected = lam**2 - (1 + r**2 + 3 * beta**2) * lam + 3 * beta**2
assert sp.expand(reduced_gram.charpoly(lam).as_expr() - expected) == 0
assert sp.simplify(expected.subs(lam, 1)) == -r**2
print("Physical squared singular values: four 1s plus exact quadratic roots")

# Exact dense anisotropic example: the controls are fixed independently of it.
example = sp.Matrix([[4, 1, 1], [1, 3, 0], [1, 0, 2]])
assert all(example[:j, :j].det() > 0 for j in (1, 2, 3))
example_q = sp.Integer(2)
example_gamma = 3 * sp.sqrt(2)
example_rho = example_q * example_gamma
example_t = sp.trace(example)
cs = sp.Matrix([
    sp.simplify((inner(example, example_q * control) + example_rho) / example_t)
    for control in controls
])
theta = matrix_simplify(D.T * (cs / example_q) / 6)
P_reconstructed = I3 / 3 + sum((theta[a + 1] * basis[a] for a in range(5)), sp.zeros(3))
example_reconstructed = matrix_simplify(example_gamma * P_reconstructed / theta[0])
assert example_reconstructed == example
assert sp.simplify(theta[0] - example_gamma / example_t) == 0
print("Six-control reconstruction of a dense SPD tensor: exact recovery")

# Algebra underlying the uniform minimax condition bound.
m, M = sp.symbols("m M", positive=True)
ell = sp.symbols("ell1:4", real=True)
variance_gap = (m + M) * sum(ell) - (sum(value**2 for value in ell) + 3 * m * M)
endpoint_gap = sum((value - m) * (M - value) for value in ell)
assert sp.expand(variance_gap - endpoint_gap) == 0
gamma = sp.sqrt(3 * m * M)
for high_count in range(4):
    endpoint_trace = high_count * M + (3 - high_count) * m
    endpoint_norm_squared = high_count * M**2 + (3 - high_count) * m**2
    condition_sum = sp.sqrt(3) * (endpoint_norm_squared + gamma**2) / (gamma * endpoint_trace)
    assert sp.simplify(condition_sum - (sp.sqrt(M / m) + sp.sqrt(m / M))) == 0
    aa = sp.sqrt(3) * gamma / endpoint_trace
    TT = 3 * (endpoint_norm_squared + gamma**2) / endpoint_trace**2
    assert sp.simplify((3 * m / endpoint_trace)**2 - TT * (3 * m / endpoint_trace) + aa**2) == 0
    assert sp.simplify((3 * M / endpoint_trace)**2 - TT * (3 * M / endpoint_trace) + aa**2) == 0
print("Uniform condition bound: exact algebra; every endpoint-eigenvalue tensor attains sqrt(M/m)")

# Finite-error inverse identity, without replacing the inverse by its derivative.
dbeta = sp.Symbol("dbeta", real=True)
dz = sp.Matrix(sp.symbols("dz1:6", real=True))
P = I3 / 3 + sum((zz[a] * basis[a] for a in range(5)), sp.zeros(3))
dZ = sum((dz[a] * basis[a] for a in range(5)), sp.zeros(3))
true_tensor = gamma * P / beta
estimated_tensor = gamma * (P + dZ) / (beta + dbeta)
error_formula = (gamma / beta) * (dZ - P * dbeta / beta) / (1 + dbeta / beta)
assert matrix_simplify(estimated_tensor - true_tensor - error_formula) == sp.zeros(3)
print("Finite measurement-error identity: exact symbolic check passed")
print("All controlled electrostatic checks passed.")
