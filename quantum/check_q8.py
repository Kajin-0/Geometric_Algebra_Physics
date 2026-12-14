"""Exact checks for chapter 7: local phase, curvature, and electromagnetic coupling.

Run: python quantum/check_q8.py
Dependency: SymPy. No random sampling or floating-point tolerances.

General differential identities act on arbitrary smooth test functions.
The charge q is signed and nonzero; hbar, m, and the ring length are positive.
The ring is an assumed one-dimensional kinetic model with a fixed lab spin
state and the explicitly specified periodic or twisted boundary domain.

The Berry comparison checks an exact derivative projection and norm
decomposition. It does not assert that projection supplies autonomous
single-band dynamics or that electromagnetic and Berry curvatures are the
same physical field.
"""

from collections import Counter
from time import perf_counter
import sympy as sp


started = perf_counter()
counts = Counter()


def exact_zero(expression):
    """Use exact exponential rewriting before scalar simplification."""
    return sp.simplify(sp.expand(sp.sympify(expression).rewrite(sp.exp)))


def check(group, label, actual, expected):
    """Count one grouped mathematical statement, not each matrix entry."""
    difference = actual - expected
    entries = list(difference) if isinstance(difference, sp.MatrixBase) else [difference]
    residuals = [exact_zero(entry) for entry in entries]
    if any(residual != 0 for residual in residuals):
        raise AssertionError(f"{group}: {label}: {residuals}")
    counts[group] += 1


i = sp.I
hbar, mass = sp.symbols("hbar m", positive=True, real=True)
charge = sp.symbols("q", nonzero=True, real=True)
x, y, z, time = sp.symbols("x y z t", real=True)
coords = (x, y, z)
arguments = (*coords, time)
potential = tuple(sp.Function(name, real=True)(*arguments)
                  for name in ("A_x", "A_y", "A_z"))
scalar_potential = sp.Function("Phi", real=True)(*arguments)
phase_angle = sp.Function("lambda", real=True)(*arguments)
f = sp.Function("f")(*arguments)
g = sp.Function("g")(*arguments)
phase = sp.exp(i*phase_angle)
new_potential = tuple(potential[k]+hbar*phase_angle.diff(coords[k])/charge
                      for k in range(3))
new_scalar_potential = scalar_potential-hbar*phase_angle.diff(time)/charge


def spatial_covariant(axis, expression, potentials=potential):
    return expression.diff(coords[axis])-i*charge*potentials[axis]*expression/hbar


def temporal_covariant(expression, scalar=scalar_potential):
    return expression.diff(time)+i*charge*scalar*expression/hbar


def momentum(axis, expression, potentials=potential):
    return -i*hbar*expression.diff(coords[axis])-charge*potentials[axis]*expression


def covariant_energy(expression, scalar=scalar_potential):
    return i*hbar*expression.diff(time)-charge*scalar*expression


def hamiltonian(expression, potentials=potential, scalar=scalar_potential):
    return sum(momentum(k, momentum(k, expression, potentials), potentials)
               for k in range(3))/(2*mass)+charge*scalar*expression


def magnetic_field(potentials):
    return sp.Matrix([
        potentials[2].diff(y)-potentials[1].diff(z),
        potentials[0].diff(z)-potentials[2].diff(x),
        potentials[1].diff(x)-potentials[0].diff(y),
    ])


def electric_field(potentials, scalar):
    return sp.Matrix([-scalar.diff(coords[k])-potentials[k].diff(time)
                      for k in range(3)])


magnetic = magnetic_field(potential)
electric = electric_field(potential, scalar_potential)
check("local phase and covariance", "ordinary differentiation has the extra phase derivative",
      sp.Matrix([(phase*f).diff(u)-phase*f.diff(u) for u in arguments]),
      sp.Matrix([i*phase*phase_angle.diff(u)*f for u in arguments]))
check("local phase and covariance", "all four covariant derivatives transform with the state",
      sp.Matrix([spatial_covariant(k, phase*f, new_potential) for k in range(3)]
                + [temporal_covariant(phase*f, new_scalar_potential)]),
      phase*sp.Matrix([spatial_covariant(k, f) for k in range(3)]
                      + [temporal_covariant(f)]))
check("local phase and covariance", "mechanical momentum and energy use the stated derivative signs",
      sp.Matrix([momentum(k, f)+i*hbar*spatial_covariant(k, f) for k in range(3)]
                + [covariant_energy(f)-i*hbar*temporal_covariant(f)]),
      sp.zeros(4, 1))
