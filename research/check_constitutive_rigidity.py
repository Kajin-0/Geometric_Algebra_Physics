"""Exact finite-polarization constitutive checks. Requires SymPy.

Run: python research/check_constitutive_rigidity.py

No numerical fitting: constructs an integer 48-by-36 matrix and verifies its
kernel, characteristic polynomial, and the independent gradient constraint.
See constitutive-rigidity.md for the physical scope and the explicit basis.
"""

import sympy as sp


def cross_matrix(n):
    return sp.Matrix(
        [[0, -n[2], n[1]], [n[2], 0, -n[0]], [-n[1], n[0], 0]]
    )


def wedge_matrix(k):
    """Coefficients of k wedge f, up to a fixed signed permutation."""
    n = k[1:4, :]
    result = sp.zeros(4, 6)
    result[0, 3:6] = n.T
    result[1:4, 0:3] = -cross_matrix(n)
    result[1:4, 3:6] = k[0] * sp.eye(3)
    return result


I3, I6 = sp.eye(3), sp.eye(6)
J = sp.zeros(6, 6)
J[0:3, 3:6] = I3
J[3:6, 0:3] = -I3
assert J * J == -I6
assert J.T * J == I6
assert sp.trace(J) == 0

rows = []
probe_count = 0
for axis in range(3):
    for direction in (1, -1):
        n = direction * I3[:, axis]
        k = sp.Matrix([1]).col_join(n)
        W = wedge_matrix(k)
        for polarization in range(3):
            e = I3[:, polarization]
            if n.dot(e):
                continue
            f = e.col_join(cross_matrix(n) * e)
            assert W * f == sp.zeros(4, 1)
            assert W * J * f == sp.zeros(4, 1)
            for output in range(4):
                rows.append(
                    sp.Matrix(
                        1, 36,
                        lambda _, q: W[output, q // 6] * f[q % 6]
                    )
                )
            probe_count += 1

C = sp.Matrix.vstack(*rows)
flatten = lambda M: sp.Matrix(list(M))  # SymPy iterates matrix entries row first.
assert probe_count == 12
assert C.shape == (48, 36)
assert C * flatten(I6) == sp.zeros(48, 1)
assert C * flatten(J) == sp.zeros(48, 1)
rank = C.rank()
assert rank == 34

G = C.T * C
lam = sp.Symbol("lambda")
expected_polynomial = sp.Poly(
    lam**2 * (lam - 2)**4 * (lam - 6)**4 * (lam - 8)**2
    * (lam**2 - 8*lam + 8)**12,
    lam,
)
assert G.charpoly(lam).as_poly() == expected_polynomial

expected_spectrum = {
    sp.Integer(0): 2,
    4 - 2 * sp.sqrt(2): 12,
    sp.Integer(2): 4,
    sp.Integer(6): 4,
    4 + 2 * sp.sqrt(2): 12,
    sp.Integer(8): 2,
}
assert G.eigenvals() == expected_spectrum

# Constant backgrounds impose da wedge F + db wedge (*F) = 0.
# Unknowns are the four coefficients of da and then the four of db.
I4 = sp.eye(4)
gradient_rows = []
for field_index in range(6):
    f = I6[:, field_index]
    block = sp.Matrix.hstack(
        *(wedge_matrix(I4[:, mu]) * f for mu in range(4)),
        *(wedge_matrix(I4[:, mu]) * J * f for mu in range(4)),
    )
    gradient_rows.extend(block.tolist())
gradient_matrix = sp.Matrix(gradient_rows)
assert gradient_matrix.shape == (24, 8)
assert gradient_matrix.rank() == 8

print(f"Polarized null probes: {probe_count}")
print(f"Constitutive constraint matrix: {C.rows} x {C.cols}")
print(f"Exact rank: {rank}; kernel dimension: {C.cols-rank}")
print("Exact kernel: span{Id, Hodge star}")
print("Exact squared singular values and multiplicities:")
for value, multiplicity in sorted(expected_spectrum.items(), key=lambda pair: float(pair[0])):
    print(f"  {value}: {multiplicity}")
print("Characteristic polynomial: exact match")
print(f"Sharp lower bound: {4-2*sp.sqrt(2)}")
print(f"Sharp upper bound: 8")
print(f"Constant-background gradient matrix rank: {gradient_matrix.rank()} / 8")
print("All exact checks passed.")
