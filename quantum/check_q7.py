"""Exact checks for chapter 6: joint states, reductions, and entanglement.

Run: python quantum/check_q7.py
Dependency: SymPy. No random sampling or floating-point tolerances.

The representation is C^2 tensor C^2, with commuting local Pauli copies and
one common complex scalar. It is not a six-vector Cl(6,0) representation.
General Fano coefficients are arbitrary real symbols; positivity of physical
states and unit measurement axes are assumptions supplied in the text.

For general pure kets, polynomial identities are checked before normalization.
N is the squared norm; the normalized state requires N > 0. The coefficient
matrix has row index A and column index B, so its B reduction is C^T C*.
The separable fidelity bound uses the written Cauchy-Schwarz and convexity
argument, not a claim that symbolic formulas alone prove an inequality.
"""

from collections import Counter
from time import perf_counter
import sympy as sp


started = perf_counter()
counts = Counter()


def exact_zero(expression):
    """Expand exact exponentials before applying the scalar simplifier."""
    return sp.simplify(sp.expand(sp.sympify(expression).rewrite(sp.exp)))


def check(group, label, actual, expected):
    """Count one mathematical statement, not its individual scalar entries."""
    difference = actual - expected
    entries = list(difference) if isinstance(difference, sp.MatrixBase) else [difference]
    residuals = [exact_zero(entry) for entry in entries]
    if any(residual != 0 for residual in residuals):
        raise AssertionError(f"{group}: {label}: {residuals}")
    counts[group] += 1


i = sp.I
one2, one4 = sp.eye(2), sp.eye(4)
X = sp.Matrix([[0, 1], [1, 0]])
Y = sp.Matrix([[0, -i], [i, 0]])
Z = sp.diag(1, -1)
sigma = (X, Y, Z)
A = tuple(sp.kronecker_product(op, one2) for op in sigma)
B = tuple(sp.kronecker_product(one2, op) for op in sigma)
local_basis = (one2, X, Y, Z)
joint_basis = tuple(sp.kronecker_product(p, q) for p in local_basis for q in local_basis)
hbar = sp.symbols("hbar", positive=True, real=True)
kappa = sp.symbols("kappa", positive=True, real=True)
theta, phi = sp.symbols("theta phi", real=True)


def pauli(vector):
    return sum((vector[k] * sigma[k] for k in range(3)), sp.zeros(2))


def expect(state, operator):
    return sp.expand(sp.trace(state * operator))


def trace_b(state):
    """Trace out B in basis |00>, |01>, |10>, |11>."""
    return sp.Matrix(2, 2, lambda a, c: sum(state[2*a+b, 2*c+b] for b in range(2)))


def trace_a(state):
    """Trace out A in basis |00>, |01>, |10>, |11>."""
    return sp.Matrix(2, 2, lambda b, d: sum(state[2*a+b, 2*a+d] for a in range(2)))


def moments(state):
    return sp.Matrix(
        [expect(state, op) for op in A] + [expect(state, op) for op in B]
        + [expect(state, A[k]*B[l]) for k in range(3) for l in range(3)]
    )


def fano(first, second, tensor):
    return (
        one4
        + sum((first[k]*A[k] for k in range(3)), sp.zeros(4))
        + sum((second[k]*B[k] for k in range(3)), sp.zeros(4))
        + sum((tensor[k, l]*A[k]*B[l] for k in range(3) for l in range(3)), sp.zeros(4))
    ) / 4


check("composite algebra", "local squares and commuting subsystem copies",
      sp.Matrix.hstack(
          *(A[k]*A[k] for k in range(3)), *(B[k]*B[k] for k in range(3)),
          *(A[k]*B[l]-B[l]*A[k] for k in range(3) for l in range(3))),
      sp.Matrix.hstack(*(one4 for _ in range(6)), sp.zeros(4, 36)))
check("composite algebra", "both pseudoscalars share the same complex scalar",
      sp.Matrix.hstack(A[0]*A[1]*A[2], B[0]*B[1]*B[2]),
      sp.Matrix.hstack(i*one4, i*one4))
check("composite algebra", "trace orthogonality of the complete joint Pauli basis",
      sp.Matrix(16, 16, lambda k, l: sp.trace(joint_basis[k]*joint_basis[l])),
      4*sp.eye(16))

r = sp.Matrix(sp.symbols("r_x r_y r_z", real=True))
s = sp.Matrix(sp.symbols("s_x s_y s_z", real=True))
T = sp.Matrix(3, 3, sp.symbols("T_xx T_xy T_xz T_yx T_yy T_yz T_zx T_zy T_zz", real=True))
rho = fano(r, s, T)
rho_a, rho_b = (one2+pauli(r))/2, (one2+pauli(s))/2

