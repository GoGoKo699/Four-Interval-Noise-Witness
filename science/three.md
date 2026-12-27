# One classical law for every three-interval program

[Theorem](model.md) · [Four-interval contrast](witness.md) · [Two spins](spin.md)

An experimenter can run as many pulse pairs as desired on a fixed three-interval schedule. The following construction matches all the resulting qubit channels with **one** probability distribution. Matching only individual experiments separately would leave a different distribution for each pulse pair and would give no lower bound.

## Remove the bath frame

Allow an arbitrary pair of conditional bath unitaries $`(V_j,U_j)`$ on the two computational states of the qubit during each interval. These include static pure dephasing with arbitrary interval lengths. Start with the bath in $`I_d/d`$. Set

```math
L_0=I,\quad L_j=V_j L_{j-1},\quad
W_j=L_{j-1}^\dagger V_j^\dagger U_j L_{j-1}.
```

Moving into this frame replaces the two blocks by $`I,W_j`$. Bath frame changes commute with all probe pulses and the last one disappears under the partial trace.

Take orthonormal eigenvectors $`p_i`$ of $`W_1`$ and $`r_k`$ of $`W_3`$, with eigenvalues $`z_{1i}`$ and $`z_{3k}`$. Degeneracies allow any choice of orthonormal eigenbasis. Write

```math
x_{ki}=\langle r_k|p_i\rangle,\qquad
y_{ki}=\langle r_k|W_2|p_i\rangle .
```

Resolve the initial mixed bath in the first basis and trace out the last in the second basis. With $`D(z)=\mathrm{diag}(1,z)`$ and arbitrary intervening pulses $`Q,T`$, the resulting Kraus matrices are

```math
\frac1{\sqrt d}\,D(z_{3k})\, T\,
\mathrm{diag}(x_{ki},y_{ki})\, Q\,D(z_{1i}).
```

The middle diagonal matrix need not be proportional to a unitary. This is the obstacle to reading the Kraus representation itself as a random phase law.

## Replace the middle block

For each pair write $`x=x_{ki}, y=y_{ki}`$. Draw that pair with probability $`p_{ik}=(|x|^2+|y|^2)/(2d)`$. Both overlap matrices are unitary, so the probabilities sum to one. Skip pairs of zero probability. Keep the two outer phases and draw a unit-modulus middle phase with conditional mean

```math
m_{ik}=\frac{\overline{x}y}{d p_{ik}}.
```

Its modulus is at most one by the arithmetic–geometric mean inequality. If $`m_{ik}=\rho e^{i\theta}`$, take the phases $`e^{i(\theta\pm\arccos\rho)}`$ with equal probabilities. At zero mean choose any opposite pair. The model has at most $`2d^2`$ atoms. It depends only on the three free interactions.

## Why the replacement works

Compare the original and random middle maps **including their weights**. On off-diagonal inputs the lower-left multiplier is $`y\overline{x}/d`$ in both, and the upper-right multiplier is its conjugate. On the span of $`I,Z`$, the original minus random maps send

```math
I\longmapsto h Z,\qquad Z\longmapsto h I,\qquad
h=\frac{|x|^2-|y|^2}{2d}.
```

For a traceless input, each preceding pulse and phase preserves tracelessness. The only discrepancy is a multiple of the identity. Subsequent unitaries keep it scalar, and the sum of scalar discrepancies vanishes because both overall channels preserve trace. For the identity input both overall channels are unital. Indeed the actual joint unitary preserves a maximally mixed probe and bath, and every random-phase program preserves the probe identity. Equality on this operator basis proves equality for every input and terminal measurement.

Inserting identity interactions also covers shorter grids. Combine this simulation with the [noncommuting spin example](spin.md) to get the sharp worst-case lower bound. The argument relies on unitary interleavings. A measurement record or an operation converting identity to polarization can retain information that the proof discards.

## What changes if the grid changes?

The construction makes no joint assertion about laws on different grids. For a scalar classical field whose accumulated phase must be consistent across times, even two intervals per trial can suffice when many schedules are compared.

For static qubit dephasing let $`H_\pm=A\pm B`$. Prepare a computational eigenstate, wait until time $`u`$, rotate to an equatorial state and measure both transverse components in separate trials at $`v`$. The unchanged mixed bath gives the complex coherence

```math
C(v-u)=\tau_d(e^{iH_-(v-u)}e^{-iH_+(v-u)}).
```

A common classical phase $`z(t)`$ starting at one must therefore have $`\mathbb E[z(v)\overline{z(u)}]=C(v-u)`$, up to the common phase convention. Spectral resolution of both Hamiltonians writes $`C`$ as a finite positive mixture of exponentials. The weights are squared eigenbasis overlaps divided by $`d`$.

Sample successive multiples of a small step $`h`$. The covariance matrix is supported on the span of the sampled exponentials. Every vector in its kernel has zero mean squared inner product with the random phase vector, so that vector lies in the span almost surely. Choose $`h`$ small enough to avoid aliasing among frequencies and their distinct differences. Use at least three time points and at least as many as there are distinct differences, including zero. The squared modulus of each realization is constant one. Vandermonde independence makes every nonzero difference coefficient vanish. If two or more frequencies were active in a realization, the difference between the highest and lowest active frequencies would have a unique nonzero coefficient. Hence every realization uses just one frequency and equal adjacent increments cancel perfectly in a spin echo.

The quantum echo instead has real coherence $`1-\|[e^{-ihH_+},e^{-ihH_-}]\|_2^2/2`$, with normalized Hilbert–Schmidt norm. This follows by taking the squared distance between the two conditional products in opposite orders. Their commutator has a nonzero quadratic term when $`[A,B]\ne 0`$. The contradiction uses data from **different** timing grids and a common scalar field, outside the lower bound above.
