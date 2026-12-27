# A two-spin experiment with unit contrast

[Protocol](witness.md) · [Why three intervals fail](three.md) · [Check the numbers](../verification/README.md)

Take a probe qubit with $`H=I\otimes A+Z\otimes B`$. Prepare the two eigenstates of $`X`$, read $`X`$ and use $`Q=e^{-i\pi X/4}`$ before the central pulse and $`Q^\dagger`$ after it. Average over the four Pauli choices in the middle. All four free intervals have the same duration $`t`$.

## A short calculation

Define $`U_\pm=e^{-it(A\pm B)}`$. After the first interval the coefficient of the probe's $`Y`$ in the evolved $`X\otimes I`$ is

```math
J=\frac{U_-U_+^\dagger-U_+U_-^\dagger}{2i}.
```

The first rotation sends $`Y`$ to $`Z`$. Only this population term contributes to the normalized probe trace after the second interval. Thus

```math
F(t)=\tfrac12(U_+J U_+^\dagger-U_-J U_-^\dagger).
```

The [third-order formula](witness.md) gives $`F_3=-2[B,[A,B]]`$ because $`Q[Z,X]Q^\dagger=2iZ`$. The observable contrast starts at

```math
W(t)=-4t^6\tau_d([B,[A,B]]^2)+O(t^8).
```

This one pulse choice works at sufficiently short times for every noncommuting pair $`A,B`$ in any finite bath dimension.

## Exact peak

Use a second qubit with $`A=aX`$ and $`B=bZ`$. Let $`r=\sqrt{a^2+b^2}`$, $`c=\cos(rt)`$ and $`u=\sin(rt)/r`$ with its continuous value at zero. Multiplying $`U_\pm=cI-iu(aX\pm bZ)`$ gives $`J=2bcuZ-2abu^2Y`$ and

```math
F(t)=8ab^2cu^3 X,\qquad
W(t)=-64a^2b^4c^2u^6 .
```

The two terms in $`J`$ contribute equally to $`F`$. In particular $`a=1`$, $`b=\sqrt 2`$ and $`t=\pi/(3\sqrt 3)`$ give $`W=-1`$. This saturates the range of the signed readout. At $`rt=\pi`$ the same Hamiltonian gives no signal because both conditional propagators are scalar. A single zero at a preselected time cannot establish classicality.

## A drift that changes the diagnosis

Equations (29)–(30) of [White et al.](https://doi.org/10.22331/q-2025-04-08-1695) include the choice $`A=\omega_L Z`$, $`B=g(X+Z)`$. The interaction alone has a product eigenbasis. The full drift does not preserve the bath axis of the interaction when $`\omega_L g\ne 0`$. Substitution gives

```math
W(t)=-128\omega_L^2 g^4 t^6+O(t^8).
```

Thus in the maximally mixed product setting a fixed random history of probe channels cannot explain all pulse programs for this Hamiltonian. The calculation tests the extension from diagonalizing an interaction to simulating the full drift. It makes no claim about the outcome of the paper's particular restricted XY4 reconstruction, or about entanglement of its process tensor.
