# What does an instantaneous skewon mean physically?

**Checkpoint 9; 2026-12-13.** This note distinguishes a pointwise inverse
problem from a material model that can remain passive for every field history.
The passivity constraint has direct prior art [1]. The calculations below give
a self-contained field-space proof, explicit work cycles for the four spatially
invisible parameters, and a passive dispersive counterexample to extending the
instantaneous conclusion to a frequency response. No priority claim is made.

## 1. Can an invisible constitutive parameter supply energy?

The spatial nodal measurement map cannot distinguish

\[
\Delta K=\begin{pmatrix}rI_3&0\\L&-rI_3\end{pmatrix},
\qquad L^T=-L.
\tag{1}
\]

There are four parameters: one scalar \(r\) and three entries of \(L\).
Before interpreting them as hidden properties of an ordinary dielectric,
we should ask what they do to electromagnetic work.

Use the chapter's observer and orientation, with \(c=1\) and a fixed
reference admittance absorbed into the variables. Thus all electric/magnetic
variables below are consistently scaled; the displayed work has a common
positive conversion factor to physical units. Retain

\[
f=(\mathbf E,-\mathbf B),\qquad Kf=(-\mathbf H,-\mathbf D).
\tag{2}
\]

For \(K=\begin{pmatrix}A&B\\C&D\end{pmatrix}\),

\[
\mathbf D=-C\mathbf E+D\mathbf B,
\qquad \mathbf H=-A\mathbf E+B\mathbf B.
\tag{3}
\]

The bold vector \(\mathbf D\) and matrix block \(D\) are different objects.
Equivalently write

\[
\mathbf D=a\mathbf E+b\mathbf B,\qquad
\mathbf H=c\mathbf E+d\mathbf B,
\quad (a,b,c,d)=(-C,D,-A,B).
\tag{4}
\]

All matrices in Sections 1--5 are real, stationary and instantaneous at the
material point. There are no additional hidden state variables or memory terms.

## 2. Work is a one-form on the space of field values

Poynting's identity identifies the local electromagnetic power entering the
constitutive response as

\[
p=\mathbf E\cdot\dot{\mathbf D}
  +\mathbf H\cdot\dot{\mathbf B}.
\tag{5}
\]

Define the six-dimensional field-value coordinate
\(z=(\mathbf E,\mathbf B)\). Work along a field history is the line integral
of the one-form

\[
\begin{aligned}
\omega
&=\mathbf E\cdot d\mathbf D+\mathbf H\cdot d\mathbf B\\
&=\mathbf E^Ta\,d\mathbf E
 +\mathbf E^T(b+c^T)\,d\mathbf B
 +\mathbf B^Td^T\,d\mathbf B.
\end{aligned}
\tag{6}
\]

The \(d\) in this equation differentiates in *field-value space*. It is not
the spacetime exterior derivative in Maxwell's equations.

Write \(\omega=(Jz)\cdot dz\), with

\[
J=\begin{pmatrix}a^T&0\\b^T+c&d\end{pmatrix}.
\tag{7}
\]

Its exterior derivative is represented by the skew matrix
\(\Omega=J^T-J\):

\[
d\omega=\sum_{i<j}\Omega_{ij}\,dz_i\wedge dz_j.
\tag{8}
\]

Thus

\[
\boxed{d\omega=0
\iff a=a^T,\quad d=d^T,\quad b=-c^T.}
\tag{9}
\]

When these conditions hold, the cross term vanishes and

\[
\omega=dU,\qquad
U=\frac12\mathbf E^Ta\mathbf E+
  \frac12\mathbf B^Td\mathbf B.
\tag{10}
\]

The constitutive law then has a field-only energy function. A closed field
cycle returns exactly the work supplied while loading that energy.

### The geometric-algebra symmetry is the same condition

The wedge pairing in the chapter is

\[
\mathsf P=\begin{pmatrix}0&I_3\\I_3&0\end{pmatrix}.
\]

Let \(T=\operatorname{diag}(I_3,-I_3)\). Direct substitution of (3) into
(7) gives

\[
\boxed{\Omega=-T(\mathsf P K-K^T\mathsf P)T.}
\tag{11}
\]

Consequently the work one-form is closed exactly when \(K\) is wedge
self-adjoint. The wedge-antisymmetric constitutive sector is measured by the
failure of work to depend only on the endpoints of a field history.

If

\[
K_{\rm sk}=\frac12(K-\mathsf P K^T\mathsf P),
\]

then, in the declared observer's Frobenius matrix norm,