check("joint state and reductions", "Hermiticity and unit trace",
      sp.Matrix(list(rho-rho.conjugate().T)+[sp.trace(rho)]),
      sp.Matrix([0]*16+[1]))
check("joint state and reductions", "partial traces retain the local coefficients and factor",
      sp.Matrix.hstack(trace_b(rho), trace_a(rho)),
      sp.Matrix.hstack(rho_a, rho_b))
check("joint state and reductions", "all fifteen coefficients are observable moments",
      moments(rho), sp.Matrix(list(r)+list(s)+list(T)))
check("joint state and reductions", "global purity separates local vectors and correlations",
      sp.trace(rho**2),
      (1+r.dot(r)+s.dot(s)+sum(entry**2 for entry in T))/4)
product_substitution = {T[k, l]: r[k]*s[l] for k in range(3) for l in range(3)}
check("joint state and reductions", "zero connected tensor gives a product density",
      rho.subs(product_substitution), sp.kronecker_product(rho_a, rho_b))
axis_a = sp.Matrix(sp.symbols("a_x a_y a_z", real=True))
axis_b = sp.Matrix(sp.symbols("b_x b_y b_z", real=True))
alpha, beta = sp.symbols("alpha beta", real=True)
# These effects are projectors for unit axes and alpha,beta in {+1,-1}.
effect_a, effect_b = (one2+alpha*pauli(axis_a))/2, (one2+beta*pauli(axis_b))/2
check("joint state and reductions", "joint outcome probability formula",
      expect(rho, sp.kronecker_product(effect_a, effect_b)),
      (1+alpha*axis_a.dot(r)+beta*axis_b.dot(s)+alpha*beta*(axis_a.T*T*axis_b)[0])/4)

# One continuous local rotation checks the tensor-index convention on an
# otherwise arbitrary Fano state. The two-sided law has a written proof.
U_a_z = sp.cos(phi/2)*one4-i*sp.sin(phi/2)*A[2]
O_z = sp.Matrix([[sp.cos(phi), -sp.sin(phi), 0],
                 [sp.sin(phi), sp.cos(phi), 0], [0, 0, 1]])
check("local rotations", "a local rotor rotates its vector and its tensor index",
      moments(U_a_z*rho*U_a_z.conjugate().T),
      sp.Matrix(list(O_z*r)+list(s)+list(O_z*T)))

# Keep the four general pure-state amplitudes complex. Polynomial identities
# before normalization avoid assuming a square root or dividing by N=0.
c00, c01, c10, c11 = sp.symbols("c00 c01 c10 c11", complex=True)
ket_general = sp.Matrix([c00, c01, c10, c11])
coefficient = sp.Matrix([[c00, c01], [c10, c11]])
pure_unnormalized = ket_general*ket_general.conjugate().T
norm_squared = sum(value*sp.conjugate(value) for value in ket_general)
pure_a, pure_b = trace_b(pure_unnormalized), trace_a(pure_unnormalized)
determinant_amplitude = c00*c11-c01*c10
determinant_squared = determinant_amplitude*sp.conjugate(determinant_amplitude)
check("general pure states", "row-A column-B convention gives both reductions",
      sp.Matrix.hstack(pure_a, pure_b),
      sp.Matrix.hstack(coefficient*coefficient.conjugate().T,
                       coefficient.T*coefficient.conjugate()))
check("general pure states", "unnormalized rank-one density is idempotent up to N",
      pure_unnormalized**2, norm_squared*pure_unnormalized)
check("general pure states", "both local determinants equal the squared amplitude determinant",
      sp.Matrix([pure_a.det(), pure_b.det()]),
      sp.Matrix([determinant_squared, determinant_squared]))
eigenvalue = sp.symbols("lambda_eig", real=True)
check("general pure states", "both reductions have the same characteristic polynomial",
      sp.Matrix([(eigenvalue*one2-pure_a).det(), (eigenvalue*one2-pure_b).det()]),
      sp.Matrix([eigenvalue**2-norm_squared*eigenvalue+determinant_squared]*2))
pure_moments_a = sp.Matrix([expect(pure_a, op) for op in sigma])
pure_moments_b = sp.Matrix([expect(pure_b, op) for op in sigma])
check("general pure states", "purity and local Bloch lengths give the pure concurrence identity",
      sp.Matrix([sp.trace(pure_a**2), sp.trace(pure_b**2),
                 pure_moments_a.dot(pure_moments_a), pure_moments_b.dot(pure_moments_b)]),
      sp.Matrix([norm_squared**2-2*determinant_squared]*2
                + [norm_squared**2-4*determinant_squared]*2))

