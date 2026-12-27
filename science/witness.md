# How information returns through the bath

[Theorem and assumptions](model.md) · [Sharpness](three.md) · [Sensitivity](sensitivity.md)

Choose a traceless Hermitian probe operator $`M`$ of norm at most one and a unitary $`Q`$. Prepare $`(I\pm M)/s`$ with equal probability. Apply in time order

```math
U_t,\quad Q,\quad U_t,\quad P,\quad U_t,\quad Q^\dagger,\quad U_t .
```

Only the free propagator acts jointly. Read $`M`$ at the end and multiply the result by the initial sign. The mean $`W(t)`$ is half the difference of the two mean readouts, averaged over the central pulse $`P`$. The sign is part of the scoring rule and never enters the chosen dynamics.

## The central average

In a computational basis take $`P=X^a Z^b`$ with $`a,b`$ independent uniform residues modulo $`s`$. Here $`X`$ shifts the basis by one and $`Z`$ multiplies basis vector $`j`$ by $`e^{2\pi i j/s}`$. Averaging the phases removes off-diagonal blocks and averaging shifts equalizes the diagonal blocks. Thus on joint operators the average is the orthogonal projection

```math
\mathcal P(Y)=I_s\otimes\tau_s(Y).
```

On every fixed classical trajectory, trace preservation keeps the difference of the two probe states traceless. The central average annihilates the difference. Subsequent maps are identical for the two signs, so the score is zero. This argument allows arbitrary memory in the initial draw of the trajectory and requires independence from the pulses. The device performs a unitary on each run. Discarding the pulse label in the average implements the effect of a depolarizing channel.

Define $`\mathcal U_t(Y)=U_t Y U_t^\dagger`$, let $`R`$ denote conjugation by $`Q`$ on the probe, and set

```math
F(t)=\tau_s[\mathcal U_t R\mathcal U_t(M\otimes I_d)].
```

This is the bath part of the surviving difference, in normalized units. With the normalized Hilbert–Schmidt product, move the last two intervals and the inverse pulse to the readout side. The adjoint of $`\mathcal U_t R^{-1}\mathcal U_t`$ is $`\mathcal U_{-t}R\mathcal U_{-t}`$. The self-adjoint projection then gives

```math
W(t)=\tau_d[F(-t)F(t)] .
```

All physical durations are positive. The right side is real, even and analytic. If $`F_k`$ is the first nonzero Taylor coefficient, then

```math
W(t)=(-1)^k t^{2k}\tau_d(F_k^2)+O(t^{2k+2}).
```

The two halves therefore cannot cancel at leading order. We next show that some choice reaches order two or three in $`F`$ whenever the bath has no fixed control basis.

## A pulse can isolate a bath commutator

Use the [bath coefficients](model.md). Write $`D=\sum_i S_i\otimes B_i`$, $`L=-i[D,\cdot]`$ and $`L_0=-i[I\otimes A,\cdot]`$. Below, a bare probe operator in a joint map includes the bath identity. Since $`\tau_s LM=0`$ and $`L_0 M=0`$, both constant and linear coefficients of $`F`$ vanish. Define

```math
T_C(R,M)=\sum_{ij}\tau_s(S_j R[S_i,M]) C_{ji}.
```

Here $`R[S_i,M]`$ means applying the rotation to the commutator. A useful separation fact is that if this expression vanishes for all $`Q,M`$, every $`C_{ji}`$ vanishes.

To see it, the adjoint action of the unitaries on complex traceless matrices is irreducible. Indeed, an invariant subspace is closed under commutation with every matrix by differentiating conjugations. A nonzero off-diagonal entry can be isolated with diagonal phase averages, and permutations then give all matrix units off the diagonal. Their brackets give all traceless diagonals. A nonscalar diagonal already gives an off-diagonal element by a bracket. By Schur orthogonality, the matrix entries of this irreducible representation are linearly independent functions of the unitary. Equivalently, rotations span all linear maps on this sector over the complex numbers.

In the identity for $`T_C`$ we may consequently replace $`R`$ by the map $`Y\mapsto S_j\tau_s(XY)`$ with $`X`$ traceless. This isolates the row $`j`$ against the coordinates of $`[M,X]`$. Such commutators span the whole traceless sector. Hermitian contractions suffice by linearity and rescaling. This argument proves existence of an actual unitary pulse. The auxiliary linear map is used only in the proof.

## Second order

Expanding both exponentials gives, for $`C_{ji}=-[B_j,B_i]`$ and $`G(M)=T_C(\mathrm{id},M)=\tau_s L^2M`$,

```math
F_2=\tfrac12 G(M)+T_C(R,M)+\tfrac12 G(RM).
```

For the cross term, the first commutator produces $`-i[S_i,M]\otimes B_i`$. The second produces the bath commutator after taking the probe trace. Terms involving $`L_0`$ vanish because it kills the starting operator and commutes with the probe trace in the sense $`\tau_s L_0Y=-i[A,\tau_s Y]`$.

If this coefficient vanishes identically, choosing $`Q=I`$ first gives $`2G(M)=0`$. The separation fact then forces all $`B_i`$ to commute. Thus any pair of noncommuting coupling coefficients yields positive fourth-order contrast for some settings.

## Third order

Suppose now that the $`B_i`$ commute. Products of interactions alone give zero bath transfer at every order, by the common bath basis for $`D`$. Terms with fewer than two interactions vanish by the zero probe trace of a single commutator. A drift on the far right kills the input. On the far left it acts on a zero second-order transfer. The remaining drift lies between two interactions.

The single-interval expression $`\tau_s LL_0 LM`$ vanishes. Its probe coefficient $`\tau_s(S_j[S_i,M])`$ is antisymmetric in the two indices, whereas $`[B_j,[A,B_i]]`$ is symmetric by the Jacobi identity. The two cross terms have weights one half each. They agree because the drift commutes with $`R`$. Hence

```math
\begin{aligned}
F_3 &=\tau_s L R L_0 LM=T_C(R,M),\\
C_{ji}&=i[B_j,[A,B_i]] .
\end{aligned}
```

If the coefficient vanished for every setting, we would have $`[B_i,[A,B_i]]=0`$ for every $`i`$. In a basis diagonalizing $`B_i`$ the entries of this double commutator are $`-(b_p-b_q)^2 A_{pq}`$. Thus $`[A,B_i]=0`$ for all $`i`$. This proves the missing implication of the theorem. When the drift does rotate a coupling, some setting gives negative sixth-order contrast.

The argument gives one setting for an entire sufficiently short interval of times. The [randomized procedure](sensitivity.md) also removes the need to know which setting. The [approximation theorem](approximation.md) explains why the sixth power cannot in general be improved by changing the pulses.