check("local phase and covariance", "both electromagnetic fields are gauge invariant",
      sp.Matrix.vstack(magnetic_field(new_potential),
                       electric_field(new_potential, new_scalar_potential)),
      sp.Matrix.vstack(magnetic, electric))
check("local phase and covariance", "time-dependent gauge preserves the Schrodinger residual",
      i*hbar*(phase*f).diff(time)-hamiltonian(phase*f, new_potential, new_scalar_potential),
      phase*(i*hbar*f.diff(time)-hamiltonian(f)))

# Actual ordered differential operators retain all product-rule terms.
spatial_pairs = ((0, 1, 2), (1, 2, 0), (2, 0, 1))
check("curvature and the Clifford square", "spatial covariant-derivative commutators",
      sp.Matrix([spatial_covariant(a, spatial_covariant(b, f))
                 - spatial_covariant(b, spatial_covariant(a, f))
                 for a, b, _ in spatial_pairs]),
      sp.Matrix([-i*charge*magnetic[c]*f/hbar for _, _, c in spatial_pairs]))
check("curvature and the Clifford square", "time-space covariant-derivative commutators",
      sp.Matrix([temporal_covariant(spatial_covariant(k, f))
                 - spatial_covariant(k, temporal_covariant(f)) for k in range(3)]),
      i*charge*electric*f/hbar)
check("curvature and the Clifford square", "mechanical momentum commutators",
      sp.Matrix([momentum(a, momentum(b, f))-momentum(b, momentum(a, f))
                 for a, b, _ in spatial_pairs]),
      sp.Matrix([i*charge*hbar*magnetic[c]*f for _, _, c in spatial_pairs]))
check("curvature and the Clifford square", "energy-momentum commutators",
      sp.Matrix([covariant_energy(momentum(k, f))-momentum(k, covariant_energy(f))
                 for k in range(3)]),
      i*charge*hbar*electric*f)

identity = sp.eye(2)
sigma = (
    sp.Matrix([[0, 1], [1, 0]]),
    sp.Matrix([[0, -i], [i, 0]]),
    sp.diag(1, -1),
)
psi = sp.Matrix([f, g])


def clifford_derivative(expression):
    return sum((sigma[k]*spatial_covariant(k, expression) for k in range(3)),
               sp.zeros(2, 1))


scalar_derivative_square = sum(
    (spatial_covariant(k, spatial_covariant(k, psi)) for k in range(3)),
    sp.zeros(2, 1))
spin_magnetic = sum((sigma[k]*magnetic[k] for k in range(3)), sp.zeros(2))
check("curvature and the Clifford square", "the spatial Clifford square retains magnetic curvature",
      clifford_derivative(clifford_derivative(psi)),
      scalar_derivative_square+charge*spin_magnetic*psi/hbar)

curl_electric = sp.Matrix([
    electric[2].diff(y)-electric[1].diff(z),
    electric[0].diff(z)-electric[2].diff(x),
    electric[1].diff(x)-electric[0].diff(y),
])
check("curvature and the Clifford square", "smooth-potential homogeneous Maxwell identities",
      sp.Matrix([sum(magnetic[k].diff(coords[k]) for k in range(3))]
                + list(curl_electric+magnetic.diff(time))),
      sp.zeros(4, 1))

# These outer commutators with multiplication by curvature are the
# coefficient form of the spatial and mixed Jacobi identities.
spatial_jacobi = sum(
    momentum(k, i*charge*hbar*magnetic[k]*f)
    - i*charge*hbar*magnetic[k]*momentum(k, f) for k in range(3))
mixed_jacobi = []
for a, b, c in spatial_pairs:
    mixed_jacobi.append(
        covariant_energy(i*charge*hbar*magnetic[c]*f)
        - i*charge*hbar*magnetic[c]*covariant_energy(f)
        + momentum(a, -i*charge*hbar*electric[b]*f)
        + i*charge*hbar*electric[b]*momentum(a, f)
        + momentum(b, i*charge*hbar*electric[a]*f)
        - i*charge*hbar*electric[a]*momentum(b, f))
check("curvature and the Clifford square", "Jacobi coefficients have the magnetic and Faraday signs",
      sp.Matrix([spatial_jacobi]+mixed_jacobi),
      sp.zeros(4, 1))