# Exact entangling anchor. The product generator is a composite observable;
# it is not an ordinary bivector from six anticommuting spatial vectors.
ket00, ket11 = sp.Matrix([1, 0, 0, 0]), sp.Matrix([0, 0, 0, 1])
phi_plus, phi_minus = (ket00+ket11)/sp.sqrt(2), (ket00-ket11)/sp.sqrt(2)
joint_generator = A[0]*B[1]
U_anchor = sp.cos(theta/2)*one4-i*sp.sin(theta/2)*joint_generator
H_anchor = hbar*kappa*joint_generator/2
ket_anchor = U_anchor*ket00
rho_anchor = ket_anchor*ket_anchor.conjugate().T
r_anchor = sp.Matrix([0, 0, sp.cos(theta)])
s_anchor = r_anchor
T_anchor = sp.diag(sp.sin(theta), -sp.sin(theta), 1)
Gamma_anchor = sp.diag(sp.sin(theta), -sp.sin(theta), sp.sin(theta)**2)
purity_anchor = (1+sp.cos(theta)**2)/2

check("entangling anchor", "Hermitian involution and its unitary exponential",
      sp.Matrix.hstack(joint_generator.conjugate().T, joint_generator**2,
                       U_anchor.conjugate().T*U_anchor),
      sp.Matrix.hstack(joint_generator, one4, one4))
check("entangling anchor", "signed interaction creates the real Schmidt superposition",
      ket_anchor, sp.cos(theta/2)*ket00+sp.sin(theta/2)*ket11)
check("entangling anchor", "propagator solves Schrodinger evolution with theta=kappa*t",
      i*hbar*kappa*U_anchor.diff(theta), H_anchor*U_anchor)
check("entangling anchor", "local vectors and all nine correlations",
      moments(rho_anchor), sp.Matrix(list(r_anchor)+list(s_anchor)+list(T_anchor)))
check("entangling anchor", "global purity, local purities, and squared concurrence",
      sp.Matrix([sp.trace(rho_anchor**2), sp.trace(trace_b(rho_anchor)**2),
                 sp.trace(trace_a(rho_anchor)**2), 4*trace_b(rho_anchor).det()]),
      sp.Matrix([1, purity_anchor, purity_anchor, sp.sin(theta)**2]))
check("entangling anchor", "connected tensor and total purity accounting",
      sp.Matrix(list(T_anchor-r_anchor*s_anchor.T)
                + [r_anchor.dot(r_anchor)+s_anchor.dot(s_anchor)
                   + sum(entry**2 for entry in T_anchor)]),
      sp.Matrix(list(Gamma_anchor)+[3]))
check("entangling anchor", "product endpoints and the intervening Bell state",
      sp.Matrix.hstack(ket_anchor.subs(theta, 0), ket_anchor.subs(theta, sp.pi/2),
                       ket_anchor.subs(theta, sp.pi)),
      sp.Matrix.hstack(ket00, phi_plus, ket11))
check("entangling anchor", "global energy spread remains fixed",
      sp.Matrix([expect(rho_anchor, H_anchor),
                 expect(rho_anchor, H_anchor**2)-expect(rho_anchor, H_anchor)**2]),
      sp.Matrix([0, hbar**2*kappa**2/4]))
check("entangling anchor", "local purity loss starts quadratically",
      sp.Matrix([kappa*purity_anchor.diff(theta),
                 (kappa*purity_anchor.diff(theta)).subs(theta, 0),
                 (kappa**2*purity_anchor.diff(theta, 2)).subs(theta, 0)]),
      sp.Matrix([-kappa*sp.sin(theta)*sp.cos(theta), 0, -kappa**2]))

