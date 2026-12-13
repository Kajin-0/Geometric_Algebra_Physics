"""Exact algebra and examples for resonance-response-envelopes.md."""
import sympy as s
from itertools import product

def eq(u,v):
    assert s.simplify(u-v)==0, (u,v)

def lower(m,r,x):
    h=s.Matrix(r,r,lambda i,j:m[i+j])
    k=s.Matrix(r,r,lambda i,j:m[i+j+1])
    v=s.Matrix(m[:r])
    return s.factor((v.T*(x*h+k).inv()*v)[0])

a,x=s.symbols('a x',positive=True)
L=s.symbols('L',nonnegative=True)
c=s.symbols('c0:3',real=True)
p=sum(c[j]*a**j for j in range(3))
ell=2*p-(x+a)*p**2
up=(1-(a-L)*ell)/(x+L)
eq(1/(x+a)-ell,(1-(x+a)*p)**2/(x+a))
eq(up-1/(x+a),(a-L)*(1-(x+a)*p)**2/((x+L)*(x+a)))
print('PASS 1: exact lower and support-floor upper square certificates')

B,mean,var=s.symbols('B mean var',positive=True)
m=[B,B*mean,B*(mean**2+var)]
nu=[m[j+1]-L*m[j] for j in range(2)]
lo=lower(m,1,x);up=s.factor((B-lower(nu,1,x))/(x+L));d=mean-L
eq(lo,B/(x+mean))
eq(up,B/(x+L)*(1-d*d/(d*(x+mean)+var)))
eq(up-lo,B*var*d/((x+L)*(x+mean)*(d*(x+mean)+var)))
high=mean+var/d;wlow=var/(var+d*d)
for j in range(3): eq(B*(wlow*L**j+(1-wlow)*high**j),m[j])
eq(B*(wlow/(x+L)+(1-wlow)/(x+high)),up)
print('PASS 2: mean/variance formulas, gap and positive Radau extremizer')

nodes=[s.Integer(2),s.Integer(5),s.Integer(11)]
weights=[s.Rational(1,6),s.Rational(1,3),s.Rational(1,2)]
mom=[sum(w*t**j for w,t in zip(weights,nodes)) for j in range(6)]
actual=sum(w/(x+t) for w,t in zip(weights,nodes))
shifted=[mom[j+1]-mom[j] for j in range(5)]
los=[lower(mom,r,x) for r in (1,2)]
ups=[s.factor((mom[0]-lower(shifted,r,x))/(x+1)) for r in (1,2)]
for gap in [actual-v for v in los]+[v-actual for v in ups]+[los[1]-los[0],ups[0]-ups[1]]:
    num,den=s.fraction(s.factor(gap))
    assert all(v>=0 for v in s.Poly(num,x).all_coeffs())
    assert all(v>0 for v in s.Poly(den,x).all_coeffs())
for val,target in zip(los+[actual]+ups,[s.Rational(2,21),s.Rational(1021,9316),s.Rational(31,280),s.Rational(157,1304),s.Rational(3521,31685)]):
    eq(val.subs(x,3),target)
eq(lower(mom,3,x),actual)
h=s.Matrix(2,2,lambda i,j:mom[i+j]);k=s.Matrix(2,2,lambda i,j:mom[i+j+1])
cc=(x*h+k).inv()*s.Matrix(mom[:2]);pp=cc[0]+cc[1]*a
eq(sum(w*(2*pp-(x+a)*pp**2).subs(a,t) for w,t in zip(weights,nodes)),los[1])
print('PASS 3: rational envelopes, nesting, rank-three exactness and projection')

fixed=[s.Integer(1),s.Integer(5),s.Integer(41)];eps=s.Rational(1,1000)
lp=s.Rational(11,36)-a/36
upoly=s.Rational(119,200)-a/10+a*a/200
def value(poly,mm): return sum(s.expand(poly).coeff(a,j)*mm[j] for j in range(3))
def error(poly): return eps*sum(abs(s.expand(poly).coeff(a,j)) for j in range(3))
eq(value(lp,fixed),s.Rational(1,6));eq(value(upoly,fixed),s.Rational(3,10))
eq(error(lp),s.Rational(1,3000));eq(error(upoly),s.Rational(7,10000))
for signs in product((-1,1),repeat=3):
    pert=[fixed[j]+signs[j]*eps for j in range(3)]
    for poly in (lp,upoly): assert abs(value(poly,pert)-value(poly,fixed))<=error(poly)
print('PASS 4: deterministic moment-noise allowances and all interval corners')

t=s.symbols('t',positive=True)
z=mean+var/(mean-t);wt=var/(var+(mean-t)**2)
for j in range(3): eq(B*(wt*t**j+(1-wt)*z**j),m[j])
static=B*(wt/t+(1-wt)/z)
eq(s.limit(t*static,t,0,dir='+'),B*var/(var+mean**2))
assert s.limit(static,t,0,dir='+')==s.oo
print('PASS 5: fixed positive moments and unbounded static susceptibility')

laplace=s.symbols('s',positive=True)
for lv,uv in zip(los,ups):
    gf=1/(laplace*(1+actual.subs(x,3)))
    gl=1/(laplace*(1+uv.subs(x,3)))
    gu=1/(laplace*(1+lv.subs(x,3)))
    assert s.simplify(laplace*(gf-gl))>0
    assert s.simplify(laplace*(gu-gf))>0
print('PASS 6: normalized Maxwell Laplace-response interval')
print('All 6 exact envelope verification groups passed.')
