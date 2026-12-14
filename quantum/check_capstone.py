"""Exact checks for the closing quantum capstone: a spinor on a flux ring.

Run from the repository root: python quantum/check_capstone.py
Dependency: SymPy. All checks use exact expressions, not numerical tolerances.

The assumed model is H = pi^2/(2m) tensored with the spin identity on a
periodic ring of circumference L. The laboratory spin basis is fixed.
The normalized pure family is
    Psi(x) = f_n(x) [cos(theta/2), exp(i*2*pi*w*x/L)*sin(theta/2)]^T,
where n,w are integers, w != 0, and 0 <= theta <= pi. The effective
two-qubit interpretation is restricted to the two orthogonal orbital modes
n and n+w. The separate w=0 check recomputes the reduction before taking
any conclusions that depend on that orthogonality.

The normal-residual and finite-time-leakage checks distinguish an exact
kinetic compression from an autonomous evolution on a prescribed internal
ray. An incoherent mixture tests the role of the pure-joint-state premise.
No dynamical postulate, experimental preparation, self-adjointness theorem,
global gauge classification, or adiabatic approximation is proved by this
script. Those assumptions and the operator domain belong to the text.
"""

from collections import Counter
from time import perf_counter

import sympy as sp


started = perf_counter()
counts = Counter()


def exact_zero(expression):
    """Expand exact exponentials to make phase cancellations explicit."""
    return sp.simplify(sp.expand(sp.sympify(expression).rewrite(sp.exp)))


def check(group, label, actual, expected):
    """One count is one grouped statement, not one matrix-entry comparison."""
    difference = actual - expected
    entries = list(difference) if isinstance(difference, sp.MatrixBase) else [difference]
    residuals = [exact_zero(entry) for entry in entries]
    if any(residual != 0 for residual in residuals):
        raise AssertionError(f"{group}: {label}: {residuals}")
    counts[group] += 1


def inner(first, second):
    return (first.conjugate().T * second)[0]


def ring_integral(expression):
    return sp.integrate(sp.simplify(expression), (x, 0, length))


def spin_reduction(matrix):
    """Trace the orbital factor in |0 up>, |0 down>, |1 up>, |1 down>."""
    return sp.Matrix(2, 2, lambda a, b: sum(
        matrix[2*j+a, 2*j+b] for j in range(2)))


def orbital_reduction(matrix):
    return sp.Matrix(2, 2, lambda a, b: sum(
        matrix[2*a+j, 2*b+j] for j in range(2)))


i = sp.I
x, time, theta, alpha = sp.symbols("x t theta alpha", real=True)
length, hbar, mass = sp.symbols("L hbar m", positive=True, real=True)
charge = sp.symbols("q", nonzero=True, real=True)
n, winding_gauge = sp.symbols("n ell", integer=True)
w = sp.symbols("w", integer=True, nonzero=True)
h = 2*sp.pi*hbar
energy_scale = h**2/(2*mass*length**2)
current_scale = charge*h/(mass*length**2)
k = 2*sp.pi*w/length
c = sp.cos(theta/2)
s = sp.sin(theta/2)
identity = sp.eye(2)
sigma = (
    sp.Matrix([[0, 1], [1, 0]]),
    sp.Matrix([[0, -i], [i, 0]]),
    sp.diag(1, -1),
)
reference = sp.Matrix([1, 0])


def fourier_mode(index):
    return sp.exp(i*2*sp.pi*index*x/length)/sp.sqrt(length)


def momentum(expression):
    return -i*hbar*expression.diff(x)-h*alpha*expression/length


def hamiltonian(expression):
    return momentum(momentum(expression))/(2*mass)


def spectrum(index):
    return energy_scale*(index-alpha)**2


fn = fourier_mode(n)
u = sp.Matrix([c, s*sp.exp(i*k*x)])
psi = fn*u
projector = u*u.H
complement = identity-projector
v = sp.Matrix([-s, c*sp.exp(i*k*x)])
joint = sp.Matrix([c, 0, 0, s])
joint_density = joint*joint.H

# Tie the finite two-mode description to the actual periodic wavefunctions.
check("state, reduction, and uncertainty", "distinct integer modes are orthogonal",
      ring_integral(sp.conjugate(fn)*fourier_mode(n+w)), 0)