# Every real local field and interaction coefficient is retained in the
# reduced Hamiltonian equations. Scalar energy shifts drop out.
Omega_a = sp.Matrix(sp.symbols("Omega_Ax Omega_Ay Omega_Az", real=True))
Omega_b = sp.Matrix(sp.symbols("Omega_Bx Omega_By Omega_Bz", real=True))
coupling = sp.Matrix(3, 3, sp.symbols("G_xx G_xy G_xz G_yx G_yy G_yz G_zx G_zy G_zz", real=True))
h0 = sp.symbols("h_0", real=True)
H_general = h0*one4+hbar*(
    sum((Omega_a[k]*A[k]+Omega_b[k]*B[k] for k in range(3)), sp.zeros(4))
    + sum((coupling[k, l]*A[k]*B[l] for k in range(3) for l in range(3)), sp.zeros(4))
)/2
rho_dot = -i*(H_general*rho-rho*H_general)/hbar
r_dot = sp.Matrix([expect(rho_dot, op) for op in A])
s_dot = sp.Matrix([expect(rho_dot, op) for op in B])
interaction_a = sum((coupling[:, j].cross(T[:, j]) for j in range(3)), sp.zeros(3, 1))
interaction_b = sum((coupling[k, :].T.cross(T[k, :].T) for k in range(3)), sp.zeros(3, 1))
check("correlations and reduced dynamics", "local equations use columns for A and rows for B",
      sp.Matrix.vstack(r_dot, s_dot),
      sp.Matrix.vstack(Omega_a.cross(r)+interaction_a, Omega_b.cross(s)+interaction_b))
Gamma = sp.Matrix(3, 3, sp.symbols("Gamma_xx Gamma_xy Gamma_xz Gamma_yx Gamma_yy Gamma_yz Gamma_zx Gamma_zy Gamma_zz", real=True))
connected_substitution = {T[k, l]: r[k]*s[l]+Gamma[k, l] for k in range(3) for l in range(3)}
connected_torque = sum((coupling[:, j].cross(Gamma[:, j]) for j in range(3)), sp.zeros(3, 1))
check("correlations and reduced dynamics", "mean precession separates from the connected torque",
      r_dot.subs(connected_substitution),
      (Omega_a+coupling*s).cross(r)+connected_torque)
rho_a_dot = trace_b(rho_dot)
local_purity_rate = sp.trace(rho_a_dot*rho_a+rho_a*rho_a_dot)
check("correlations and reduced dynamics", "connected torque supplies the local purity rate",
      sp.Matrix([local_purity_rate, local_purity_rate.subs(connected_substitution)]),
      sp.Matrix([r.dot(r_dot), r.dot(connected_torque)]))
anchor_coupling = sp.zeros(3)
anchor_coupling[0, 1] = kappa
anchor_torque = sum((anchor_coupling[:, j].cross(Gamma_anchor[:, j])
                     for j in range(3)), sp.zeros(3, 1))
check("correlations and reduced dynamics", "anchor correlation torque reproduces the reduced motion",
      sp.Matrix(list(anchor_torque)+[r_anchor.dot(anchor_torque)]),
      sp.Matrix([0, 0, -kappa*sp.sin(theta), -kappa*sp.sin(theta)*sp.cos(theta)]))

# An initially separable correlated state can have a nonzero local purity
# rate. Compute that rate directly from the joint Hamiltonian commutator.
ket_plus = sp.Matrix([1, 1])/sp.sqrt(2)
ket_plus_plus = sp.kronecker_product(ket_plus, ket_plus)
rho_star = (ket00*ket00.T+ket_plus_plus*ket_plus_plus.conjugate().T)/2
star_moments = moments(rho_star)
r_star, s_star = star_moments[:3, 0], star_moments[3:6, 0]
T_star = sp.Matrix(3, 3, list(star_moments[6:15, 0]))
Gamma_star = T_star-r_star*s_star.T
H_star = hbar*kappa*A[1]*B[0]/2
rho_star_dot = -i*(H_star*rho_star-rho_star*H_star)/hbar
rho_star_a, rho_star_a_dot = trace_b(rho_star), trace_b(rho_star_dot)
check("correlations and reduced dynamics", "separable correlations can change local purity",
      sp.Matrix(list(star_moments)+list(Gamma_star)+[sp.trace(rho_star_a**2)]
                + [expect(rho_star_dot, op) for op in A]
                + [sp.trace(rho_star_a_dot*rho_star_a+rho_star_a*rho_star_a_dot)]),
      sp.Matrix([sp.Rational(1, 2), 0, sp.Rational(1, 2)]*2
                + list(sp.diag(sp.Rational(1, 2), 0, sp.Rational(1, 2)))
                + list(sp.Matrix([[1, 0, -1], [0, 0, 0], [-1, 0, 1]])/4)
                + [sp.Rational(3, 4), 0, 0, -kappa/2, -kappa/4]))

# Identical local reductions can belong to different global states. A fixed
# Bell-fidelity witness is sufficient but is not a complete classification.
rho_bell = phi_plus*phi_plus.conjugate().T
rho_classical = (ket00*ket00.T+ket11*ket11.T)/2
rho_independent = one4/4
rho_bell_minus = phi_minus*phi_minus.conjugate().T
contrast_states = (rho_bell, rho_classical, rho_independent)
check("correlations and entanglement witness", "three distinct states share both local reductions",
      sp.Matrix.hstack(*(reduction(state) for state in contrast_states
                         for reduction in (trace_b, trace_a))),
      sp.Matrix.hstack(*(one2/2 for _ in range(6))))