# Native even-GA matrix representative. Right multiplication by B0=iZ
# represents the complex scalar on the reference first column.
u, v = sp.symbols("u v", real=True)
components = tuple(sp.Function(f"p_{k}", real=True)(u, v) for k in range(4))
even_state = components[0]*identity+i*sum(
    (components[k+1]*sigma[k] for k in range(3)), sp.zeros(2))
B0 = i*sigma[2]
lam_uv = sp.Function("lambda_uv", real=True)(u, v)
a_u = sp.Function("a_u", real=True)(u, v)
a_v = sp.Function("a_v", real=True)(u, v)
right_phase = sp.diag(sp.exp(i*lam_uv), sp.exp(-i*lam_uv))
reference = sp.Matrix([1, 0])
check("native GA right phase", "the right bivector phase is the scalar phase on the reference ket",
      even_state*right_phase*reference,
      sp.exp(i*lam_uv)*even_state*reference)


def right_covariant(expression, coordinate, connection):
    return expression.diff(coordinate)-connection*expression*B0


check("native GA right phase", "the right-acting covariant derivative has the same gauge law",
      sp.Matrix.hstack(
          right_covariant(even_state*right_phase, u, a_u+lam_uv.diff(u)),
          right_covariant(even_state*right_phase, v, a_v+lam_uv.diff(v))),
      sp.Matrix.hstack(right_covariant(even_state, u, a_u)*right_phase,
                       right_covariant(even_state, v, a_v)*right_phase))
check("native GA right phase", "right-acting curvature multiplies the same fixed bivector",
      right_covariant(right_covariant(even_state, v, a_v), u, a_u)
      - right_covariant(right_covariant(even_state, u, a_u), v, a_v),
      -(a_v.diff(u)-a_u.diff(v))*even_state*B0)

# A single-particle ring, with its boundary conditions retained.
length = sp.symbols("L", positive=True, real=True)
flux = sp.symbols("Phi_B", real=True)
n, winding = sp.symbols("n w", integer=True)
alpha = sp.symbols("alpha", real=True)
h = 2*sp.pi*hbar
alpha_flux = charge*flux/h
ring_state = sp.exp(2*sp.pi*i*n*x/length)/sp.sqrt(length)
kinetic_eigenvalue = h*(n-alpha_flux)/length
ring_energy = h**2*(n-alpha_flux)**2/(2*mass*length**2)


def ring_momentum(expression):
    return -i*hbar*expression.diff(x)-charge*flux*expression/length


def free_ring_hamiltonian(expression):
    return -hbar**2*expression.diff(x, 2)/(2*mass)


check("flux-threaded ring", "normalization and periodic value and derivative",
      sp.Matrix([
          sp.integrate(sp.conjugate(ring_state)*ring_state, (x, 0, length)),
          ring_state.subs(x, length)-ring_state.subs(x, 0),
          ring_state.diff(x).subs(x, length)-ring_state.diff(x).subs(x, 0),
      ]), sp.Matrix([1, 0, 0]))
check("flux-threaded ring", "mechanical momentum and exact energy eigenvalues",
      sp.Matrix([ring_momentum(ring_state),
                 ring_momentum(ring_momentum(ring_state))/(2*mass)]),
      sp.Matrix([kinetic_eigenvalue*ring_state, ring_energy*ring_state]))

removing_phase = sp.exp(-i*charge*flux*x/(hbar*length))
state_in_zero_potential = removing_phase*ring_state
boundary_twist = sp.exp(-i*charge*flux/hbar)
check("flux-threaded ring", "removing the local potential leaves the same energy",
      free_ring_hamiltonian(state_in_zero_potential),
      ring_energy*state_in_zero_potential)
check("flux-threaded ring", "the transformed domain has twisted value and derivative",
      sp.Matrix([
          state_in_zero_potential.subs(x, length),
          state_in_zero_potential.diff(x).subs(x, length),
      ]),
      boundary_twist*sp.Matrix([
          state_in_zero_potential.subs(x, 0),
          state_in_zero_potential.diff(x).subs(x, 0),
      ]))
ring_holonomy = sp.exp(i*sp.integrate(charge*flux/(hbar*length), (x, 0, length)))
check("flux-threaded ring", "holonomy and the opposite boundary twist",
      sp.Matrix([ring_holonomy, boundary_twist*ring_holonomy]),
      sp.Matrix([sp.exp(2*sp.pi*i*alpha_flux), 1]))
check("flux-threaded ring", "integer winding makes the removing phase single valued",
      sp.Matrix([
          removing_phase.subs({flux: h*winding/charge, x: length}),
          ring_holonomy.subs(flux, h*winding/charge),
      ]), sp.Matrix([1, 1]))

