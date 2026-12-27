# A noise history that must work for every pulse

A single channel observed at a single time can hide how the environment responds to the probe. Even an entire set of pulse experiments might admit a common description by random fields. The issue is whether one distribution makes the right predictions for **all** choices of input, pulses and final observable on the same grid.

## Two models

The probe has dimension $`s\ge 2`$, the bath dimension $`d\ge 1`$. Each trial begins in $`\rho\otimes I_d/d`$. The same Hermitian Hamiltonian $`H`$ generates every free interval via $`U_t=e^{-itH}`$, in units with $`\hbar=1`$. The laboratory chooses the initial density operator, applies instantaneous unitaries to the probe at the interior grid points and performs one terminal probe measurement. There are no auxiliary systems, intermediate measurements, coupling switches or bath operations. The pulse choices can be randomized and their labels retained. All trials count.

A classical common cause draws a label before the trial, independently of the preparation, pulses and readout. Given the label it applies a sequence of completely positive trace-preserving (CPTP) maps on the probe, one per free interval, interleaved with the actual pulses. The maps can differ and their joint law is arbitrary. This includes random Hamiltonians with correlations and nonunital channel sequences. It excludes records updated from probe measurements that influence later maps. It also excludes learning the selected program in advance.

We allow a separate classical law for each grid. All tests on that grid must share the law, including runs in which an interior pulse is the identity. We compare exact outcome distributions. [Finite data](sensitivity.md) require a nonzero separation and a confidence specification.

## Theorem

The following conditions are equivalent.

1. There is one orthonormal bath basis in which
   $`H=\sum_\lambda H_\lambda\otimes |\lambda\rangle\langle\lambda|`$.
2. Every finite timing grid admits a classical common cause.
3. For every sufficiently small positive $`t`$, the grid with four intervals of length $`t`$ admits a classical common cause.

If the first condition fails, one fixed choice of the two inputs, outer rotation and readout gives a nonzero averaged contrast for **all sufficiently small positive** $`t`$. Zeros at other, isolated times are possible. A grid chosen in advance at a revival can miss the effect completely.

Four is the smallest interval count that works uniformly over finite dimensions. In particular, there exist nonclassical qubit dephasing Hamiltonians for which **each** fixed grid of at most three intervals, of any lengths, has a joint random-phase model. This worst-case assertion leaves room for detection in fewer intervals for other systems.

## Decomposition and proof route

Write $`\tau_s=\mathrm{Tr}_S/s`$ and $`\tau_d=\mathrm{Tr}_E/d`$, also for normalized partial traces. Choose an orthonormal traceless Hermitian basis $`S_i`$ with $`\tau_s(S_{i}S_{j})=\delta_{ij}`$. With $`N=s^2-1`$ write

```math
H=I_s\otimes A+\sum_{i=1}^N S_i\otimes B_i .
```

Here $`A=\tau_s(H)`$ and $`B_i=\tau_s[(S_i\otimes I_d)H]`$. The coefficients are Hermitian. The first condition is precisely mutual commutation of these bath matrices, by simultaneous diagonalization. This criterion includes the free bath drift $`A`$. When it holds, draw the bath label uniformly and evolve by the corresponding system Hamiltonian in every interval. That proves the first implication, and restriction gives the second.

The [return experiment](witness.md) proves the converse by exhibiting a contrast that vanishes on every preselected channel trajectory. The [three-interval proof](three.md) constructs one distribution for the full family of shorter qubit experiments. The [spin example](spin.md) puts both statements in the same laboratory setting.

## What the signal means

Information about the chosen input can survive outside a fully randomized probe and change the mean terminal result. This rejects common causes in the specified model. Classical feedforward can also carry information across a break. For example, a device could record a measurement of the incoming probe and prepare the corresponding eigenstate after the break. Thus the contrast by itself does not certify entanglement or a minimum dimension of quantum storage. See the [comparison with stronger intervention models](../references/RELATED_WORK.md).
