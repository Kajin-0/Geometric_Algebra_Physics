"""Exact checks for skewon work curvature and a passive memory countermodel."""

import json
import sympy as s


def symbols_matrix(prefix):
    return s.Matrix(3, 3, lambda i, j: s.Symbol(f"{prefix}{i}{j}", real=True))


def cross(v):
    x, y, z = v
    return s.Matrix([[0, -z, y], [z, 0, -x], [-y, x, 0]])


def is_zero(matrix):
    return all(s.simplify(x) == 0 for x in matrix)


I = s.eye(3)
O = s.zeros(3)
A, B, C, D = (symbols_matrix(p) for p in "ABCD")
K = A.row_join(B).col_join(C.row_join(D))
P = O.row_join(I).col_join(I.row_join(O))
T = s.diag(1, 1, 1, -1, -1, -1)
J = (-C.T).row_join(O).col_join((D.T - A).row_join(B))
Omega = J.T - J
assert is_zero(Omega + T * (P * K - K.T * P) * T)
Ksk = (K - P * K.T * P) / 2
assert s.expand(s.trace(Omega.T * Omega) - 4 * s.trace(Ksk.T * Ksk)) == 0

ell = s.Matrix(s.symbols("ell1 ell2 ell3", real=True))
r, aa, bb, theta = s.symbols("r a b theta", real=True)
L = cross(ell)
blind = (r * I).row_join(O).col_join(L.row_join(-r * I))
assert s.simplify(s.trace(blind.T * blind) - 6*r**2 - 2*ell.dot(ell)) == 0


def cycle_work(E, Bv):
    delta_D = -L * E - r * Bv
    delta_H = -r * E
    power = E.dot(s.diff(delta_D, theta)) + delta_H.dot(s.diff(Bv, theta))
    return s.simplify(s.integrate(s.expand_trig(power), (theta, 0, 2*s.pi)))


basis = [I[:, i] for i in range(3)]
electric_loops = []
for i, j, k in [(0, 1, 2), (1, 2, 0), (2, 0, 1)]:
    E = aa*((s.cos(theta)-1)*basis[j] + s.sin(theta)*basis[k])
    work = cycle_work(E, s.zeros(3, 1))
    assert s.simplify(work - 2*s.pi*aa**2*ell[i]) == 0
    electric_loops.append(str(work))
mixed_work = cycle_work(aa*(s.cos(theta)-1)*basis[0], bb*s.sin(theta)*basis[0])
assert s.simplify(mixed_work + 2*s.pi*aa*bb*r) == 0

# General field-space loop formula.
u = s.Matrix([1, 0, 0, 0, 0, 0])
v = s.Matrix([0, 0, 0, 1, 0, 0])
zloop = aa*(s.cos(theta)-1)*u + bb*s.sin(theta)*v
integrand = (J*zloop).dot(s.diff(zloop, theta))
loop = s.integrate(s.expand_trig(integrand), (theta, 0, 2*s.pi))
assert s.simplify(loop - s.pi*aa*bb*(u.T*Omega*v)[0]) == 0

# Gyroscopic oscillator energy balance: only positive damping remains.
pos = s.Matrix(s.symbols("p1 p2 p3", real=True))
vel = s.Matrix(s.symbols("v1 v2 v3", real=True))
E = s.Matrix(s.symbols("E1 E2 E3", real=True))
gamma, w0, wg, g, w = s.symbols("gamma w0 Omega_g g omega", real=True)
C3 = cross(basis[2])
acc = g*E - gamma*vel - w0**2*pos - wg*C3*vel
internal_energy_rate = vel.dot(acc) + w0**2*pos.dot(vel)
assert s.expand(g*E.dot(vel) - internal_energy_rate - gamma*vel.dot(vel)) == 0

# Work with an independent complex z for a concise exact susceptibility check.
zz = s.Symbol("z")
M = zz*I - s.I*w*wg*C3
chi = g**2*M.inv()
chi_minus = chi.subs(wg, -wg)
difference = 2*s.I*g**2*w*wg/(zz**2-w**2*wg**2)*C3
assert is_zero(chi - chi_minus - difference)
assert is_zero((chi + chi.T)/2 - (chi_minus + chi_minus.T)/2)

# In the lossless real-frequency case, susceptibility is Hermitian away from poles.
zreal = s.Symbol("zreal", real=True)
chi_lossless = chi.subs(zz, zreal)
assert is_zero(chi_lossless - s.conjugate(chi_lossless.T))

# The two biases differ by a bottom-left transpose-skew block.
deltaK = O.row_join(O).col_join((-difference).row_join(O))
assert is_zero(P*deltaK + deltaK.T*P)
spatial_E = s.Matrix([[1, 2, 3], [2, 4, 5], [3, 5, 6]])
assert s.simplify(s.trace((-difference)*spatial_E)) == 0
assert is_zero(deltaK[:3, :])

print(json.dumps({
    "work_curvature_congruence": True,
    "curvature_frobenius_norm_factor": 2,
    "blind_parameter_norm_squared": "6*r**2 + 2*|ell|**2",
    "electric_loop_work": electric_loops,
    "mixed_loop_work": str(mixed_work),
    "general_field_area_formula": True,
    "gyroscopic_energy_balance": True,
    "opposite_bias_susceptibility_difference": str(difference),
    "lossless_susceptibility_hermitian": True,
    "opposite_bias_constitutive_difference_spatially_invisible": True,
    "method": "exact symbolic algebra; no apparatus or global control claim",
    "sympy_version": s.__version__,
}, indent=2))
