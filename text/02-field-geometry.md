# 2. Squaring a field

**Core route.** Read §§2.1–2.2 and the physical rest-frame construction in
§2.3; the projector algebra supplies a deeper derivation. Keep nullity,
positive energy and local observer choice distinct. Continue to
[Changing a field](03-modulation.md).

A pure light wave transports energy at \(c\), whereas the static field of a capacitor does not. Is there a single algebraic operation that distinguishes these behaviors, without assuming a plane wave or an electrostatic geometry?

## 2.1 The square of the electromagnetic bivector

Use the conventions of [Chapter 1](01-one-field.md). Since \(I\) commutes with relative vectors, the cross terms in the square give the symmetric product:

$$F^2=p+Iq,\qquad p=E^2-c^2B^2,\quad q=2c\mathbf E\cdot\mathbf B.$$

Both \(p\) and \(q\) are Lorentz invariants for proper Lorentz transformations (the latter is a pseudoscalar under orientation reversal). In the complex bivector representation, the inverse exists precisely when \(p^2+q^2>0\):

$$F^{-1}=F\frac{p-Iq}{p^2+q^2}.$$

A nonzero field with \(F^2=0\) is called null. Its electric and magnetic fields are orthogonal and \(E=cB\).

## 2.2 From algebra to energy transport

In SI units let

$$u=\frac{\epsilon_0}{2}(E^2+c^2B^2),\qquad \mathbf S=\epsilon_0c^2\mathbf E\times\mathbf B.$$

Direct expansion using the vector identity for the squared cross product gives

$$\boxed{\chi^2=u^2-\frac{|\mathbf S|^2}{c^2}=\frac{\epsilon_0^2}{4}(p^2+q^2).}$$

The quantity \(\chi\ge0\) is the proper electromagnetic energy density. For nonzero fields, define \(v_E=|\mathbf S|/u\). Then \(0\le v_E\le c\), and

$$F^2=0\quad\Longleftrightarrow\quad v_E=c.$$

The nilpotent elements of the electromagnetic algebra correspond exactly to local light-speed energy flow. This is not a statement about a global pulse velocity or information transport in an arbitrary material.

## 2.3 Squaring energy transport itself

The stress-energy map is

$$T(a)=\frac{\epsilon_0}{2}Fa\widetilde F$$

for a spacetime vector \(a\). In the laboratory frame \(T(\gamma_0)=u\gamma_0+(S^i/c)\gamma_i\). The map contains energy, momentum and stress; it is not simply multiplication by an energy density.

Apply it twice. Since the reverse of \(F^2\) is \(F^2\), and \(I\) anticommutes with vectors,

$$T^2(a)=\frac{\epsilon_0^2}{4}(p+Iq)a(p+Iq)=\chi^2 a.$$

This is the algebraic Rainich identity. When \(\chi>0\) the operators

$$P_\pm=\tfrac12(\mathrm{Id}\pm T/\chi)$$

are complementary projectors. The positive-eigenvalue plane contains timelike observers; normalize \(P_+(\gamma_0)\) to construct one. Its velocity relative to the laboratory is

$$\boxed{\mathbf v_{\rm rest}=\frac{\mathbf S}{u+\chi}.}$$

In that observer's frame, the Poynting vector vanishes locally, and the energy density is \(\chi\). This is the particular boost along the original Poynting vector, not a unique rest observer. Other boosts along the common electric/magnetic axis are possible.

If \(v_E=0.8c\), the corresponding boost is \(0.5c\). If the field is nonzero and null, \(\chi=0\) and the construction is singular: no timelike observer has zero energy flux.

### Try it

- Evaluate \(F^2\), \(\chi\) and the rest-frame speed for a pure electric field, a pure magnetic field, and crossed fields with \(E=2cB\).
- Derive the projector identities directly from \(T^2=\chi^2\mathrm{Id}\).
- Why does a null field have no rest frame even though its proper energy density vanishes?

These identities are established physics. The important discovery method is to ask what squaring an object reveals and what happens when its square vanishes.