ring_probability_current = (
    hbar*(sp.conjugate(ring_state)*ring_state.diff(x)
          - ring_state*sp.conjugate(ring_state.diff(x)))/(2*i*mass)
    - charge*flux*sp.conjugate(ring_state)*ring_state/(mass*length))
ring_charge_current = charge*ring_probability_current
expected_current = charge*h*(n-alpha_flux)/(mass*length**2)
check("flux-threaded ring", "charge current equals velocity times charge density and flux derivative",
      sp.Matrix([ring_charge_current, -ring_energy.diff(flux)]),
      sp.Matrix([expected_current, expected_current]))
energy_alpha = h**2*(n-alpha)**2/(2*mass*length**2)
current_alpha = charge*h*(n-alpha)/(mass*length**2)
check("flux-threaded ring", "one signed flux period relabels the spectrum and currents",
      sp.Matrix([energy_alpha.subs({n: n+1, alpha: alpha+1}, simultaneous=True),
                 current_alpha.subs({n: n+1, alpha: alpha+1}, simultaneous=True)]),
      sp.Matrix([energy_alpha, current_alpha]))
check("flux-threaded ring", "the half-integer crossing has equal energies and opposite branch currents",
      sp.Matrix([
          energy_alpha.subs({n: winding, alpha: winding+sp.Rational(1, 2)}, simultaneous=True),
          energy_alpha.subs({n: winding+1, alpha: winding+sp.Rational(1, 2)}, simultaneous=True),
          current_alpha.subs({n: winding, alpha: winding+sp.Rational(1, 2)}, simultaneous=True),
          current_alpha.subs({n: winding+1, alpha: winding+sp.Rational(1, 2)}, simultaneous=True),
      ]),
      sp.Matrix([h**2/(8*mass*length**2)]*2
                + [-charge*h/(2*mass*length**2), charge*h/(2*mass*length**2)]))

# General scalar-wave current on a smooth amplitude/phase patch. The
# algebraic transformation also holds at zeros by the unnormalized formula.
amplitude = sp.Function("R", real=True)(*arguments)
action_phase = sp.Function("S", real=True)(*arguments)
wave = amplitude*sp.exp(i*action_phase)


def probability_current(expression, potentials):
    # For real coordinates, differentiate the conjugated smooth field.
    # This equivalent ordering lets SymPy use the declared real functions
    # before differentiation, without unresolved conjugate(Derivative(...)).
    return sp.Matrix([
        hbar*(sp.conjugate(expression)*expression.diff(coords[k])
              - expression*sp.conjugate(expression).diff(coords[k]))/(2*i*mass)
        - charge*potentials[k]*sp.conjugate(expression)*expression/mass
        for k in range(3)])


base_current = probability_current(wave, potential)
check("gauge versus phase imprint", "the amplitude-phase current uses mechanical momentum",
      base_current,
      sp.Matrix([amplitude**2*(hbar*action_phase.diff(coords[k])-charge*potential[k])/mass
                 for k in range(3)]))
check("gauge versus phase imprint", "simultaneous gauge transformation preserves current",
      probability_current(phase*wave, new_potential), base_current)
check("gauge versus phase imprint", "a phase imprint at fixed potentials changes current",
      probability_current(phase*wave, potential)-base_current,
      sp.Matrix([hbar*amplitude**2*phase_angle.diff(coords[k])/mass for k in range(3)]))

width = sp.symbols("w_G", positive=True, real=True)
wave_number = sp.symbols("k", real=True)
gaussian = sp.exp(-x**2/(2*width**2))/(sp.pi*width**2)**sp.Rational(1, 4)
imprinted = sp.exp(i*wave_number*x)*gaussian


def integral_on_line(expression):
    return sp.integrate(exact_zero(expression), (x, -sp.oo, sp.oo))


gaussian_normalization = integral_on_line(sp.conjugate(gaussian)*gaussian)
initial_momentum = integral_on_line(sp.conjugate(gaussian)*(-i*hbar*gaussian.diff(x)))
final_momentum = integral_on_line(sp.conjugate(imprinted)*(-i*hbar*imprinted.diff(x)))
initial_energy = integral_on_line(sp.conjugate(gaussian)*free_ring_hamiltonian(gaussian))
final_energy = integral_on_line(sp.conjugate(imprinted)*free_ring_hamiltonian(imprinted))
check("gauge versus phase imprint", "a normalizable Gaussian retains density under a physical imprint",
      sp.conjugate(imprinted)*imprinted, gaussian**2)