\[
\boxed{\|\Omega\|_F=2\|K_{\rm sk}\|_F.}
\tag{12}
\]

This is a matrix-norm statement. The Euclidean norm of the corresponding
two-form's independent coefficients differs by the usual factor \(\sqrt2\).

## 3. Why all-history passivity excludes a real instantaneous skewon

Assume local constitutive passivity: from a resting state, the supplied work
\(\int_0^\tau p\,dt\) is nonnegative for every smooth local field history and
every final time. This assumption concerns arbitrary source-supported histories,
not just freely propagating plane waves or one frequency.

If \(\Omega\ne0\), choose unit coordinate directions \(u,v\) with
\(u^T\Omega v\ne0\). Consider the closed field-value loop

\[
z(\theta)=\alpha(\cos\theta-1)u+\beta\sin\theta\,v,
\qquad 0\leq\theta\leq2\pi.
\tag{13}
\]

It starts and ends at zero, and direct integration gives

\[
\boxed{W_{\rm loop}=\pi\alpha\beta\,u^T\Omega v.}
\tag{14}
\]

Reverse its orientation. Its endpoints remain zero but its work changes sign.
One orientation therefore extracts positive net energy from a response with no
remaining field energy or internal state. Its amplitudes can be arbitrarily
small. Repeating that cycle also contradicts any fixed finite allowance for
initial stored energy. Hence passivity requires \(\Omega=0\).

Smoothness is not a loophole: choose a monotone \(\theta(t)\) flat at the
endpoints. This makes the history smooth at rest and preserves its line integral.

With (9) established, straight loading histories with \(\mathbf B=0\) or
\(\mathbf E=0\) further require \(a\succeq0\) and \(d\succeq0\).
Conversely these conditions make (10) nonnegative for every field value.
Therefore, for this stationary instantaneous model,

\[
\boxed{
\text{local all-history passivity}
\iff
\mathsf P K=K^T\mathsf P,\quad -C\succeq0,\quad B\succeq0.
}
\tag{15}
\]

The implication concerning the instantaneous coefficients is an established
result: Karlsson and Kristensson prove it even in a wider time-domain model
with regular causal memory kernels [1, Theorem 4.1 and Appendix D]. Equation
(15) is the memory-free specialization with its elementary converse.

### Are arbitrary local field histories Maxwell-compatible?

At a chosen origin, prescribed smooth histories \(\mathbf E_0(t)\) and
\(\mathbf B_0(t)\) can be embedded locally using a vector potential

\[
\mathbf A(x,t)=\frac12\mathbf B_0(t)\times x
 -\int^t\mathbf E_0(s)\,ds,\qquad \phi=0.
\tag{16}
\]

This gives

\[
\mathbf B(x,t)=\mathbf B_0(t),\qquad
\mathbf E(x,t)=\mathbf E_0(t)-\frac12\dot{\mathbf B}_0(t)\times x.
\]

The homogeneous Maxwell equations hold. The sourced equations determine the
electric sources for the chosen material. This supports the local constitutive
test; it does not assert boundary controllability with sources prescribed
independently of an unknown material. Measuring a work loop also requires
excitation or power information beyond the pointwise field/source data of the
nodal reconstruction problem.

## 4. Four invisible parameters become four oriented work areas

Write \(Lv=\ell\times v\). The perturbation (1) gives

\[
\Delta\mathbf D=-L\mathbf E-r\mathbf B,
\qquad \Delta\mathbf H=-r\mathbf E.
\tag{17}
\]

Its additional closed-cycle work is

\[
\boxed{
\Delta W=-\oint\mathbf E\cdot L\,d\mathbf E
         -2r\oint\mathbf E\cdot d\mathbf B.
}
\tag{18}
\]

The first term measures an oriented area swept out by the electric field.
The second measures a mixed electric/magnetic area. Neither can be inferred
from the endpoints alone.

For a right-oriented coordinate triple \((e_j,e_k,e_i)\), choose

\[
\mathbf E=a[(\cos\theta-1)e_j+\sin\theta\,e_k],\quad
\mathbf B=0.
\]

Then

\[
\Delta W_i=2\pi a^2\ell_i,\qquad i=1,2,3.
\tag{19}
\]

For a fourth loop use

\[
\mathbf E=a(\cos\theta-1)e_1,\qquad
\mathbf B=b\sin\theta\,e_1.
\]

The electric path is one-dimensional, so the \(L\) term vanishes, and

\[
\Delta W_4=-2\pi ab\,r.
\tag{20}
\]