check("correlations and entanglement witness", "their correlations and global purities differ",
      sp.Matrix([expect(state, A[k]*B[l]) for state in contrast_states
                 for k in range(3) for l in range(3)]
                + [sp.trace(state**2) for state in contrast_states]),
      sp.Matrix(list(sp.diag(1, -1, 1))+list(sp.diag(0, 0, 1))
                + [0]*9+[1, sp.Rational(1, 2), sp.Rational(1, 4)]))
check("correlations and entanglement witness", "Bell projector expansion",
      rho_bell, (one4+A[0]*B[0]-A[1]*B[1]+A[2]*B[2])/4)
check("correlations and entanglement witness", "general and product-state fidelity formulas",
      sp.Matrix([expect(rho, rho_bell), expect(sp.kronecker_product(rho_a, rho_b), rho_bell)]),
      sp.Matrix([(1+T[0, 0]-T[1, 1]+T[2, 2])/4,
                 (1+r[0]*s[0]-r[1]*s[1]+r[2]*s[2])/4]))
check("correlations and entanglement witness", "detection of anchor and a missed entangled state",
      sp.Matrix([expect(rho_anchor, rho_bell), expect(rho_bell_minus, rho_bell)]
                + [expect(state, rho_bell) for state in contrast_states]),
      sp.Matrix([(1+sp.sin(theta))/2, 0, 1, sp.Rational(1, 2), sp.Rational(1, 4)]))

# For a physical projective outcome, |b|=1 and beta=+/-1. Partial-trace
# cyclicity and projector idempotence turn the sandwich into this one-sided
# expression. Its polynomial formula is valid without those restrictions.
conditional_general = trace_b(rho*sp.kronecker_product(one2, effect_b))
check("local measurements and no signalling", "general unnormalized conditional Bloch map",
      conditional_general,
      ((1+beta*s.dot(axis_b))*one2+pauli(r+beta*T*axis_b))/4)
check("local measurements and no signalling", "outcome probability and averaged marginal",
      sp.Matrix(list(conditional_general.subs(beta, 1)+conditional_general.subs(beta, -1))
                + [sp.trace(conditional_general)]),
      sp.Matrix(list(rho_a)+[(1+beta*s.dot(axis_b))/2]))

# An arbitrary complex local Kraus operator checks the cyclicity identity.
# Summing over Kraus operators and imposing completeness yields the general
# written trace-preserving no-signalling proof.
m00, m01, m10, m11 = sp.symbols("m00 m01 m10 m11", complex=True)
M = sp.Matrix([[m00, m01], [m10, m11]])
M_joint = sp.kronecker_product(one2, M)
check("local measurements and no signalling", "partial-trace cyclicity for a local Kraus operator",
      trace_b(M_joint*rho*M_joint.conjugate().T),
      trace_b(rho*sp.kronecker_product(one2, M.conjugate().T*M)))
for axis_name, axis in (("Z", Z), ("X", X)):
    projectors = tuple((one2+sign*axis)/2 for sign in (1, -1))
    joint_projectors = tuple(sp.kronecker_product(one2, projector) for projector in projectors)
    nonselective = sum((projector*rho*projector for projector in joint_projectors), sp.zeros(4))
    check("local measurements and no signalling",
          f"unrecorded Bob {axis_name} measurement preserves arbitrary Alice marginal",
          trace_b(nonselective), rho_a)
    conditional = tuple(trace_b(projector*rho_bell*projector) for projector in joint_projectors)
    check("local measurements and no signalling",
          f"recorded Bob {axis_name} outcomes select matching Alice rays with probability one half",
          sp.Matrix.hstack(*conditional),
          sp.Matrix.hstack(*(projector/2 for projector in projectors)))

elapsed = perf_counter()-started
print(f"PASS: {sum(counts.values())} exact identities/reduction checks; SymPy {sp.__version__}")
for group, count in counts.items():
    print(f"  {group}: {count}")
print(f"Runtime: {elapsed:.3f} s")
print("Scope: general two-qubit Fano identities, complex pure-state reductions, exact entangling evolution, correlation-dependent local dynamics, witness formulas, and conditional/nonselective local measurements.")
print("Not checked: the separable fidelity inequality beyond its algebraic ingredients, complete mixed-state entanglement classification, a physical implementation of the coupling, experimental values, or teaching efficacy.")
