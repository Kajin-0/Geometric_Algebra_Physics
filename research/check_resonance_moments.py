"""Exact finite certificates for resonance-moment-reconstruction.md.

The general rank/frontier and continuum assertions are proved in the note.
This script checks symbolic identities and independent state realizations.
The final continuum transform values are numerical illustrations, not proofs.
"""
import json
import sympy as sp
import mpmath as mp


def eq(left, right):
    if isinstance(left, sp.MatrixBase):
        assert left.shape == right.shape
        assert all(sp.simplify(v) == 0 for v in left - right)
    else:
        assert sp.simplify(left - right) == 0, (left, right)


def moments(nodes, weights, last):
    return [sum(w*a**k for a, w in zip(nodes, weights))
            for k in range(last+1)]


def state_jumps(nodes, weights, gamma, last):
    """Independent scalar Maxwell/material state generator, eps absorbed."""
    size = 1 + 2*len(nodes)
    matrix = sp.zeros(size)
    for j, (a, beta) in enumerate(zip(nodes, weights)):
        p, v = 1+2*j, 2+2*j
        matrix[0, v] = -1
        matrix[p, v] = 1
        matrix[v, 0], matrix[v, p], matrix[v, v] = beta, -a, -gamma
    state = sp.zeros(size, 1)
    state[0] = 1
    result = []
    for k in range(last+1):
        result.append(sp.expand(state[0]))
        state = matrix*state
    return result


