"""Exact certificates for memory-impulse-reconstruction.md (SymPy).

These checks verify identities and exact examples; the universal rank and
minimality proofs are in the companion note. No experimental data are used.
"""
import sympy as s


def cross(v):
    x, y, z = v
    return s.Matrix([[0, -z, y], [z, 0, -x], [-y, x, 0]])


def eq(x, y):
    if isinstance(x, s.MatrixBase):
        assert x.shape == y.shape
        assert all(s.simplify(v) == 0 for v in x - y), (x, y)
    else:
        assert s.simplify(x - y) == 0, (x, y)


def generator(eps, a, b, gamma, omega):
    z, eye = s.zeros(3), s.eye(3)
    g = gamma * eye + cross(omega)
    return z.row_join(z).row_join(-eps.inv()).col_join(
        z.row_join(z).row_join(eye)
    ).col_join((b * eye).row_join(-a * eye).row_join(-g))


eye = s.eye(3)
eps, a, b = s.symbols('eps a b', positive=True)
gamma = s.symbols('gamma', nonnegative=True)
omega = s.Matrix(s.symbols('ox oy oz', real=True))
e = s.Matrix(s.symbols('ex ey ez', real=True))
g = gamma * eye + cross(omega)
beta = b / eps
m = generator(eps * eye, a, b, gamma, omega)
delta = e.col_join(s.zeros(6, 1))
expected = [e, s.zeros(3, 1), -beta * e, beta * g * e,
            beta * ((a + beta) * eye - g * g) * e]
for j in range(5):
    eq(delta[:3, :], expected[j])
    delta = m * delta
print('PASS 1: arbitrary-vector regular jump recurrence through order four')

# A linear state generator implies M^k(x+delta)-M^k x=M^k delta.
# Check the nonzero unknown state explicitly at the first four derivatives.
x = s.Matrix(s.symbols('state0:9'))
left, right = x + e.col_join(s.zeros(6, 1)), x
for j in range(5):
    eq(left[:3, :] - right[:3, :], expected[j])
    left, right = m * left, m * right
print('PASS 2: unknown pre-impulse state cancels exactly')

n = eye[:, 0]
z = g * n
w = ((a + beta) * eye - g * g) * n
h = n.cross(z)
eq(n.dot(z), gamma)
eq(h, omega - n.dot(omega) * n)
eq(n.dot(w) + gamma**2 - h.dot(h) - beta, a)
eq(-h.dot(w) / h.dot(h), omega[0])
example = {eps: 3, a: 4, b: 6, gamma: 1,
           omega[0]: 2, omega[1]: 3, omega[2]: 4,
           e[0]: 1, e[1]: 0, e[2]: 0}
eq(expected[2].subs(example), s.Matrix([-2, 0, 0]))
eq(expected[3].subs(example), s.Matrix([2, 8, -6]))
eq(expected[4].subs(example), s.Matrix([60, -28, -4]))
print('PASS 3: generic one-impulse inverse and all seven example coefficients')

for n2 in (eye[:, 1], s.Matrix([s.Rational(3, 5), s.Rational(4, 5), 0])):
    directions = [n, n2]
    data = [g * q for q in directions]
    gram = sum((eye - q * q.T for q in directions), s.zeros(3))
    eq(sum(q.dot(v) for q, v in zip(directions, data)) / 2, gamma)
    eq(gram.inv() * sum((q.cross(v) for q, v in zip(directions, data)),
                       s.zeros(3, 1)), omega)
    design = s.Matrix.vstack(*[q.row_join(-cross(q)) for q in directions])
    normalize = s.diag(1 / s.sqrt(3), *([1 / s.sqrt(2)] * 3))
    hgram = normalize * design.T * design * normalize
    c = abs(n.dot(n2))
    t = s.symbols('t')
    target = (t - s.Rational(2, 3)) * (t - (1-c)/2) * (t - (1+c)/2) * (t-1)
    eq(hgram.charpoly(t).as_expr(), target)
design3 = s.Matrix.vstack(*[eye[:, j].row_join(-cross(eye[:, j])) for j in range(3)])
eq(normalize * design3.T * design3 * normalize, s.eye(4))
print('PASS 4: two-direction reconstruction and Frobenius conditioning spectra')