check("state, reduction, and uncertainty", "density and global normalization",
      sp.Matrix([inner(psi, psi), ring_integral(inner(psi, psi))]),
      sp.Matrix([1/length, 1]))
check("state, reduction, and uncertainty", "both periodic endpoint conditions",
      sp.Matrix.vstack(psi.subs(x, length)-psi.subs(x, 0),
                       psi.diff(x).subs(x, length)-psi.diff(x).subs(x, 0)),
      sp.zeros(4, 1))

spatial_spin_density = sp.Matrix(2, 2, lambda a, b:
    ring_integral(psi[a]*sp.conjugate(psi[b])))
reduced_spin = spin_reduction(joint_density)
reduced_orbit = orbital_reduction(joint_density)
check("state, reduction, and uncertainty", "spatial and tensor reductions agree",
      spatial_spin_density, reduced_spin)
check("state, reduction, and uncertainty", "two reductions and pure joint projector",
      sp.Matrix(list(reduced_spin)+list(reduced_orbit)
                +list(joint_density*joint_density-joint_density)),
      sp.Matrix(list(sp.diag(c**2, s**2))+list(sp.diag(c**2, s**2))+[0]*16))

bloch_reduced = sp.Matrix([sp.trace(reduced_spin*pauli) for pauli in sigma])
purity = sp.trace(reduced_spin**2)
concurrence_squared = 4*reduced_spin.det()
check("state, reduction, and uncertainty", "Bloch vector, purity, and concurrence",
      sp.Matrix(list(bloch_reduced)+[purity, concurrence_squared, 2*c*s]),
      sp.Matrix([0, 0, sp.cos(theta), (1+sp.cos(theta)**2)/2,
                 sp.sin(theta)**2, sp.sin(theta)]))

mean_x = sp.trace(reduced_spin*sigma[0])
mean_y = sp.trace(reduced_spin*sigma[1])
delta_x = sigma[0]-mean_x*identity
delta_y = sigma[1]-mean_y*identity
variance_x = sp.trace(reduced_spin*delta_x**2)
variance_y = sp.trace(reduced_spin*delta_y**2)
covariance_xy = sp.trace(reduced_spin*(delta_x*delta_y+delta_y*delta_x))/2
commutator_xy = sp.trace(reduced_spin*(delta_x*delta_y-delta_y*delta_x))/(2*i)
uncertainty_gap = variance_x*variance_y-covariance_xy**2-commutator_xy**2
check("state, reduction, and uncertainty", "transverse uncertainty statistics",
      sp.Matrix([variance_x, variance_y, covariance_xy, commutator_xy, uncertainty_gap]),
      sp.Matrix([1, 1, 0, sp.cos(theta), sp.sin(theta)**2]))
check("state, reduction, and uncertainty", "physical spin gap and pure-family relations",
      sp.Matrix([hbar**4*uncertainty_gap/16,
                 uncertainty_gap-concurrence_squared,
                 2*(1-purity)-concurrence_squared]),
      sp.Matrix([hbar**4*sp.sin(theta)**2/16, 0, 0]))

# A periodic even-GA representative gives the actual internal spin ray.
rotor = sp.Matrix([[c, -s*sp.exp(-i*k*x)], [s*sp.exp(i*k*x), c]])
conditional_bloch = sp.Matrix([inner(u, pauli*u) for pauli in sigma])
bloch_target = sp.Matrix([sp.sin(theta)*sp.cos(k*x),
                          sp.sin(theta)*sp.sin(k*x), sp.cos(theta)])
bloch_operator = sum((bloch_target[j]*sigma[j] for j in range(3)), sp.zeros(2))
check("GA and internal geometry", "rotor normalization and reference column",
      sp.Matrix(list(rotor.H*rotor-identity)+list(rotor*reference-u)),
      sp.zeros(6, 1))
check("GA and internal geometry", "rotor image and conditional spin direction",
      rotor*sigma[2]*rotor.H, bloch_operator)
check("GA and internal geometry", "conditional direction, unit norm, and spatial average",
      sp.Matrix(list(conditional_bloch)+[inner(conditional_bloch, conditional_bloch)]
                + [ring_integral(conditional_bloch[j]/length) for j in range(3)]),
      sp.Matrix(list(bloch_target)+[1, 0, 0, sp.cos(theta)]))
