#!/usr/bin/env python3
"""Exact checks for text/01-one-field.md and text/conventions.md.

Run from the repository root with:
    python research/check_chapter1_core.py

Requires SymPy. The only algebra implementation is a 16-component Clifford
product for diag(+1, -1, -1, -1); no geometric-algebra package is used.
Every multivector equality is checked in all 16 real basis coefficients.
The field/profile functions are arbitrary symbolic smooth functions, not
sampled numerical fields. The final directional-wave check proves an
unrestricted polynomial residual identity, explicitly exhibiting its two
constraints; it does not test only selected propagation directions.

The assertions transcribe the chapter's equations. They check algebra and
calculus under the stated conventions, not the empirical Maxwell premise.
"""

import platform

import sympy as sp


METRIC = (1, -1, -1, -1)
SIZE = 16
ZERO = (sp.S.Zero,) * SIZE
IDENTITIES = 0
GROUPS = 0


def blade(mask):
    """Ordered basis blade; bit i records the presence of gamma_i."""
    return tuple(sp.S.One if i == mask else sp.S.Zero for i in range(SIZE))


def add(*args):
    return tuple(sum(a[i] for a in args) for i in range(SIZE))


def scale(coefficient, a):
    return tuple(coefficient * value for value in a)


def subtract(a, b):
    return add(a, scale(-1, b))


def gp(a, b):
    """Clifford product, computed by swaps and repeated-vector squares."""
    out = [sp.S.Zero] * SIZE
    for left, av in enumerate(a):
        if av == 0:
            continue
        for right, bv in enumerate(b):
            if bv == 0:
                continue
            swaps = sum(
                (right & ((1 << bit) - 1)).bit_count()
                for bit in range(4)
                if left & (1 << bit)
            )
            sign = (-1) ** swaps
            for bit in range(4):
                if (left & right) & (1 << bit):
                    sign *= METRIC[bit]
            out[left ^ right] += sign * av * bv
    return tuple(out)


def grade(a, rank):
    return tuple(value if i.bit_count() == rank else sp.S.Zero
                 for i, value in enumerate(a))


def reverse(a):
    return tuple((-1) ** (i.bit_count() * (i.bit_count() - 1) // 2) * value
                 for i, value in enumerate(a))


def diff(a, coordinate, order=1):
    return tuple(sp.diff(value, coordinate, order) for value in a)


def check(label, actual, expected=ZERO):
    global IDENTITIES
    residual = [sp.simplify(sp.expand(a - b))
                for a, b in zip(actual, expected)]
    failures = [(mask, value) for mask, value in enumerate(residual)
                if value != 0]
    if failures:
        raise AssertionError(f"{label}: nonzero (blade mask, coefficient): {failures}")
    IDENTITIES += 1


def check_scalar(label, actual, expected=0):
    check(label, scale(actual, ONE), scale(expected, ONE))


def passed(label):
    global GROUPS
    GROUPS += 1
    print(f"PASS {GROUPS:02d}: {label}")


ONE = blade(0)
GAMMA = [blade(1 << i) for i in range(4)]
RECIPROCAL = [scale(METRIC[i], GAMMA[i]) for i in range(4)]
SIGMA = [gp(GAMMA[i + 1], GAMMA[0]) for i in range(3)]
I = gp(gp(gp(GAMMA[0], GAMMA[1]), GAMMA[2]), GAMMA[3])
c, eps, tau = sp.symbols("c epsilon_0 tau", positive=True)
mu = 1 / (eps * c**2)
t, x, y, z = sp.symbols("t x y z", real=True)
COORDINATES = (t, x, y, z)
SPACE = (x, y, z)
DIRAC_BASIS = [scale(1 / c, GAMMA[0])] + RECIPROCAL[1:]


def relative(components):
    return add(*(scale(value, basis)
                 for value, basis in zip(components, SIGMA)))


def spatial_spacetime(components):
    return add(*(scale(value, basis)
                 for value, basis in zip(components, GAMMA[1:])))


def dot(a, b):
    return sum(ai * bi for ai, bi in zip(a, b))


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1],
            a[2] * b[0] - a[0] * b[2],
            a[0] * b[1] - a[1] * b[0])