# A noncommuting SPD background catches matrix-order mistakes.
ep = s.Matrix([[4, 1, 0], [1, 3, 1], [0, 1, 2]])
assert ep.is_positive_definite
om = s.Matrix([2, 3, 4])
gg = eye + cross(om)
assert ep * gg != gg * ep
qq = s.Matrix([[1, 0, 1], [0, 2, 1], [1, 0, 2]])
ff = ep.inv() * qq
mm = generator(ep, s.Integer(4), s.Integer(6), s.Integer(1), om)
state = ff.col_join(s.zeros(6, 3))
jumps = []
for j in range(5):
    jumps.append(state[:3, :])
    state = mm * state
eq(qq * ff.inv(), ep)
for j in range(3):
    ee = ff[:, j]
    eq(-ee.dot(ep * jumps[2][:, j]) / ee.dot(ee), 6)
eq(ep * jumps[3] * ff.inv() / 6, gg)
remainder = ep * jumps[4] * ff.inv() / 6 - 6 * ep.inv() + gg * gg
eq(remainder, 4 * eye)
print('PASS 5: twelve-coefficient inverse for noncommuting anisotropic background')

# Uniform lower-bound examples: an axial gyro is invisible to axial data;
# an unused normal permittivity is invisible to a plane-preserving system.
axis_bias = s.symbols('axis_bias', real=True)
plane_eps = s.symbols('plane_eps', positive=True)
axial = generator(eps * eye, a, b, gamma, s.Matrix([axis_bias, 0, 0]))
axis_selector = s.zeros(9, 3)
for col, row in enumerate((0, 3, 6)):
    axis_selector[row, col] = 1
eq((axial * axis_selector).diff(axis_bias), s.zeros(9, 3))
plane = generator(s.diag(2, 3, plane_eps), a, b, gamma, s.zeros(3, 1))
plane_selector = s.zeros(9, 6)
for col, row in enumerate((0, 1, 3, 4, 6, 7)):
    plane_selector[row, col] = 1
eq((plane * plane_selector).diff(plane_eps), s.zeros(9, 6))
eq(s.diag(0,0,1,0,0,1,0,0,1) * plane * plane_selector,
   s.zeros(9, 6))
print('PASS 6: invariant-subspace counterexamples for direction minimality')

# High-frequency expansion in inverse Laplace variable z.
z = s.symbols('z')
m0, m1, m2 = s.symbols('m0 m1 m2', real=True)
chi_over_eps = (m0*z**2 - gamma*m0*z**3 + (gamma**2*m0-m1)*z**4
                + (2*gamma*m1-gamma**3*m0)*z**5
                + (m2-3*gamma**2*m1+gamma**4*m0)*z**6)
series = s.series(z / (1+chi_over_eps), z, 0, 8).removeO().expand()
abar, var = s.symbols('abar var', real=True)
lam = abar + m0
predicted = [1, 0, -m0, gamma*m0, m0*(lam-gamma**2),
             m0*gamma*(gamma**2-2*lam),
             m0*(-lam**2+3*gamma**2*lam-gamma**4-var)]
for j in range(7):
    actual = series.coeff(z, j+1).subs({m1:m0*abar, m2:m0*(abar**2+var)})
    eq(actual, predicted[j])
print('PASS 7: symbolic sixth-jump variance from independent transfer expansion')

# Two exact state-space realizations: one and two active resonances.
def scalar_mixture_jumps(stiffnesses, strengths, ep, damping):
    count = len(stiffnesses)
    mat = s.zeros(1+2*count)
    for j, (aj, bj) in enumerate(zip(stiffnesses, strengths)):
        p, v = 1+2*j, 2+2*j
        mat[0, v] = -1/s.sympify(ep)
        mat[p, v] = 1
        mat[v, 0], mat[v, p], mat[v, v] = bj, -aj, -damping
    inc = s.zeros(1+2*count, 1)
    inc[0] = 1
    result = []
    for _ in range(7):
        result.append(inc[0])
        inc = mat * inc
    return result

mix = scalar_mixture_jumps([1,9], [1,1], 2, 1)
single = scalar_mixture_jumps([5], [2], 2, 1)
assert mix[:6] == single[:6] == [1,0,-1,1,5,-11]
assert mix[6] == -35 and single[6] == -19
eq(-mix[6] - 6**2 + 3*6 - 1, 16)
# Positive weights imply a variance sum; identity verified without signs.
w1, w2, aa1, aa2 = s.symbols('w1 w2 aa1 aa2')
mean = (w1*aa1+w2*aa2)/(w1+w2)
variance = (w1*(aa1-mean)**2+w2*(aa2-mean)**2)/(w1+w2)
eq(variance, w1*w2*(aa1-aa2)**2/(w1+w2)**2)
print('PASS 8: identical first five jumps, differing sixth jump, positive variance')
print('All 8 exact verification groups passed.')