check("GA and internal geometry", "periodic rotor and full right-phase spinor",
      sp.Matrix(list(rotor.subs(x, length)-rotor.subs(x, 0))
                +list(rotor*sp.diag(sp.exp(i*2*sp.pi*n*x/length),
                                    sp.exp(-i*2*sp.pi*n*x/length))*reference
                      -sp.sqrt(length)*psi)),
      sp.zeros(6, 1))

berry_connection = -i*inner(u, u.diff(x))
metric_xx = inner(u.diff(x), complement*u.diff(x))
normal_derivative = complement*u.diff(x)
geometric_energy = hbar**2*metric_xx/(2*mass)
check("GA and internal geometry", "Berry connection and perpendicular spatial derivative",
      sp.Matrix([berry_connection]+list(normal_derivative)),
      sp.Matrix([k*s**2]+list(i*k*s*c*v)))
check("GA and internal geometry", "metric and Bloch-vector derivative",
      sp.Matrix([metric_xx, inner(bloch_target.diff(x), bloch_target.diff(x))/4]),
      sp.Matrix([k**2*s**2*c**2, k**2*sp.sin(theta)**2/4]))

local_mean_x = inner(u, sigma[0]*u)
local_mean_y = inner(u, sigma[1]*u)
local_variance_x = 1-local_mean_x**2
local_variance_y = 1-local_mean_y**2
local_covariance = -local_mean_x*local_mean_y
local_commutator = inner(u, sigma[2]*u)
check("GA and internal geometry", "position-conditioned pure spin has zero full gap",
      local_variance_x*local_variance_y-local_covariance**2-local_commutator**2, 0)

# Evaluate the full kinetic model before using its geometric decomposition.
energy_n = spectrum(n)
energy_nw = spectrum(n+w)
delta_energy = sp.factor(energy_nw-energy_n)
mean_energy = c**2*energy_n+s**2*energy_nw
mean_momentum = h*(n+w*s**2-alpha)/length
momentum_variance = (c**2*(h*(n-alpha)/length)**2
                     +s**2*(h*(n+w-alpha)/length)**2-mean_momentum**2)
effective_connection = 2*sp.pi*alpha/length-berry_connection
energy_split = energy_scale*((n+w*s**2-alpha)**2+w**2*s**2*c**2)
check("energy, current, and holonomy", "full energy from H and from the kinetic form",
      sp.Matrix([length*inner(psi, hamiltonian(psi)),
                 length*inner(momentum(psi), momentum(psi))/(2*mass)]),
      sp.Matrix([mean_energy, mean_energy]))
check("energy, current, and holonomy", "parallel and metric energy split",
      mean_energy, energy_split)
check("energy, current, and holonomy", "mean momentum and its variance",
      sp.Matrix([length*inner(psi, momentum(psi)), momentum_variance]),
      sp.Matrix([mean_momentum, h**2*w**2*s**2*c**2/length**2]))
check("energy, current, and holonomy", "metric energy equals momentum-variance energy",
      sp.Matrix([geometric_energy, momentum_variance/(2*mass),
                 energy_scale*w**2*uncertainty_gap/4,
                 energy_scale*w**2*(1-purity)/2]),
      sp.ones(4, 1)*energy_scale*w**2*sp.sin(theta)**2/4)

charge_current = charge*inner(psi, momentum(psi))/mass
check("energy, current, and holonomy", "charge current and fixed-state flux derivative",
      sp.Matrix([charge_current, -charge*sp.diff(mean_energy, alpha)/h]),
      sp.ones(2, 1)*current_scale*(n+w*s**2-alpha))
check("energy, current, and holonomy", "mean-flow energy plus the geometric remainder",
      mean_energy, mass*length**2*charge_current**2/(2*charge**2)+geometric_energy)
check("energy, current, and holonomy", "horizontal Berry and effective loop phases",
      sp.Matrix([-berry_connection*length,
                 sp.exp(i*effective_connection*length)]),
      sp.Matrix([-2*sp.pi*w*s**2, sp.exp(i*2*sp.pi*(alpha-w*s**2))]))
check("energy, current, and holonomy", "one-dimensional connection is locally flat",
      effective_connection.diff(x), 0)

# The Hamiltonian compression is exact, but there is a normal component.
phi = sp.Function("phi")(x)


def effective_momentum(expression):
    return -i*hbar*expression.diff(x)-hbar*effective_connection*expression


def compressed_hamiltonian(expression):
    return effective_momentum(effective_momentum(expression))/(2*mass)+geometric_energy*expression