def divergence(a):
    return sum(sp.diff(value, coordinate)
               for value, coordinate in zip(a, SPACE))


def curl(a):
    return (sp.diff(a[2], y) - sp.diff(a[1], z),
            sp.diff(a[0], z) - sp.diff(a[2], x),
            sp.diff(a[1], x) - sp.diff(a[0], y))


def partial(a):
    return add(*(gp(basis, diff(a, coordinate))
                 for basis, coordinate in zip(DIRAC_BASIS, COORDINATES)))


def box(a):
    return add(scale(1 / c**2, diff(a, t, 2)),
               *(scale(-1, diff(a, coordinate, 2)) for coordinate in SPACE))


def field(electric, magnetic):
    return add(relative(electric), scale(c, gp(I, relative(magnetic))))


def source(rho, current):
    return scale(1 / eps,
                 add(scale(rho, GAMMA[0]),
                     scale(1 / c, spatial_spacetime(current))))


def main():
    print("Chapter 1 exact symbolic verification")
    print(f"Python {platform.python_version()}; SymPy {sp.__version__}")
    print("Convention: Cl(1,3), x^0=ct, sigma_i=gamma_i gamma_0, F=E+I c B")

    # Conventions and the chapter's elementary Euclidean-plane examples.
    for i in range(4):
        for j in range(4):
            check(f"spacetime metric {i},{j}",
                  add(gp(GAMMA[i], GAMMA[j]), gp(GAMMA[j], GAMMA[i])),
                  scale(2 * METRIC[i] if i == j else 0, ONE))
            check(f"reciprocal basis {i},{j}",
                  scale(sp.Rational(1, 2), add(gp(RECIPROCAL[i], GAMMA[j]),
                                               gp(GAMMA[j], RECIPROCAL[i]))),
                  scale(int(i == j), ONE))
    for i in range(3):
        for j in range(3):
            check(f"relative metric {i},{j}",
                  add(gp(SIGMA[i], SIGMA[j]), gp(SIGMA[j], SIGMA[i])),
                  scale(2 * int(i == j), ONE))
        check(f"I commutes with sigma_{i + 1}",
              gp(I, SIGMA[i]), gp(SIGMA[i], I))
        check(f"relative-vector spacetime reversion {i + 1}",
              reverse(SIGMA[i]), scale(-1, SIGMA[i]))
        j, k = (i + 1) % 3, (i + 2) % 3
        check(f"magnetic plane orientation {i + 1}",
              gp(I, SIGMA[i]), scale(-1, gp(GAMMA[j + 1], GAMMA[k + 1])))
    for i in range(4):
        check(f"I anticommutes with gamma_{i}",
              add(gp(I, GAMMA[i]), gp(GAMMA[i], I)))
    check("relative orientation", gp(gp(SIGMA[0], SIGMA[1]), SIGMA[2]), I)
    check("I squared", gp(I, I), scale(-1, ONE))
    check("I reversion", reverse(I), I)
    aa, bb = sp.symbols("a_x a_y a_z"), sp.symbols("b_x b_y b_z")
    check("relative dot-cross product", gp(relative(aa), relative(bb)),
          add(scale(dot(aa, bb), ONE), gp(I, relative(cross(aa, bb)))))
    plane = gp(SIGMA[0], SIGMA[1])
    check("Euclidean mixed product", gp(SIGMA[0], add(SIGMA[0], SIGMA[1])),
          add(ONE, plane))
    a = add(SIGMA[0], scale(2, SIGMA[1]))
    b = add(scale(3, SIGMA[0]), scale(-1, SIGMA[1]))
    check("Euclidean worked product ab", gp(a, b), add(ONE, scale(-7, plane)))
    check("Euclidean worked product ba", gp(b, a), add(ONE, scale(7, plane)))
    check("Euclidean plane squared", gp(plane, plane), scale(-1, ONE))
    passed("metric, relative basis, orientation, I, reversion, and Euclidean products")

    e = tuple(sp.Function(f"E_{axis}")(*COORDINATES) for axis in "xyz")
    b = tuple(sp.Function(f"B_{axis}")(*COORDINATES) for axis in "xyz")
    rho = sp.Function("rho")(*COORDINATES)
    j = tuple(sp.Function(f"j_{axis}")(*COORDINATES) for axis in "xyz")
    f = field(e, b)
    jf = source(rho, j)
    check("F spacetime bivector grade", grade(f, 2), f)
    check("F spacetime reversion", reverse(f), scale(-1, f))
    check("partial F has only vector and trivector grades", partial(f),
          add(grade(partial(f), 1), grade(partial(f), 3)))
    relative_maxwell = add(
        scale(divergence(e), ONE),
        relative(tuple(sp.diff(ei, t) / c - c * ci
                       for ei, ci in zip(e, curl(b)))),
        gp(I, relative(tuple(sp.diff(bi, t) + ci
                             for bi, ci in zip(b, curl(e))))),
        scale(c * divergence(b), I))
    check("full observer Maxwell expansion", gp(GAMMA[0], partial(f)),
          relative_maxwell)
    residual = gp(GAMMA[0], subtract(partial(f), jf))
    check_scalar("Gauss electric sector", residual[0], divergence(e) - rho / eps)
    for i in range(3):
        check_scalar(f"Ampere-Maxwell sector {i}", gp(residual, SIGMA[i])[0],
                     -c * (curl(b)[i] - sp.diff(e[i], t) / c**2 - mu * j[i]))
        check_scalar(f"Faraday sector {i}", -gp(residual, gp(I, SIGMA[i]))[0],
                     sp.diff(b[i], t) + curl(e)[i])
    check_scalar("Gauss magnetic sector", -gp(residual, I)[0], c * divergence(b))
    passed("full Maxwell expansion in all 16 coefficients and all four relative sectors")

    q = sp.symbols("q_t q_x q_y q_z", real=True)
    operator = add(*(scale(qi, basis) for qi, basis in zip(q, DIRAC_BASIS)))
    check("observer derivative translation", gp(GAMMA[0], operator),
          add(scale(q[0] / c, ONE), relative(q[1:])))
    check("normalized current translation", gp(GAMMA[0], jf),
          add(scale(rho / eps, ONE), scale(-1 / (eps * c), relative(j))))
    physical_current = add(scale(c * rho, GAMMA[0]), spatial_spacetime(j))
    check("physical four-current normalization", jf, scale(1 / (eps * c), physical_current))
    check_scalar("vacuum SI constant identity", eps * mu * c**2, 1)
    passed("observer derivative and normalized source signs, including SI factors")

    # Independent symmetric mixed-derivative symbols implement commuting derivatives.
    second = {(i, j): sp.Symbol(f"d_{i}{j}")
              for i in range(4) for j in range(i, 4)}
    derivative_square = add(*(
        scale(second[min(i, j), max(i, j)], gp(DIRAC_BASIS[i], DIRAC_BASIS[j]))
        for i in range(4) for j in range(4)))
    check("symmetric second-derivative contraction", derivative_square,
          scale(second[0, 0] / c**2 - sum(second[i, i] for i in range(1, 4)), ONE))
    check("derivative square on arbitrary electromagnetic field", partial(partial(f)), box(f))
    check("box preserves bivector grade", grade(box(f), 2), box(f))
    passed("derivative square is the scalar wave operator with commuting derivatives")

    continuity = sp.diff(rho, t) + divergence(j)
    electric_wave_source = tuple(-sp.diff(rho, coordinate) / eps - mu * sp.diff(ji, t)
                                 for coordinate, ji in zip(SPACE, j))
    magnetic_wave_source = tuple(mu * value for value in curl(j))
    expected_dj = add(scale(continuity / (eps * c), ONE),
                      relative(electric_wave_source),
                      scale(c, gp(I, relative(magnetic_wave_source))))
    check("full source derivative", partial(jf), expected_dj)
    check("source continuity scalar", grade(partial(jf), 0),
          scale(continuity / (eps * c), ONE))
    for i in range(3):
        check_scalar(f"electric sourced wave coefficient {i}",
                     gp(partial(jf), SIGMA[i])[0], electric_wave_source[i])
        check_scalar(f"magnetic sourced wave coefficient {i}",
                     -gp(partial(jf), gp(I, SIGMA[i]))[0] / c, magnetic_wave_source[i])
    passed("full derivative of J, continuity normalization, and both sourced wave equations")

    # A real wave vector has k^2 scalar; k(k F0)=k^2 F0 is the null-characteristic step.
    omega = sp.Symbol("omega", real=True)
    kappa = sp.symbols("kappa_x kappa_y kappa_z", real=True)
    k = add(scale(omega / c, GAMMA[0]), spatial_spacetime(kappa))
    phase = omega * t - dot(kappa, SPACE)
    e0 = sp.symbols("e0_x e0_y e0_z", real=True)
    b0 = sp.symbols("b0_x b0_y b0_z", real=True)
    amplitude = field(e0, b0)
    profile = sp.Function("profile")
    u = sp.Symbol("u", real=True)
    phase_prime = sp.Subs(sp.diff(profile(u), u), u, phase)
    check("derivative of k dot x", partial(scale(phase, ONE)), k)
    check("plane-profile product order", partial(scale(profile(phase), amplitude)),
          scale(phase_prime, gp(k, amplitude)))
    k_square = omega**2 / c**2 - dot(kappa, kappa)
    check("wave-vector square", gp(k, k), scale(k_square, ONE))
    check("null-characteristic implication identity", gp(k, gp(k, amplitude)),
          scale(k_square, amplitude))
    passed("real plane-profile chain rule, factor order, and null-characteristic identity")

    E0, B0 = sp.symbols("E_0 B_0", real=True)
    h = sp.Function("h")
    zeta = z - c * t
    hp = sp.Subs(sp.diff(h(u), u), u, zeta)
    ell = add(GAMMA[0], GAMMA[3])
    f0 = scale(E0, add(SIGMA[0], gp(I, SIGMA[1])))
    check("+z null vector", gp(ell, ell))
    check("+z amplitude factorization", f0, scale(E0, gp(GAMMA[1], ell)))
    check("+z direction annihilates amplitude", gp(ell, f0))
    check("+z field is null", gp(f0, f0))
    check("+z phase derivative", partial(scale(zeta, ONE)), scale(-1, ell))
    check("+z arbitrary-profile derivative", partial(scale(h(zeta), f0)),
          scale(-hp, gp(ell, f0)))
    check("+z arbitrary-profile vacuum equation", partial(scale(h(zeta), f0)))
    check("+z arbitrary-profile wave equation", box(scale(h(zeta), f0)))
    passed("+z null factorization, amplitude square, and arbitrary smooth light-wave profile")

    uniform_static = scale(E0, SIGMA[0])
    check("constant electric field solves vacuum Maxwell", partial(uniform_static))
    check("constant electric field is non-null", gp(uniform_static, uniform_static),
          scale(E0**2, ONE))
    passed("constant electric-field contrast: vacuum Maxwell does not require a null field")

    time_function = sp.Function("f")
    fp = sp.Subs(sp.diff(time_function(u), u), u, t / tau)
    uniform_e = (E0 * time_function(t / tau), 0, 0)
    uniform_j = (-eps * E0 * fp / tau, 0, 0)
    uniform_f = field(uniform_e, (0, 0, 0))
    check("uniform-time electric field source", partial(uniform_f), source(0, uniform_j))
    check_scalar("uniform-time electric Gauss law", divergence(uniform_e))
    check_scalar("uniform-time electric source continuity", divergence(uniform_j))
    check("uniform-time sourced electric wave sign", box(uniform_f),
          relative(tuple(-mu * sp.diff(ji, t) for ji in uniform_j)))
    passed("exercise 1: arbitrary uniform-time E requires j=-epsilon_0 dE/dt and conserves charge")

    longitudinal_f = field((0, 0, E0 * h(zeta)), (0, 0, 0))
    longitudinal_rho = eps * E0 * hp
    longitudinal_j = (0, 0, eps * c * E0 * hp)
    longitudinal_source = source(longitudinal_rho, longitudinal_j)
    check("longitudinal component wave equation", box(longitudinal_f))
    check("longitudinal ordinary electric source", partial(longitudinal_f), longitudinal_source)
    check("longitudinal residual null source direction", partial(longitudinal_f), scale(E0 * hp, ell))
    check_scalar("longitudinal source continuity",
                 sp.diff(longitudinal_rho, t) + divergence(longitudinal_j))
    check("longitudinal source derivative vanishes", partial(longitudinal_source))
    passed("exercise 4: longitudinal wave has nonzero electric sources, continuity, and box F=0")

    magnetic_function = sp.Function("g")
    bp = sp.Subs(sp.diff(magnetic_function(u), u), u, t / tau)
    uniform_b = field((0, 0, 0), (0, 0, B0 * magnetic_function(t / tau)))
    magnetic_residual = partial(uniform_b)
    expected_magnetic_residual = scale(B0 * bp / tau, gp(GAMMA[0], gp(I, SIGMA[2])))
    check("uniform-time magnetic derivative", magnetic_residual, expected_magnetic_residual)
    check("uniform-time magnetic residual has no electric-source grade", grade(magnetic_residual, 1))
    check("uniform-time magnetic residual is purely trivector", grade(magnetic_residual, 3), magnetic_residual)
    check("uniform-time magnetic Faraday residual", gp(GAMMA[0], magnetic_residual),
          scale(B0 * bp / tau, gp(I, SIGMA[2])))
    check("electric sources cannot cancel the Faraday residual",
          grade(subtract(magnetic_residual, jf), 3), magnetic_residual)
    passed("exercise 5: time-varying uniform B has a Faraday/trivector residual no electric J cancels")

    # No numerical direction is chosen. These polynomial identities hold for
    # unrestricted real n and e, and show exactly where the constraints enter.
    n = sp.symbols("n_x n_y n_z", real=True)
    ev = sp.symbols("e_x e_y e_z", real=True)
    n2, transverse = dot(n, n), dot(n, ev)
    nr, er = relative(n), relative(ev)
    general_amplitude = add(er, gp(I, relative(cross(n, ev))))
    general_ell = add(GAMMA[0], spatial_spacetime(n))
    constrained_residual = add(scale(1 - n2, er),
                               scale(transverse, subtract(nr, ONE)))
    check("arbitrary-direction exact residual identity",
          gp(subtract(ONE, nr), general_amplitude), constrained_residual)
    check("arbitrary-direction exact null-vector constraint", gp(general_ell, general_ell),
          scale(1 - n2, ONE))
    check("arbitrary-direction transverse factorization identity", general_amplitude,
          add(gp(spatial_spacetime(ev), general_ell), scale(transverse, ONE)))
    check("arbitrary-direction field square constraint", gp(general_amplitude, general_amplitude),
          scale((1 - n2) * dot(ev, ev) + transverse**2, ONE))
    general_phase = dot(n, SPACE) - c * t
    general_hp = sp.Subs(sp.diff(h(u), u), u, general_phase)
    general_field = scale(h(general_phase), general_amplitude)
    check("arbitrary-direction phase derivative", partial(scale(general_phase, ONE)),
          scale(-1, general_ell))
    check("arbitrary-direction complete Maxwell residual",
          gp(GAMMA[0], partial(general_field)),
          scale(-general_hp, constrained_residual))
    check("arbitrary-direction full wave equation residual", box(general_field),
          scale((1 - n2) * sp.Subs(sp.diff(h(u), u, 2), u, general_phase), general_amplitude))
    longitudinal_amplitude = sp.Symbol("a_parallel", real=True)
    pure_longitudinal = relative(tuple(longitudinal_amplitude * ni for ni in n))
    check("longitudinal polarization obstruction for a unit direction",
          gp(subtract(ONE, nr), pure_longitudinal),
          add(scale(longitudinal_amplitude, subtract(nr, ONE)),
              scale(longitudinal_amplitude * (1 - n2), ONE)))
    passed("exercise 6: arbitrary-direction wave residual is exactly proportional to n^2-1 and n dot e")

    print(f"SUCCESS: {GROUPS} groups; {IDENTITIES} exact multivector identities; all 16 coefficients checked per identity.")
    print("Directional-wave assumptions: n dot n=1 and n dot e=0; no sampled directions or floating-point tests.")


if __name__ == "__main__":
    main()