def recover(jumps):
    last = len(jumps)-1
    assert jumps[0] == 1 and jumps[1] == 0
    mass = -jumps[2]
    gamma = sp.cancel(jumps[3]/mass)
    cs = [sp.Integer(0)]*(last+1)
    for n in range(1, last+1):
        cs[n] = sp.expand(-jumps[n]-sum(jumps[j]*cs[n-j] for j in range(1,n)))
    recovered = []
    for k in range((last-2)//2+1):
        prev = sum((-1)**j*sp.binomial(2*k-j,j)*gamma**(2*k-2*j)*recovered[j]
                   for j in range(k))
        recovered.append(sp.expand((-1)**k*(cs[2*k+2]-prev)))
    return gamma, recovered, cs


def hankel(ms, r, shift=0):
    return sp.Matrix(r,r,lambda i,j:ms[i+j+shift])


def inverse_known_count(ms, r):
    x = sp.symbols('x')
    mat = hankel(ms,r)
    q = sp.Matrix(ms[r:2*r])
    coefficients = -mat.inv()*q
    polynomial = sp.expand(x**r+sum(coefficients[k]*x**k for k in range(r)))
    roots = sp.polys.polytools.ground_roots(polynomial,x)
    assert sum(roots.values()) == r and all(n==1 for n in roots.values())
    nodes = sorted(roots)
    vandermonde = sp.Matrix([[a**k for a in nodes] for k in range(r)])
    weights = list(vandermonde.inv()*sp.Matrix(ms[:r]))
    return nodes, weights, polynomial, mat


gamma, a, beta = sp.symbols('gamma a beta', positive=True)
jumps = state_jumps([a],[beta],gamma,10)
recovered_gamma, ms, cs = recover(jumps)
eq(recovered_gamma,gamma)
for k, val in enumerate(ms):
    eq(val,beta*a**k)
for n in range(2,11):
    target = sum((-1)**(n-k-2)*sp.binomial(n-k-2,k)
                 *gamma**(n-2*k-2)*beta*a**k
                 for k in range((n-2)//2+1))
    eq(cs[n],target)

# A formal moment series, independently inverted, confirms the leading
# coefficient and that each odd jump uses only already available moments.
z = sp.symbols('z')
mus = sp.symbols('m0:5')
c = [sp.Integer(0)]*12
for n in range(2,12):
    c[n] = sum((-1)**(n-k-2)*sp.binomial(n-k-2,k)
               *gamma**(n-2*k-2)*mus[k]
               for k in range((n-2)//2+1))
h = [sp.Integer(1)] + [sp.Integer(0)]*11
for n in range(1,12):
    h[n] = sp.expand(-sum(c[j]*h[n-j] for j in range(1,n+1)))
for k in range(5):
    eq(sp.diff(h[2*k+2],mus[k]),(-1)**(k+1))
    assert not (h[2*k+3].free_symbols & set(mus[k+1:]))

# Reconstruct three physical resonance branches from a separate state matrix.
nodes3 = list(map(sp.Integer,[1,4,9]))
weights3 = list(map(sp.Integer,[1,2,3]))
h3 = state_jumps(nodes3,weights3,sp.Integer(2),14)
gamma3, ms3, _ = recover(h3)
assert gamma3 == 2
assert ms3 == moments(nodes3,weights3,6)
rec_nodes, rec_weights, p3, mat3 = inverse_known_count(ms3,3)
assert rec_nodes == nodes3 and rec_weights == weights3
x = sp.symbols('x')
eq(p3,(x-1)*(x-4)*(x-9))
eq(mat3.det(),86400)
eq((hankel(ms3,3,1)-x*mat3).det(),mat3.det()*sp.prod(a-x for a in nodes3))
q3 = sp.Matrix(ms3[3:6])
eq(ms3[6]-(q3.T*mat3.inv()*q3)[0],0)

# Two-versus-three exact ambiguity through order nine; tenth jump resolves it.
nodes2 = [sp.Integer(3),sp.Integer(5)]
weights2 = [sp.Rational(1,2),sp.Rational(1,2)]
other_nodes = [sp.Integer(2),sp.Integer(4),sp.Integer(6)]
other_weights = [sp.Rational(1,8),sp.Rational(3,4),sp.Rational(1,8)]
h2 = state_jumps(nodes2,weights2,sp.Integer(1),10)
hmore = state_jumps(other_nodes,other_weights,sp.Integer(1),10)
assert h2[:10] == hmore[:10]
eq(hmore[10]-h2[10],-3)
m2, mmore = moments(nodes2,weights2,4),moments(other_nodes,other_weights,4)
assert m2[:4] == mmore[:4] == [1,4,17,76]
assert (m2[4],mmore[4]) == (353,356)
rr,ww,p2,mat2 = inverse_known_count(m2,2)
assert rr == nodes2 and ww == weights2
eq(p2,x*x-8*x+15)
q2 = sp.Matrix(m2[2:4])
delta2 = m2[4]-(q2.T*mat2.inv()*q2)[0]
deltamore = mmore[4]-(q2.T*mat2.inv()*q2)[0]
assert delta2 == 0 and deltamore == 3
eq(deltamore,sum(w*p2.subs(x,a)**2 for a,w in zip(other_nodes,other_weights)))
eq(hankel(mmore,3).det(),mat2.det()*deltamore)

# The main chapter continues its earlier resonances at stiffnesses 1 and 9.
chapter_nodes=[sp.Integer(1),sp.Integer(9)]
chapter_weights=[sp.Rational(1,2)]*2
chapter_other_nodes=[sp.Rational(1,2),sp.Integer(5),sp.Rational(19,2)]
chapter_other_weights=[sp.Rational(32,81),sp.Rational(17,81),sp.Rational(32,81)]
chapter_ms=moments(chapter_nodes,chapter_weights,4)
chapter_other_ms=moments(chapter_other_nodes,chapter_other_weights,4)
assert chapter_ms==[1,5,41,365,3281]
assert chapter_other_ms==[1,5,41,365,3349]
chapter_h=state_jumps(chapter_nodes,chapter_weights,sp.Integer(1),10)
chapter_other_h=state_jumps(chapter_other_nodes,chapter_other_weights,sp.Integer(1),10)
assert chapter_h[:10]==chapter_other_h[:10]
eq(chapter_other_h[10]-chapter_h[10],-68)
chapter_mat=hankel(chapter_ms,2)
chapter_q=sp.Matrix(chapter_ms[2:4])
eq(chapter_other_ms[4]-(chapter_q.T*chapter_mat.inv()*chapter_q)[0],68)

# Known-two lower frontier: equal moments through degree two, distinct third.
tilde_nodes = [sp.Rational(7,2),sp.Integer(6)]
tilde_weights = [sp.Rational(4,5),sp.Rational(1,5)]
htilde = state_jumps(tilde_nodes,tilde_weights,sp.Integer(1),8)
assert htilde[:8] == h2[:8]
eq(htilde[8]-h2[8],sp.Rational(3,2))
assert moments(tilde_nodes,tilde_weights,3) == [1,4,17,sp.Rational(155,2)]

# The exact nonzero determinant supports the implicit-function lower bounds.
b1,b2,a1,a2 = sp.symbols('b1 b2 a1 a2')
ph = sp.Matrix([b1*a1**k+b2*a2**k for k in range(4)])
jac = ph.jacobian([b1,a1,b2,a2])
eq(jac.det(),b1*b2*(a2-a1)**4)
numeric_jac = jac.subs({b1:sp.Rational(1,2),b2:sp.Rational(1,2),a1:3,a2:5})
assert numeric_jac[:3,:].rank() == 3
insertion_tangent = -numeric_jac.inv()*sp.Matrix([7**k for k in range(4)])
eq(numeric_jac*insertion_tangent+sp.Matrix([7**k for k in range(4)]),sp.zeros(4,1))

# Positivity is necessary: a signed fifth difference annihilates moments 0..4.
signed_nodes = list(map(sp.Integer,range(1,7)))
signed_weights = [(-1)**j*sp.binomial(5,j) for j in range(6)]
signed_moments = moments(signed_nodes,signed_weights,5)
assert signed_moments[:5] == [0]*5 and signed_moments[5] != 0

# Exact all-integer-moment identity for the positive lognormal family.
k = sp.symbols('k',integer=True,nonnegative=True)
sigma,astar,total = sp.symbols('sigma astar total',positive=True)
perturbation = total*astar**k*sp.exp(sigma**2*k*k/2-2*sp.pi**2/sigma**2)*sp.sin(2*sp.pi*k)
eq(perturbation,0)
# A numerical illustration of distinct Stieltjes transforms, not the proof.
mp.mp.dps = 60
def f_lognormal(rho):
    def integrand(y):
        base=mp.exp(-y*y/8)/(2*mp.sqrt(2*mp.pi))
        return base*(1+rho*mp.sin(mp.pi*y/2))/(1+mp.exp(y))
    return mp.quad(integrand,[-mp.inf,-16,-8,-4,0,4,8,16,mp.inf])
fplus,fminus = f_lognormal(mp.mpf('0.5')),f_lognormal(mp.mpf('-0.5'))
assert abs(fplus-fminus)>mp.mpf('1e-12')
assert abs((fplus+fminus)/2-mp.mpf('0.5'))<mp.mpf('1e-45')

# Check the contour formula against independent real quadrature away from
# x=1 as well, testing its phase and scale factors.
def transform_perturbation_numeric(sig,xvalue):
    def integrand(y):
        base=mp.exp(-y*y/(2*sig*sig))/(sig*mp.sqrt(2*mp.pi))
        return base*mp.sin(2*mp.pi*y/(sig*sig))/(xvalue+mp.exp(y))
    return mp.quad(integrand,[-mp.inf,-8*sig,-4*sig,-2*sig,0,2*sig,4*sig,8*sig,mp.inf])
def transform_perturbation_exact(sig,xvalue):
    logx=mp.log(xvalue)
    return (-mp.sqrt(2*mp.pi)/(sig*xvalue)
            *mp.exp(-(logx*logx+3*mp.pi**2)/(2*sig*sig))
            *mp.cos(mp.pi*logx/(sig*sig)))
contour_errors=[]
for sig,xvalue in [(mp.mpf(2),mp.mpf(1)),(mp.mpf(2),mp.mpf(3)),
                  (mp.mpf('1.5'),mp.mpf('0.2'))]:
    error=abs(transform_perturbation_numeric(sig,xvalue)
              -transform_perturbation_exact(sig,xvalue))
    assert error<mp.mpf('1e-45'),error
    contour_errors.append(error)

print(json.dumps({
  'status':'all resonance-moment checks passed',
  'jump_to_moment_recursion':'exact through order 10, independent state generator',
  'new_moment_entry':'m_k first enters H_(2k+2) with coefficient (-1)^(k+1)',
  'odd_jump_information':'no new stiffness moment after damping calibration',
  'three_resonance_inverse':{'nodes':[str(a) for a in rec_nodes],
       'weights':[str(b) for b in rec_weights],'hankel_determinant':str(mat3.det()),
       'annihilator':str(sp.factor(p3)),'count_certificate':0},
  'two_versus_three':{'common_moments':[str(v) for v in m2[:4]],
       'fourth_moments':[str(m2[4]),str(mmore[4])],
       'common_jumps_through_9':[str(v) for v in h2[:10]],
       'tenth_jumps':[str(h2[10]),str(hmore[10])],
       'schur_residuals':[str(delta2),str(deltamore)]},
  'known_two_lower_bound':{'first_difference_order':8,'jump_difference':str(htilde[8]-h2[8])},
  'chapter_two_versus_three':{'common_moments':['1','5','41','365'],
       'fourth_moments':['3281','3349'],'tenth_jumps':[str(chapter_h[10]),str(chapter_other_h[10])],
       'schur_residuals':[0,68]},
  'confluent_jacobian':'exact b1*b2*(a2-a1)^4',
  'positive_atom_insertion_tangent':[str(v) for v in insertion_tangent],
  'signed_measure_exception':'six signed atoms annihilate moments zero through four',
  'lognormal_moment_identity':'exact for every nonnegative integer k',
  'contour_transform_formula_max_abs_error':mp.nstr(max(contour_errors),8),
  'lognormal_transform_illustration':{'sigma':2,'astar':1,'total_strength':1,'x':1,
       'rho_plus':0.5,'F_plus':mp.nstr(fplus,35),'rho_minus':-0.5,'F_minus':mp.nstr(fminus,35)},
  'scope':'symbolic checks support written finite-rank, IFT and Hilbert-space proofs; no experiment'
},indent=2))