These four scalar work differences reconstruct the four parameters. They apply
after subtracting any already-known constitutive contribution, or directly
when the rest of the response is wedge self-adjoint and hence has zero
closed-cycle work. They are an alternative measurement model, not a replacement
for the minimal current-and-jet count.

For \(b=a\), errors \(\delta W_s\) propagate exactly as

\[
\|\delta K\|_F^2
=\frac{2\sum_{i=1}^3|\delta W_i|^2+6|\delta W_4|^2}
       {4\pi^2a^4},
\qquad
\|\Delta K\|_F^2=2|\ell|^2+6r^2.
\tag{21}
\]

Thus even a very small real instantaneous blind skewon has a local cyclic-work
signature that is incompatible with the all-history passivity model. Its
invisibility to spatial nodal data is not invisibility to every experiment.

## 5. Wedge symmetry is not ordinary reciprocity

The work condition in (9) has \(b=-c^T\). Conventional local Lorentz
reciprocity in these \((\mathbf E,\mathbf B)\) variables instead has
\(b=c^T\), alongside symmetric \(a,d\); the full time-domain treatment
also constrains the memory kernels [1, Theorem 6.1].

For example, the axion-shifted vacuum map

\[
K=\begin{pmatrix}\alpha I&I\\-I&\alpha I\end{pmatrix}
\]

gives \(\mathbf D=\mathbf E+\alpha\mathbf B\),
\(\mathbf H=\mathbf B-\alpha\mathbf E\). It satisfies the work condition
and stores the usual positive quadratic energy, while the stated reciprocity
condition fails when \(\alpha\ne0\).

In contrast, the pure \(r\) perturbation of vacuum in (1) has
\(b=c=-rI\). It satisfies this reciprocity algebra but fails all-history
instantaneous passivity through (20). A reciprocity label cannot replace a
work calculation or a precise constitutive-model assumption.

## 6. Passive memory restores a spatially invisible frequency response

Does passivity alone resolve the phasor ambiguity? No: a passive causal medium
can have a transpose-antisymmetric frequency response because it has internal
state and memory.

Here is an explicit construction. Let \(p(t)\in\mathbb R^3\) obey

\[
\ddot p+\gamma\dot p+\omega_0^2p+\Omega_g\,e_3\times\dot p=g\mathbf E,
\quad \gamma\geq0,\quad \omega_0>0,
\tag{22}
\]

and take

\[
\mathbf D=\varepsilon_\infty\mathbf E+gp,
\qquad \mathbf H=\mu^{-1}\mathbf B,
\quad\varepsilon_\infty,\mu>0.
\tag{23}
\]

The internal gyroscopic term does no work because
\(\dot p\cdot(e_3\times\dot p)=0\). Multiplying (22) by \(\dot p\)
therefore gives the exact energy identity

\[
\begin{aligned}
\mathbf E\cdot\dot{\mathbf D}+\mathbf H\cdot\dot{\mathbf B}
&=\frac{d}{dt}\left[
\frac{\varepsilon_\infty}{2}|\mathbf E|^2+
\frac{1}{2\mu}|\mathbf B|^2+
\frac12|\dot p|^2+\frac{\omega_0^2}{2}|p|^2\right]
+\gamma|\dot p|^2.
\end{aligned}
\tag{24}
\]

With zero initial internal state the medium is passive. Solving the ODE
retarded from that state makes it causal. For \(\gamma>0\), its zero-input
state is asymptotically stable; the energy derivative is nonpositive and its
largest invariant zero-dissipation set is \(p=\dot p=0\).

For the convention \(e^{-i\omega t}\), set

\[
z=\omega_0^2-\omega^2-i\gamma\omega,
\qquad C_3v=e_3\times v.
\]

Then the electric susceptibility is

\[
\chi_{\Omega_g}(\omega)=g^2(zI-i\omega\Omega_g C_3)^{-1}.
\tag{25}
\]

On the transverse two-dimensional plane its symmetric and skew parts are

\[
\chi_{\Omega_g}^{\rm sym}
=\frac{g^2z}{z^2-\omega^2\Omega_g^2}I_2,
\qquad
\chi_{\Omega_g}^{\rm sk}
=\frac{i g^2\omega\Omega_g}{z^2-\omega^2\Omega_g^2}C_3.
\tag{26}
\]

The longitudinal susceptibility is \(g^2/z\). At \(\gamma=0\) and a real
frequency away from a pole, the response is Hermitian but generally not
transpose symmetric. Hermitian and wedge self-adjoint conditions are different.