check("gauge versus phase imprint", "the Gaussian imprint supplies momentum and kinetic energy",
      sp.Matrix([gaussian_normalization, initial_momentum, final_momentum,
                 initial_energy, final_energy-initial_energy]),
      sp.Matrix([1, 0, hbar*wave_number, hbar**2/(4*mass*width**2),
                 hbar**2*wave_number**2/(2*mass)]))

# A directional derivative of a normalized spin section. Independent
# tangent coefficients represent arbitrary first derivatives at a point.
theta, phi, theta_dot, phi_dot = sp.symbols("theta phi theta_dot phi_dot", real=True)
section = sp.Matrix([sp.cos(theta/2), sp.exp(i*phi)*sp.sin(theta/2)])
section_dot = section.diff(theta)*theta_dot+section.diff(phi)*phi_dot
projector = section*section.conjugate().T
complement = identity-projector
berry_connection = -i*(section.conjugate().T*section_dot)[0]
metric = ((complement*section_dot).conjugate().T*(complement*section_dot))[0]
expected_berry = sp.sin(theta/2)**2*phi_dot
expected_metric = (theta_dot**2+sp.sin(theta)**2*phi_dot**2)/4
check("electromagnetic and Berry connections", "the section has unit norm and the stated connection",
      sp.Matrix([(section.conjugate().T*section)[0], berry_connection]),
      sp.Matrix([1, expected_berry]))
check("electromagnetic and Berry connections", "the discarded derivative has the quantum metric norm",
      metric, expected_metric)

coefficient, coefficient_dot = sp.symbols("f_coefficient f_derivative", complex=True)
a_em = sp.symbols("a_EM", real=True)
joint_derivative = coefficient_dot*section+coefficient*section_dot-i*a_em*coefficient*section
projected = (section.conjugate().T*joint_derivative)[0]
effective_derivative = coefficient_dot-i*(a_em-expected_berry)*coefficient
check("electromagnetic and Berry connections", "projection gives the connection difference",
      projected, effective_derivative)
check("electromagnetic and Berry connections", "the perpendicular derivative is retained separately",
      complement*joint_derivative, coefficient*complement*section_dot)
check("electromagnetic and Berry connections", "the exact derivative norm includes a positive metric term",
      (joint_derivative.conjugate().T*joint_derivative)[0],
      sp.conjugate(effective_derivative)*effective_derivative
      + sp.conjugate(coefficient)*coefficient*expected_metric)

basis_phase, basis_phase_dot = sp.symbols("beta beta_derivative", real=True)
new_section = sp.exp(i*basis_phase)*section
new_section_dot = sp.exp(i*basis_phase)*(section_dot+i*basis_phase_dot*section)
new_coefficient = sp.exp(-i*basis_phase)*coefficient
new_coefficient_dot = sp.exp(-i*basis_phase)*(coefficient_dot-i*basis_phase_dot*coefficient)
new_berry = -i*(new_section.conjugate().T*new_section_dot)[0]
new_total_derivative = (
    new_coefficient_dot*new_section+new_coefficient*new_section_dot
    - i*a_em*new_coefficient*new_section)
check("electromagnetic and Berry connections", "local basis rephasing shifts Berry connection and inversely rephases the coefficient",
      sp.Matrix(list(new_coefficient*new_section)+list(new_total_derivative)+[new_berry]),
      sp.Matrix(list(coefficient*section)+list(joint_derivative)
                + [expected_berry+basis_phase_dot]))
check("electromagnetic and Berry connections", "the projected coefficient derivative transforms inversely with the basis",
      new_coefficient_dot-i*(a_em-new_berry)*new_coefficient,
      sp.exp(-i*basis_phase)*effective_derivative)

elapsed = perf_counter()-started
print(f"PASS: {sum(counts.values())} exact identities/operator checks; SymPy {sp.__version__}")
for group, count in counts.items():
    print(f"  {group}: {count}")
print(f"Runtime: {elapsed:.3f} s")
print("Scope: arbitrary smooth electromagnetic potentials and test fields, native GA right phase, the exact flux-threaded ring, physical phase imprinting, and the projected Berry/EM connection with its metric remainder.")
print("Not checked: quantum or electromagnetic dynamical postulates, global gauge classifications, self-adjointness or spectral completeness proofs, experimental persistent currents, adiabatic error bounds, or teaching efficacy.")