normal_operator = s*c*(hbar*k*momentum(phi)/mass+hbar**2*k**2*phi/(2*mass))
check("exact evolution and projection", "exact scalar Hamiltonian compression",
      inner(u, hamiltonian(phi*u)), compressed_hamiltonian(phi))
check("exact evolution and projection", "normal residual for an arbitrary scalar field",
      complement*hamiltonian(phi*u), normal_operator*v)
check("exact evolution and projection", "normal residual for the selected Fourier mode",
      complement*hamiltonian(psi), delta_energy*s*c*fn*v)

energy_variance = c**2*energy_n**2+s**2*energy_nw**2-mean_energy**2
normal_mode = complement*hamiltonian(psi)
check("exact evolution and projection", "energy variance equals squared normal residual",
      sp.Matrix([energy_variance, length*inner(normal_mode, normal_mode)]),
      sp.ones(2, 1)*delta_energy**2*s**2*c**2)

psi_time = sp.diag(sp.exp(-i*energy_n*time/hbar),
                   sp.exp(-i*energy_nw*time/hbar))*psi
joint_time = sp.Matrix([c*sp.exp(-i*energy_n*time/hbar), 0, 0,
                        s*sp.exp(-i*energy_nw*time/hbar)])
check("exact evolution and projection", "full time-dependent Schrodinger equation",
      i*hbar*psi_time.diff(time)-hamiltonian(psi_time), sp.zeros(2, 1))
check("exact evolution and projection", "local orbital unitary and unchanged spin reduction",
      sp.Matrix.vstack(
          sp.kronecker_product(sp.diag(sp.exp(-i*energy_n*time/hbar),
                                       sp.exp(-i*energy_nw*time/hbar)), identity)*joint-joint_time,
          sp.Matrix(list(spin_reduction(joint_time*joint_time.H)-reduced_spin))),
      sp.zeros(8, 1))

conditional_time = sp.Matrix([c, s*sp.exp(i*(k*x-delta_energy*time/hbar))])
check("exact evolution and projection", "conditional spin direction rotates with the signed relative phase",
      sp.Matrix([inner(conditional_time, pauli*conditional_time) for pauli in sigma]),
      sp.Matrix([sp.sin(theta)*sp.cos(k*x-delta_energy*time/hbar),
                 sp.sin(theta)*sp.sin(k*x-delta_energy*time/hbar), sp.cos(theta)]))
normal_evolved = complement*psi_time
leakage = length*inner(normal_evolved, normal_evolved)
check("exact evolution and projection", "exact finite-time leakage from the fixed ray family",
      leakage, sp.sin(theta)**2*sp.sin(delta_energy*time/(2*hbar))**2)

time_metric = (inner(joint_time.diff(time), joint_time.diff(time))
               -inner(joint_time, joint_time.diff(time))
               *sp.conjugate(inner(joint_time, joint_time.diff(time))))
check("exact evolution and projection", "temporal projective metric and energy variance",
      time_metric, energy_variance/hbar**2)

# Flux gauges and internal rephasing must preserve the physical data.
remove_potential = sp.exp(-i*2*sp.pi*alpha*x/length)
cut_state = remove_potential*psi
twist = sp.exp(-i*2*sp.pi*alpha)
check("gauge and boundary conditions", "both twisted endpoint conditions",
      sp.Matrix.vstack(cut_state.subs(x, length)-twist*cut_state.subs(x, 0),
                       cut_state.diff(x).subs(x, length)-twist*cut_state.diff(x).subs(x, 0)),
      sp.zeros(4, 1))
check("gauge and boundary conditions", "free differential expression on the transformed domain",
      -hbar**2*cut_state.diff(x, 2)/(2*mass), remove_potential*hamiltonian(psi))
beta = 2*sp.pi*winding_gauge*x/length
rephased_u = sp.exp(i*beta)*u
rephased_coefficient = sp.exp(-i*beta)*fn
rephased_berry = -i*inner(rephased_u, rephased_u.diff(x))
check("gauge and boundary conditions", "internal basis and coefficient rephase inversely",
      sp.Matrix(list(rephased_coefficient*rephased_u-psi)
                + [rephased_berry-berry_connection]),
      sp.Matrix([0, 0, beta.diff(x)]))