More strongly, consider the two passive causal models with bias parameters
\(+\Omega_g\) and \(-\Omega_g\), using \(\gamma>0\) if desired. Their
symmetric response is identical and their antisymmetric response changes sign:

\[
\chi_{\Omega_g}-\chi_{-\Omega_g}
=\frac{2ig^2\omega\Omega_g}{z^2-\omega^2\Omega_g^2}C_3.
\tag{27}
\]

Their constitutive maps therefore differ by

\[
K_{\Omega_g}(\omega)-K_{-\Omega_g}(\omega)
=\begin{pmatrix}0&0\\
-(\chi_{\Omega_g}-\chi_{-\Omega_g})&0\end{pmatrix},
\tag{28}
\]

which lies exactly in the spatial nodal kernel. All local full-phasor-node
first-jet measurements at that frequency give the same response for the two
maps. This is a pointwise measurement-map statement, not equality of their
complete boundary scattering experiments or all nonnodal measurements.

Equation (28) holds at every frequency where the responses are defined; with
\(\gamma>0\), there are no real-frequency poles. Consequently a frequency
sweep restricted to this same local full-phasor-node first-jet data still cannot
distinguish the two bias signs, even when the candidate responses must be
causal and passive. The missing information is not supplied merely by adding
frequencies to a measurement geometry that remains blind to it.

Thus three statements can hold together: the medium is passive, the material
has memory, and spatial phasor-node measurements miss a constitutive response.
At an instantaneous field zero, the internal variables \(p,\dot p\) need
not vanish. Applying the memory-free nodal product rule to this model would
discard real state information.

The [transient-control and memory note](transient-control-and-memory.md) gives
an even simpler passive scalar Debye example with a vanishing entire field
first jet but a nonzero source caused by the retained material state. Memory
can invalidate the instantaneous nodal formula without any gyrotropic response.

## 7. What the skewon literature does and does not establish here

Ni separates skewon tensors into metric-dependent Type I and Type II classes
and studies attenuation/amplification in a weak-field propagation expansion
[2]. The reported absence of a first-order attenuation signature for Type II
does not prove local passivity for all imposed field histories. Itin examines
skewon-modified characteristic surfaces and exceptional propagation regimes
[3]. A real wave root or a characteristic cone is likewise a different test
from (15).

Our four-dimensional spatial kernel should not simply be labeled Type II.
The \(3\times3\) matrix \(L\) being skew does not by itself identify the
metric-raised \(4\times4\) skewon tensor used in that classification. No
type assignment is needed for the work proof.

The practical conclusion is conditional and useful. If the medium is known
to satisfy the stationary real instantaneous all-history-passive model, the
four skewon directions are excluded by that physical prior. If temporal data
appear to reveal them, one should test the model's memory, external pumping,
state reproducibility and calibration assumptions. With memory admitted,
passivity alone does not remove the frequency-domain ambiguity, as (22)--(28)
demonstrate.

## Verification and sources

[check_skewon_physical_scope.py](check_skewon_physical_scope.py) verifies the
work-curvature identity, all four oriented loop integrals, Frobenius norm,
gyroscopic energy cancellation, susceptibility inverse and opposite-bias
spatial-kernel counterexample with exact symbolic algebra.

1. A. Karlsson and G. Kristensson, [Constitutive relations, dissipation and
   reciprocity for the Maxwell equations in the time domain](https://lup.lub.lu.se/record/530161),
   TEAT-7005, revised 1999; published in *Journal of Electromagnetic Waves and
   Applications* **6**, 537--551 (1992), DOI
   [10.1163/156939392X01309](https://doi.org/10.1163/156939392X01309).
   [Author-hosted full report](https://lup.lub.lu.se/search/files/6159690/624834.pdf),
   especially Theorem 4.1, Appendix D and Theorem 6.1.
2. W.-T. Ni, [Skewon field and cosmic wave propagation](https://arxiv.org/abs/1312.3056),
   *Physics Letters A* **378**, 1217--1223 (2014), DOI
   [10.1016/j.physleta.2014.02.039](https://doi.org/10.1016/j.physleta.2014.02.039).
   Its perturbative scope is explicit in Sections 4 and 6.
3. Y. Itin, [On skewon modification of the light cone structure](https://arxiv.org/abs/1407.6722),
   *Physical Review D* **91**, 085002 (2015), DOI
   [10.1103/PhysRevD.91.085002](https://doi.org/10.1103/PhysRevD.91.085002).
