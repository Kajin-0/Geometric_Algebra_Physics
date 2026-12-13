import sympy as s
I=s.I; eye=s.eye(2); X=s.Matrix([[0,1],[1,0]]); Y=s.Matrix([[0,-I],[I,0]]); Z=s.diag(1,-1); basis=(X,Y,Z)
n=0
def ck(a,b):
 global n
 d=a-b
 assert all(s.simplify(s.expand(x))==0 for x in d) if isinstance(d,s.MatrixBase) else s.simplify(s.expand(d))==0,(a,b)
 n+=1
def v(r):return sum((r[j]*basis[j] for j in range(3)),s.zeros(2))
def rho(r):return (eye+v(r))/2
r,t,m=[s.Matrix(s.symbols(k+'0:3',real=True)) for k in ('r','t','m')]
R=rho(r); T=rho(t); M=v(m)
ck(R.H,R);ck(s.trace(R),1);ck(R.det(),(1-r.dot(r))/4);ck(s.trace(R**2),(1+r.dot(r))/2);ck(R**2-R,(r.dot(r)-1)*eye/4)
ck(s.trace(R*M),r.dot(m));ck(s.trace(R*rho(m)),(1+r.dot(m))/2)
ck((R-T)**2,(r-t).dot(r-t)*eye/4)
ck(s.trace((R-T)*rho(m)),(r-t).dot(m)/2)
ck(s.trace(R*T),(1+r.dot(t))/2)
D=(R+Z*R*Z)/2; rz=s.Matrix([0,0,r[2]])
ck(D,rho(rz));ck((R-D)**2,(r[0]**2+r[1]**2)*eye/4);ck(s.trace(R**2-D**2),(r[0]**2+r[1]**2)/2)
ck((D+Z*D*Z)/2,D)
p=s.symbols('p',real=True); mix=p*R+(1-p)*T; avg=p*r+(1-p)*t
ck(mix,rho(avg));ck(p*r.dot(r)+(1-p)*t.dot(t)-avg.dot(avg),p*(1-p)*(r-t).dot(r-t))
a,b,c,d=s.symbols('a b c d',real=True); U=a*eye+I*(b*X+c*Y+d*Z); N=a*a+b*b+c*c+d*d; ket=U*s.Matrix([1,0]);ck(ket,s.Matrix([a+I*d,-c+I*b]));ck(U.H*U,N*eye);ck(U*Z*U.H,2*ket*ket.H-N*eye)
for j in range(3):ck(s.trace(R*basis[j]),r[j])
ck((rho(s.Matrix([1,0,0]))+rho(s.Matrix([-1,0,0])))/2,eye/2)
ck((rho(s.Matrix([0,0,1]))+rho(s.Matrix([0,0,-1])))/2,eye/2)
ck(s.trace(rho(s.Matrix([1,0,0]))*rho(s.Matrix([0,0,1]))),s.Rational(1,2))
ck(s.trace(rho(s.Matrix([1,0,0]))**2),1)
ck(s.trace((eye/2)**2),s.Rational(1,2))
ck(s.trace(rho(s.Matrix([1,0,0]))*(eye/2)),s.Rational(1,2))
ck(s.trace(rho(s.Matrix([s.Rational(3,5),0,s.Rational(4,5)]))**2),1)
ck(s.trace(rho(s.Matrix([0,0,s.Rational(4,5)]))**2),s.Rational(41,50))
print(f'PASS: {n} exact symbolic identities')