check("gauge and boundary conditions", "integer internal winding leaves effective holonomy invariant",
      sp.exp(i*(2*sp.pi*alpha/length-rephased_berry)*length),
      sp.exp(i*effective_connection*length))

# Degenerate modes, vanishing current, and separable alternatives bound scope.
stationary_flux = n+w/2
check("limits and physical scope", "degeneracy and stationary energy",
      sp.Matrix([delta_energy.subs(alpha, stationary_flux),
                 mean_energy.subs(alpha, stationary_flux),
                 charge_current.subs(alpha, stationary_flux)]),
      sp.Matrix([0, energy_scale*w**2/4, -current_scale*w*sp.cos(theta)/2]))
check("limits and physical scope", "equal-weight stationary state has zero current and finite metric energy",
      sp.Matrix([mean_energy, charge_current, geometric_energy,
                 concurrence_squared, purity]).subs({theta: sp.pi/2, alpha: stationary_flux}),
      sp.Matrix([energy_scale*w**2/4, 0, energy_scale*w**2/4, 1, sp.Rational(1, 2)]))
check("limits and physical scope", "zero current can coexist with nonstationary relative phase",
      sp.Matrix([charge_current, mean_energy-geometric_energy, delta_energy]).subs(
          alpha, n+w*s**2),
      sp.Matrix([0, 0, energy_scale*w**2*sp.cos(theta)]))
check("limits and physical scope", "one stationary mode does not make the prescribed ray family invariant",
      (spectrum(n+1+w)-spectrum(n+1)).subs(alpha, stationary_flux),
      2*energy_scale*w)
check("limits and physical scope", "constant-ray endpoints have zero metric and entanglement",
      sp.Matrix([geometric_energy.subs(theta, 0), geometric_energy.subs(theta, sp.pi),
                 concurrence_squared.subs(theta, 0), concurrence_squared.subs(theta, sp.pi),
                 mean_energy.subs(theta, 0), mean_energy.subs(theta, sp.pi)]),
      sp.Matrix([0, 0, 0, 0, energy_n, energy_nw]))

# Recompute the w=0 reduction from the wavefunction. The prior diagonal
# reduction depended on w != 0 and cannot simply be continued to w=0.
constant_u = sp.Matrix([c, s])
zero_winding_state = fn*constant_u
zero_winding_reduction = sp.Matrix(2, 2, lambda a, b:
    ring_integral(zero_winding_state[a]*sp.conjugate(zero_winding_state[b])))
check("limits and physical scope", "zero winding is a product before reduction",
      sp.Matrix(list(zero_winding_reduction-constant_u*constant_u.H)
                + [sp.trace(zero_winding_reduction**2),
                   4*zero_winding_reduction.det(),
                   inner(constant_u.diff(x), constant_u.diff(x))]),
      sp.Matrix([0, 0, 0, 0, 1, 0, 0]))

incoherent = sp.diag(c**2, 0, 0, s**2)
joint_energy = sp.diag(energy_n, energy_n, energy_nw, energy_nw)
joint_current = sp.diag(current_scale*(n-alpha), current_scale*(n-alpha),
                        current_scale*(n+w-alpha), current_scale*(n+w-alpha))
joint_xx = sp.kronecker_product(sigma[0], sigma[0])
check("limits and physical scope", "separable mixture shares coarse observables but loses joint coherence",
      sp.Matrix(list(spin_reduction(incoherent)-reduced_spin)
                + [sp.trace(incoherent*joint_energy)-mean_energy,
                   sp.trace(incoherent*joint_current)-charge_current,
                   sp.trace(incoherent**2),
                   sp.trace(joint_density*joint_xx), sp.trace(incoherent*joint_xx)]),
      sp.Matrix([0, 0, 0, 0, 0, 0, purity, sp.sin(theta), 0]))

print(f"PASS: {sum(counts.values())} exact grouped checks; SymPy {sp.__version__}")
for group, count in counts.items():
    print(f"  {group}: {count}")
print(f"Runtime: {perf_counter()-started:.3f} s")
print("Scope: the stipulated periodic spin-independent flux ring, the pure two-mode "
      "family, its exact GA/state-space geometry, current and energy, reductions, "
      "gauge domains, normal residual, and exact time evolution.")
print("Not checked: dynamical or composition postulates, experimental preparation, "
      "self-adjointness/completeness proofs, general mixed-state entanglement, "
      "autonomous projected dynamics, adiabatic error bounds, or teaching efficacy.")
